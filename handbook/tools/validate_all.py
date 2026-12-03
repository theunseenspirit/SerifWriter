"""Check the form of every syllogism in one or more handbook files.

Usage: python3 validate_all.py FILE [FILE ...]

Section numbers cited in any file may be defined in any of the files given,
so pass the Christianity volume with the later volumes to check both.

Checks:
  dup          a label used twice in one section
  indent       indentation is not 4 spaces per level of depth
  last not C   the last labeled line of a section is not C
  backslash    a line other than C lacks the closing backslash, or C has one
  orphan       a supporting line whose parent label does not exist
  undef        a cited label (P2.1, C1, ...) does not exist in the section cited
  nosection    a cited section number does not exist
  range        a range of sections runs backward or has an end that does not exist
  heading      the heading does not match the conclusion word for word
  unused       a premise or intermediate conclusion is used neither by the
               conclusion nor by any other section
  partial      a premise cites some of its supporting lines but not all
"""
import re
import sys
from collections import Counter

SEC = re.compile(r'^(#{3,4}) (\d+\.\d+(?:\.\d+)?) (.*)$')
LAB = re.compile(r'^( *)((?:P\d+(?:\.\d+)*)|C\d*): (.*)$')
SECNUM = re.compile(r'\d+\.\d+(?:\.\d+)?')
LABEL = re.compile(r'P\d+(?:\.\d+)*|C\d*|A\d+|R\d+|D\d+')


def key(s):
    return tuple(int(x) for x in s.split('.'))


def parse(path):
    lines = open(path).read().split('\n')
    secs, order, cur = {}, [], None
    for i, l in enumerate(lines):
        m = SEC.match(l)
        if m:
            cur = m.group(2)
            secs[cur] = {'line': i + 1, 'title': m.group(3), 'lines': [], 'labels': {}}
            order.append(cur)
            continue
        if cur is None:
            continue
        if l.startswith('#'):
            cur = None
            continue
        secs[cur]['lines'].append((i + 1, l))
        m = LAB.match(l)
        if m:
            secs[cur]['labels'].setdefault(m.group(2), (i + 1, len(m.group(1)), m.group(3)))
    # axioms of 1.0
    for s, d in secs.items():
        for n, l in d['lines']:
            m = re.match(r'^((?:A|R|D)\d+): (.*)$', l)
            if m:
                d['labels'][m.group(1)] = (n, 0, m.group(2))
    return lines, secs, order


def final_paren(text):
    m = re.search(r'\(([^()]*)\)\s*\\?$', text)
    return m.group(1) if m else None


def groups(paren):
    """Split a parenthetical into citation groups. A group that starts with a
    section number or label is a citation; any other group (a Bible verse, an
    author and year, an ancient source such as 'Antiquities 20.200') is not."""
    out = []
    for g in paren.split(';'):
        toks = [t.strip() for t in g.split(',') if t.strip()]
        if not toks:
            continue
        first = re.sub(r'^(any one of|each of) ', '', toks[0])
        head = first.split('–')[0]
        if SECNUM.fullmatch(head) or LABEL.fullmatch(head):
            out.append([re.sub(r'^(any one of|each of) ', '', t) for t in toks])
    return out


def local_cites(text):
    """Labels of the same section cited at the end of a line."""
    p = final_paren(text)
    out = set()
    if p is None:
        return out
    for g in groups(p):
        if SECNUM.fullmatch(g[0].split('–')[0]):
            continue
        for t in g:
            if '–' in t:
                a, b = t.split('–')
                ma, mb = re.fullmatch(r'([PC])(\d+(?:\.\d+)*)', a), re.fullmatch(r'([PC])(\d+(?:\.\d+)*)', b)
                if ma and mb:
                    pa, pb = ma.group(2).split('.'), mb.group(2).split('.')
                    for k in range(int(pa[-1]), int(pb[-1]) + 1):
                        out.add(ma.group(1) + '.'.join(pa[:-1] + [str(k)]))
                continue
            if LABEL.fullmatch(t):
                out.add(t)
    return out


def norm_conclusion(text):
    t = re.sub(r'\s*\([^()]*\)\s*$', '', text.strip())
    t = re.sub(r'^Therefore, ', '', t).rstrip('.')
    return t[:1].lower() + t[1:]


