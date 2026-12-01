#!/usr/bin/env python3
"""Reference checker for all-books-combined-with-parts.txt.

Counts:
  bad refs      - section numbers cited in a parenthetical that do not exist,
                  or that are not earlier than the citing section
  missing labels- cited labels (P2.1, C1, A3 ...) that do not exist in the
                  section they point to
  possible pairs- a line ending "is possible." followed by a line citing (1.17)
  wording       - (diagnostic) lines citing exactly one other section/label
                  whose wording differs from that label's wording
Usage: check.py [book] [-v]
"""
import re, sys

path = 'all-books-combined-with-parts.txt'
verbose = '-v' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('-')]
if args:
    path = args[0]
lines = open(path, encoding='utf-8').read().split('\n')

SEC = re.compile(r'^### (\d+\.\d+) (.*)$')
LAB = re.compile(r'^\s*((?:[PCADR]\d+(?:\.\d+)*)|C): (.*)$')
SECTOK = re.compile(r'^\d+\.\d+$')
LABTOK = re.compile(r'^(?:[PCADR]\d+(?:\.\d+)*|C)$')

sections = {}   # num -> dict(idx, title, labels{label: text})
order = []
cur = None
line_sec = []
for i, ln in enumerate(lines):
    m = SEC.match(ln)
    if m:
        cur = m.group(1)
        if cur in sections:
            print(f'DUPLICATE SECTION {cur} at line {i+1}')
        sections[cur] = {'idx': len(order), 'title': m.group(2), 'labels': {}, 'line': i + 1}
        order.append(cur)
    else:
        m2 = LAB.match(ln)
        if m2 and cur:
            lab = m2.group(1)
            if lab in sections[cur]['labels'] and verbose:
                print(f'  duplicate label {cur} {lab} line {i+1}')
            sections[cur]['labels'][lab] = m2.group(2)
    line_sec.append(cur)

TRAIL = re.compile(r'\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*$')

def strip_cite(text):
    return TRAIL.sub('', text).strip()

def label_text(sec, lab):
    if lab is None:
        c = sections[sec]['labels'].get('C')
        if c:
            t = strip_cite(c)
            return re.sub(r'^Therefore, ', '', t)
        return sections[sec]['title']
    t = sections[sec]['labels'].get(lab)
    return strip_cite(t) if t is not None else None

def norm(t):
    t = re.sub(r'^(So|Therefore),? ', '', t)
    t = t.rstrip('.').strip()
    return t[:1].upper() + t[1:]

def expand(tok):
    # "P2.1–P2.3" -> endpoints
    parts = re.split(r'[–-]', tok)
    return [p.strip() for p in parts if p.strip()]

bad_refs, missing, pairs, wording = [], [], [], []
for i, ln in enumerate(lines):
    s = line_sec[i]
    if s is None:
        continue
    m2 = LAB.match(ln)
    for par in re.findall(r'\(([^()]*)\)', ln):
        refs = []  # (sec or None, label or None)
        for chunk in par.split(';'):
            chunk = re.sub(r'^\s*any one of\s+', '', chunk.strip())
            toks = [t.strip() for t in chunk.split(',') if t.strip()]
            if not toks:
                continue
            first = toks[0]
            if SECTOK.match(first):
                tsec = first
                labs = []
                for t in toks[1:]:
                    for e in expand(t):
                        if LABTOK.match(e):
                            labs.append(e)
                        elif SECTOK.match(e):
                            refs.append((e, None))
                if labs:
                    refs.extend((tsec, l) for l in labs)
                else:
                    refs.append((tsec, None))
            elif all(LABTOK.match(e) for t in toks for e in expand(t)):
                for t in toks:
                    for e in expand(t):
                        refs.append((None, e))
            else:
                # e.g. "Genesis 1:9, 1:14" or "Manu 2.10": not a reference chunk
                continue
        ext = []
        for tsec, lab in refs:
            if tsec is None:
                if lab not in sections[s]['labels']:
                    missing.append((i + 1, s, f'{lab} (local)'))
                continue
            if tsec not in sections:
                bad_refs.append((i + 1, s, f'{tsec} missing'))
                continue
            if sections[tsec]['idx'] >= sections[s]['idx']:
                bad_refs.append((i + 1, s, f'{tsec} forward'))
            if lab and lab not in sections[tsec]['labels']:
                missing.append((i + 1, s, f'{tsec}, {lab}'))
            ext.append((tsec, lab))
        # wording check: the trailing parenthetical cites exactly one external label and nothing else
        if m2 and par == (TRAIL.search(ln).group(1) if TRAIL.search(ln) else None):
            pure = re.fullmatch(r'\s*\d+\.\d+(\s*,\s*[PCADR]\d*(?:\.\d+)*)?\s*', par)
            if pure and len(refs) == 1 and len(ext) == 1:
                tsec, lab = ext[-1]
                if tsec in sections and (lab is None or lab in sections[tsec]['labels']):
                    want = label_text(tsec, lab)
                    have = strip_cite(m2.group(2))
                    if want is not None and norm(have) != norm(want):
                        wording.append((i + 1, s, f'({tsec}{", " + lab if lab else ""})', have, want))
    if ln.rstrip().endswith('is possible.') and i + 1 < len(lines) and '(1.17)' in lines[i + 1]:
        pairs.append((i + 1, s, ln.strip()[:80]))

def show(name, items):
    print(f'{name}: {len(items)}')
    if verbose:
        for it in items:
            print('   ', ' | '.join(str(x) for x in it))

show('bad refs (forward or missing sections)', bad_refs)
show('missing labels', missing)
show('"is possible." + (1.17) pairs', pairs)
show('single-label wording mismatches (diagnostic)', wording)
print(f'sections: {len(order)}')
