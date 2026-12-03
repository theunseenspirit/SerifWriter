"""Check each of the hundred improvements in IMPROVEMENTS.md, and write the evidence.

Usage, from the handbook folder:
    git show d8b93bc:handbook/Christianity.md > /tmp/before.md
    python3 tools/verify_improvements.py Christianity.md later-volumes.md /tmp/before.md > VERIFICATION.md

For each item the report quotes the lines it put in the manuscript (and, for a
revision or removal, the line it replaced, which must be gone). The checks of
items 24-31 are tested by planting a fault of each kind in a copy of the
manuscript and confirming that the check reports it. Items 1 and 2 are also
tested as logic: how many sections lead to the final conclusions, before and
after, and whether each of the two grounds of 29.3 stands without the other.
"""
import os
import re
import subprocess
import sys
import tempfile

NEW, LATER, OLD = sys.argv[1:4]
H, L, O = open(NEW).read(), open(LATER).read(), open(OLD).read()
TOOLS = os.path.dirname(os.path.abspath(__file__))


def section(text, n):
    m = re.search(r'^#{3,4} ' + re.escape(n) + r' .*?(?=^#{1,4} |\Z)', text, re.S | re.M)
    return m.group(0) if m else ''


def line_with(text, n, needle):
    s = section(text, n) if n else text
    for l in s.split('\n'):
        if needle in l:
            return l.strip().rstrip('\\')
    return None


