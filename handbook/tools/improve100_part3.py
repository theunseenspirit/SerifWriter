import sys
sys.path.insert(0, '/home/claude/scripts')
from edlib import Doc

d = Doc('/home/claude/work/Handbook_v16b.md')
A = "P1: An argument shows us that its conclusion is true only if it is valid and its premises have been shown to be true by evidence or reason. (4.1)\\"
R = "P5: The evidence that the resurrection happened is weaker than the evidence for its negation. (29.2, C4)\\"

# ---------- 65. 30.1 ----------
d.rep("""C1: So the premise that the resurrection explains these facts best has not been shown to be true. (P3, P4, P5)\\
C: Therefore, the minimal facts argument does not show that the resurrection happened. (P1, P2, C1)""",
"""C1: So the premise that the resurrection explains these facts best has not been shown to be true. (P3, P4, P5)\\
P6: That the tomb was empty is not among the facts that nearly all scholars grant: in the survey of one of the argument's authors, about a quarter of the scholars writing on it judge that the arguments oppose it. (Habermas 2005)\\
C: Therefore, the minimal facts argument does not show that the resurrection happened. (P1, P2, C1, P6)""")

# ---------- 21, 97. 30.3 ----------
d.rep("""    P3.1: That others added the claims to the story after him is not ruled out by the argument.\\
    P3.2: That he was sincerely mistaken, without being a lunatic, is not ruled out by the argument.\\""",
"""    P3.1: That others added the claims to the story after him is not ruled out by the argument. (P3.1.1)\\
        P3.1.1: That legend takes more than two generations to grow has not been shown. (30.24, P3)\\
    P3.2: That he was sincerely mistaken, without being a lunatic, is not ruled out by the argument. (P3.2.1, P3.2.2)\\
        P3.2.1: The Bible states a false proposition about when the end would come. (7.24)\\
        P3.2.2: By the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken. (7.25)\\""")
d.rep("""C: Therefore, the trilemma does not show that Jesus is God. (P1, P2, P3, P4)""",
"""P5: That he was not a lunatic has not been shown by the argument: the Bible states that his own family said, "He is out of his mind." (Mark 3:21)\\
C: Therefore, the trilemma does not show that Jesus is God. (P1, P2, P3, P4, P5)""")

# ---------- 66, 67. 30.4 ----------
d.rep("""P5: Some of the prophecies the Gospels cite were not about the future, or are not in the prophets. (P5.1)\\
    P5.1: The Bible states two propositions about what its prophets foretold, one requiring the negation of the other. (7.18)\\""",
"""P5: Some of the prophecies the Gospels cite were not about the future, or are not in the prophets. (P5.1, P5.2, P5.3)\\
    P5.1: The Bible states two propositions about what its prophets foretold, one requiring the negation of the other. (7.18)\\
    P5.2: Matthew states that the flight to Egypt fulfilled "Out of Egypt I called my son," and Hosea states it of Israel, in the past: "When Israel was a child, I loved him, and out of Egypt I called my son." (Matthew 2:15; Hosea 11:1)\\
    P5.3: The Bible states two propositions about the words "they took the thirty pieces of silver," one requiring the negation of the other. (7.7.86)\\""")

# ---------- 64. 30.7 ----------
d.rep("""    P3.3: The deaths of most of the twelve are told only in writings from a century or more after them. (McDowell 2015)\\
""",
"""    P3.3: The deaths of most of the twelve are told only in writings from a century or more after them. (McDowell 2015)\\
    P3.4: The evangelical scholar who has studied their fates most fully rates the martyrdom of Peter, Paul, James the son of Zebedee, and James the brother of Jesus at the highest probability, that of Thomas as more probable than not, and that of Andrew as more plausible than not, and of the rest writes that "we simply don't know what happened to them." (McDowell 2015; McDowell 2017)\\
""")

# ---------- 95. 30.9 ----------
d.rep("""    P3.1: The movement that founded the state, Zionism, worked from 1896 on to gather the Jews into the land, and many of its supporters knew and cited the prophecies. (Herzl 1896)\\
""",
"""    P3.1: The movement that founded the state, Zionism, worked from 1896 on to gather the Jews into the land, and many of its supporters knew and cited the prophecies. (Herzl 1896)\\
    P3.2: The state was declared in 1948 after the United Nations General Assembly voted in 1947 to divide the land, and was held by war. (United Nations General Assembly Resolution 181)\\
""")

# ---------- 83. 30.12 ----------
d.rep("P5: Isaiah 40–55 was written in the 6th century BC, during the exile, by someone other than Isaiah. (Blenkinsopp 2002)\\",
      "P5: The Bible states that Isaiah, of the days of Hezekiah, spoke the words of Isaiah 40–55, and the evidence for its negation is stronger than the evidence for it. (26.1.5)\\")

