import re, sys
L = open(sys.argv[1]).read().split('\n')
SEC = re.compile(r'^(#{3,4}) (\d+\.\d+(?:\.\d+)?) ')
LAB = re.compile(r'^( *)((?:P\d+(?:\.\d+)*)|C\d*): ')
secs = {}
cur = None
for i, l in enumerate(L):
    m = SEC.match(l)
    if m:
        cur = m.group(2); secs[cur] = {'line': i+1, 'labels': {}, 'lines': []}
        continue
    if cur is None: continue
    if l.startswith('#'):
        cur = None; continue
    secs[cur]['lines'].append((i+1, l))
issues = []
order = list(secs)
pos = {s: k for k, s in enumerate(order)}
for s, d in secs.items():
    labs = d['labels']
    arg = [(n, l) for n, l in d['lines'] if LAB.match(l)]
    for n, l in arg:
        m = LAB.match(l); ind, lab = len(m.group(1)), m.group(2)
        if lab in labs: issues.append((n, s, 'dup', lab))
        labs[lab] = n
        depth = lab.count('.') + 1 if lab.startswith('P') else 1
        if ind != 4*(depth-1): issues.append((n, s, 'indent', lab))
    if arg:
        last = arg[-1]
        if not re.match(r'^C: ', last[1]): issues.append((last[0], s, 'last not C', last[1][:40]))
        for n, l in arg[:-1]:
            if not l.endswith('\\'): issues.append((n, s, 'no backslash', l[:40]))
        if last[1].endswith('\\'): issues.append((last[0], s, 'C has backslash', ''))
    # parent existence
    for lab in labs:
        if lab.startswith('P') and '.' in lab:
            par = lab.rsplit('.', 1)[0]
            if par not in labs: issues.append((labs[lab], s, 'orphan', lab))
for s, d in secs.items():
    for n, l in d['lines']:
        for par in re.findall(r'\(([^()]*)\)', l):
            for g in par.split(';'):
                toks = [t.strip() for t in g.split(',')]
                ctx = s
                for t in toks:
                    t2 = re.sub(r'^any one of ', '', t)
                    if re.fullmatch(r'\d+\.\d+(?:\.\d+)?', t2):
                        if t2 in secs:
                            ctx = t2
                        continue
                    for piece in re.split(r'–', t2):
                        piece = piece.strip()
                        if re.fullmatch(r'(P\d+(?:\.\d+)*|C\d*)', piece):
                            target = secs.get(ctx)
                            if target is None or piece not in target['labels']:
                                issues.append((n, s, 'undef', f'{ctx}:{piece}'))
            # section refs that look like sections but don't exist
            for t in re.findall(r'(?<![\w.:])(\d+\.\d+(?:\.\d+)?)(?![\w.:])', par):
                pass
print(len(secs), 'sections;', len(issues), 'issues')
from collections import Counter
print(Counter(i[2] for i in issues))
for x in issues[:60]: print(x)
