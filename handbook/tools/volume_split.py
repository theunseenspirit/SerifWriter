import re, sys
SRC, OUT_MAIN, OUT_LATER = sys.argv[1:4]
L = open(SRC).read().split('\n')

cut = L.index('# Part IV: Islam')
main = L[:cut]
while main and main[-1] == '':
    main.pop()
later = L[cut:]

# ---------- restructure 7.8 in the main volume ----------
s = next(i for i, l in enumerate(main) if l.startswith('### 7.8 '))
e = next(i for i, l in enumerate(main) if l.startswith('### 7.9 '))
blk = main[s:e]
while blk and blk[-1] == '':
    blk.pop()
assert blk[1] == 'P1: A text is infallible when it states no false proposition about faith or practice.\\'
PRINCIPLE = 'When a text states something of God as what God is, or because of what God is, it states it as true of God at all times.'
assert blk[2] == 'P2: ' + PRINCIPLE + '\\'
assert blk[3].startswith('P3: The Bible states two propositions about what God does, one requiring the negation of the other. (any one of')
tail_start = next(i for i, l in enumerate(blk) if l.startswith('P4: '))
expected_tail = [
    'P4: A proposition and its negation cannot both be true. (1.0, A2)\\',
    'C1: So the Bible states two propositions about what God does that cannot both be true. (P3, P4)\\',
    'P5: If two propositions cannot both be true, at least one of them is not true.\\',
    'P6: A proposition is false when it is not true. (1.0, D2)\\',
    'C2: So the Bible states at least one false proposition about what God does. (C1, P5, P6)\\',
    'P7: A proposition about what God does is a proposition about faith or practice.\\',
    'C3: So the Bible states at least one false proposition about faith or practice. (C2, P7)\\',
    'C: Therefore, the Bible is not infallible. (P1, C3)',
]
assert blk[tail_start:] == expected_tail, blk[tail_start:]
body = blk[4:tail_start]
quads = []
for l in body:
    m = re.match(r'^    P3\.(\d+): ', l)
    if m and int(m.group(1)) % 4 == 1:
        quads.append([])
    quads[-1].append(l)
assert len(quads) == 11

TOPICS = [
    "he regrets",
    "he punishes children for their fathers' sins",
    "he tempts anyone",
    "he justified Abraham by works",
    "he commanded Israel about sacrifices when he brought them out of Egypt",
    "he lies",
    "he knows all that is in every person's heart",
    "he desires the death of the wicked",
    "he commanded Israel to offer their children by fire",
    "he grows weary",
    "he will always keep a Levitical priest offering sacrifices before him",
]

