import sys, re
sys.path.insert(0, '/home/claude/scripts')
from edlib import Doc
d = Doc('/home/claude/work/Later_v14.md')
# 39.1: duplicated range, and the third item left out
d.rep("(any one of P2.1–P2.3, P2.1–P2.3, P2.4–P2.6)\\", "(any one of P2.1–P2.3, P2.4–P2.6, P2.7–P2.9)\\")
# 64.10: C2 needs P1 to bear on rebirth
d.rep("C2: So the evidence that beings are reborn is weaker than the evidence for its negation. (C1, P4, P5, P6)\\",
      "C2: So the evidence that beings are reborn is weaker than the evidence for its negation. (P1, C1, P4, P5, P6)\\")
# 35.8: premise restated by its only supporting line
d.rep("""    P1.2: Islam requires that what Allah states is true. (P1.2.1)\\
        P1.2.1: Islam requires that what Allah states is true: "Who is more true in statement than Allah?" (35.2, P2)\\""",
"""    P1.2: Islam requires that what Allah states is true: "Who is more true in statement than Allah?" (35.2, P2)\\""")
# partial citations: cite every supporting line
lines = d.t.split('\n')
LAB = re.compile(r'^( *)(P\d+(?:\.\d+)*): ')
fixes = {}
for i, l in enumerate(lines):
    m = LAB.match(l)
    if not m:
        continue
    lab = m.group(2)
    kids = []
    for l2 in lines[i+1:]:
        m2 = LAB.match(l2)
        if not m2 or not m2.group(2).startswith(lab + '.'):
            if m2 and not m2.group(2).startswith(lab + '.'):
                break
            if not m2:
                break
        if m2.group(2).count('.') == lab.count('.') + 1:
            kids.append(m2.group(2))
    pm = re.search(r'\(([^()]*)\)\\$', l)
    if not kids or not pm:
        continue
    cited = set(re.findall(r'P\d+(?:\.\d+)*', pm.group(1)))
    if re.fullmatch(r'(P\d+(?:\.\d+)*)(, P\d+(?:\.\d+)*)*', pm.group(1)) and cited and cited < set(kids):
        lines[i] = l[:pm.start()] + '(' + ', '.join(kids) + ')\\'
        fixes[i + 1] = lab
d.t = '\n'.join(lines)
d.save('/home/claude/work/Later_v14.md')
print(fixes)