# ---------- 62, 63. 30.14 ----------
d.rep("""P4: Josephus calls James "the brother of Jesus who was called Christ," and does not there report that Jesus rose. (Josephus, Antiquities 20.200)\\
P5: The passage of Josephus""",
"""P4: Josephus calls James "the brother of Jesus who was called Christ," and does not there report that Jesus rose. (Josephus, Antiquities 20.200)\\
P5: Pliny the Younger, about AD 112, reports that Christians sang "a hymn to Christ as to a god," and does not report that he rose. (Pliny, Letters 10.96)\\
P6: Suetonius reports that Claudius expelled from Rome the Jews who made disturbances "at the instigation of Chrestus," and does not report that anyone rose. (Suetonius, Claudius 25.4)\\
P7: The passage of Josephus""")
d.rep("""(Josephus, Antiquities 18.63–64; Meier 1991)\\
    P5.1: That the line is Josephus's own is unlikely. (P5.1.1)\\
        P5.1.1: Origen""",
"""(Josephus, Antiquities 18.63–64; Meier 1991)\\
    P7.1: That the line is Josephus's own is unlikely. (P7.1.1)\\
        P7.1.1: Origen""")
d.rep("""    P5.2: Josephus was a Jew who did not become a Christian, and a Jew who believed that Jesus rose and was the Christ would have been a Christian.\\
C1: So the writers outside the Bible confirm at most that Jesus lived and was put to death, not that he rose. (P3, P4, P5)\\
P6: That a text is right about some things does not show that it is right about others, as a text can name real places and state what did not happen in them. (P6.1)\\
    P6.1: A text can name real places and state what did not happen in them, as novels do. (2.19, P1.4)\\
C: Therefore, mentions of Jesus outside the Bible do not show that the resurrection happened. (P1, P2, C1, P6)""",
"""    P7.2: Josephus was a Jew who did not become a Christian, and a Jew who believed that Jesus rose and was the Christ would have been a Christian.\\
C1: So the writers outside the Bible confirm at most that Jesus lived and was put to death, and that his followers worshiped him, not that he rose. (P3, P4, P5, P6, P7)\\
P8: That a text is right about some things does not show that it is right about others, as a text can name real places and state what did not happen in them. (P8.1)\\
    P8.1: A text can name real places and state what did not happen in them, as novels do. (2.19, P1.4)\\
C: Therefore, mentions of Jesus outside the Bible do not show that the resurrection happened. (P1, P2, C1, P8)""")

# ---------- 98. 30.15 ----------
d.rep("""    P5.2: A doubt that is overcome in the story serves the story's purpose: "these are written so that you may believe." (John 20:31)\\
""",
"""    P5.2: A doubt that is overcome in the story serves the story's purpose: "these are written so that you may believe." (John 20:31)\\
    P5.3: Where a detail shamed their side, later writers changed it: where Mark has "he could do no mighty work there," Matthew has "he did not do many mighty works there." (Mark 6:5; Matthew 13:58; 26.2)\\
""")

# ---------- 22. 30.16 ----------
d.rep("""P3: That Jesus is God has not been shown. (P3.1)\\
    P3.1: The trilemma does not show that Jesus is God. (30.3)\\""",
"""P3: That Jesus is God has not been shown. (P3.1, P3.2)\\
    P3.1: The trilemma does not show that Jesus is God. (30.3)\\
    P3.2: By the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken. (7.25)\\""")

# ---------- 96. 30.17 ----------
d.rep("""    P3.3: The Bible states that the Passover had not been kept as it was then kept "since the days of the judges who judged Israel." (2 Kings 23:22)\\
""",
"""    P3.3: The Bible states that the Passover had not been kept as it was then kept "since the days of the judges who judged Israel." (2 Kings 23:22)\\
    P3.4: The Bible states that the generation after Joshua "did not know the LORD or the work that he had done for Israel." (Judges 2:10)\\
""")

# ---------- 84. 30.18 ----------
d.rep("""    P3.1: The count gives the first five books to Moses, and they tell his death and burial: "So Moses the servant of the LORD died there," and "no one knows the place of his burial to this day." (Deuteronomy 34:5–6)\\""",
"""    P3.1: The count gives the first five books to Moses, which it is unlikely he wrote, and they tell his death and burial: "So Moses the servant of the LORD died there," and "no one knows the place of his burial to this day." (Deuteronomy 34:5–6; 26.1.4)\\""")
d.rep("""    P3.3: The count gives Isaiah 40–55 to Isaiah, and Isaiah 40–55 was written in the 6th century BC, during the exile, by someone other than Isaiah. (P3.3.1)\\
        P3.3.1: Isaiah 40–55 was written in the 6th century BC, during the exile, by someone other than Isaiah. (30.12, P5)\\""",
"""    P3.3: The count gives Isaiah 40–55 to Isaiah, which it is unlikely he wrote. (26.1.5)\\""")

