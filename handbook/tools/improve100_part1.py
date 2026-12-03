import sys
sys.path.insert(0, '/home/claude/scripts')
from edlib import Doc

d = Doc('/home/claude/work/Handbook_v15.md')

# ---------- C. Introduction (45-47) ----------
d.rep("Part III covers Christianity: the Bible on its own terms, where it states propositions that cannot all be true; the Bible against the evidence, from creation to prophecy; the resurrection; the arguments Christians give for their faith;",
      "Part III covers Christianity: the Bible on its own terms, where it states propositions that cannot all be true; the Bible against the evidence, from creation to prophecy; what Christianity requires, from the resurrection to the Trinity; the arguments Christians give for their faith;")
d.rep("The conclusion is that we should not believe that Christianity is true, and that this would change if the evidence changed.\n",
      "The conclusion is that we should not believe that Christianity is true, and that this would change if the evidence changed.\nThe conclusion rests on more than one ground, and each is enough by itself.\n")
d.rep("In each section, P1, P2, and so on are premises, the lines beneath a premise support it, C is the conclusion, and the parentheses give what each line rests on.\n",
      "In each section, P1, P2, and so on are premises, the lines beneath a premise support it, C is the conclusion, and the parentheses give what each line rests on.\n"
      "Where the parentheses say \"any one of,\" each of the sections or lines named is enough by itself.\n"
      "A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16)\n")

# ---------- 48. Note at head of Part III ----------
d.rep('Quotations of the Bible are from the English Standard Version, with the Hebrew or Greek where the wording matters. "The Bible" is the Bible as we have it, in its manuscripts and the editions printed from them. (1.28)',
      'Quotations of the Bible are from the English Standard Version, with the Hebrew or Greek where the wording matters. "The Bible" is the Bible as we have it, in its manuscripts and the editions printed from them. (1.28) Words given as Jesus\'s are the words the Bible gives him.')

# ---------- 92. 2.6 ----------
d.rep("    P3.1: That the dead stay dead has held in every death that has been recorded and checked.\\\n",
      "    P3.1: That the dead stay dead has held in every death that has been recorded and checked.\\\n"
      "        P3.1.1: About 117 billion people are estimated to have been born, of whom about 8 billion were alive in 2022. (Kaneda and Haub 2022)\\\n")

# ---------- 34. 4.25 ----------
d.rep("C1: So the wager is not evidence that God exists. (P3, P4)\\",
      "C1: So the wager is not evidence that God exists. (P1, P3, P4)\\")

# ---------- 19, 82. 5.1 ----------
d.rep("    P4.3: That suffering came from the fall of man does not apply to suffering before man existed.\\\n",
      "    P4.3: That suffering came from the fall of man does not apply to suffering before man existed.\\\n"
      "    P4.4: If the Bible is true, the free will defense does not explain why there is evil. (7.12)\\\n"
      "    P4.5: The contrast theodicy does not explain the suffering in the world. (5.8)\\\n"
      "    P4.6: The soul-making theodicy does not explain the suffering of animals before humans existed, and has not been shown to explain the suffering of infants who die. (5.10)\\\n")
d.rep("    P5.5: That God's purposes are hidden from us would fit any suffering whatever, so nothing would be different if it were false.\\",
      "    P5.5: That God's purposes are hidden from us, so that we should not expect to see them, would fit any suffering whatever, so nothing would be different if it were false. (Wykstra 1984)\\")

# ---------- 94. 5.2 ----------
d.rep("    P2.1: Some who believed in God, and wanted to go on believing, stopped believing after seeking evidence for him.\\\n",
      "    P2.1: Some who believed in God, and wanted to go on believing, stopped believing after seeking evidence for him.\\\n"
      "        P2.1.1: A preacher of nineteen years tells of five years of reading before he stopped believing. (Barker 1992)\\\n")

# ---------- 16, 20. 5.4 ----------
d.rep("P3: The evidence offered that God exists is given in these arguments.\\\nC1: So no evidence has been shown that such a God exists. (P1, P2, P3)\\",
      "P3: The evidence offered that God exists is given in these arguments.\\\n"
      "    P3.1: That the arguments against God taken up in chapter 6 do not succeed does not show that God exists. (6.9)\\\n"
      "C1: So no evidence has been shown that such a God exists. (P1, P2, P3)\\")
