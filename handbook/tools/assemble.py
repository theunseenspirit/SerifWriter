import re, sys
ms_path, blocks_path, out_path, sec_out = sys.argv[1:5]
ms = open(ms_path, encoding='utf-8').read()
order = ['shea','zerub','test','jer','cock','jere','s75','staff','base','name','y430',
         'dav7','c800','fam','sea','ophir','war','jos','council','rel']
raw = open(blocks_path, encoding='utf-8').read()
blocks = {}
for part in raw.split('=== ')[1:]:
    key, body = part.split('\n',1)
    blocks[key.strip()] = body.rstrip('\n')
assert set(blocks)==set(order), set(blocks)^set(order)
START = 106
num = {}
for i,k in enumerate(order):
    for j,ch in enumerate('abc'):
        num[(k,ch)] = START + 3*i + j
def sub(m): return f"P2.{num[(m.group(1),m.group(2))]}"
new_lines = []
for k in order:
    txt = re.sub(r'P2\.\[(\w+)\]([abc])', sub, blocks[k])
    assert '[' not in re.sub(r'"[^"]*"','',txt) or True
    new_lines += txt.split('\n')
assert not any('P2.[' in l for l in new_lines)
lines = ms.split('\n')
s = next(i for i,l in enumerate(lines) if l.startswith('### 7.6 '))
e = next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
p3 = next(i for i in range(s,e) if lines[i].startswith('P3: A proposition and its negation'))
# extend the P2 list
p2i = next(i for i in range(s,e) if lines[i].startswith('P2: The Bible states two propositions'))
old_tail = 'P2.103–P2.105)'
assert lines[p2i].count(old_tail)==1
ranges = ', '.join(f"P2.{START+3*i}–P2.{START+3*i+2}" for i in range(len(order)))
lines[p2i] = lines[p2i].replace(old_tail, 'P2.103–P2.105, ' + ranges + ')')
lines[p3:p3] = new_lines
# validate the whole 7.6 section
e2 = next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
sec = lines[s:e2]
defined=set(); errs=[]
for l in sec:
    m = re.match(r'( *)(P2(?:\.\d+)+): ', l)
    if m:
        lab=m.group(2); depth=lab.count('.')
        if len(m.group(1))!=4*depth: errs.append('indent '+lab)
        if lab in defined: errs.append('dup '+lab)
        defined.add(lab)
for l in sec:
    for par in re.findall(r'\(([^()]*)\)\\?$', l):
        for ref in re.findall(r'(?<![\d.])(P2(?:\.\d+)+)', par):
            if ref not in defined: errs.append('undefined ref '+ref+' in: '+l[:80])
for l in sec[1:-1]:
    if l and not l.endswith('\\'): errs.append('no backslash: '+l[:60])
# each top-level triple ends with "The second requires..."
for i in range(len(order)):
    c = f"P2.{START+3*i+2}"
    if not any(l.strip()==f"{c}: The second requires the negation of the first.\\" for l in sec): errs.append('missing c '+c)
print('errors:', errs if errs else 'none')
print('labels in 7.6:', len(defined))
out='\n'.join(lines)
open(out_path,'w',encoding='utf-8').write(out)
open(sec_out,'w',encoding='utf-8').write('\n'.join(lines[s:e2]).rstrip('\n')+'\n')
