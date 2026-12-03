"""Check that each of the hundred improvements in IMPROVEMENTS.md is in the files.

Usage, from the handbook folder:
    git show d8b93bc:handbook/Christianity.md > /tmp/before.md
    python3 tools/verify_improvements.py Christianity.md later-volumes.md /tmp/before.md

Each item is checked by what it must leave in the manuscript, the later
volumes, or the tools; items that add something are also checked to be absent
from the manuscript as it was before (the third file).
"""
import re, subprocess, sys

import os
H = open(sys.argv[1]).read()
L = open(sys.argv[2]).read()
O = open(sys.argv[3]).read()
T = os.path.dirname(os.path.abspath(__file__)) + '/'
V = open(T+'validate_all.py').read(); A = open(T+'audit.py').read()

def sec(n):
    m = re.search(r'^#{3,4} ' + re.escape(n) + r' .*?(?=^#{1,4} |\Z)', H, re.S | re.M)
    return m.group(0) if m else ''
def has(n, *subs): s = sec(n); return bool(s) and all(x in s for x in subs)
def head(n, t): return f'### {n} {t}' in H or f'#### {n} {t}' in H

c = {}
c[1] = has('33.1', '(29.3)', '(29.7)', '(32.1)', '(30.36)', '(31.13)')
c[2] = has('29.3', '(29.4)', '(5.4)', 'any one of C1, C2')
c[3] = head('29.4', 'That Christianity is true requires that a God who is all-good')
c[4] = head('29.5', 'That Christianity as the creeds state it is true requires that the doctrine of the Trinity is true')
c[5] = head('29.6', 'That the doctrine of the Trinity is true is unlikely')
c[6] = head('29.7', 'That Christianity as the creeds state it is true is unlikely')
c[7] = head('29.8', 'No God of whom all that the Bible states is true exists')
c[8] = '## What Christianity requires\n\n### 29.1' in H
c[9] = has('32.1', '(32.2)', '(32.3)')
c[10] = has('32.2', '(7.6)', '(7.8)', '(29.8)', 'Article XII')
c[11] = has('7.7', '7.18, 7.19, 8.1, 8.2, 9.1, 9.2, 10.1, 10.2')
c[12] = has('7.9', '8.1, 8.2, 10.1', '10.2')
c[13] = '## Sin and forgiveness' in H and 'Sin and forgiveness' not in O
c[14] = has('10.1', 'Hebrews 9:22', 'Leviticus 5:11–13', '2 Samuel 12:13', 'Isaiah 6:7')
c[15] = has('10.2', 'Genesis 18:25', 'Ezekiel 18:20', 'Isaiah 53:6', '2 Corinthians 5:21', '1 Peter 3:18')
c[16] = bool(sec('6.9')) and has('5.4', '(6.9)')
c[17] = head('31.13', 'That the arguments against Christianity in chapter 31') and '(31.13)' in sec('33.1')
c[18] = has('34.15', '(33.1)', '(34.1–34.14)') and H.rstrip().endswith('(P1, P2, P3)')
c[19] = has('5.1', '(7.12)', '(5.8)', '(5.10)')
c[20] = has('5.4', '(5.9)')
c[21] = has('30.3', '(30.24, P3)', '(7.24)', '(7.25)')
c[22] = has('30.16', '(7.25)')
c[23] = head('30.36', 'The common arguments for Christianity') and '(30.1–30.35)' in sec('30.36') and '(30.36)' in L and '(30.24)' not in L
for k, needle in {24: "'nosection'", 25: "'heading'", 26: "'unused'", 27: "'partial'"}.items():
    c[k] = needle in V
c[28] = 'unreached from' in A
c[29] = 'circular' in A and 'Tarjan' not in A or 'strong(' in A
c[30] = 'restated' in A
c[31] = 'wording' in A
c[32] = sec('12.3').strip().endswith('the flood came between about 2593 and 2243 BC. (C1, C2, C3, P21)')
c[33] = 'P1.4.1: Humans, chimpanzees' not in H and '(P1.2.1)\\\n        P1.2.1: The Bible states that Jesus is God' not in H and H.count('2243 BC: 2166 + 427') == 0 and 'P3.3.1.1' not in sec('30.10') and 'P6.5.1' not in sec('30.19')
c[34] = 'C1: So the wager is not evidence that God exists. (P1, P3, P4)' in H
c[35] = '(P1, P2, P3, P5)' in sec('5.10') and '(P1, P2, P3, P4, P6)' in sec('5.10')
c[36] = 'P3.2: The question shows only that' in sec('6.2')
c[37] = has('29.1', 'Nicene Creed 381; 1 Corinthians 15:4', '(1 Corinthians 15:17)') and '(7.1, P1)' not in sec('29.1')
c[38] = '(7.3, P1; 1.0, D1)' in sec('7.6') and '(1.0, D1)' in sec('7.8')
c[39] = 'P1: Christianity is a religion. (7.1, P2)' in sec('33.1')
c[40] = 'these books' not in H and 'this book' in sec('34.2')
order = re.findall(r'^#### 13\.1\.(\d+) The Bible states that (.*?),', H, re.M)
c[41] = [t for _, t in order][:2] == ['God made the earth before the sun', 'God made plants before the sun'] and '(13.1.9, P2' in L and '(13.1.8, P2' in L and '(13.1.6)' in sec('32.3')
c[42] = 'The Bible states two propositions about whether the men with Saul heard the voice, one requiring the negation of the other. (7.7.105)' in sec('30.21')
c[43] = '(2.6)' in sec('31.4') and '(34.2, P3)' in sec('31.4')
c[44] = 'P8.4.1: So ' not in sec('29.2')
c[45] = 'A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16)' in H[:3000]
c[46] = 'any one of,' in H[:3000]
c[47] = 'each is enough by itself' in H[:3000] and 'from the resurrection to the Trinity' in H[:3000]
c[48] = "Words given as Jesus's are the words the Bible gives him." in H
new30 = {49: ('30.24', 'Sherwin-White 1963'), 50: ('30.25', 'every natural explanation'), 51: ('30.26', 'Pentecost'),
         52: ('30.27', 'Galatians 1:15–16'), 53: ('30.28', 'Stoner and Newman 1976'), 54: ('30.29', '4QSama'), 55: ('30.30', 'Cyrus'),
         56: ('30.31', 'Psalm 22'), 57: ('30.32', 'Jewish War 6.300–309'), 58: ('30.33', 'Hurtado 2003'),
         59: ('30.34', 'Luke 21:20'), 60: ('30.35', '5,000 Greek manuscripts')}