d.rep("C2: So the evidence for the negation of that such a God exists is stronger than the evidence shown for it. (C1, P4, P5, P6, P7)\\\nP8: A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16, P1)\\\nC: Therefore, that a God who is all-good, all-powerful, and wants all people to believe in him exists is unlikely. (C2, P8)",
      "P8: The arguments for a good God show an evil God as well, and the reasons against an evil God weigh alike against a good God. (5.9)\\\n"
      "C2: So the evidence for the negation of that such a God exists is stronger than the evidence shown for it. (C1, P4, P5, P6, P7, P8)\\\n"
      "P9: A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16, P1)\\\n"
      "C: Therefore, that a God who is all-good, all-powerful, and wants all people to believe in him exists is unlikely. (C2, P9)")

# ---------- 33. merge 1626 (5.11) ----------
d.rep("    P1.4: Humans, chimpanzees, orangutans, and macaques carry the same broken gene for making vitamin C. (P1.4.1)\\\n        P1.4.1: Humans, chimpanzees, orangutans, and macaques carry the same broken gene for making vitamin C, in the same place, with shared disabling mutations. (4.5, P4.1)\\",
      "    P1.4: Humans, chimpanzees, orangutans, and macaques carry the same broken gene for making vitamin C, in the same place, with shared disabling mutations. (4.5, P4.1)\\")

# ---------- 35. 5.10 ----------
d.rep("C1: So the soul-making theodicy does not explain the suffering of animals before humans existed. (P1, P2.1, P3, P5)\\",
      "C1: So the soul-making theodicy does not explain the suffering of animals before humans existed. (P1, P2, P3, P5)\\")
d.rep("C2: So it has not been shown that the soul-making theodicy explains the suffering of infants who die. (P1, P2.3, P3, P4, P6)\\",
      "C2: So it has not been shown that the soul-making theodicy explains the suffering of infants who die. (P1, P2, P3, P4, P6)\\")

# ---------- 36. 6.2 ----------
d.rep("    P3.1: That everything that exists has an explanation has not been shown. (4.3, P3)\\\n"
      "P4: The cosmological argument's premise is that whatever begins to exist has a cause, which applies to God only if God began to exist, and that God, if God exists, began to exist has not been shown. (P4.2)\\\n"
      "    P4.1: The question does show that, if every existing thing needed a maker, God would need one alike.\\\n"
      "    P4.2: The cosmological argument is that whatever begins to exist has a cause, that the universe began to exist, and so that the universe has a cause. (4.2, P2)\\",
      "    P3.1: That everything that exists has an explanation has not been shown. (4.3, P3)\\\n"
      "    P3.2: The question shows only that, if every existing thing needed a maker, God would need one alike.\\\n"
      "P4: The cosmological argument's premise is that whatever begins to exist has a cause, which applies to God only if God began to exist, and that God, if God exists, began to exist has not been shown. (P4.1)\\\n"
      "    P4.1: The cosmological argument is that whatever begins to exist has a cause, that the universe began to exist, and so that the universe has a cause. (4.2, P2)\\")

# ---------- 16. New 6.9 ----------
d.insert_after("### 6.8 ", """### 6.9 That these arguments against God do not succeed does not show that God exists
P1: An argument shows us that its conclusion is true only if it is valid and its premises have been shown to be true by evidence or reason. (4.1)\\
P2: An argument can fail for a true conclusion as for a false one.\\
C1: So that an argument fails does not show whether its conclusion is true or false. (P1, P2)\\
P3: The arguments against God in this chapter do not succeed. (6.1–6.8)\\
C: Therefore, that these arguments against God do not succeed does not show that God exists. (C1, P3)
""")

# ---------- 38. 7.6, 7.8 cite D1 ----------
d.rep("P1: A text is inerrant when it states no false proposition. (7.3, P1)\\\nP2: The Bible states at least one false proposition. (7.7)\\",
      "P1: A text is inerrant when it states no false proposition. (7.3, P1; 1.0, D1)\\\nP2: The Bible states at least one false proposition. (7.7)\\")
