# One hundred improvements to the Christianity volume

Section numbers are those of the revised volume.

## A. Making the book one argument

1. 33.1 rests on the whole case (29.3, 29.7, 29.11, 32.1, 30.36, 31.13), not on 29.3 alone. Before this, 275 of 437 sections led to nothing the final conclusions used; now every section but one does, and that one (1.24) is used by the closing part of the later volumes.
2. 29.3 gives two independent grounds, the resurrection and the God Christianity requires, and states that its conclusion stands on either alone.
3. New 29.4: Christianity requires a God who is all-good, all-powerful, and wants all people to believe in him (1 John 1:5; Apostles' Creed; Luke 1:37; 1 Timothy 2:4; John 17:3).
4. New 29.5: Christianity as the creeds state it requires the doctrine of the Trinity (Athanasian Creed; Nicene Creed).
5. New 29.6: That the doctrine of the Trinity is true is unlikely.
6. New 29.7: That Christianity as the creeds state it is true is unlikely.
7. New 29.8: No God of whom all that the Bible states is true exists.
8. Chapter 29 renamed "What Christianity requires."
9. 32.1 cites 32.2 and 32.3, which before fed nothing.
10. 32.2 adds that a conservative reading holds the Bible inerrant and infallible (7.6, 7.8) and all it states of God true (29.8), and quotes Article XII of the Chicago Statement.
11. 7.7 counts 7.18, 7.19, 8.1, 8.2, 9.1, 9.2, 10.1, and 10.2 among its contradictions, which before fed nothing.
12. 7.9 counts 8.1, 8.2, 10.1, and 10.2 among its contradictions about faith or practice.
13. New chapter 10, "Sin and forgiveness," fills the gap in the numbering of chapters.
14. 10.1: whether sins are forgiven without the shedding of blood (Hebrews 9:22; Leviticus 5:11–13; 2 Samuel 12:13; Isaiah 6:7).
15. 10.2: whether God punishes the righteous for the sins of the wicked (Genesis 18:25; Ezekiel 18:20; Isaiah 53:6, 53:10; 2 Corinthians 5:21; 1 Peter 2:24, 3:18).
16. New 6.9: that the arguments against God in chapter 6 do not succeed does not show that God exists; 5.4 cites it.
17. The summary of chapter 31 becomes 31.13, and 33.1 cites it.
18. New 34.15 closes the book: the objections do not change the conclusion.
19. 5.1 cites the failure of the theodicies (5.8, 5.10, 7.12) where it says that no purpose has been found.
20. 5.4 counts 5.9, that the reasons against an evil God weigh alike against a good God.
21. 30.3 supports the fourth option, that Jesus was sincerely mistaken, with 7.24 and 7.25, and the option of legend with 30.24.
22. 30.16 adds that Jesus's words about the end fail the Bible's own test of a prophet (7.25).
23. The summary of chapter 30 becomes 30.36, cites all of 30.1–30.35, and the later volumes cite it by its new number.

## B. Formal checks and repairs

24. validate_all.py checks that every section cited exists and that ranges run forward, ignoring the numbers of ancient sources such as "Antiquities 20.200."
25. validate_all.py checks that every heading matches its conclusion word for word.
26. validate_all.py checks that every premise and intermediate conclusion is used by the conclusion.
27. validate_all.py checks that a premise that cites some of its supporting lines cites all of them.
28. New tools/audit.py reports sections that do not lead to the book's final conclusions.
29. audit.py reports circular reasoning: any section that rests on itself through a chain of citations.
30. audit.py reports premises that only restate their one supporting line.
31. audit.py reports lines that restate a cited conclusion in words that differ from it.
32. 12.3: the conclusion now matches the heading; the arithmetic moved to a premise.
33. Ten premises that only restated their one supporting line were merged with it.
34. 4.25: what the wager is (P1) is now used by the conclusion.
35. 5.10: C1 and C2 cite P2, not its supporting lines.
36. 6.2: the uncited concession became a supporting line of the premise it supports.
37. 29.1: P2 is supported by the Nicene Creed and 1 Corinthians 15, not by a repeat of 7.1.
38. 1.0, D1 was never cited; 7.6 and 7.8 now cite it where they use a definition to deny.
39. 33.1: "Christianity is a religion" cites 7.1.
40. "These books" becomes "this book" in 34.2, 34.3, 34.7, and 34.8.
41. The sub-arguments of 13.1 follow the order of the days of creation; references in both files were renumbered to match.
42. 30.21 restates 7.7.105 word for word.
43. 31.4 restates 2.6 and 34.2 word for word.
44. 29.2: a restated conclusion no longer begins with "So."

## C. Introduction and notes

45. The introduction says what "unlikely" means.
46. The introduction says what "any one of" means.
47. The introduction says that the conclusion rests on more than one ground, each enough by itself, and names what Christianity requires.
48. The note at the head of Part III says that words given as Jesus's are the words the Bible gives him.

## D. New answers to arguments for Christianity

49. 30.24: legend could not grow within two generations (Sherwin-White 1963; Scholem 1973).
50. 30.25: every natural explanation fails.
51. 30.26: the preaching in Jerusalem needed an empty tomb.
52. 30.27: Paul's conversion (Galatians 1:15–16; Barker 1992).
53. 30.28: the odds of one man fulfilling eight prophecies (Stoner and Newman 1976).
54. 30.29: the Dead Sea Scrolls (1 Samuel 17:4; 4QSama; 4QJerb; Tov 2012).
55. 30.30: Isaiah's naming of Cyrus.
56. 30.31: Psalm 22.
57. 30.32: Jesus's foretelling of the temple's fall (Josephus, Jewish War 6.300–309).
58. 30.33: the early worship of Jesus (Hurtado 2003).
59. 30.34: Acts ends before Paul's death (Robinson 1976; Luke 21:20; Mark 13:14).
60. 30.35: the number of the New Testament's manuscripts.
61. 30.20 answers "no archaeological discovery has ever controverted a Biblical reference" (Glueck 1959).
62. 30.14 adds Pliny (Letters 10.96).
63. 30.14 adds Suetonius (Claudius 25.4).
64. 30.7 adds the evangelical McDowell's own ratings of each apostle's martyrdom.
65. 30.1 adds Habermas's own count: about a quarter of the scholars he surveyed judge against the empty tomb.
66. 30.4 adds a prophecy that was not about the future: "Out of Egypt I called my son" (Hosea 11:1).
67. 30.4 adds a prophecy that is not in the prophet named (7.7.86).

## E. New arguments against Christianity

68. 7.25: by the Bible's own test of a prophet (Deuteronomy 18:22), the words it gives Jesus about when the end would come are words that the LORD has not spoken.
69. 7.24 adds the nearness of the end in the letters (1 Corinthians 7:29; James 5:8–9; 1 Peter 4:7).
70. 7.10 adds David's census: God incited it and killed 70,000 for it (2 Samuel 24:1, 24:15, 24:17).
71. 7.10 adds the forty-two boys and the bears (2 Kings 2:23–24).
72. 7.10 answers "the doors of hell are locked on the inside" (Lewis 1940).
73. 7.7.115: when God made the beasts of the field (Genesis 1:24–26, 2:18–20).
74. 7.24 adds Jesus's "before the Son of Man comes" (Matthew 10:23).
75. 16.1.3 adds "If you ask me anything in my name, I will do it" (John 14:14) and answers "according to his will" (1 John 5:14).
76. 26.1.4: Moses wrote the books of the law, in Jesus's words (John 5:46; Mark 12:26; Genesis 14:14, 36:31; Judges 18:29; Friedman 1987).
77. 26.1.5: Isaiah spoke the words of Isaiah 40–55 (John 12:38–41; Isaiah 44:26–28, 45:1, 48:20; Blenkinsopp 2002).
78. 27.1.5: Jonah lived three days in a fish, in Jesus's words (Matthew 12:40; Davis 1991).
79. 34.13: that those who stop believing were never truly Christians does not answer the arguments (1 John 2:19; Hebrews 6:4–6).
80. 34.14: that the method cannot itself be shown by evidence does not show it wrong.
81. 34.8 answers "my ways are not your ways" (Isaiah 55:8).
82. 5.1 names skeptical theism (Wykstra 1984).
83. 30.12 rests the dating of Isaiah 40–55 on 26.1.5 instead of a bare citation.
84. 30.18 rests the authorship of the law and of Isaiah on 26.1.4 and 26.1.5.

## F. Arguments against Christianity that do not succeed

85. 31.9: that the Bible commands what people now judge wrong does not show that it is false.
86. 31.10: the argument that the disciples hallucinated (Lüdemann 1995).
87. 31.11: the sea Solomon made, ten cubits across and thirty around (1 Kings 7:23–26).
88. 31.12: the argument that the Bible was changed by being translated from translations (ESV Preface; Tov 2012).
89. 31.7 says what contradictions in the Gospels do show: that the Bible is not inerrant (7.7), not that the event did not happen.
90. 31.7 adds that the Senate's report of 1912 concluded that the Titanic sank intact.

## G. Evidence

91. 29.2 adds that about 117 billion people are estimated to have been born (Kaneda and Haub 2022).
92. 2.6 adds the same.
93. 31.3: the council's creed and its twenty canons give no list of books (Tanner 1990, checked).
94. 5.2 adds a preacher of nineteen years who stopped believing after five years of reading (Barker 1992).
95. 30.9 adds that the state was founded after a vote of the United Nations, and war (Resolution 181).
96. 30.17 adds that the generation after Joshua "did not know the LORD or the work that he had done for Israel" (Judges 2:10).
97. 30.3 adds that Jesus's own family said, "He is out of his mind" (Mark 3:21).
98. 30.15 adds that later writers changed details that shamed their side (Mark 6:5; Matthew 13:58).
99. 33.3 names evidence that would change the conclusion.
100. 7.17 adds "he has mercy on whomever he wills, and he hardens whomever he wills" (Romans 9:18).

## Also fixed along the way

- 29.6 now states the step from "neither 'is the same as' nor 'is a'" to "a third relation," which the first draft of it left out.
- 34.2: "This book grants ... and hold" corrected to "holds"; 34.2 also cites 1.18.
- 33.3 cites 1.12 (we should not believe dogmas), 4.5 cites 5.11, and 30.36 cites 5.7, so that these sections lead to the final conclusions.
- 6.9 and 31.13 have headings that name their chapters, so that 5.4 and 33.1 can cite them word for word.
- In the later volumes: 39.1 cited one range twice and left out a third item; 64.10 now uses its first premise; 35.8 no longer restates a line; seven premises now cite all their supporting lines.

## Also added to close the last gaps

- 29.9–29.11: that the mind survives the death of the brain is unlikely (5.5, 5.6, 2.18, 11.2), that Christianity as most churches hold it requires it (Philippians 1:23; Luke 23:43; Catechism of the Catholic Church 366; Westminster Confession 32.1), and so that Christianity as most churches hold it is unlikely; 33.1 cites 29.11 as a further ground.
- 2.30 counts 2.4 (a religion judged only by its own standards) and 2.15 (prayers coming true) among the common arguments.
- 11.1 rests on two grounds, the Bible's own errors and the rule for any religious text (2.33, 2.34), either enough.
- 32.1 adds the rule of 2.35: a religion that requires every proposition of a text to be true is unlikely if the text states an unlikely proposition.
- 30.25 cites 5.12, that events once explained by gods have been explained by natural causes, and none the other way.
- In the later volumes, 114.2 uses 1.24.

## Result

| Check | Before | After |
|---|---|---|
| Sections in this volume | 437 | 472 |
| Sections that lead to nothing the final conclusions use | 275 | 1 (1.24, used by the later volumes) |
| Sections that rest on themselves | 0 | 0 |
| Premises that only restate their one supporting line, both files | 8 | 0 |
| Issues found by the new validate_all.py, this volume | 4 | 0 |
| Issues found by the new validate_all.py, later volumes | 8 | 0 |


## Verification

`VERIFICATION.md`, made by `tools/verify_improvements.py`, gives the evidence for each item: the lines it put in the manuscript, and for a revision or removal the line it replaced, which is gone. Each new section is confirmed absent from the manuscript as it was before. The checks of items 24–31 are tested by planting a fault of each kind in a copy of the manuscript, and each is reported. Items 1 and 2 are tested as logic: the count of sections that lead to the final conclusions, before and after, and that neither ground of 29.3 cites the other. Result: 100 of 100 pass, and `validate_all.py` finds no issues in either file.

Sources for the new material, checked online:

- Checked as cited: Kaneda and Haub 2022 (about 117 billion born); McDowell 2015 and 2017 (ratings of the apostles' martyrdoms); Habermas 2005 (about 75% favor the empty tomb, about 25% oppose); Sherwin-White 1963; Glueck 1959, p. 31; Davis 1991 (Bartley); Lewis 1940; Josephus, Jewish War 6.300–309; 1 Samuel 17:4 in 4QSama and the Septuagint (Ulrich 2010); 4QJerb (Tov 2012); the Dead Sea Scrolls and Esther; the Chicago Statement, Article XII; the ESV Preface; Barker 1992; Wykstra 1984; Tanner 1990; the Senate's report of 1912 on the Titanic; Scholem 1973; Hurtado 2003; Friedman 1987; Lüdemann 1995; Craig 2008 (the empty tomb and the preaching in Jerusalem); Catechism of the Catholic Church 366; Westminster Confession 32.1.
- Corrected on checking: Stoner's figure of one in 10^17, his eight prophecies, and the students' estimates are now cited to the edition checked (Stoner and Newman 1976), and 30.28 adds that one of the eight is Psalm 22:16; the argument that Acts was written before 62 is cited to Robinson 1976; 30.33 credits Hurtado with the history of early worship, not with the apologetic inference drawn from it.