# ---------- 33. merge 30.10 and 30.19 restatements ----------
d.rep("""        P3.3.1: Matthew's account of the call of Matthew is Mark's account of the call of Levi, in Mark's words, with the name changed. (P3.3.1.1)\\
            P3.3.1.1: Matthew's account""", """        P3.3.1: Matthew's account""")
d.rep("""    P6.5: The Bible states that a solid expanse holds back waters above it, and that the sun, moon, and stars are set in it. (P6.5.1)\\
        P6.5.1: The Bible states that a solid expanse""", """    P6.5: The Bible states that a solid expanse""")

# ---------- 61. 30.20 ----------
d.rep("""P2: The argument from archaeology is that finds confirm people and places named in the Bible, and so that the Bible can be trusted in what it reports. (Strobel 1998)\\""",
"""P2: The argument from archaeology is that finds confirm people and places named in the Bible, that "no archaeological discovery has ever controverted a Biblical reference," and so that the Bible can be trusted in what it reports. (Strobel 1998; Glueck 1959)\\""")
d.rep("""P5: Finds also stand against what the Bible states about the past, as at Jericho, Ai, Arad, and Gibeon. (20.1.2–20.1.5)\\""",
"""P5: Finds also stand against what the Bible states about the past, as at Jericho, Ai, Arad, and Gibeon, so that the claim that no find has gone against it is false. (20.1.2–20.1.5)\\""")

# ---------- 42. 30.21 ----------
d.rep("""    P4.3: Acts states that the men with Saul heard the voice, and in another place that they did not. (7.7.105)\\""",
"""    P4.3: The Bible states two propositions about whether the men with Saul heard the voice, one requiring the negation of the other. (7.7.105)\\""")

# ---------- 23. old 30.24 -> 30.36 ----------
d.rep("### 30.24 The common arguments for Christianity do not show that it is true, even together",
      "### 30.36 The common arguments for Christianity do not show that it is true, even together")
d.rep("P5: The arguments taken up in this chapter each do not show what they conclude. (30.1–30.23)\\",
      "P5: The arguments taken up in this chapter each do not show what they conclude. (30.1–30.35)\\")