def external_cites(allsecs):
    """(section, label) pairs that some other section cites."""
    out = set()
    for s, d in allsecs.items():
        for n, l in d['lines']:
            for paren in re.findall(r'\(([^()]*)\)', l):
                for g in groups(paren):
                    ctx = None
                    for t in g:
                        if SECNUM.fullmatch(t):
                            ctx = t
                        elif ctx and ctx != s and LABEL.fullmatch(t):
                            out.add((ctx, t))
    return out


def check(path, allsecs, ext=frozenset()):
    lines, secs, order = parse(path)
    issues = []
    for s, d in secs.items():
        labs = d['labels']
        arg = [(n, l) for n, l in d['lines'] if LAB.match(l)]
        seen = set()
        for n, l in arg:
            m = LAB.match(l)
            ind, lab = len(m.group(1)), m.group(2)
            if lab in seen:
                issues.append((n, s, 'dup', lab))
            seen.add(lab)
            depth = lab.count('.') + 1 if lab.startswith('P') else 1
            if ind != 4 * (depth - 1):
                issues.append((n, s, 'indent', lab))
            if lab.startswith('P') and '.' in lab and lab.rsplit('.', 1)[0] not in labs:
                issues.append((n, s, 'orphan', lab))
        if not arg:
            continue
        last = arg[-1]
        if not re.match(r'^C: ', last[1]):
            issues.append((last[0], s, 'last not C', last[1][:40]))
        for n, l in arg[:-1]:
            if not l.endswith('\\'):
                issues.append((n, s, 'backslash', l[:40]))
        if last[1].endswith('\\'):
            issues.append((last[0], s, 'backslash', 'C has one'))
        # heading matches conclusion
        c = labs.get('C')
        if c and norm_conclusion(c[2]) != norm_conclusion(d['title']):
            issues.append((c[0], s, 'heading', d['title'][:60]))
        # every top-level premise and intermediate conclusion is used
        used = set()
        stack = ['C'] + [lab for (sec, lab) in ext if sec == s]
        used |= set(stack)
        while stack:
            x = stack.pop()
            for y in local_cites(labs.get(x, (0, 0, ''))[2]):
                if y not in used:
                    used.add(y)
                    stack.append(y)
        for lab, (n, _, _) in labs.items():
            if '.' not in lab and lab != 'C' and lab[0] in 'PC' and lab not in used:
                issues.append((n, s, 'unused', lab))
        # partial citation of supporting lines
        for lab, (n, _, text) in labs.items():
            if not lab.startswith('P'):
                continue
            kids = [k for k in labs if k.startswith(lab + '.') and k.count('.') == lab.count('.') + 1]
            if kids:
                cited = local_cites(text)
                miss = [k for k in kids if k not in cited]
                if miss and len(miss) < len(kids):
                    issues.append((n, s, 'partial', lab + ' omits ' + ', '.join(miss)))
    # references
    for s, d in secs.items():
        for n, l in d['lines']:
            for paren in re.findall(r'\(([^()]*)\)', l):
                for g in groups(paren):
                    ctx = s
                    for t in g:
                        if '–' in t and SECNUM.fullmatch(t.split('–')[0]):
                            a, b = t.split('–')
                            if a not in allsecs or b not in allsecs:
                                issues.append((n, s, 'range', t))
                            elif key(a) >= key(b) or len(key(a)) != len(key(b)):
                                issues.append((n, s, 'range', t))
                            continue
                        if SECNUM.fullmatch(t):
                            if t in allsecs:
                                ctx = t
                            else:
                                issues.append((n, s, 'nosection', t))
                                ctx = None
                            continue
                        for piece in t.split('–'):
                            piece = piece.strip()
                            if LABEL.fullmatch(piece) and ctx is not None:
                                if piece not in allsecs[ctx]['labels']:
                                    issues.append((n, s, 'undef', f'{ctx}:{piece}'))
    return secs, issues


def main(paths):
    allsecs = {}
    for p in paths:
        allsecs.update(parse(p)[1])
    ext = external_cites(allsecs)
    total = 0
    for p in paths:
        secs, issues = check(p, allsecs, ext)
        total += len(issues)
        print(f'{p}: {len(secs)} sections; {len(issues)} issues')
        if issues:
            print('  ', dict(Counter(i[2] for i in issues)))
        for x in issues[:80]:
            print('   ', x)
    return total


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