d.rep("P1: A text is infallible when it states no false proposition about faith or practice.\\",
      "P1: A text is infallible when it states no false proposition about faith or practice. (1.0, D1)\\")

# ---------- 11. 7.7 P1 ----------
d.rep("P1: The Bible states two propositions, one requiring the negation of the other. (any one of 7.7.1–7.7.114)\\",
      "P1: The Bible states two propositions, one requiring the negation of the other. (any one of 7.7.1–7.7.115, 7.18, 7.19, 8.1, 8.2, 9.1, 9.2, 10.1, 10.2)\\")

# ---------- 12. 7.9 ----------
d.rep("""P1: The Bible states two propositions about what God does, one requiring the negation of the other. (any one of 7.9.1–7.9.11)\\
P2: A proposition and its negation cannot both be true. (1.0, A2)\\
C1: So the Bible states two propositions about what God does that cannot both be true. (P1, P2)\\
P3: If two propositions cannot both be true, at least one of them is not true.\\
P4: A proposition is false when it is not true. (1.0, D2)\\
C2: So the Bible states at least one false proposition about what God does. (C1, P3, P4)\\
P5: A proposition about what God does is a proposition about faith or practice.\\
C: Therefore, the Bible states at least one false proposition about faith or practice. (C2, P5)""",
"""P1: The Bible states two propositions about what God does, one requiring the negation of the other. (any one of 7.9.1–7.9.11, 10.2)\\
P2: The Bible states two propositions about the law or about forgiveness, one requiring the negation of the other. (any one of 8.1, 8.2, 10.1)\\
P3: Propositions about what God does, about the law, and about forgiveness are propositions about faith or practice.\\
C1: So the Bible states two propositions about faith or practice, one requiring the negation of the other. (P3; any one of P1, P2)\\
P4: A proposition and its negation cannot both be true. (1.0, A2)\\
C2: So the Bible states two propositions about faith or practice that cannot both be true. (C1, P4)\\
P5: If two propositions cannot both be true, at least one of them is not true.\\
P6: A proposition is false when it is not true. (1.0, D2)\\
C: Therefore, the Bible states at least one false proposition about faith or practice. (C2, P5, P6)""")

# ---------- 33. merge 3534 (7.16) ----------
d.rep("""    P1.2: The Bible states that Jesus is God. (P1.2.1)\\
        P1.2.1: The Bible states that Jesus is God: "the Word was God," "the Word became flesh," and "My Lord and my God!" (7.11, P1)\\""",
      """    P1.2: The Bible states that Jesus is God: "the Word was God," "the Word became flesh," and "My Lord and my God!" (7.11, P1)\\""")

# ---------- 70, 71, 72. 7.10 ----------
d.rep("P2: The Bible states at least one command, law, or act of God that is unjust by its own standard. (any one of P2.1, P2.2, P2.3, P2.4, P2.5, P2.6)\\",
      "P2: The Bible states at least one command, law, or act of God that is unjust by its own standard. (any one of P2.1, P2.2, P2.3, P2.4, P2.5, P2.6, P2.7, P2.8)\\")
d.rep("    P2.3: The Bible states that God punishes without end what it states should be punished in proportion. (P2.3.1, P2.3.2, P2.3.3)\\",
      "    P2.3: The Bible states that God punishes without end what it states should be punished in proportion. (P2.3.1, P2.3.2, P2.3.3, P2.3.4)\\")