# ---------- 49-60. New 30.24-30.35 ----------
d.insert_after("### 30.23 ", f"""### 30.24 The argument that legend could not grow within two generations does not show that the resurrection happened
{A}
P2: The argument is that, in the writing of ancient history, legend took more than two generations to wipe out the core of what happened, that the Gospels were written within two generations of Jesus, and so that their accounts of the resurrection are not legend. (Sherwin-White 1963; Craig 2008)\\
P3: That legend takes more than two generations to grow has not been shown. (P3.1, P3.2)\\
    P3.1: In 1665 and 1666, within his lifetime, reports of miracles done by Sabbatai Zevi, who was proclaimed the Messiah, spread through the Jewish communities of Europe and the Near East. (Scholem 1973)\\
    P3.2: The Book of Mormon was printed in 1830 with the signed statement of three witnesses that an angel showed them golden plates, less than a year after they said it happened. (30.2, P3.2)\\
P4: That a belief was stated soon after an event is evidence of when the belief arose, not of whether it is true. (30.2, P3)\\
{R}
C: Therefore, the argument that legend could not grow within two generations does not show that the resurrection happened. (P1, P2, P3, P4, P5)

### 30.25 The argument that every natural explanation fails does not show that the resurrection happened
{A}
P2: The argument is that the natural explanations of the reports, that the body was stolen, that Jesus did not die, and that the disciples hallucinated, each fail, and so that the resurrection happened. (Habermas and Licona 2004)\\
P3: An argument that rules out the explanations it names shows its conclusion only if no explanation it does not name remains.\\
P4: Explanations it does not name remain. (P4.1, P4.2)\\
    P4.1: That the accounts grew in the retelling, as the reports of Sabbatai Zevi's miracles did, is not among those ruled out. (30.24, P3.1)\\
    P4.2: That what happened is not known is not among those ruled out, and not knowing what explains an event is not evidence. (1.11)\\
P5: The more evidence supports how events usually go, the more evidence for a miracle claim we need before we should believe it. (2.6)\\
C: Therefore, the argument that every natural explanation fails does not show that the resurrection happened. (P1, P2, P3, P4, P5)

### 30.26 The argument that the preaching in Jerusalem needed an empty tomb does not show that the resurrection happened
{A}
P2: The argument is that the disciples preached the resurrection in Jerusalem, where the tomb was, that the preaching could not have lasted if the body were still there, and so that the tomb was empty. (Craig 2008)\\
P3: The Bible states that the first public preaching came at Pentecost, fifty days after the Passover at which Jesus died. (Acts 2:1–36; Leviticus 23:15–16)\\
    P3.1: After fifty days a body could not be known by its face.\\
P4: The earliest writer on the resurrection does not mention the tomb. (P4.1)\\
    P4.1: Paul's list of what he "delivered" states that Jesus "was buried" and "was raised," and names no tomb, no women, and no one who found it empty. (1 Corinthians 15:3–8)\\
P5: In Mark, the earliest Gospel, the women "said nothing to anyone." (Mark 16:8; 7.7.96)\\
P6: That the Jews said the disciples took the body is reported only by Matthew, written about 80 to 90, as a story told "to this day." (Matthew 28:15; 30.10, P3.4.1)\\
P7: An empty tomb is not a risen body. (30.5, P3.3)\\
C: Therefore, the argument that the preaching in Jerusalem needed an empty tomb does not show that the resurrection happened. (P1, P2, P3, P4, P5, P6, P7)

### 30.27 Paul's conversion does not show that the resurrection happened
{A}
P2: The argument is that Paul persecuted the church, that only a sight of the risen Jesus would turn such a man, and so that Jesus rose. (Habermas and Licona 2004)\\
P3: That only a sight of the risen Jesus would turn him has not been shown. (P3.1, P3.2, P3.3)\\
    P3.1: People turn from a faith to its opposite: a preacher of nineteen years became an atheist. (Barker 1992)\\
    P3.2: Paul calls it a revealing in himself: God "was pleased to reveal his Son to me," in the Greek en emoi, "in me." (Galatians 1:15–16)\\
    P3.3: The Bible states two propositions about whether the men with Saul heard the voice, one requiring the negation of the other. (7.7.105)\\
P4: That Paul believed he saw Jesus is evidence of what he believed, not of what he saw. (P4.1)\\
    P4.1: Believing a proposition does not depend on whether it is true. (1.4)\\
P5: The Bible calls Paul's sight of the risen Jesus "the heavenly vision." (Acts 26:19)\\
C: Therefore, Paul's conversion does not show that the resurrection happened. (P1, P2, P3, P4, P5)

### 30.28 The odds that one man would fulfill eight prophecies do not show that the Bible's prophecies came from knowledge of the future
P1: The argument from the odds is that the chance that any man would fulfill eight prophecies of the Messiah, such as birth in Bethlehem, the entry on a donkey, and the thirty pieces of silver, is one in 10^17, and so that Jesus's fulfilling them shows that they came from God. (Stoner 1969)\\
P2: A prophecy matching an event is evidence that it came from knowledge of the future only if it is specific, written before the event, not brought about by people who knew of it, and shown to match by evidence independent of those who report it fulfilled. (2.7)\\
P3: The odds are of a man fulfilling the prophecies by chance, and the fulfillments were reported by writers who knew the prophecies, and some brought about by people who knew them. (P3.1, P3.2)\\
    P3.1: Each prophecy the Gospels report fulfilled is shown to match only by those who report it fulfilled. (30.4, P4)\\
    P3.2: The Bible states that Jesus had a donkey brought for his entry into Jerusalem, and that "this took place to fulfill what was spoken by the prophet." (2.7, P5.1)\\
P4: Where Mark has Judas promised "money," Matthew has "thirty pieces of silver," the sum in Zechariah, and states that it fulfilled what was spoken by the prophet. (30.4, P4.3.2)\\
P5: The Bible states that the ruler from Bethlehem whom Micah foretold is not Jesus. (7.18, P1.8)\\
P6: The odds given for each prophecy are estimates, not counts of events. (Stoner 1969)\\
C: Therefore, the odds that one man would fulfill eight prophecies do not show that the Bible's prophecies came from knowledge of the future. (P1, P2, P3, P4, P5, P6)

### 30.29 The Dead Sea Scrolls do not show that what the Bible states is true
{A}
P2: The argument is that the Great Isaiah Scroll, copied about a thousand years before the oldest Hebrew manuscripts known before it, agrees closely with them, and so that the Bible was kept without change and can be trusted. (McDowell and McDowell 2017)\\
P3: That a text was copied without change is evidence of what its first copy stated, not that what it stated is true. (P3.1)\\
    P3.1: A religious text surviving in many early manuscripts is not evidence that what it states is true. (2.20)\\
P4: The scrolls also show the text changing. (P4.1, P4.2)\\
    P4.1: The Masoretic Hebrew gives Goliath's height as "six cubits and a span," and a scroll of Samuel from Qumran and the oldest Greek translation give "four cubits and a span." (1 Samuel 17:4; 4QSama; Ulrich 2010)\\
    P4.2: Scrolls of Jeremiah from Qumran have a shorter text, like that of the Greek translation, beside the longer text of the Masoretic Hebrew. (4QJerb; Tov 2012)\\
C: Therefore, the Dead Sea Scrolls do not show that what the Bible states is true. (P1, P2, P3, P4)

### 30.30 Isaiah's naming of Cyrus does not show that the Bible's prophecies came from knowledge of the future
P1: The argument from Cyrus is that Isaiah named Cyrus, who would let Jerusalem be rebuilt, about 150 years before he ruled. (Isaiah 44:28, 45:1; McDowell and McDowell 2017)\\
P2: A prophecy matching an event is evidence that it came from knowledge of the future only if it is specific, written before the event, not brought about by people who knew of it, and shown to match by evidence independent of those who report it fulfilled. (2.7)\\
P3: That the words naming Cyrus were written before Cyrus has not been shown. (P3.1)\\
    P3.1: The Bible states that Isaiah, of the days of Hezekiah, spoke the words of Isaiah 40–55, and the evidence for its negation is stronger than the evidence for it. (26.1.5)\\
C: Therefore, Isaiah's naming of Cyrus does not show that the Bible's prophecies came from knowledge of the future. (P1, P2, P3)

### 30.31 Psalm 22 does not show that the Bible's prophecies came from knowledge of the future
P1: The argument from Psalm 22 is that it foretold the crucifixion: "they have pierced my hands and feet," and "they divide my garments among them, and for my clothing they cast lots." (Psalm 22:16, 22:18)\\
P2: A prophecy matching an event is evidence that it came from knowledge of the future only if it is specific, written before the event, not brought about by people who knew of it, and shown to match by evidence independent of those who report it fulfilled. (2.7)\\
P3: "They have pierced" is not the reading of the Masoretic Hebrew. (P3.1)\\
    P3.1: The Masoretic Hebrew of Psalm 22:16 reads ka'ari, "like a lion, my hands and my feet," and the oldest Greek translation reads "they dug my hands and my feet." (7.4, P1.4)\\
P4: The Gospel writers knew the psalm and tell the crucifixion in its words. (P4.1, P4.2)\\
    P4.1: Mark gives Jesus's cry in the psalm's first words: "My God, my God, why have you forsaken me?" (Mark 15:34; Psalm 22:1)\\
    P4.2: John states of the soldiers' casting lots: "This was to fulfill the Scripture." (John 19:24)\\
P5: A prophecy shown to match only by those who report it fulfilled is as likely to match the event whether or not it came from knowledge of the future. (2.7, P6)\\
C: Therefore, Psalm 22 does not show that the Bible's prophecies came from knowledge of the future. (P1, P2, P3, P4, P5)

### 30.32 Jesus's foretelling of the temple's fall does not show that the Bible's prophecies came from knowledge of the future
P1: The argument is that Jesus foretold the fall of the temple, "There will not be left here one stone upon another," about forty years before the Romans destroyed it in AD 70. (Mark 13:2)\\
P2: A prophecy matching an event is evidence that it came from knowledge of the future only if it is specific, written before the event, not brought about by people who knew of it, and shown to match by evidence independent of those who report it fulfilled. (2.7)\\
P3: That the words were written before the event has not been shown. (P3.1)\\
    P3.1: Mark is dated about AD 70, Matthew and Luke about 80 to 90, and John about 90 to 110. (30.10, P3.4.1)\\
P4: Others foretold the same in those years with no knowledge of the future claimed for them: from AD 62, Jesus son of Ananias cried "a voice against Jerusalem and the holy house" until the siege. (Josephus, Jewish War 6.300–309)\\
P5: The Bible states a false proposition about when the end would come. (7.24)\\
    P5.1: It is in the same discourse as the temple's fall. (Mark 13:2, 13:30)\\
C: Therefore, Jesus's foretelling of the temple's fall does not show that the Bible's prophecies came from knowledge of the future. (P1, P2, P3, P4, P5)

### 30.33 The early worship of Jesus does not show that Jesus is God
{A}
P2: The argument is that Jesus was worshiped as divine within a few years of his death, by Jews who worshiped one God, who would not have done so unless he rose and was God. (Hurtado 2003)\\
P3: That a belief was stated soon after an event is evidence of when the belief arose, not of whether it is true. (30.2, P3)\\
P4: Jews who held to one God have come to hold beliefs about a Messiah that their tradition did not lead them to expect: many followers of Sabbatai Zevi went on believing in him after he became a Muslim in 1666. (Scholem 1973)\\
P5: Believing a proposition does not depend on whether it is true. (1.4)\\
C: Therefore, the early worship of Jesus does not show that Jesus is God. (P1, P2, P3, P4, P5)

### 30.34 The argument that Acts ends before Paul's death does not show that the resurrection happened
{A}
P2: The argument is that Acts ends with Paul alive in Rome, about AD 62, and says nothing of his death or of the fall of Jerusalem, so that Acts, and Luke before it, and Mark before Luke, were written before AD 62, too soon for legend, and so that what they report happened. (Acts 28:30–31; Geisler and Turek 2004)\\
P3: That Acts was written before AD 62 has not been shown. (P3.1, P3.2, P3.3)\\
    P3.1: A book can end where its story ends: Acts sets out the witness going from Jerusalem "to the end of the earth," and ends with Paul at Rome "proclaiming the kingdom of God." (Acts 1:8, 28:31)\\
    P3.2: Where Mark, which the writer of Luke copied, has "when you see the abomination of desolation," Luke has "when you see Jerusalem surrounded by armies." (Mark 13:14; Luke 21:20; 26.2)\\
    P3.3: Mark is dated about AD 70, Matthew and Luke about 80 to 90, and John about 90 to 110. (30.10, P3.4.1)\\
P4: That a belief was stated soon after an event is evidence of when the belief arose, not of whether it is true. (30.2, P3)\\
{R}
C: Therefore, the argument that Acts ends before Paul's death does not show that the resurrection happened. (P1, P2, P3, P4, P5)

### 30.35 The number of the New Testament's manuscripts does not show that what it states is true
{A}
P2: The argument is that the New Testament survives in more than 5,000 Greek manuscripts, far more than any other ancient book, and so that what it states can be trusted. (McDowell and McDowell 2017; Metzger and Ehrman 2005)\\
P3: A religious text surviving in many early manuscripts is not evidence that what it states is true. (2.20)\\
P4: The manuscripts differ from one another. (P4.1)\\
    P4.1: An evangelical scholar of the text puts the variants near 400,000, against about 138,000 words in the Greek New Testament, while holding that most of them do not change the sense. (7.3, P3.1.1)\\
C: Therefore, the number of the New Testament's manuscripts does not show that what it states is true. (P1, P2, P3, P4)
""")

