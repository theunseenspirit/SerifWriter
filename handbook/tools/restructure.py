import re, sys

SRC, OUT = sys.argv[1], sys.argv[2]
L = open(SRC).read().split('\n')

s = L.index('### 7.6 The Bible is not inerrant')
e = L.index('### 7.7 The Bible is not infallible')
block = L[s:e]
p3 = [i for i, l in enumerate(block) if l.startswith('P3: A proposition and its negation')][0]
pairs_lines = block[2:p3]  # skip heading and P1; line 2 is the long P2 header
assert pairs_lines[0].startswith('P2: The Bible states two propositions')
pairs_lines = pairs_lines[1:]

# split into pairs
pairs = []
for l in pairs_lines:
    m = re.match(r'^    P2\.(\d+): ', l)
    if m and int(m.group(1)) % 3 == 1:
        pairs.append([])
    pairs[-1].append(l)
assert len(pairs) == 114, len(pairs)

TOPICS = {
1:"when God made the birds",2:"the father of Shelah",3:"the father of Basemath, Esau's wife",
4:"where Benjamin was born",5:"the name by which God made himself known to Abraham",
6:"how long Israel lived in Egypt",7:"where the tent of meeting stood",8:"the number of the Levites",
9:"the age at which the Levites came on duty",10:"where the ark went when Israel set out from Sinai",
11:"where Aaron died",12:"when Moses put the second tablets in the ark",13:"the ambush at Ai",
14:"the Philistines after Samuel's victory near Mizpah",15:"David's place among the sons of Jesse",
16:"whether Saul knew whose son David was",17:"who killed Goliath",
18:"whether Saul asked the LORD for guidance",19:"whether Michal had a child",
20:"the horsemen David took from Hadadezer",21:"the Syrian charioteers David killed",
22:"the father of Amasa",23:"how many the chief of David's mighty men killed at one time",
24:"the plot of ground defended against the Philistines",25:"the count of David's census",
26:"the famine Gad offered David",27:"the price of the threshing floor",28:"Solomon's stalls of horses",
29:"what the sea Solomon made held",30:"the gold brought from Ophir",31:"the war between Asa and Baasha",
32:"when Baasha died",33:"the year Ahaziah king of Judah began to reign",
34:"Ahaziah's age when he began to reign",35:"how Ahaziah king of Judah died",
36:"the year Jehoash king of Israel began to reign",37:"the year Azariah began to reign",
38:"the year Zechariah son of Jeroboam began to reign",39:"the length of Jotham's reign",
40:"whether the king of Assyria helped Ahaz",41:"the year Hoshea began to reign",
42:"the year Hezekiah began to reign",43:"where Josiah died",44:"Jehoiachin's age when he became king",
45:"the height of the capitals on the bronze pillars",46:"the king's counselors taken from Jerusalem",
47:"the day Jehoiachin was freed",48:"the order of the sons of Josiah",
49:"the number of the sons of Shemaiah",50:"the vessels Sheshbazzar brought up from Babylon",
51:"the sons of Arah who came up with Zerubbabel",52:"the sons of Pahath-moab who came up with Zerubbabel",
53:"the sons of Zattu who came up with Zerubbabel",54:"the sons of Bebai who came up with Zerubbabel",
55:"the sons of Azgad who came up with Zerubbabel",56:"the sons of Adonikam who came up with Zerubbabel",
57:"the sons of Bigvai who came up with Zerubbabel",58:"the sons of Adin who came up with Zerubbabel",
59:"the sons of Bezai who came up with Zerubbabel",60:"the sons of Hashum who came up with Zerubbabel",
61:"the men of Bethlehem and Netophah who came up with Zerubbabel",
62:"the men of Bethel and Ai who came up with Zerubbabel",
63:"the sons of Lod, Hadid, and Ono who came up with Zerubbabel",
64:"the sons of Senaah who came up with Zerubbabel",
65:"the singers, the sons of Asaph, who came up with Zerubbabel",
66:"the sons of the gatekeepers who came up with Zerubbabel",
67:"the sons of Delaiah, Tobiah, and Nekoda who came up with Zerubbabel",
68:"the male and female singers who came up with Zerubbabel",
69:"the gold given to the treasury of the work",70:"the silver given to the treasury of the work",
71:"the father of Zerubbabel",72:"the father of Shealtiel",73:"the father of Joseph",
74:"the generations from David to the exile",75:"where Joseph and Mary lived before Egypt",
76:"where Jesus's family went after his birth",77:"whether the centurion came to Jesus himself",
78:"whether the ruler's daughter had died",80:"the sign given to that generation",
81:"when Jesus drove the sellers out of the temple",82:"the praise prepared out of the mouth of infants",
83:"when the disciples saw the fig tree withered",
84:"the father of the Zechariah murdered between the sanctuary and the altar",
85:"when the rooster crowed",88:"the high priest when David ate the holy bread",
89:"whether Jesus allowed the twelve a staff",90:"when the Passover meal was eaten",
91:"the second to say that Peter was one of Jesus's followers",92:"the hour Jesus was crucified",
93:"the men crucified with Jesus",94:"what Mary Magdalene was told at her first coming to the tomb",
95:"when the women came to the tomb",96:"whether the women told anyone",
97:"where Jesus healed the blind man at Jericho",98:"Jesus's testimony about himself",
99:'the words "Out of his heart will flow rivers of living water"',100:"who acquired the Field of Blood",
101:"the number of Jacob's house who went down into Egypt",102:"where Jacob was laid",
103:"who bought the tomb at Shechem",105:"whether the men with Saul heard the voice",
110:"what Scripture says of the one who ascended on high",
111:"what the Lord says of Israel in the prophecy of the new covenant",
112:'the words "a body have you prepared for me"',113:"what Jacob bowed over",
114:'the words "He yearns jealously over the spirit that he has made to dwell in us"',
}
for k in (79, 86, 87, 104, 106, 107, 108, 109):
    m = re.search(r'the words "([^"]+)"', pairs[k-1][0])
    TOPICS[k] = f'the words "{m.group(1)}"'
