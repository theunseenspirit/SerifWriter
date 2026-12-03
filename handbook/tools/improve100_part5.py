import sys
sys.path.insert(0, '/home/claude/scripts')
from edlib import Doc
d = Doc('/home/claude/work/Handbook_v16.md')

# Context-free headings for the two chapter summaries, cited word for word
d.rep("### 6.9 That these arguments against God do not succeed does not show that God exists",
      "### 6.9 That the arguments against God in chapter 6 do not succeed does not show that God exists")
d.rep("C: Therefore, that these arguments against God do not succeed does not show that God exists. (C1, P3)",
      "C: Therefore, that the arguments against God in chapter 6 do not succeed does not show that God exists. (C1, P3)")
d.rep("    P3.1: That the arguments against God taken up in chapter 6 do not succeed does not show that God exists. (6.9)\\",
      "    P3.1: That the arguments against God in chapter 6 do not succeed does not show that God exists. (6.9)\\")
d.rep("### 31.13 That these arguments against Christianity do not succeed does not show that it is true",
      "### 31.13 That the arguments against Christianity in chapter 31 do not succeed does not show that it is true")
d.rep("C: Therefore, that these arguments against Christianity do not succeed does not show that it is true. (C1, P3)",
      "C: Therefore, that the arguments against Christianity in chapter 31 do not succeed does not show that it is true. (C1, P3)")
d.rep("P7: That these arguments against Christianity do not succeed does not show that it is true. (31.13)\\",
      "P7: That the arguments against Christianity in chapter 31 do not succeed does not show that it is true. (31.13)\\")

# 4.5 cites 5.11
d.rep("""        P4.3.1: Guinea pigs, which also cannot make vitamin C, carry the gene broken by other mutations, so that the breaks are shared where descent is shared and differ where it is not, as descent predicts. (P4.2; Nishikimi, Kawai, and Yagi 1992)\\
""", """        P4.3.1: Guinea pigs, which also cannot make vitamin C, carry the gene broken by other mutations, so that the breaks are shared where descent is shared and differ where it is not, as descent predicts. (P4.2; Nishikimi, Kawai, and Yagi 1992)\\
    P4.4: That living things are built in ways that descent explains and no engineer would choose is evidence that an all-wise designer did not make each kind as it is. (5.11)\\
""")

# 30.36 cites 5.7
d.rep("""P4: That a creator exists would not be evidence for one religion that claims a creator over another. (4.26)\\
P5: The arguments taken up in this chapter""", """P4: That a creator exists would not be evidence for one religion that claims a creator over another. (4.26)\\
    P4.1: The design argument, if it showed a designer, would show one unlike God. (5.7)\\
P5: The arguments taken up in this chapter""")

# 33.3 cites 1.12
d.rep("""C: Therefore, what we should believe about Christianity would change if the evidence changed. (P1, P2, P3, P4)""",
"""P5: We should not believe dogmas. (1.12)\\
P6: A dogma is a proposition about the world that we would believe whatever the evidence shows. (1.12, P4)\\
C: Therefore, what we should believe about Christianity would change if the evidence changed. (P1, P2, P3, P4, P5, P6)""")

# 34.2 grammar, and cite 1.18
d.rep("""    P4.1: This book grants that a miracle is possible, and hold only that its being possible is not evidence that it happened. (P4.1.1)\\
        P4.1.1: That a proposition about the world is possible is not evidence that it is true. (1.17)\\""",
"""    P4.1: This book grants that a miracle is possible, and holds only that its being possible is not evidence that it happened. (P4.1.1, P4.1.2)\\
        P4.1.1: That a proposition about the world is possible is not evidence that it is true. (1.17)\\
        P4.1.2: We should not believe a proposition about the world unless it is likely, not merely possible. (1.18)\\""")
d.save('/home/claude/work/Handbook_v16.md')
print('ok')