# ---------- 93. 31.3 ----------
d.rep("    P3.1: The council's creed and canons give no list of books. (Tanner 1990)\\",
      "    P3.1: The council's creed and its twenty canons give no list of books. (Tanner 1990)\\")

# ---------- 43. 31.4 ----------
d.rep("""P4: That miracles cannot happen has not been shown. (P4.1)\\
    P4.1: The evidence against a miracle claim is evidence of how events usually go, which makes a miracle unlikely, not impossible. (2.6)\\""",
"""P4: That miracles cannot happen has not been shown. (P4.1, P4.2)\\
    P4.1: The more evidence supports how events usually go, the more evidence for a miracle claim we need before we should believe it. (2.6)\\
    P4.2: To need more evidence for a proposition is not to hold that it cannot be true. (34.2, P3)\\""")

# ---------- 89, 90. 31.7 ----------
d.rep("""    P3.1: Survivors of the Titanic gave the inquiries of 1912 conflicting accounts of whether the ship broke in two, and the wreck, found in 1985, lies in two pieces. (United States Senate 1912; Ballard 1987)\\
C1: So that accounts contradict one another in details does not show that the event they report did not happen. (P3)\\
C: Therefore, that the Gospels contradict one another in details does not show that the resurrection did not happen. (P1, P2, C1)""",
"""    P3.1: Survivors of the Titanic gave the inquiries of 1912 conflicting accounts of whether the ship broke in two, the Senate's report concluded that she sank intact, and the wreck, found in 1985, lies in two pieces. (United States Senate 1912; Ballard 1987)\\
C1: So that accounts contradict one another in details does not show that the event they report did not happen. (P3)\\
P4: What contradictions in the Gospels do show is that the Bible states at least one false proposition, as 7.7 concludes, not that the event they report did not happen. (7.7; C1)\\
C: Therefore, that the Gospels contradict one another in details does not show that the resurrection did not happen. (P1, P2, C1, P4)""")