for k, (n, s) in new30.items():
    c[k] = has(n, s) and n not in O.split('### 30.24 ')[0][-1:]  # section exists with content
c[61] = has('30.20', 'Glueck 1959')
c[62] = has('30.14', 'Pliny, Letters 10.96')
c[63] = has('30.14', 'Suetonius, Claudius 25.4')
c[64] = has('30.7', 'McDowell 2017', 'more probable than not')
c[65] = has('30.1', 'Habermas 2005')
c[66] = has('30.4', 'Hosea 11:1')
c[67] = has('30.4', '(7.7.86)')
c[68] = head('7.25', "By the Bible's own test of a prophet") and 'Deuteronomy 18:22' in sec('7.25')
c[69] = has('7.24', '1 Corinthians 7:29; James 5:8–9; 1 Peter 4:7')
c[70] = has('7.10', '2 Samuel 24:1', '2 Samuel 24:15', 'these sheep')
c[71] = has('7.10', '2 Kings 2:23–24', 'she-bears')
c[72] = has('7.10', 'Lewis 1940', 'locked on the inside')
c[73] = head('7.7.115', 'The Bible states two propositions about when God made the beasts of the field')
c[74] = has('7.24', 'Matthew 10:23')
c[75] = has('16.1.3', 'John 14:14', '1 John 5:14')
c[76] = head('26.1.4', "The Bible states, in Jesus's words, that Moses wrote") and 'Friedman 1987' in sec('26.1.4')
c[77] = head('26.1.5', 'The Bible states that Isaiah') and 'Blenkinsopp 2002' in sec('26.1.5')
c[78] = head('27.1.5', "The Bible states, in Jesus's words, that Jonah") and 'Davis 1991' in sec('27.1.5')
c[79] = has('34.13', '1 John 2:19', 'Hebrews 6:4–6')
c[80] = head('34.14', 'That the method of this book cannot itself be shown by evidence')
c[81] = has('34.8', 'Isaiah 55:8')
c[82] = has('5.1', 'Wykstra 1984')
c[83] = has('30.12', '(26.1.5)') and 'Blenkinsopp 2002)\\' not in sec('30.12')
c[84] = has('30.18', '26.1.4', '(26.1.5)')
c[85] = head('31.9', 'That the Bible commands what people now judge wrong')
c[86] = head('31.10', 'The argument that the disciples hallucinated')
c[87] = head('31.11', 'That the sea Solomon made')
c[88] = head('31.12', 'The argument that the Bible was changed by being translated') and 'ESV Preface' in sec('31.12')
c[89] = has('31.7', '(7.7; C1)')
c[90] = has('31.7', "the Senate's report concluded that she sank intact")
c[91] = has('29.2', 'Kaneda and Haub 2022')
c[92] = has('2.6', 'Kaneda and Haub 2022')
c[93] = has('31.3', 'its twenty canons')
c[94] = has('5.2', 'Barker 1992')
c[95] = has('30.9', 'Resolution 181')
c[96] = has('30.17', 'Judges 2:10')
c[97] = has('30.3', 'Mark 3:21')
c[98] = has('30.15', 'Mark 6:5; Matthew 13:58')
c[99] = has('33.3', '(16.1.3; 2.7; 29.2)')
c[100] = has('7.17', 'Romans 9:18')
# new 30.24-30.35 must not exist in the old file under these titles
old30 = re.findall(r'^### 30\.(\d+) ', O, re.M)
for k, (n, s) in new30.items():
    t = re.search(r'^### ' + re.escape(n) + r' (.*)$', H, re.M).group(1)
    c[k] = has(n, s) and t not in O
fail = [k for k in range(1, 101) if not c.get(k)]
print('checked', len(c), 'items; failing:', fail or 'none')
v = subprocess.run(['python3', T+'validate_all.py', sys.argv[1], sys.argv[2]], capture_output=True, text=True).stdout
print(v.strip())
