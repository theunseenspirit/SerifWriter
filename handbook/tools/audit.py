"""Check the handbook as one argument.

Usage: python3 audit.py FILE [FILE ...] [--final 33.1,33.2,33.3,34.15]

Reports:
  unreached    sections that no chain of citations leads to from the final
               conclusions (the book is meant to be one argument)
  circular     sections that rest on themselves through a chain of citations
  restated     premises whose only supporting line says the same thing, or the
               same thing with its quotation (taking one part of a line that
               says 'A, and B' is a step of logic, and is not reported)
  wording      lines that restate a cited conclusion in other words
               (a warning: a line may cite a conclusion it does not restate)
"""
import re
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from validate_all import parse, groups, SECNUM, key  # noqa: E402

LAB = re.compile(r'^( *)((?:P\d+(?:\.\d+)*)|C\d*): (.*)$')


def section_refs(secs, allsecs, order):
    refs = defaultdict(set)
    for s, d in secs.items():
        for n, l in d['lines']:
            for paren in re.findall(r'\(([^()]*)\)', l):
                for g in groups(paren):
                    for t in g:
                        if '–' in t and SECNUM.fullmatch(t.split('–')[0]):
                            a, b = t.split('–')
                            if a in allsecs and b in allsecs:
                                for x in order:
                                    if len(key(x)) == len(key(a)) and key(a) <= key(x) <= key(b):
                                        refs[s].add(x)
                        elif SECNUM.fullmatch(t) and t in allsecs:
                            refs[s].add(t)
    return refs


def body(t):
    t = t.rstrip('\\').strip()
    t = re.sub(r'\s*\([^()]*\)$', '', t).strip()
    t = re.sub(r'^(Therefore|So),? ', '', t)
    return t.rstrip('.')


def main(argv):
    final = ['33.1', '33.2', '33.3', '34.15']
    if '--final' in argv:
        i = argv.index('--final')
        final = argv[i + 1].split(',')
        argv = argv[:i] + argv[i + 2:]
    allsecs, order, per = {}, [], {}
    for p in argv:
        lines, secs, o = parse(p)
        allsecs.update(secs)
        order += o
        per[p] = secs
    refs = section_refs(allsecs, allsecs, order)

    # unreached
    first = per[argv[0]]
    seen, stack = set(final), list(final)
    while stack:
        x = stack.pop()
        for y in refs[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    unreached = [s for s in first if s not in seen]
    print(f'unreached from {",".join(final)}: {len(unreached)} of {len(first)}')
    if unreached:
        others = set()
        for p2 in argv[1:]:
            for s2 in per[p2]:
                others |= refs[s2]
        print('   cited only by the other files:', ' '.join(u for u in unreached if u in others) or '-')
        print('   cited nowhere:', ' '.join(u for u in unreached if u not in others) or '-')

    # circular: a section depends on the conclusions it cites; a citation of
    # one of another section's premises depends only on what that premise cites
    def line_refs(text):
        out = []
        for paren in re.findall(r'\(([^()]*)\)', text):
            for g in groups(paren):
                ctx = None
                for t in g:
                    if '–' in t and SECNUM.fullmatch(t.split('–')[0]):
                        a, b = t.split('–')
                        if a in allsecs and b in allsecs:
                            for x in order:
                                if len(key(x)) == len(key(a)) and key(a) <= key(x) <= key(b):
                                    out.append((x, None))
                        ctx = None
                    elif SECNUM.fullmatch(t):
                        ctx = t if t in allsecs else None
                        if ctx and (len(g) == 1 or not re.fullmatch(r'P[\d.]+', g[g.index(t) + 1] if g.index(t) + 1 < len(g) else '')):
                            out.append((ctx, None))
                    elif ctx and re.fullmatch(r'P[\d.]+', t):
                        out.append((ctx, t))
        return out

    memo = {}

    def premise_deps(s, lab, trail=()):
        if (s, lab) in memo:
            return memo[(s, lab)]
        if (s, lab) in trail:
            return set()
        deps = set()
        for l2, (_, _, text) in allsecs[s]['labels'].items():
            if l2 == lab or l2.startswith(lab + '.'):
                for t, pl in line_refs(text):
                    if pl is None:
                        deps.add(t)
                    elif t != s:
                        deps |= premise_deps(t, pl, trail + ((s, lab),))
        memo[(s, lab)] = deps
        return deps

    dep = defaultdict(set)
    for s, d in allsecs.items():
        for n, l in d['lines']:
            for t, pl in line_refs(l):
                if pl is None:
                    dep[s].add(t)
                elif t != s:
                    dep[s] |= premise_deps(t, pl)

    index, low, onstack, st, comps, counter = {}, {}, set(), [], [], [0]
    sys.setrecursionlimit(100000)

    def strong(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        st.append(v)
        onstack.add(v)
        for w in dep[v]:
            if w not in index:
                strong(w)
                low[v] = min(low[v], low[w])
            elif w in onstack:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = st.pop()
                onstack.discard(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1 or v in dep[v]:
                comps.append(comp)
    for v in order:
        if v not in index:
            strong(v)
    print(f'circular: {len(comps)}')
    for c in comps:
        print('  ', ' '.join(sorted(c, key=key)))

    # restated premises and wording
    restated, wording = [], []
    for p, secs in per.items():
        for s, d in secs.items():
            lab = d['labels']
            for l, (n, _, text) in lab.items():
                kids = [k for k in lab if k.startswith(l + '.') and k.count('.') == l.count('.') + 1]
                if len(kids) == 1 and not any(k.startswith(kids[0] + '.') for k in lab):
                    a, b = body(text), body(lab[kids[0]][2])
                    if a and (a == b or b.startswith(a + ':') or b.startswith(a + ',  ') or a.endswith(': ' + b)):
                        restated.append((p, n, s, l))
                m = re.search(r'\(([^()]*)\)\s*\\?$', text)
                if not m:
                    continue
                ref = m.group(1).strip()
                target = None
                if SECNUM.fullmatch(ref) and ref in allsecs:
                    target = allsecs[ref]['title']
                mm = re.fullmatch(r'(\d+\.\d+(?:\.\d+)?), ((?:P\d+(?:\.\d+)*)|C\d*|A\d|R\d|D\d)', ref)
                if mm and mm.group(1) in allsecs and mm.group(2) in allsecs[mm.group(1)]['labels']:
                    target = body(allsecs[mm.group(1)]['labels'][mm.group(2)][2])
                if target is None:
                    continue
                a, b = body(text), target
                a, b = a[:1].lower() + a[1:], b[:1].lower() + b[1:]
                if a != b and not b.startswith(a) and not a.startswith(b):
                    wording.append((p, n, s, l, ref))
    print(f'restated: {len(restated)}')
    for x in restated:
        print('  ', x)
    print(f'wording (warnings): {len(wording)}')
    for x in wording:
        print('  ', x)
    return len(comps) + len(restated)


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
