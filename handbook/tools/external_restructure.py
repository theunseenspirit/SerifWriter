import re, sys
MAIN_IN, LATER_IN, MAIN_OUT, LATER_OUT = sys.argv[1:5]
L = open(MAIN_IN).read().split('\n')
later = open(LATER_IN).read()

CHAPS = [f'{n}.1' for n in range(13, 29)]
TAIL = 'and the evidence for its negation is stronger than the evidence for it'
LABEL = re.compile(r'(?<![\w.])P2\.(\d+)((?:\.\d+)*)(?![\w])')


def role(n):
    return (n + 2) // 3, {1: 'P1', 2: 'P2', 0: 'P3'}[n % 3]


def statement(aline):
    text = re.sub(r'^P2\.\d+: ', '', aline.strip()).rstrip('\\').rstrip()
    text = re.sub(r'\s*\([^()]*\)$', '', text)
    if ':' in text:
        text = text.split(':', 1)[0]
    return text.rstrip('.,;')


def fixpar_factory(chap):
    def fixpar(pm):
        inner = pm.group(1)
        if '@@' not in inner:
            return pm.group(0)
        out = []
        for g in [g.strip() for g in inner.split(';')]:
            toks = [t.strip() for t in g.split(',')]
            local, cross, order = [], {}, []
            for t in toks:
                cm = re.match(r'@@(\d+)@@(.*)', t)
                if cm:
                    j = cm.group(1)
                    if j not in cross:
                        cross[j] = []; order.append(j)
                    cross[j].append(cm.group(2))
                else:
                    local.append(t)
            if local:
                out.append(', '.join(local))
            for j in order:
                out.append(f'{chap}.{j}, ' + ', '.join(cross[j]))
        return '(' + '; '.join(out) + ')'
    return fixpar


# ---------- remap references from elsewhere ----------
def remap_group(g):
    toks = [t.strip() for t in g.split(',')]
    m = re.fullmatch(r'(any one of )?((1[3-9]|2[0-8])\.1)', toks[0])
    if not m or len(toks) < 2 or not toks[1].startswith('P2.'):
        return None
    chap = m.group(2)
    byk, order, whole = {}, [], []
    for t in toks[1:]:
        rm = re.fullmatch(r'P2\.(\d+)–P2\.(\d+)', t)
        if rm:
            a, b = int(rm.group(1)), int(rm.group(2))
            assert a % 3 == 1 and b == a + 2 or (a % 3 == 1 and b % 3 == 0), t
            ka, kb = (a + 2) // 3, (b + 2) // 3
            whole.append(f'{chap}.{ka}' if ka == kb else f'{chap}.{ka}–{chap}.{kb}')
            continue
        lm = re.fullmatch(r'P2\.(\d+)((?:\.\d+)*)', t)
        assert lm, (g, t)
        j, r = role(int(lm.group(1)))
        if j not in byk:
            byk[j] = []; order.append(j)
        byk[j].append(r + lm.group(2))
    parts = []
    if whole:
        parts.append(', '.join(whole))
    for j in order:
        parts.append(f'{chap}.{j}, ' + ', '.join(byk[j]))
    return '; '.join(parts)


def remap(text):
    def fix(pm):
        groups = pm.group(1).split(';')
        out, changed = [], False
        for g in groups:
            r = remap_group(g.strip())
            if r is None:
                out.append(g.strip())
            else:
                out.append(r); changed = True
        return '(' + '; '.join(out) + ')' if changed else pm.group(0)
    return re.sub(r'\(([^()]*)\)', fix, text)



headings_report = []
for chap in CHAPS:
    s = next(i for i, l in enumerate(L) if l.startswith(f'### {chap} '))
    e = next(i for i in range(s + 1, len(L)) if L[i].startswith('#'))
    blk = L[s:e]
    while blk and blk[-1] == '':
        blk.pop()
    p2 = next(i for i, l in enumerate(blk) if l.startswith('P2: '))
    c = next(i for i, l in enumerate(blk) if l.startswith('C: '))
    assert blk[1].startswith('P1: A proposition is unlikely'), chap
    assert c == len(blk) - 1, chap
    items = blk[p2 + 1:c]
    triples = []
    for l in items:
        m = re.match(r'^    P2\.(\d+): ', l)
        if m and int(m.group(1)) % 3 == 1:
            triples.append([])
        triples[-1].append(l)
    k_max = len(triples)
    # chapter P2 header
    head = re.sub(r'\((?:any one of )?P2\.1[^()]*\)\\$', f'(any one of {chap}.1–{chap}.{k_max})\\\\' if k_max > 1 else f'({chap}.1)\\\\', blk[p2])
    assert head != blk[p2], (chap, blk[p2])
    new = [blk[0], blk[1], head, blk[c]]
    for k, tr in enumerate(triples, 1):
        stmt = statement(tr[0])
        assert stmt.startswith('The Bible states'), (chap, k, stmt)
        headings_report.append(f'{chap}.{k} {stmt}')
        def rep(m, k=k):
            n = int(m.group(1)); rest = m.group(2)
            j, r = role(n)
            return (r if j == k else f'@@{j}@@{r}') + rest
        new.append('')
        new.append(f'#### {chap}.{k} {stmt}, {TAIL}')
        for l in tr:
            assert l.startswith('    '), (chap, l)
            x = remap(l[4:])
            lm = re.match(r'^(\s*)(P2\.\d+(?:\.\d+)*)(: .*)$', x)
            assert lm, (chap, k, x)
            x = lm.group(1) + LABEL.sub(rep, lm.group(2)) + lm.group(3)
            def conv(pm, rep=rep):
                gs = []
                for g in pm.group(1).split(';'):
                    gg = g.strip()
                    if re.match(r'^(any one of )?\d+\.\d+', gg):
                        gs.append(gg)
                    else:
                        for tk in re.split(r'[,]', gg):
                            assert not re.fullmatch(r'C\d*|P[013-9]\d*', tk.strip()), (chap, k, x)
                        gs.append(LABEL.sub(rep, gg))
                return '(' + '; '.join(gs) + ')'
            x = re.sub(r'\(([^()]*)\)', conv, x)
            x = re.sub(r'\(([^()]*)\)', fixpar_factory(chap), x)
            assert '@@' not in x, x
            new.append(x)
        assert new[-1].endswith('\\'), new[-1]
        low = stmt[0].lower() + stmt[1:]
        new.append(f'C: Therefore, {low}, {TAIL}. (P1, P2, P3)')
    # fix the chapter's own subsection references in its P2 header line are done; splice
    L[s:e] = new + ['']

txt = '\n'.join(L)


txt = remap(txt)
later = remap(later)
open(MAIN_OUT, 'w').write(txt)
open(LATER_OUT, 'w').write(later)
open('/tmp/headings.txt', 'w').write('\n'.join(headings_report))
print('ok', len(headings_report))
