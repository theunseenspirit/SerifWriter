import re, sys
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
start = next(i for i,l in enumerate(src) if l.startswith('### 7.6 '))
end = next(i for i,l in enumerate(src) if l.startswith('### 7.7 '))
sec = src[start:end]
# check for external refs to P2.x preceded by a section number
for l in sec:
    if re.search(r'\d+\.\d+, P2\.', l): print('EXTERNAL?', l[:120])
def sym(m):
    n = int(m.group(1)); k=(n-1)//3+1; return f"P2.[o{k}]{'abc'[(n-1)%3]}"
blocks = {}
order = []
cur = None
for l in sec:
    m = re.match(r'    P2\.(\d+): ', l)
    if m:
        n=int(m.group(1)); k=f"o{(n-1)//3+1}"
        if k not in blocks: blocks[k]=[]; order.append(k)
        cur=k
    elif not l.startswith('        '):
        cur=None
    if cur:
        blocks[cur].append(re.sub(r'(?<![\d.\w])P2\.(\d+)', sym, l))
with open(sys.argv[2],'w',encoding='utf-8') as f:
    for k in order:
        f.write(f"=== {k}\n" + '\n'.join(blocks[k]) + '\n')
print(len(order), 'blocks; section lines', start+1, end)
