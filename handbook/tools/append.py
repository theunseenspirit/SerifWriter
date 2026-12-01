import re, sys
ms_path, blocks_path, out_path, sec_out, start, order_csv = sys.argv[1:7]
START=int(start); order=order_csv.split(',')
blocks={}
for part in open(blocks_path,encoding='utf-8').read().split('=== ')[1:]:
    k,b=part.split('\n',1); blocks[k.strip()]=b.rstrip('\n')
assert set(blocks)==set(order), set(blocks)^set(order)
num={(k,ch):START+3*i+j for i,k in enumerate(order) for j,ch in enumerate('abc')}
new=[]
for k in order: new+=re.sub(r'P2\.\[(\w+)\]([abc])', lambda m: f"P2.{num[(m.group(1),m.group(2))]}", blocks[k]).split('\n')
assert not any('P2.[' in l for l in new)
lines=open(ms_path,encoding='utf-8').read().split('\n')
s=next(i for i,l in enumerate(lines) if l.startswith('### 7.6 '))
e=next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
p2=next(i for i in range(s,e) if lines[i].startswith('P2: The Bible states two'))
p3=next(i for i in range(s,e) if lines[i].startswith('P3: A proposition and its negation'))
tail=f"P2.{START-3}–P2.{START-1})"
assert lines[p2].count(tail)==1, tail
lines[p2]=lines[p2].replace(tail, f"P2.{START-3}–P2.{START-1}, "+', '.join(f"P2.{START+3*i}–P2.{START+3*i+2}" for i in range(len(order)))+')')
lines[p3:p3]=new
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
for l in sec:
    m=re.match(r'    (P2\.\d+): .*\(((?:P2\.\d+\.\d+(?:, )?)+)\)\\$', l)
    if m:
        for ref in m.group(2).split(', '):
            if not ref.startswith(m.group(1)+'.'): errs.append('bad child '+ref)
npairs=(START-1)//3+len(order)
for i in range(1,npairs+1):
    if not any(l.strip()==f"P2.{3*i}: The second requires the negation of the first.\\" for l in sec): errs.append(f'missing c {3*i}')
for l in sec[1:]:
    if l.strip() and not l.endswith('\\') and not l.startswith('C:'): errs.append('no backslash: '+l[:60])
print('pairs:', npairs, 'errors:', errs or 'none')
open(out_path,'w',encoding='utf-8').write('\n'.join(lines))
open(sec_out,'w',encoding='utf-8').write('\n'.join(sec).rstrip('\n')+'\n')
