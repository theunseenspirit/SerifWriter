import re, sys
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
s = next(i for i,l in enumerate(lines) if l.startswith('### 7.6 '))
e = next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
def sym(m):
    n=int(m.group(1)); return f"P2.[q{(n-1)//3+1}]{'abc'[(n-1)%3]}"
out=[]; cur=None
for l in lines[s:e]:
    m=re.match(r'    P2\.(\d+): ', l)
    if m:
        k=f"q{(int(m.group(1))-1)//3+1}"
        if k!=cur: out.append(f"=== {k}"); cur=k
    elif not l.startswith('        '): cur=None; continue
    out.append(re.sub(r'(?<![\d.\w])P2\.(\d+)', sym, l))
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out)+'\n')