d.rep("""                P2.3.3.4.1: The Bible states of the condemned that "the smoke of their torment goes up forever and ever, and they have no rest, day or night," and only one who is not destroyed has no rest. (Revelation 14:11)\\
""",
"""                P2.3.3.4.1: The Bible states of the condemned that "the smoke of their torment goes up forever and ever, and they have no rest, day or night," and only one who is not destroyed has no rest. (Revelation 14:11)\\
        P2.3.4: That the condemned keep themselves there, so that "the doors of hell are locked on the inside," does not make the two agree: the Bible states that they are sent and thrown there, "Depart from me, you cursed, into the eternal fire," and "he was thrown into the lake of fire." (Lewis 1940; Matthew 25:41; Revelation 20:15; 7.2)\\
""")
d.rep("""            P2.6.4.1: That Pharaoh first hardened his own heart does not make the two agree: the firstborn of the captive did not harden Pharaoh's heart, whoever hardened it. (Exodus 8:15, 12:29; 7.2)\\
""",
"""            P2.6.4.1: That Pharaoh first hardened his own heart does not make the two agree: the firstborn of the captive did not harden Pharaoh's heart, whoever hardened it. (Exodus 8:15, 12:29; 7.2)\\
    P2.7: The Bible states that God put seventy thousand people to death for a census that he moved David to take. (P2.7.1, P2.7.2, P2.7.3)\\
        P2.7.1: The Bible states that God moved David to take it: "the anger of the LORD was kindled against Israel, and he incited David against them, saying, 'Go, number Israel and Judah.'" (2 Samuel 24:1)\\
        P2.7.2: The Bible states that God then put seventy thousand to death for it: "So the LORD sent a pestilence on Israel," and "there died of the people from Dan to Beersheba 70,000 men." (2 Samuel 24:15)\\
            P2.7.2.1: The Bible states that David asked what they had done: "I have sinned, and I have done wickedly. But these sheep, what have they done?" (2 Samuel 24:17)\\
        P2.7.3: The Bible states that putting people to death for what others did is unjust: "Each one shall be put to death for his own sin." (Deuteronomy 24:16)\\
            P2.7.3.1: That the people died for sins of their own, for which God's anger was kindled, does not make the two agree: the Bible gives the census as the sin, "I have sinned greatly in what I have done," and leaves David's question unanswered. (2 Samuel 24:10, 24:17; 7.2)\\
    P2.8: The Bible states that, at a curse in the name of the LORD, forty-two small boys were torn by bears for jeering. (P2.8.1, P2.8.2)\\
        P2.8.1: The Bible states: "some small boys came out of the city and jeered at him, saying, 'Go up, you baldhead!'" and "he cursed them in the name of the LORD. And two she-bears came out of the woods and tore forty-two of the boys." (2 Kings 2:23–24)\\
            P2.8.1.1: A curse in the name of the LORD that is carried out is carried out by the LORD.\\
            P2.8.1.2: That the "small boys" were young men is unlikely. (P2.8.1.2.1; 7.2)\\
                P2.8.1.2.1: The Hebrew is ne'arim qetannim, "small boys," the words used of Hadad, who fled to Egypt "still a little child." (2 Kings 2:23; 1 Kings 11:17)\\
        P2.8.2: The Bible states that just punishment is "in proportion to his offense." (Deuteronomy 25:2)\\
            P2.8.2.1: Being torn by bears is not in proportion to jeering.\\
""")

# ---------- 100. 7.17 ----------
d.rep("""    P4.1: That God wants all to be saved, but wants something else more, such as free choice, is unlikely. (P4.1.1; 7.2)\\
        P4.1.1: The Bible states that God's saving does not wait on human choice: "it depends not on human will or exertion, but on God, who has mercy." (Romans 9:16)\\""",
"""    P4.1: That God wants all to be saved, but wants something else more, such as free choice, is unlikely. (P4.1.1, P4.1.2; 7.2)\\
        P4.1.1: The Bible states that God's saving does not wait on human choice: "it depends not on human will or exertion, but on God, who has mercy." (Romans 9:16)\\
        P4.1.2: The Bible states that God chooses whom to harden: "So then he has mercy on whomever he wills, and he hardens whomever he wills." (Romans 9:18)\\""")

# ---------- 69, 74. 7.24 ----------
d.rep("""    P2.3: The Bible states that Paul expected to be alive for it: "we who are alive, who are left." (1 Thessalonians 4:17)\\
""",
"""    P2.3: The Bible states that Paul expected to be alive for it: "we who are alive, who are left." (1 Thessalonians 4:17)\\
    P2.8: The Bible states the same nearness in other words of Jesus: "you will not have gone through all the towns of Israel before the Son of Man comes." (Matthew 10:23)\\
    P2.9: The Bible states the same nearness in the letters: "the appointed time has grown very short," "the coming of the Lord is at hand," "the Judge is standing at the door," and "The end of all things is at hand." (1 Corinthians 7:29; James 5:8–9; 1 Peter 4:7)\\
""")