LABEL = re.compile(r'(?<![\w.])P3\.(\d+)((?:\.\d+)*)(?![\w])')
new = [
    '### 7.8 The Bible is not infallible',
    'P1: A text is infallible when it states no false proposition about faith or practice.\\',
    'P2: The Bible states at least one false proposition about faith or practice. (7.9)\\',
    'C: Therefore, the Bible is not infallible. (P1, P2)',
    '',
    '### 7.9 The Bible states at least one false proposition about faith or practice',
    'P1: The Bible states two propositions about what God does, one requiring the negation of the other. (any one of 7.9.1–7.9.11)\\',
    'P2: A proposition and its negation cannot both be true. (1.0, A2)\\',
    'C1: So the Bible states two propositions about what God does that cannot both be true. (P1, P2)\\',
    'P3: If two propositions cannot both be true, at least one of them is not true.\\',
    'P4: A proposition is false when it is not true. (1.0, D2)\\',
    'C2: So the Bible states at least one false proposition about what God does. (C1, P3, P4)\\',
    'P5: A proposition about what God does is a proposition about faith or practice.\\',
    'C: Therefore, the Bible states at least one false proposition about faith or practice. (C2, P5)',
]
for k, q in enumerate(quads, 1):
    a = 4*k - 3
    uses_principle = '(P2, ' in q[0]
    def rep(m):
        n = int(m.group(1)); rest = m.group(2)
        assert (n + 3) // 4 == k, (k, m.group(0))
        role = {1: 'P1', 2: 'P2', 3: 'P3', 0: 'P4'}[n % 4]
        if role == 'P1' and uses_principle and rest:
            parts = rest.split('.')[1:]
            parts[0] = str(int(parts[0]) + 1)
            rest = '.' + '.'.join(parts)
        return role + rest
    topic = f'about what God does, on whether {TOPICS[k-1]},'
    new.append('')
    new.append(f'#### 7.9.{k} The Bible states two propositions {topic} one requiring the negation of the other')
    for i, l in enumerate(q):
        assert l.startswith('    ')
        x = LABEL.sub(rep, l[4:])
        if i == 0 and uses_principle:
            assert '(P2, P1.2' in x, x
            x = x.replace('(P2, P1.2', '(P1.1, P1.2', 1)
            new.append(x)
            new.append('    P1.1: ' + PRINCIPLE + '\\')
            continue
        assert not re.search(r'\(P2[,)]', x) or i > 0, x
        new.append(x)
    assert new[-2] == 'P3: The second requires the negation of the first.\\', (k, new[-2])
    assert new[-1] == 'P4: Both are propositions about what God does.\\', (k, new[-1])
    new.append(f'C: Therefore, the Bible states two propositions {topic} one requiring the negation of the other. (P1, P2, P3, P4)')
new.append('')

# ---------- renumber 7.9..7.23 -> 7.10..7.24 everywhere else ----------
SKIP = ('Rig Veda 7.18', 'Analects 7.21')
def renum(l):
    if any(x in l for x in SKIP):
        return l
    return re.sub(r'(?<![\w.])7\.(\d+)(?![\d])',
                  lambda m: f'7.{int(m.group(1))+1}' if 9 <= int(m.group(1)) <= 23 else m.group(0), l)
before = [renum(l) for l in main[:s]]
after = [renum(l) for l in main[e:]]
later = [renum(l) for l in later]
main = before + new + after

txt = '\n'.join(main)
a, b = '(7.7; 7.8, C3)', '(7.7; 7.9)'
assert txt.count(a) == 1
txt = txt.replace(a, b)

# ---------- introduction ----------
i0 = txt.index('# Introduction\n')
i1 = txt.index('# Part I: Foundations')
INTRO = '''# Introduction

This book asks whether Christianity is true.
It answers by evidence and reason alone, and holds Christianity to the same test it would hold any religion to.
It examines Christianity from every side from which it is argued for or can be tested.
Part I sets out how we know what is true, why the common arguments for any religion do not show that it is true, and why people believe.
Part II examines the arguments for God, the arguments against God, and the arguments against God that do not succeed.
Part III examines Christianity itself: the Bible on its own terms, where it states propositions that cannot all be true; the Bible against the evidence, from creation to prophecy; the resurrection; the arguments Christians give for their faith; and the conservative and liberal readings of the Bible.
An argument shows that its conclusion is true only if it is valid and its premises are true, and of each argument for Christianity the book shows that it is invalid or rests on a premise that has not been shown to be true.
Its conclusion is that we should not believe that Christianity is true, and that this would change if the evidence changed; it closes by answering objections to its method.
The book is one argument: each section draws one conclusion from premises that are self-evident, supported by evidence, or shown in another section.
In each section, P1, P2, and so on are premises, the lines beneath a premise support it, C is the conclusion, and the parentheses give what each line rests on.

'''
txt = txt[:i0] + INTRO + txt[i1:]
open(OUT_MAIN, 'w').write(txt.rstrip('\n') + '\n')
open(OUT_LATER, 'w').write('# For later volumes: Parts IV–XIV\n\n' + '\n'.join(later).rstrip('\n') + '\n')
print('ok')