# ---------- 17. old 31.9 -> 31.13 ----------
d.rep("### 31.9 That these arguments against Christianity do not succeed does not show that it is true",
      "### 31.13 That these arguments against Christianity do not succeed does not show that it is true")
d.rep("P3: The arguments against Christianity in this chapter do not succeed. (31.1–31.8)\\",
      "P3: The arguments against Christianity in this chapter do not succeed. (31.1–31.12)\\")

# ---------- 85-88. New 31.9-31.12 ----------
d.insert_after("### 31.8 ", f"""### 31.9 That the Bible commands what people now judge wrong does not show that it is false
{A}
P2: The argument is that the Bible commands and allows what people now judge wrong, such as slavery and the killing of whole peoples, and so that it is false.\\
P3: That what people now judge wrong is wrong is not shown by their judging it so. (P3.1, P3.2)\\
    P3.1: Believing a proposition does not depend on whether it is true. (1.4)\\
    P3.2: Some held slavery to be right as a moral truth: the vice-president of the Confederacy called it the black man's "natural and normal condition," and "in conformity with the ordinance of the Creator." (34.12, P2.1)\\
C: Therefore, that the Bible commands what people now judge wrong does not show that it is false. (P1, P2, P3)

### 31.10 The argument that the disciples hallucinated does not show that the resurrection did not happen
{A}
P2: The argument is that the disciples' sights of Jesus after his death were hallucinations, and so that he did not rise. (Lüdemann 1995)\\
P3: That the sights were hallucinations has not been shown. (P3.1, P3.2, P3.3)\\
    P3.1: That the disciples, Paul, and James believed Jesus appeared to them, and that the tomb was empty, are known only from testimony in the Bible and in later Christian texts. (30.1, P4)\\
    P3.2: Grieving people often sense, see, or hear the dead: almost half of the widowed people in one study did. (30.1, P3.3)\\
    P3.3: That a proposition about the world is possible is not evidence that it is true. (1.17)\\
C: Therefore, the argument that the disciples hallucinated does not show that the resurrection did not happen. (P1, P2, P3)

### 31.11 That the sea Solomon made was ten cubits across and thirty around does not show that the Bible states a false proposition
{A}
P2: The argument is that the Bible gives the sea Solomon made as "ten cubits from brim to brim" with "a line of thirty cubits" around it, which makes a circle three times as far around as across, and so that the Bible states a false proposition. (1 Kings 7:23)\\
P3: That the Bible states the ratio of a circle's circumference to its width has not been shown. (P3.1, P3.2, P3.3)\\
    P3.1: The verse gives two measures of one vessel, in whole cubits, and states no rule for circles. (1 Kings 7:23)\\
    P3.2: The Bible states that the rim was a handbreadth thick, with a brim "like the brim of a cup," so that the measure from brim to brim and the line around need not be of one circle. (1 Kings 7:26)\\
    P3.3: A circle thirty cubits around is about 9.5 cubits across, so the measures differ from the true ratio by less than the cubit they are given in: 30 ÷ 3.14 = 9.55.\\
C: Therefore, that the sea Solomon made was ten cubits across and thirty around does not show that the Bible states a false proposition. (P1, P2, P3)

### 31.12 The argument that the Bible was changed by being translated from translations does not show that the Bible we have differs from what was first written
{A}
P2: The argument is that the Bible was translated from language to language over many centuries, each translation changing it, as a message changes when passed down a line of people, and so that what we read is not what was first written.\\
P3: That modern Bibles are translated from translations has not been shown. (P3.1, P3.2)\\
    P3.1: The ESV is translated from the Masoretic Hebrew, as printed in Biblia Hebraica Stuttgartensia, and from the Greek New Testament of the United Bible Societies and of Nestle and Aland. (ESV Preface)\\
    P3.2: The Dead Sea Scrolls, copied between about 250 BC and AD 68, hold parts of every book of the Hebrew Bible but Esther. (Tov 2012)\\
C: Therefore, the argument that the Bible was changed by being translated from translations does not show that the Bible we have differs from what was first written. (P1, P2, P3)
""")