# ---------- 68. New 7.25 ----------
d.insert_after("### 7.24 ", """### 7.25 By the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken
P1: The Bible states a test of a prophet: "when a prophet speaks in the name of the LORD, if the word does not come to pass or come true, that is a word that the LORD has not spoken." (Deuteronomy 18:22)\\
P2: The Bible gives Jesus words about when the end would come, spoken as from God: "this generation will not pass away until all these things take place." (Mark 13:30)\\
    P2.1: The Bible states that Jesus spoke as the Father gave him to speak: "the Father who sent me has himself given me a commandment—what to say and what to speak." (John 12:49)\\
    P2.2: Jesus sets these words above heaven and earth: "Heaven and earth will pass away, but my words will not pass away." (Mark 13:31)\\
P3: The words did not come to pass. (P3.1)\\
    P3.1: The Bible states a false proposition about when the end would come. (7.24)\\
C: Therefore, by the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken. (P1, P2, P3)
""")

# ---------- 13, 14, 15. Chapter 10 ----------
d.insert_before("## The Bible and the evidence", """## Sin and forgiveness

### 10.1 The Bible states two propositions about whether sins are forgiven without the shedding of blood, one requiring the negation of the other
P1: The Bible states that sins are not forgiven without the shedding of blood: "without the shedding of blood there is no forgiveness of sins." (Hebrews 9:22)\\
    P1.1: That "almost" limits it is unlikely. (P1.1.1; 7.2)\\
        P1.1.1: "Almost" is said of what is purified, in the clause before, and the clause on forgiveness has no "almost": "under the law almost everything is purified with blood, and without the shedding of blood there is no forgiveness of sins." (Hebrews 9:22)\\
P2: The Bible states that sins are forgiven without the shedding of blood. (P2.1, P2.2, P2.3, P2.4)\\
    P2.1: The Bible states that one who could not afford two birds brought "a tenth of an ephah of fine flour for a sin offering," and that "he shall be forgiven." (Leviticus 5:11–13)\\
        P2.1.1: Flour sheds no blood.\\
    P2.2: The Bible states that David's sin was put away with no offering: "The LORD also has put away your sin; you shall not die." (2 Samuel 12:13)\\
    P2.3: The Bible states that Isaiah's sin was atoned for by a coal touched to his lips: "your guilt is taken away, and your sin atoned for." (Isaiah 6:7)\\
    P2.4: That these were forgiven by the blood of Christ to come does not make the two agree: Hebrews states it of the law's own offerings, "under the law," and Leviticus gives the flour itself as the sin offering by which "he shall be forgiven." (Hebrews 9:22; Leviticus 5:11–13; 7.2)\\
P3: The second requires the negation of the first.\\
C: Therefore, the Bible states two propositions about whether sins are forgiven without the shedding of blood, one requiring the negation of the other. (P1, P2, P3)

### 10.2 The Bible states two propositions about what God does, on whether he punishes the righteous for the sins of the wicked, one requiring the negation of the other
P1: The Bible states that God never punishes the righteous for the sins of the wicked. (P1.1, P1.2, P1.3, P1.4)\\
    P1.1: When a text states something of God as what God is, or because of what God is, it states it as true of God at all times. (7.9.1, P1.1)\\
    P1.2: The Bible states that God does not put the righteous to death with the wicked, because he is "the Judge of all the earth": "Far be it from you to do such a thing, to put the righteous to death with the wicked, so that the righteous fare as the wicked!" and "Shall not the Judge of all the earth do what is just?" (Genesis 18:25)\\
        P1.2.1: God grants it: "For the sake of ten I will not destroy it." (Genesis 18:32)\\
    P1.3: "The Judge of all the earth" is about what God is.\\
    P1.4: The Bible states God's own rule of judgment: "The righteousness of the righteous shall be upon himself, and the wickedness of the wicked shall be upon himself." (Ezekiel 18:20)\\
P2: The Bible states that God punished the righteous for the sins of the wicked. (P2.1, P2.2, P2.3, P2.4)\\
    P2.1: The Bible states that God laid the sins of others on one who did not sin: "the LORD has laid on him the iniquity of us all," and "For our sake he made him to be sin who knew no sin." (Isaiah 53:6; 2 Corinthians 5:21)\\
    P2.2: The Bible states that he suffered for it as the righteous for the wicked: "Christ also suffered once for sins, the righteous for the unrighteous," and "He himself bore our sins in his body on the tree." (1 Peter 3:18, 2:24)\\
    P2.3: The Bible states that it was God's doing: "it was the will of the LORD to crush him." (Isaiah 53:10)\\
    P2.4: That he went willingly does not make the two agree: Ezekiel's rule is whose wickedness is upon whom, "the wickedness of the wicked shall be upon himself," not whether the righteous one consents. (John 10:18; Ezekiel 18:20; 7.2)\\
P3: The second requires the negation of the first.\\
P4: Both are propositions about what God does.\\
C: Therefore, the Bible states two propositions about what God does, on whether he punishes the righteous for the sins of the wicked, one requiring the negation of the other. (P1, P2, P3, P4)
""")