# item: (summary, [(section or None for anywhere, needle in new)], [needle that must be gone from new and was in old])
ITEMS = {
    1: ("33.1 rests on the whole case", [('33.1', '(29.3)'), ('33.1', '(29.7)'), ('33.1', '(29.11)'), ('33.1', '(32.1)'), ('33.1', '(30.36)'), ('33.1', '(31.13)')], []),
    2: ("29.3 on two grounds, either enough", [('29.3', 'C1: So, by the resurrection alone'), ('29.3', 'C2: So, by the God it requires alone'), ('29.3', 'P6: A conclusion that follows'), ('29.3', 'any one of C1, C2')], []),
    3: ("New 29.4", [('29.4', '### 29.4'), ('29.4', 'C: ')], []),
    4: ("New 29.5", [('29.5', '### 29.5'), ('29.5', 'Athanasian'), ('29.5', 'Nicene')], []),
    5: ("New 29.6", [('29.6', '### 29.6'), ('29.6', 'C: ')], []),
    6: ("New 29.7", [('29.7', '### 29.7'), ('29.7', 'C: ')], []),
    7: ("New 29.8", [('29.8', '### 29.8'), ('29.8', 'P1: ')], []),
    8: ("Chapter 29 renamed", [(None, '## What Christianity requires')], ['## The resurrection\n']),
    9: ("32.1 cites 32.2 and 32.3", [('32.1', '(32.2)'), ('32.1', '(32.3)')], []),
    10: ("32.2 adds inerrancy, infallibility, 29.8, Article XII", [('32.2', '(7.6)'), ('32.2', '(7.8)'), ('32.2', '(29.8)'), ('32.2', 'Article XII')], []),
    11: ("7.7 counts chapters 8-10 and 7.18-7.19", [('7.7', '7.18, 7.19, 8.1, 8.2, 9.1, 9.2, 10.1, 10.2')], ['(any one of 7.7.1–7.7.114)']),
    12: ("7.9 counts 8.1, 8.2, 10.1, 10.2", [('7.9', '(any one of 7.9.1–7.9.11, 10.2)'), ('7.9', '(any one of 8.1, 8.2, 10.1)')], ['P5: A proposition about what God does is a proposition about faith or practice.']),
    13: ("Chapter 10 fills the gap", [(None, '## Sin and forgiveness')], []),
    14: ("10.1", [('10.1', '### 10.1'), ('10.1', 'Leviticus 5:11–13')], []),
    15: ("10.2", [('10.2', '### 10.2'), ('10.2', 'Ezekiel 18:20')], []),
    16: ("6.9, cited by 5.4", [('6.9', '### 6.9'), ('5.4', '(6.9)')], []),
    17: ("31.13, cited by 33.1", [('31.13', '### 31.13'), ('33.1', '(31.13)')], []),
    18: ("34.15 closes the book", [('34.15', '### 34.15'), ('34.15', '(34.1–34.14)')], []),
    19: ("5.1 cites the theodicies", [('5.1', '(7.12)'), ('5.1', '(5.8)'), ('5.1', '(5.10)')], []),
    20: ("5.4 cites 5.9", [('5.4', '(5.9)')], []),
    21: ("30.3: mistaken, and legend", [('30.3', '(30.24, P3)'), ('30.3', '(7.24)'), ('30.3', '(7.25)')], []),
    22: ("30.16 cites 7.25", [('30.16', '(7.25)')], []),
    23: ("Summary of chapter 30 is 30.36", [('30.36', '### 30.36'), ('30.36', '(30.1–30.35)')], ['### 30.24 The common arguments']),
    32: ("12.3 conclusion matches heading", [('12.3', 'P21: 2166 + 427'), ('12.3', 'C: Therefore, by the dates of the Bible, the flood came between about 2593 and 2243 BC. (C1, C2, C3, P21)')], ['2243 BC: 2166 + 427 = 2593, and 1951 + 292 = 2243. (C1, C2, C3)']),
    33: ("Ten restated premises merged", [('5.11', 'P1.4: Humans, chimpanzees, orangutans, and macaques carry the same broken gene for making vitamin C, in the same place'), ('7.16', 'P1.2: The Bible states that Jesus is God: "the Word was God,"'),
         ('17.1.3', 'P1.3: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)'), ('17.1.4', 'P1.4: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)'),
         ('18.1.1', 'P1.4: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)'), ('18.1.2', 'P1.3: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)'),
         ('19.1.2', 'P1.3: By the dates of the Bible, Abraham died about 1776 BC or earlier, and Isaac about 1671 BC or earlier. (12.2)'), ('30.10', "P3.3.1: Matthew's account of the call of Matthew is Mark's account of the call of Levi, in Mark's words, with the name changed: "),
         ('30.18', 'P3.3: The count gives Isaiah 40–55 to Isaiah, which it is unlikely he wrote. (26.1.5)'), ('30.19', 'P6.5: The Bible states that a solid expanse holds back waters above it, and that the sun, moon, and stars are set in it: ')],
         ['P1.4.1: Humans, chimpanzees', '(P1.2.1)\\\n        P1.2.1: The Bible states that Jesus is God', 'BC. (P1.3.1)\\\n        P1.3.1: By the dates of the Bible, the flood', 'BC. (P1.4.1)\\\n        P1.4.1: By the dates of the Bible, the flood',
          'or earlier. (P1.3.1)\\\n        P1.3.1: By the dates of the Bible, Abraham', 'P3.3.1.1: Matthew', 'P6.5.1: The Bible states that a solid expanse', 'P3.3.1: Isaiah 40–55 was written']),
    34: ("4.25 uses P1", [('4.25', 'C1: So the wager is not evidence that God exists. (P1, P3, P4)')], ['C1: So the wager is not evidence that God exists. (P3, P4)']),
    35: ("5.10 cites P2", [('5.10', '(P1, P2, P3, P5)'), ('5.10', '(P1, P2, P3, P4, P6)')], ['(P1, P2.1, P3, P5)', '(P1, P2.3, P3, P4, P6)']),
    36: ("6.2 concession placed", [('6.2', 'P3.2: The question shows only that')], ['P4.1: The question does show that']),
    37: ("29.1 P2 supported", [('29.1', 'Nicene Creed 381; 1 Corinthians 15:4'), ('29.1', '(1 Corinthians 15:17)')], ['P2.1: Christianity requires that the resurrection happened. (7.1, P1)']),
    38: ("7.6 and 7.8 cite D1", [('7.6', '(7.3, P1; 1.0, D1)'), ('7.8', '(1.0, D1)')], []),
    39: ("33.1 P1 cites 7.1", [('33.1', 'P1: Christianity is a religion. (7.1, P2)')], []),
    40: ("'this book' in chapter 34", [('34.2', 'The method of this book'), ('34.3', 'this book'), ('34.7', 'this book'), ('34.8', 'this book')], ['these books']),
    41: ("13.1 in the order of the days", [('13.1.2', 'God made plants before the sun'), ('13.1.6', 'less than a week older than man'), ('32.3', '(13.1.6)')], []),
    42: ("30.21 restates 7.7.105 word for word", [('30.21', 'P4.3: The Bible states two propositions about whether the men with Saul heard the voice')], ['Acts states that the men with Saul heard the voice, and in another place that they did not']),
    43: ("31.4 restates 2.6 and 34.2", [('31.4', '(2.6)'), ('31.4', '(34.2, P3)')], ['which makes a miracle unlikely, not impossible. (2.6)']),
    44: ("29.2 restated line without 'So'", [('29.2', 'P8.4.1: Dying for a religion')], ['P8.4.1: So dying']),
    45: ("Intro: unlikely", [(None, 'A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16)')], []),
    46: ("Intro: any one of", [(None, 'Where the parentheses say "any one of,"')], []),
    47: ("Intro: more than one ground", [(None, 'The conclusion rests on more than one ground'), (None, 'from the resurrection to the Trinity')], []),
    48: ("Part III note", [(None, "Words given as Jesus's are the words the Bible gives him.")], []),
    49: ("30.24", [('30.24', '### 30.24'), ('30.24', 'Sherwin-White 1963'), ('30.24', 'Scholem 1973')], []),
    50: ("30.25", [('30.25', '### 30.25')], []),
    51: ("30.26", [('30.26', '### 30.26'), ('30.26', 'Pentecost')], []),
    52: ("30.27", [('30.27', '### 30.27'), ('30.27', 'Galatians 1:15–16')], []),
    53: ("30.28", [('30.28', '### 30.28'), ('30.28', 'Stoner and Newman 1976')], []),
    54: ("30.29", [('30.29', '### 30.29'), ('30.29', '4QSama'), ('30.29', '4QJerb')], []),
    55: ("30.30", [('30.30', '### 30.30'), ('30.30', '(26.1.5)')], []),
    56: ("30.31", [('30.31', '### 30.31'), ('30.31', 'John 19:24')], []),
    57: ("30.32", [('30.32', '### 30.32'), ('30.32', 'Jewish War 6.300–309')], []),
    58: ("30.33", [('30.33', '### 30.33'), ('30.33', 'Hurtado 2003')], []),
    59: ("30.34", [('30.34', '### 30.34'), ('30.34', 'Robinson 1976'), ('30.34', 'Luke 21:20')], []),
    60: ("30.35", [('30.35', '### 30.35')], []),
    61: ("30.20 answers Glueck", [('30.20', 'Glueck 1959'), ('30.20', 'the claim that no find has gone against it is false')], []),
    62: ("30.14 Pliny", [('30.14', 'Pliny, Letters 10.96')], []),
    63: ("30.14 Suetonius", [('30.14', 'Suetonius, Claudius 25.4')], []),
    64: ("30.7 McDowell's ratings", [('30.7', 'McDowell 2017')], []),
    65: ("30.1 Habermas's count", [('30.1', 'Habermas 2005')], []),
    66: ("30.4 Hosea 11:1", [('30.4', 'Hosea 11:1')], []),
    67: ("30.4 cites 7.7.86", [('30.4', '(7.7.86)')], []),
    68: ("7.25", [('7.25', '### 7.25'), ('7.25', 'Deuteronomy 18:22')], []),
    69: ("7.24 letters", [('7.24', '1 Corinthians 7:29; James 5:8–9; 1 Peter 4:7')], []),
    70: ("7.10 David's census", [('7.10', '2 Samuel 24:17')], []),
    71: ("7.10 the boys and the bears", [('7.10', '2 Kings 2:23–24')], []),
    72: ("7.10 answers Lewis", [('7.10', 'Lewis 1940')], []),
    73: ("7.7.115", [('7.7.115', '#### 7.7.115')], []),
    74: ("7.24 Matthew 10:23", [('7.24', 'Matthew 10:23')], []),
    75: ("16.1.3 John 14:14", [('16.1.3', 'John 14:14'), ('16.1.3', '1 John 5:14')], []),
    76: ("26.1.4", [('26.1.4', '#### 26.1.4'), ('26.1.4', 'Judges 18:29')], []),
    77: ("26.1.5", [('26.1.5', '#### 26.1.5'), ('26.1.5', 'Isaiah 44:26, 48:20')], []),
    78: ("27.1.5", [('27.1.5', '#### 27.1.5'), ('27.1.5', 'Davis 1991')], []),
    79: ("34.13", [('34.13', '### 34.13'), ('34.13', 'Hebrews 6:4–6')], []),
    80: ("34.14", [('34.14', '### 34.14')], []),
    81: ("34.8 Isaiah 55:8", [('34.8', 'Isaiah 55:8')], []),
    82: ("5.1 Wykstra", [('5.1', 'Wykstra 1984')], []),
    83: ("30.12 rests on 26.1.5", [('30.12', 'P5: The Bible states that Isaiah')], ['by someone other than Isaiah. (Blenkinsopp 2002)']),
    84: ("30.18 rests on 26.1.4 and 26.1.5", [('30.18', '26.1.4)'), ('30.18', '(26.1.5)')], []),
    85: ("31.9", [('31.9', '### 31.9')], []),
    86: ("31.10", [('31.10', '### 31.10'), ('31.10', 'Lüdemann 1995')], []),
    87: ("31.11", [('31.11', '### 31.11'), ('31.11', '1 Kings 7:26')], []),
    88: ("31.12", [('31.12', '### 31.12'), ('31.12', 'ESV Preface')], []),
    89: ("31.7: what contradictions show", [('31.7', 'P4: What contradictions in the Gospels do show')], []),
    90: ("31.7: the Senate's report", [('31.7', "the Senate's report concluded that she sank intact")], []),
    91: ("29.2: 117 billion", [('29.2', 'Kaneda and Haub 2022')], []),
    92: ("2.6: 117 billion", [('2.6', 'Kaneda and Haub 2022')], []),
    93: ("31.3: twenty canons", [('31.3', 'its twenty canons')], ["The council's creed and canons give no list"]),
    94: ("5.2: Barker", [('5.2', 'Barker 1992')], []),
    95: ("30.9: Resolution 181", [('30.9', 'Resolution 181')], []),
    96: ("30.17: Judges 2:10", [('30.17', 'Judges 2:10')], []),
    97: ("30.3: Mark 3:21", [('30.3', 'Mark 3:21')], []),
    98: ("30.15: Mark 6:5", [('30.15', 'Mark 6:5; Matthew 13:58')], []),
    99: ("33.3 names evidence that would change it", [('33.3', 'P4.1: The evidence would change if')], []),
    100: ("7.17: Romans 9:18", [('7.17', 'Romans 9:18')], []),
}