assert len(TOPICS) == 114

def about(topic):
    # comma goes inside a closing quote
    if topic.endswith('"'):
        return f'about {topic[:-1]},"'
    return f'about {topic},'

def owner(n):
    k = (n + 2) // 3
    role = {1: 'P1', 2: 'P2', 0: 'P3'}[n % 3]
    return k, role

LABEL = re.compile(r'(?<![\w.])P2\.(\d+)((?:\.\d+)*)(?![\w])')

def convert_line(line, k):
    # labels and references
    def rep(m):
        n = int(m.group(1)); rest = m.group(2)
        j, role = owner(n)
        if j == k:
            return role + rest
        return f'@@{j}@@' + role + rest
    line = LABEL.sub(rep, line)
    # group cross-refs inside parentheses: "@@j@@X, @@j@@Y" -> "7.7.j, X, Y"
    def fixpar(pm):
        inner = pm.group(1)
        if '@@' not in inner:
            return pm.group(0)
        groups = [g.strip() for g in inner.split(';')]
        out = []
        for g in groups:
            toks = [t.strip() for t in g.split(',')]
            local, cross = [], {}
            order = []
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
                out.append(f'7.7.{j}, ' + ', '.join(cross[j]))
        return '(' + '; '.join(out) + ')'
    line = re.sub(r'\(([^()]*)\)', fixpar, line)
    assert '@@' not in line, line
    return line

new = []
new.append('### 7.6 The Bible is not inerrant')
new.append('P1: A text is inerrant when it states no false proposition. (7.3, P1)\\')
new.append('P2: The Bible states at least one false proposition. (7.7)\\')
new.append('C: Therefore, the Bible is not inerrant. (P1, P2)')
new.append('')
new.append('### 7.7 The Bible states at least one false proposition')
new.append('P1: The Bible states two propositions, one requiring the negation of the other. (any one of 7.7.1–7.7.114)\\')
new.append('P2: A proposition and its negation cannot both be true. (1.0, A2)\\')
new.append('C1: So the Bible states two propositions that cannot both be true. (P1, P2)\\')
new.append('P3: If two propositions cannot both be true, at least one of them is not true.\\')
new.append('P4: A proposition is false when it is not true. (1.0, D2)\\')
new.append('C: Therefore, the Bible states at least one false proposition. (C1, P3, P4)')
# confirm these premises match the old wording
old_tail = block[p3:p3+6]
assert old_tail[0] == 'P3: A proposition and its negation cannot both be true. (1.0, A2)\\', old_tail[0]
assert old_tail[2] == 'P4: If two propositions cannot both be true, at least one of them is not true.\\'
assert old_tail[3] == 'P5: A proposition is false when it is not true. (1.0, D2)\\'

for k, pl in enumerate(pairs, 1):
    t = about(TOPICS[k])
    new.append('')
    new.append(f'#### 7.7.{k} The Bible states two propositions {t} one requiring the negation of the other')
    for l in pl:
        assert l.startswith('    '), l
        l = convert_line(l[4:], k)
        new.append(l)
    assert new[-1] == 'P3: The second requires the negation of the first.\\', (k, new[-1])
    new.append(f'C: Therefore, the Bible states two propositions {t} one requiring the negation of the other. (P1, P2, P3)')
new.append('')

# renumber 7.7..7.22 -> 7.8..7.23 outside the old 7.6 block
SKIP = ('Rig Veda 7.18', 'Analects 7.21')
def renum(l):
    if any(x in l for x in SKIP):
        return l
    return re.sub(r'(?<![\w.])7\.(\d+)(?![\d])',
                  lambda m: f'7.{int(m.group(1))+1}' if 7 <= int(m.group(1)) <= 22 else m.group(0), l)
before = [renum(l) for l in L[:s]]
after = [renum(l) for l in L[e:]]

out = before + new + after
txt = '\n'.join(out)

reps = [
    ('P1: The Bible states at least one false proposition. (7.6, C2)\\',
     'P1: The Bible states at least one false proposition. (7.7)\\'),
    ('(7.6, C; 7.8, C3)', '(7.7; 7.8, C3)'),
    ('(Mark 16:8; 7.6, P2.286–P2.288)', '(Mark 16:8; 7.7.96)'),
    ('P6.1: The Bible states two propositions, one requiring the negation of the other. (7.6, P2)\\',
     'P6.1: The Bible states two propositions, one requiring the negation of the other. (7.7, P1)\\'),
    ('supported by evidence, or shown in an earlier section.',
     'supported by evidence, or shown in another section.'),
]
for a, b in reps:
    assert txt.count(a) == 1, a
    txt = txt.replace(a, b)
open(OUT, 'w').write(txt)
print('ok', len(out))
