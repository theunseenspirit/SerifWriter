import sys, re
sys.path.insert(0, '/home/claude/scripts')
from edlib import Doc, renumber_tokens

# 41. Put 13.1 sub-arguments in the order of the days of creation
old_to_new = {1: 1, 9: 2, 3: 3, 5: 4, 4: 5, 2: 6, 8: 7, 6: 8, 7: 9, 10: 10}
mapping = {f"13.1.{o}": f"13.1.{n}" for o, n in old_to_new.items() if o != n}

d = Doc('/home/claude/work/Handbook_v16c.md')
lines = d.t.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('#### 13.1.1 '))
end = next(i for i, l in enumerate(lines) if l.startswith('## The sky'))
blocks = {}
cur = None
for l in lines[start:end]:
    m = re.match(r'#### 13\.1\.(\d+) ', l)
    if m:
        cur = int(m.group(1)); blocks[cur] = []
    blocks[cur].append(l)
assert sorted(blocks) == list(range(1, 11))
new_to_old = {n: o for o, n in old_to_new.items()}
out = []
for n in range(1, 11):
    b = blocks[new_to_old[n]]
    while b and b[-1] == '':
        b = b[:-1]
    out += b + ['']
lines = lines[:start] + out + lines[end:]
d.t = renumber_tokens('\n'.join(lines), mapping)
d.save('/home/claude/work/Handbook_v16.md')

# Later volumes: 13.1 renumbering and 30.24 -> 30.36
L = Doc('/home/claude/work/Later_v13.md')
L.t = renumber_tokens(L.t, mapping)
L.t = renumber_tokens(L.t, {"30.24": "30.36"})
L.save('/home/claude/work/Later_v14.md')
print('ok')
