import re, sys
ms_path, all_path, rep_path, out_path, sec_out = sys.argv[1:6]
def load(p):
    d={}; order=[]
    for part in open(p,encoding='utf-8').read().split('=== ')[1:]:
        k,b=part.split('\n',1); d[k.strip()]=b.rstrip('\n'); order.append(k.strip())
    return d,order
allb, order = load(all_path)
rep, _ = load(rep_path)
for k in rep: assert k in allb; allb[k]=rep[k]
# s75 (q42): point the Stephen rebuttal at q17
q=allb['q42']
old=re.search(r'\n            P2\.\[q42\]b\.2\.4: .*?\n                P2\.\[q42\]b\.2\.4\.1: [^\n]*', q, re.S).group(0)
q=q.replace(old, '\n            P2.[q42]b.2.4: That Acts records truly what Stephen said, and Stephen erred, is unlikely. (P2.[q17]b.2.3.1; 7.2)\\')
allb['q42']=q
def sub(m):
    k=int(m.group(1)); return f"P2.{3*k-2+'abc'.index(m.group(2))}"
new=[]
for k in order: new += re.sub(r'P2\.\[q(\d+)\]([abc])', sub, allb[k]).split('\n')
assert not any('P2.[' in l for l in new)
lines=open(ms_path,encoding='utf-8').read().split('\n')
s=next(i for i,l in enumerate(lines) if l.startswith('### 7.6 '))
e=next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
p2=next(i for i in range(s,e) if lines[i].startswith('P2: The Bible states two'))
p3=next(i for i in range(s,e) if lines[i].startswith('P3: A proposition and its negation'))
lines[p2+1:p3]=new
e2=next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
sec=lines[s:e2]
defined=set(); errs=[]
for l in sec:
    m=re.match(r'( *)(P2(?:\.\d+)+): ',l)
    if m:
        lab=m.group(2)
        if len(m.group(1))!=4*lab.count('.'): errs.append('indent '+lab)
        if lab in defined: errs.append('dup '+lab)
        defined.add(lab)
for l in sec:
    for par in re.findall(r'\(([^()]*)\)\\?$', l):
        for ref in re.findall(r'(?<![\d.])(P2(?:\.\d+)+)', par):
            if ref not in defined: errs.append('undef '+ref+' :: '+l[:70])
# each listed support in a parenthetical of a top-level a/b line must be a direct child
for l in sec:
    m=re.match(r'    (P2\.\d+): .*\(((?:P2\.\d+\.\d+(?:, )?)+)\)\\$', l)
    if m:
        for ref in m.group(2).split(', '):
            if not ref.startswith(m.group(1)+'.'): errs.append('bad child '+ref)
for i in range(1,56):
    if not any(l.strip()==f"P2.{3*i}: The second requires the negation of the first.\\" for l in sec): errs.append(f'missing c {3*i}')
top=[l for l in sec if re.match(r'    P2\.\d+: ',l)]
print('top-level lines:', len(top), 'errors:', errs or 'none')
open(out_path,'w',encoding='utf-8').write('\n'.join(lines))
open(sec_out,'w',encoding='utf-8').write('\n'.join(sec).rstrip('\n')+'\n')