# ---------- 9, 10. 32.1, 32.2 ----------
d.rep("""    P2.3: How a text is read does not change what happened.\\
C: Therefore, on both conservative and liberal readings of the Bible, that Christianity is true is unlikely. (P1, P2)""",
"""    P2.3: How a text is read does not change what happened.\\
P3: A conservative reading of the Bible holds false and unlikely propositions, including one that Christianity requires. (32.2)\\
P4: A liberal reading of the Bible either holds an unlikely proposition against its own method or does not hold what Christianity requires. (32.3)\\
C: Therefore, on both conservative and liberal readings of the Bible, that Christianity is true is unlikely. (P1, P2, P3, P4)""")
d.replace_section("### 32.2 ", """### 32.2 A conservative reading of the Bible holds false and unlikely propositions, including one that Christianity requires
P1: A conservative reading holds that the Bible we have is inerrant, except where it differs from the original texts. (Chicago Statement on Biblical Inerrancy, Article X)\\
    P1.1: The Chicago Statement holds that Scripture "in its entirety is inerrant, being free from all falsehood, fraud, or deceit," and denies that inerrancy is "limited to spiritual, religious, or redemptive themes, exclusive of assertions in the fields of history and science." (Chicago Statement on Biblical Inerrancy, Article XII)\\
P2: A conservative reading holds that the passages cited in 7.7, 7.9, and 13.1 to 28.1 do not differ from the original texts.\\
P3: The appeal to the original texts gives no evidence that these passages differ from them.\\
    P3.1: What the original texts stated is shown only by the copies. (P3.1.1)\\
        P3.1.1: To test what a text states is to test the text as we have it. (1.28)\\
P4: The Bible is not inerrant. (7.6)\\
P5: The Bible is not infallible. (7.8)\\
C1: So a conservative reading holds false propositions about the Bible: that it is inerrant and infallible. (P1, P2, P3, P4, P5)\\
P6: A conservative reading holds that all that the Bible states of God is true. (P1.1)\\
P7: No God of whom all that the Bible states is true exists. (29.8)\\
C2: So a conservative reading holds a false proposition about God: that he is all that the Bible states. (P6, P7)\\
P8: The Bible states unlikely propositions about the world, from creation to what would happen. (13.1–28.1)\\
C3: So a conservative reading holds unlikely propositions about the world. (P1, P2, P3, P8)\\
P9: A conservative reading holds that a bodily resurrection happened.\\
P10: That the resurrection happened is unlikely. (29.2)\\
C: Therefore, a conservative reading of the Bible holds false and unlikely propositions, including one that Christianity requires. (C1, C2, C3, P9, P10)
""")

