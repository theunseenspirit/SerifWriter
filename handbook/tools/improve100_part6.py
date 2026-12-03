import sys
sys.path.insert(0, '/home/claude/scripts')
from edlib import Doc
d = Doc('/home/claude/serifwriter/handbook/Christianity.md')

# 2.30 counts 2.4 (judged by its own standards) and 2.15 (prayers coming true)
d.rep("P1: The common arguments for a religion appeal to its text, to experience and changed lives, to miracles, prophecy, and healing, to its age, spread, and survival, to its moral teaching and good works, and to an inner witness of the Spirit.\\",
      "P1: The common arguments for a religion appeal to its text, to its own standards, to experience and changed lives, to miracles, prophecy, healing, and prayers coming true, to its age, spread, and survival, to its moral teaching and good works, and to an inner witness of the Spirit.\\")
d.rep("P2: Each of these is no more likely if the religion is true than if it is false. (2.3, 2.5, 2.8–2.14, 2.16–2.29)\\",
      "P2: Each of these is no more likely if the religion is true than if it is false. (2.3–2.5, 2.8–2.29)\\")

# 11.1 on two grounds: the Bible's own errors, and the rule for any religious text (2.33, 2.34)
d.rep("""P4: We should not believe a proposition about the world unless the evidence for it is stronger than the evidence for its negation. (1.14)\\
C: Therefore, we should believe what the Bible states about the world only when the evidence for it is stronger than the evidence for its negation, and only as strongly as that evidence. (P1, P2, P3, P4)""",
"""P4: We should not believe a proposition about the world unless the evidence for it is stronger than the evidence for its negation. (1.14)\\
C1: So, by the Bible's own errors, we should believe what the Bible states about the world only when the evidence for it is stronger than the evidence for its negation, and only as strongly as that evidence. (P1, P2, P3, P4)\\
P5: The Bible is a religious text.\\
P6: We should believe what a religious text states about the world only when the evidence for it is stronger than the evidence for its negation, and only as strongly as that evidence. (2.34)\\
C2: So, as with any religious text, we should believe what the Bible states about the world only when the evidence for it is stronger than the evidence for its negation, and only as strongly as that evidence. (P5, P6)\\
P7: A conclusion that follows from each of two arguments by itself stands if either argument does. (29.3, P6)\\
C: Therefore, we should believe what the Bible states about the world only when the evidence for it is stronger than the evidence for its negation, and only as strongly as that evidence. (P7; any one of C1, C2)""")

# 29.9-29.11: the survival of the mind, which most churches hold (5.5, 5.6, 2.18)
d.insert_after("### 29.8 ", """### 29.9 That the mind survives the death of the brain is unlikely
P1: That the mind depends on the brain is evidence that the mind does not survive death. (5.5)\\
P2: The evidence offered that the mind survives the death of the brain is the Bible stating it, near-death experiences, and arguments, and none of these is stronger than the evidence for its negation. (P2.1, P2.2, P2.3)\\
    P2.1: Checked evidence is stronger than the Bible stating a claim about the world. (11.2)\\
    P2.2: Those who report near-death experiences did not die, so what they report is what a living brain produced, and what is met in a near-death experience follows the religion of the one who has it. (2.18, P1.3)\\
    P2.3: The argument from the inconceivability of one's own annihilation does not show that the mind survives death. (5.6)\\
P3: The evidence that the mind depends on the brain is checked evidence. (P3.1)\\
    P3.1: Damage to the brain changes character and takes away memory, and drugs acting on the brain stop consciousness, as physicians have found in many patients. (5.5, P1.1, P1.2, P1.3)\\
C1: So the evidence that the mind survives the death of the brain is weaker than the evidence for its negation. (P1, P2, P3)\\
P4: A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16, P1)\\
C: Therefore, that the mind survives the death of the brain is unlikely. (C1, P4)

### 29.10 That Christianity as most churches hold it is true requires that the mind survives the death of the brain
P1: The Bible states that those who die in Christ are with him before the resurrection of the body: "My desire is to depart and be with Christ," and "today you will be with me in paradise." (Philippians 1:23; Luke 23:43)\\
P2: The Catholic Church teaches that the soul "does not perish when it separates from the body at death." (Catechism of the Catholic Church 366)\\
P3: The Westminster Confession states that after death the bodies of men "return to dust," and that "their souls, which neither die nor sleep, having an immortal subsistence, immediately return to God who gave them." (Westminster Confession 32.1)\\
P4: A soul that is with God while its body is in the grave is a mind that survives the death of the brain.\\
P5: If a religion is true, then what it requires is true. (7.1, P3)\\
C: Therefore, that Christianity as most churches hold it is true requires that the mind survives the death of the brain. (P1, P2, P3, P4, P5)

### 29.11 That Christianity as most churches hold it is true is unlikely
P1: That Christianity as most churches hold it is true requires that the mind survives the death of the brain. (29.10)\\
P2: That the mind survives the death of the brain is unlikely. (29.9)\\
P3: If a proposition requires another that is unlikely, it is unlikely too. (1.19)\\
C: Therefore, that Christianity as most churches hold it is true is unlikely. (P1, P2, P3)
""")
d.rep("""P4: That Christianity as the creeds state it is true is unlikely. (29.7)\\
P5: On both conservative""", """P4: That Christianity as the creeds state it is true is unlikely. (29.7)\\
P9: That Christianity as most churches hold it is true is unlikely. (29.11)\\
P5: On both conservative""")
d.rep("C: Therefore, we should not believe that Christianity is true. (C1, P3, P4, P5, P6, P7, P8)",
      "C: Therefore, we should not believe that Christianity is true. (C1, P3, P4, P9, P5, P6, P7, P8)")

# 32.1 adds the rule of 2.35 for a conservative reading
d.rep("""P4: A liberal reading of the Bible either holds an unlikely proposition against its own method or does not hold what Christianity requires. (32.3)\\
C: Therefore, on both conservative and liberal readings of the Bible, that Christianity is true is unlikely. (P1, P2, P3, P4)""",
"""P4: A liberal reading of the Bible either holds an unlikely proposition against its own method or does not hold what Christianity requires. (32.3)\\
P5: If a religion requires that every proposition a text states is true, and the text states an unlikely proposition, then that the religion is true is unlikely. (2.35)\\
P6: A conservative reading of Christianity requires that every proposition the Bible states is true. (32.2, P1.1)\\
P7: The Bible states unlikely propositions about the world, from creation to what would happen. (13.1–28.1)\\
C1: So, on a conservative reading, that Christianity is true is unlikely by the Bible's own unlikely propositions as well. (P5, P6, P7)\\
C: Therefore, on both conservative and liberal readings of the Bible, that Christianity is true is unlikely. (P1, P2, P3, P4, C1)""")

# 30.25 cites 5.12
d.rep("""    P4.2: That what happened is not known is not among those ruled out, and not knowing what explains an event is not evidence. (1.11)\\
""", """    P4.2: That what happened is not known is not among those ruled out, and not knowing what explains an event is not evidence. (1.11)\\
    P4.3: That events once explained by gods have been explained by natural causes, and none the other way, is evidence that the events of the world have natural causes. (5.12)\\
""")
d.rep("P4: Explanations it does not name remain. (P4.1, P4.2)\\", "P4: Explanations it does not name remain. (P4.1, P4.2, P4.3)\\")
d.save('/home/claude/serifwriter/handbook/Christianity.md')
print('ok')