# ---------- 32. 12.3 ----------
d.rep("""C3: So the flood came at least 292 and at most 427 years before Abram was born: 2 + 35 + 30 + 34 + 30 + 32 + 30 + 29 = 222, 222 + 70 = 292, and 222 + 205 = 427. (P9, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20)\\
C: Therefore, by the dates of the Bible, the flood came between about 2593 and 2243 BC: 2166 + 427 = 2593, and 1951 + 292 = 2243. (C1, C2, C3)""",
"""C3: So the flood came at least 292 and at most 427 years before Abram was born: 2 + 35 + 30 + 34 + 30 + 32 + 30 + 29 = 222, 222 + 70 = 292, and 222 + 205 = 427. (P9, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20)\\
P21: 2166 + 427 = 2593, and 1951 + 292 = 2243.\\
C: Therefore, by the dates of the Bible, the flood came between about 2593 and 2243 BC. (C1, C2, C3, P21)""")

# ---------- 33. merge flood and Abraham restatements ----------
for lab in ("P1.3", "P1.4"):
    old = (f"    {lab}: By the dates of the Bible, the flood came between about 2593 and 2243 BC. ({lab}.1)\\\n"
           f"        {lab}.1: By the dates of the Bible, the flood came between about 2593 and 2243 BC: 2166 + 427 = 2593, and 1951 + 292 = 2243. (12.3)\\")
    n = d.t.count(old)
    d.rep(old, f"    {lab}: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)\\", count=n)
d.rep("""    P1.3: By the dates of the Bible, Abraham died about 1776 BC or earlier. (P1.3.1)\\
        P1.3.1: By the dates of the Bible, Abraham died about 1776 BC or earlier, and Isaac about 1671 BC or earlier. (12.2)\\""",
"""    P1.3: By the dates of the Bible, Abraham died about 1776 BC or earlier, and Isaac about 1671 BC or earlier. (12.2)\\""")

# ---------- 75. 16.1.3 ----------
d.rep("""    P1.5: That only the prayer of the sick one's own elders heals does not make the two agree: the promise "whatever you ask in prayer, you will receive, if you have faith" is to anyone who asks in faith, and the review of trials found no clear effect of prayer by any group. (P1.2; Roberts et al. 2009; 7.2)\\
""",
"""    P1.5: That only the prayer of the sick one's own elders heals does not make the two agree: the promise "whatever you ask in prayer, you will receive, if you have faith" is to anyone who asks in faith, and the review of trials found no clear effect of prayer by any group. (P1.2; Roberts et al. 2009; 7.2)\\
    P1.6: The Bible states the promise in Jesus's words, to those who ask in his name: "If you ask me anything in my name, I will do it." (John 14:14)\\
        P1.6.1: That "in my name" limits it to what God already wills does not make the two agree: a promise kept only where what is asked was already willed adds nothing to what would happen unasked. (1 John 5:14; 7.2)\\
""")

d.save('/home/claude/work/Handbook_v16a.md')
print("part1 ok")