# ---------- 1, 39. 33.1 ----------
d.replace_section("### 33.1 ", """### 33.1 We should not believe that Christianity is true
P1: Christianity is a religion. (7.1, P2)\\
P2: That a religion is true is a proposition about the world. (2.1)\\
C1: So that Christianity is true is a proposition about the world. (P1, P2)\\
P3: That Christianity is true is unlikely. (29.3)\\
P4: That Christianity as the creeds state it is true is unlikely. (29.7)\\
P5: On both conservative and liberal readings of the Bible, that Christianity is true is unlikely. (32.1)\\
P6: The common arguments for Christianity do not show that it is true, even together. (30.36)\\
P7: That these arguments against Christianity do not succeed does not show that it is true. (31.13)\\
P8: We should not believe an unlikely proposition about the world. (1.16)\\
C: Therefore, we should not believe that Christianity is true. (C1, P3, P4, P5, P6, P7, P8)
""")

# ---------- 99. 33.3 ----------
d.rep("""P4: If the strength of the evidence for a proposition changes, the confidence that matches it changes.\\
C: Therefore, what we should believe about Christianity would change if the evidence changed. (P1, P2, P3, P4)""",
"""P4: If the strength of the evidence for a proposition changes, the confidence that matches it changes.\\
    P4.1: The evidence would change if, for example, trials found that the sick who are prayed for in faith recover more often than others, if a prophecy were found that is specific, written before the event, not brought about by people who knew of it, and shown to match by independent evidence, or if checked evidence found that the dead rise. (16.1.3; 2.7; 29.2)\\
C: Therefore, what we should believe about Christianity would change if the evidence changed. (P1, P2, P3, P4)""")

# ---------- 40. these books -> this book ----------
n = d.t.count("these books")
d.rep("these books", "this book", count=n)
d.rep("These books grant", "This book grants")

# ---------- 81. 34.8 ----------
d.rep("""    P3.2: That a judge may not be questioned is not evidence that the judge is just.\\
""",
"""    P3.2: That a judge may not be questioned is not evidence that the judge is just.\\
    P3.3: The reply that God's ways are higher than ours, "my thoughts are not your thoughts, neither are your ways my ways," is to who may judge, as "who are you" is, and the arguments judge by the Bible's own standards. (Isaiah 55:8; P1)\\
""")

# ---------- 79, 80, 18. 34.13-34.15 ----------
d.insert_after("### 34.12 ", """### 34.13 That those who stop believing were never truly Christians does not answer the arguments of this book
P1: The reply is that those who stop believing were never truly Christians: "They went out from us, but they were not of us." (1 John 2:19)\\
P2: Who makes an argument does not change whether it is valid or whether its premises are true. (34.6)\\
P3: That one who stops believing was never truly a believer fits any case, so nothing would be different if it were false.\\
P4: We should not believe an unfalsifiable proposition. (1.22)\\
P5: That they were never believers is not what the Bible states of all who fall away. (P5.1)\\
    P5.1: The Bible speaks of some who fall away who "have once been enlightened, who have tasted the heavenly gift, and have shared in the Holy Spirit." (Hebrews 6:4–6)\\
C: Therefore, that those who stop believing were never truly Christians does not answer the arguments of this book. (P1, P2, P3, P4, P5)

### 34.14 That the method of this book cannot itself be shown by evidence does not show that it is wrong
P1: The objection is that the rule that we should determine what is true about the world by evidence cannot itself be shown by evidence, and so refutes itself.\\
P2: The rule is shown by reason, from premises about truth, believing, and arguing, not by evidence. (1.1–1.6)\\
P3: We can determine what is true only by evidence or reason. (1.23, C1)\\
P4: A rule shown by reason does not need to be shown by evidence as well.\\
C: Therefore, that the method of this book cannot itself be shown by evidence does not show that it is wrong. (P1, P2, P3, P4)

### 34.15 The objections taken up in this chapter do not change the conclusion that we should not believe that Christianity is true
P1: We should not believe that Christianity is true. (33.1)\\
P2: The objections taken up in this chapter do not succeed. (34.1–34.14)\\
P3: An objection changes a conclusion only if it succeeds.\\
C: Therefore, the objections taken up in this chapter do not change the conclusion that we should not believe that Christianity is true. (P1, P2, P3)
""")

d.save('/home/claude/work/Handbook_v16c.md')
print("part3 ok")