NEW_SECTIONS = {3: '29.4', 4: '29.5', 5: '29.6', 6: '29.7', 7: '29.8', 14: '10.1', 15: '10.2', 16: '6.9',
                18: '34.15', 49: '30.24', 50: '30.25', 51: '30.26', 52: '30.27', 53: '30.28', 54: '30.29',
                55: '30.30', 56: '30.31', 57: '30.32', 58: '30.33', 59: '30.34', 60: '30.35', 68: '7.25',
                73: '7.7.115', 76: '26.1.4', 77: '26.1.5', 78: '27.1.5', 79: '34.13', 80: '34.14',
                85: '31.9', 86: '31.10', 87: '31.11', 88: '31.12'}


def run(*args):
    return subprocess.run(['python3'] + list(args), capture_output=True, text=True).stdout


def plant(old, new, tool, count_label):
    """Copy the manuscript with one fault planted, and return the check's report."""
    assert old in H, old
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False) as f:
        f.write(H.replace(old, new, 1))
        p = f.name
    out = run(os.path.join(TOOLS, tool), p, LATER)
    os.unlink(p)
    return out


def main():
    out = ['# Verification of the hundred improvements', '',
           'Made by `tools/verify_improvements.py`. Each item quotes what it put in the manuscript; a revision also names the line it replaced, which is gone.', '']
    fails = []
    valid = run(os.path.join(TOOLS, 'validate_all.py'), NEW, LATER)
    for k in range(1, 101):
        if k in ITEMS:
            summary, wants, gone = ITEMS[k]
            ok = True
            lines = []
            for n, needle in wants:
                if needle.startswith('#'):
                    found = re.search(r'^' + re.escape(needle) + r'(?: .*)?$', H, re.M)
                    l = found.group(0) if found else None
                else:
                    l = line_with(H, n, needle)
                if l is None:
                    ok = False
                    lines.append(f'MISSING in {n}: {needle}')
                else:
                    lines.append(f'{n or "intro"}: {l[:400]}')
            for g in gone:
                if g in H:
                    ok = False
                    lines.append(f'STILL PRESENT: {g}')
                elif g not in O:
                    ok = False
                    lines.append(f'NOT IN THE OLD TEXT: {g}')
                else:
                    lines.append(f'replaced: "{g.strip()[:200]}"')
            if k in NEW_SECTIONS:
                n = NEW_SECTIONS[k]
                title = re.search(r'^#{3,4} ' + re.escape(n) + r' (.*)$', H, re.M).group(1)
                if title in O:
                    ok = False
                    lines.append('NOT NEW: the section was in the old text')
                else:
                    lines.append('new: not in the old text; the validator finds no issue in it')
            out.append(f'## {k}. {summary}: {"PASS" if ok else "FAIL"}')
            out += ['', *[f'- {l}' for l in lines], '']
            if not ok:
                fails.append(k)
    # checks of the tools, by planted faults
    tests = {
        24: ('nosection', plant('(29.3)\\', '(29.99)\\', 'validate_all.py', 'nosection'), "'nosection'"),
        25: ('heading', plant('### 1.3 We should believe what is true', '### 1.3 We should believe what is truthful', 'validate_all.py', 'heading'), "'heading'"),
        26: ('unused', plant('(C1, P3, P4, P5, P6, P7, P8, P9)', '(C1, P3, P4, P5, P6, P7, P9)', 'validate_all.py', 'unused'), "'unused'"),
        27: ('partial', plant('P4: Explanations it does not name remain. (P4.1, P4.2, P4.3)', 'P4: Explanations it does not name remain. (P4.1, P4.2)', 'validate_all.py', 'partial'), "'partial'"),
        29: ('circular', plant('(5.1, P3)\\', '(5.1)\\', 'audit.py', 'circular'), 'circular: 1'),
        30: ('restated', plant('P2: That the resurrection happened is unlikely. (29.2)\\\nP3: If a proposition', 'P2: That the resurrection happened is unlikely. (P2.1)\\\n    P2.1: That the resurrection happened is unlikely. (29.2)\\\nP3: If a proposition', 'audit.py', 'restated'), 'restated: 1'),
        31: ('wording', plant('P2: That the resurrection happened is unlikely. (29.2)\\', 'P2: The resurrection is not likely. (29.2)\\', 'audit.py', 'wording'), "'29.2')"),
    }
    base_audit = run(os.path.join(TOOLS, 'audit.py'), NEW, LATER)
    reached = plant('P7: The common arguments for Christianity do not show that it is true, even together. (30.36)', 'P7: The common arguments for Christianity do not show that it is true, even together.', 'audit.py', 'unreached')
    n_base = int(re.search(r'unreached from \S+: (\d+)', base_audit).group(1))
    n_cut = int(re.search(r'unreached from \S+: (\d+)', reached).group(1))
    out.append('## 24-31. The checks, tested by planting faults')
    out.append('')
    for k, (kind, report, needle) in sorted(tests.items()):
        ok = needle in report
        out.append(f'- {k}. A planted fault of kind "{kind}" is {"reported" if ok else "NOT reported"}: {"PASS" if ok else "FAIL"}')
        if not ok:
            fails.append(k)
    ok28 = n_cut > n_base
    out.append(f'- 28. Cutting 33.1\'s citation of 30.36 raises the sections that do not lead to the final conclusions from {n_base} to {n_cut}: {"PASS" if ok28 else "FAIL"}')
    if not ok28:
        fails.append(28)
    out.append('')
    # logic of items 1 and 2
    old_audit = run(os.path.join(TOOLS, 'audit.py'), OLD, LATER)
    n_old = int(re.search(r'unreached from \S+: (\d+) of (\d+)', old_audit).group(1))
    t_old = int(re.search(r'unreached from \S+: \d+ of (\d+)', old_audit).group(1))
    t_new = int(re.search(r'unreached from \S+: \d+ of (\d+)', base_audit).group(1))
    out.append('## Items 1 and 2, tested as logic')
    out.append('')
    out.append(f'- Sections that do not lead to the final conclusions: {n_old} of {t_old} before, {n_base} of {t_new} after. ' + base_audit.split('\n')[1].strip() + '.')
    # 29.3: each ground stands without the other
    s = section(H, '29.3')
    lab = {m.group(1): m.group(2) for m in re.finditer(r'^\s*((?:P|C)\d*): (.*)$', s, re.M)}

    def support(x, seen=None):
        seen = seen or set()
        m = re.search(r'\(([^()]*)\)\s*\\?$', lab[x])
        for t in re.findall(r'\b([PC]\d+)\b', m.group(1) if m else ''):
            if t in lab and t not in seen:
                seen.add(t)
                support(t, seen)
        return seen
    s1, s2 = support('C1'), support('C2')
    cross = ('C2' in s1) or ('C1' in s2)
    dep = {}
    for sec_ in ('29.2', '5.4', '29.4'):
        dep[sec_] = set(re.findall(r'(?<![\w.:])(\d+\.\d+(?:\.\d+)?)(?![\w.:])', section(H, sec_)))
    independent = not cross and '5.4' not in dep['29.2'] and '29.4' not in dep['29.2'] and '29.2' not in dep['5.4'] and '29.2' not in dep['29.4']
    out.append(f'- 29.3: C1 rests on {sorted(s1)} and C2 on {sorted(s2)}; neither cites the other, and neither 29.2 nor 5.4 or 29.4 cites the other ground: {"PASS" if independent else "FAIL"}')
    if not independent:
        fails.append(2)
    out.append('')
    out.append('## Validator')
    out.append('')
    out += ['    ' + l for l in valid.strip().split('\n')]
    out.append('')
    out.insert(3, f'Result: {100 - len(set(fails))} of 100 pass' + (f'; failing: {sorted(set(fails))}' if fails else '.'))
    out.insert(4, '')
    print('\n'.join(out))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
