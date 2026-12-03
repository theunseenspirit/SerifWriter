# Verification of the hundred improvements

Made by `tools/verify_improvements.py`. Each item quotes what it put in the manuscript; a revision also names the line it replaced, which is gone.
Result: 100 of 100 pass.


## 1. 33.1 rests on the whole case: PASS

- 33.1: P3: That Christianity is true is unlikely. (29.3)
- 33.1: P4: That Christianity as the creeds state it is true is unlikely. (29.7)
- 33.1: P5: That Christianity as most churches hold it is true is unlikely. (29.11)
- 33.1: P6: On both conservative and liberal readings of the Bible, that Christianity is true is unlikely. (32.1)
- 33.1: P7: The common arguments for Christianity do not show that it is true, even together. (30.36)
- 33.1: P8: That the arguments against Christianity in chapter 31 do not succeed does not show that it is true. (31.13)

## 2. 29.3 on two grounds, either enough: PASS

- 29.3: C1: So, by the resurrection alone, that Christianity is true is unlikely. (P1, P2, P3)
- 29.3: C2: So, by the God it requires alone, that Christianity is true is unlikely. (P3, P4, P5)
- 29.3: P6: A conclusion that follows from each of two arguments by itself stands if either argument does.
- 29.3: C: Therefore, that Christianity is true is unlikely. (P6; any one of C1, C2)

## 3. New 29.4: PASS

- 29.4: ### 29.4 That Christianity is true requires that a God who is all-good, all-powerful, and wants all people to believe in him exists
- 29.4: C: Therefore, that Christianity is true requires that a God who is all-good, all-powerful, and wants all people to believe in him exists. (P1, P2, P3, P4)
- new: not in the old text; the validator finds no issue in it

## 4. New 29.5: PASS

- 29.5: ### 29.5 That Christianity as the creeds state it is true requires that the doctrine of the Trinity is true
- 29.5: P1: The Athanasian Creed states that the doctrine of the Trinity must be held: "Whosoever will be saved, before all things it is necessary that he hold the Catholic Faith," and "the Catholic Faith is this: That we worship one God in Trinity, and Trinity in Unity." (Athanasian Creed)
- 29.5: P2: The Nicene Creed, held by Catholic, Orthodox, and most Protestant churches, states one God, states that the Son is "true God from true God," and states of the Holy Spirit: "With the Father and the Son he is worshiped and glorified." (Nicene Creed 381; 7.1, P1.2)
- new: not in the old text; the validator finds no issue in it

## 5. New 29.6: PASS

- 29.6: ### 29.6 That the doctrine of the Trinity is true is unlikely
- 29.6: C: Therefore, that the doctrine of the Trinity is true is unlikely. (P1, P2, P3)
- new: not in the old text; the validator finds no issue in it

## 6. New 29.7: PASS

- 29.7: ### 29.7 That Christianity as the creeds state it is true is unlikely
- 29.7: C: Therefore, that Christianity as the creeds state it is true is unlikely. (P1, P2, P3)
- new: not in the old text; the validator finds no issue in it

## 7. New 29.8: PASS

- 29.8: ### 29.8 No God of whom all that the Bible states is true exists
- 29.8: P1: The Bible states propositions about God that cannot all be true. (any one of 7.9.1–7.9.11, 7.10, 7.11, 7.13, 7.16, 7.17, 10.2)
- new: not in the old text; the validator finds no issue in it

## 8. Chapter 29 renamed: PASS

- intro: ## What Christianity requires
- replaced: "## The resurrection"

## 9. 32.1 cites 32.2 and 32.3: PASS

- 32.1: P3: A conservative reading of the Bible holds false and unlikely propositions, including one that Christianity requires. (32.2)
- 32.1: P4: A liberal reading of the Bible either holds an unlikely proposition against its own method or does not hold what Christianity requires. (32.3)

## 10. 32.2 adds inerrancy, infallibility, 29.8, Article XII: PASS

- 32.2: P4: The Bible is not inerrant. (7.6)
- 32.2: P5: The Bible is not infallible. (7.8)
- 32.2: P7: No God of whom all that the Bible states is true exists. (29.8)
- 32.2: P1.1: The Chicago Statement holds that Scripture "in its entirety is inerrant, being free from all falsehood, fraud, or deceit," and denies that inerrancy is "limited to spiritual, religious, or redemptive themes, exclusive of assertions in the fields of history and science." (Chicago Statement on Biblical Inerrancy, Article XII)

## 11. 7.7 counts chapters 8-10 and 7.18-7.19: PASS

- 7.7: P1: The Bible states two propositions, one requiring the negation of the other. (any one of 7.7.1–7.7.115, 7.18, 7.19, 8.1, 8.2, 9.1, 9.2, 10.1, 10.2)
- replaced: "(any one of 7.7.1–7.7.114)"

## 12. 7.9 counts 8.1, 8.2, 10.1, 10.2: PASS

- 7.9: P1: The Bible states two propositions about what God does, one requiring the negation of the other. (any one of 7.9.1–7.9.11, 10.2)
- 7.9: P2: The Bible states two propositions about the law or about forgiveness, one requiring the negation of the other. (any one of 8.1, 8.2, 10.1)
- replaced: "P5: A proposition about what God does is a proposition about faith or practice."

## 13. Chapter 10 fills the gap: PASS

- intro: ## Sin and forgiveness

## 14. 10.1: PASS

- 10.1: ### 10.1 The Bible states two propositions about whether sins are forgiven without the shedding of blood, one requiring the negation of the other
- 10.1: P2.1: The Bible states that one who could not afford two birds brought "a tenth of an ephah of fine flour for a sin offering," and that "he shall be forgiven." (Leviticus 5:11–13)
- new: not in the old text; the validator finds no issue in it

## 15. 10.2: PASS

- 10.2: ### 10.2 The Bible states two propositions about what God does, on whether he punishes the righteous for the sins of the wicked, one requiring the negation of the other
- 10.2: P1.4: The Bible states God's own rule of judgment: "The righteousness of the righteous shall be upon himself, and the wickedness of the wicked shall be upon himself." (Ezekiel 18:20)
- new: not in the old text; the validator finds no issue in it

## 16. 6.9, cited by 5.4: PASS

- 6.9: ### 6.9 That the arguments against God in chapter 6 do not succeed does not show that God exists
- 5.4: P3.1: That the arguments against God in chapter 6 do not succeed does not show that God exists. (6.9)
- new: not in the old text; the validator finds no issue in it

## 17. 31.13, cited by 33.1: PASS

- 31.13: ### 31.13 That the arguments against Christianity in chapter 31 do not succeed does not show that it is true
- 33.1: P8: That the arguments against Christianity in chapter 31 do not succeed does not show that it is true. (31.13)

## 18. 34.15 closes the book: PASS

- 34.15: ### 34.15 The objections taken up in this chapter do not change the conclusion that we should not believe that Christianity is true
- 34.15: P2: The objections taken up in this chapter do not succeed. (34.1–34.14)
- new: not in the old text; the validator finds no issue in it

## 19. 5.1 cites the theodicies: PASS

- 5.1: P4.4: If the Bible is true, the free will defense does not explain why there is evil. (7.12)
- 5.1: P4.5: The contrast theodicy does not explain the suffering in the world. (5.8)
- 5.1: P4.6: The soul-making theodicy does not explain the suffering of animals before humans existed, and has not been shown to explain the suffering of infants who die. (5.10)

## 20. 5.4 cites 5.9: PASS

- 5.4: P8: The arguments for a good God show an evil God as well, and the reasons against an evil God weigh alike against a good God. (5.9)

## 21. 30.3: mistaken, and legend: PASS

- 30.3: P3.1.1: That legend takes more than two generations to grow has not been shown. (30.24, P3)
- 30.3: P3.2.1: The Bible states a false proposition about when the end would come. (7.24)
- 30.3: P3.2.2: By the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken. (7.25)

## 22. 30.16 cites 7.25: PASS

- 30.16: P3.2: By the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken. (7.25)

## 23. Summary of chapter 30 is 30.36: PASS

- 30.36: ### 30.36 The common arguments for Christianity do not show that it is true, even together
- 30.36: P5: The arguments taken up in this chapter each do not show what they conclude. (30.1–30.35)
- replaced: "### 30.24 The common arguments"

## 32. 12.3 conclusion matches heading: PASS

- 12.3: P21: 2166 + 427 = 2593, and 1951 + 292 = 2243.
- 12.3: C: Therefore, by the dates of the Bible, the flood came between about 2593 and 2243 BC. (C1, C2, C3, P21)
- replaced: "2243 BC: 2166 + 427 = 2593, and 1951 + 292 = 2243. (C1, C2, C3)"

## 33. Ten restated premises merged: PASS

- 5.11: P1.4: Humans, chimpanzees, orangutans, and macaques carry the same broken gene for making vitamin C, in the same place, with shared disabling mutations. (4.5, P4.1)
- 7.16: P1.2: The Bible states that Jesus is God: "the Word was God," "the Word became flesh," and "My Lord and my God!" (7.11, P1)
- 17.1.3: P1.3: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)
- 17.1.4: P1.4: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)
- 18.1.1: P1.4: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)
- 18.1.2: P1.3: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)
- 19.1.2: P1.3: By the dates of the Bible, Abraham died about 1776 BC or earlier, and Isaac about 1671 BC or earlier. (12.2)
- 30.10: P3.3.1: Matthew's account of the call of Matthew is Mark's account of the call of Levi, in Mark's words, with the name changed: "he saw Levi the son of Alphaeus sitting at the tax booth, and he said to him, 'Follow me.' And he rose and followed him," and "he saw a man called Matthew sitting at the tax booth, and he said to him, 'Follow me.' And he rose and followed him." (26.2, P2.3)
- 30.18: P3.3: The count gives Isaiah 40–55 to Isaiah, which it is unlikely he wrote. (26.1.5)
- 30.19: P6.5: The Bible states that a solid expanse holds back waters above it, and that the sun, moon, and stars are set in it: "separated the waters that were under the expanse from the waters that were above the expanse," and "God set them in the expanse of the heavens." (14.1.1, P1)
- replaced: "P1.4.1: Humans, chimpanzees"
- replaced: "(P1.2.1)\
        P1.2.1: The Bible states that Jesus is God"
- replaced: "BC. (P1.3.1)\
        P1.3.1: By the dates of the Bible, the flood"
- replaced: "BC. (P1.4.1)\
        P1.4.1: By the dates of the Bible, the flood"
- replaced: "or earlier. (P1.3.1)\
        P1.3.1: By the dates of the Bible, Abraham"
- replaced: "P3.3.1.1: Matthew"
- replaced: "P6.5.1: The Bible states that a solid expanse"
- replaced: "P3.3.1: Isaiah 40–55 was written"

## 34. 4.25 uses P1: PASS

- 4.25: C1: So the wager is not evidence that God exists. (P1, P3, P4)
- replaced: "C1: So the wager is not evidence that God exists. (P3, P4)"

## 35. 5.10 cites P2: PASS

- 5.10: C1: So the soul-making theodicy does not explain the suffering of animals before humans existed. (P1, P2, P3, P5)
- 5.10: C2: So it has not been shown that the soul-making theodicy explains the suffering of infants who die. (P1, P2, P3, P4, P6)
- replaced: "(P1, P2.1, P3, P5)"
- replaced: "(P1, P2.3, P3, P4, P6)"

## 36. 6.2 concession placed: PASS

- 6.2: P3.2: The question shows only that, if every existing thing needed a maker, God would need one alike.
- replaced: "P4.1: The question does show that"

## 37. 29.1 P2 supported: PASS

- 29.1: P2.1: The Nicene Creed states the resurrection as the Bible states it: "On the third day he rose again in accordance with the Scriptures." (Nicene Creed 381; 1 Corinthians 15:4)
- 29.1: P2.2: The Bible states that the resurrection it tells is the one on which the faith rests: "if Christ has not been raised, your faith is futile." (1 Corinthians 15:17)
- replaced: "P2.1: Christianity requires that the resurrection happened. (7.1, P1)"

## 38. 7.6 and 7.8 cite D1: PASS

- 7.6: P1: A text is inerrant when it states no false proposition. (7.3, P1; 1.0, D1)
- 7.8: P1: A text is infallible when it states no false proposition about faith or practice. (1.0, D1)

## 39. 33.1 P1 cites 7.1: PASS

- 33.1: P1: Christianity is a religion. (7.1, P2)

## 40. 'this book' in chapter 34: PASS

- 34.2: ### 34.2 The method of this book does not assume that miracles cannot happen
- 34.3: ### 34.3 The arguments of this book do not require that Jesus did not exist
- 34.7: ### 34.7 The arguments of this book do not require that Christianity copied other religions
- 34.8: ### 34.8 That we may not question God does not answer the moral arguments of this book
- replaced: "these books"

## 41. 13.1 in the order of the days: PASS

- 13.1.2: #### 13.1.2 The Bible states that God made plants before the sun, and the evidence for its negation is stronger than the evidence for it
- 13.1.6: #### 13.1.6 The Bible states that the earth is less than a week older than man, and the evidence for its negation is stronger than the evidence for it
- 32.3: P1.1: A liberal reading does not hold, for example, that the earth is less than a week older than man. (13.1.6)

## 42. 30.21 restates 7.7.105 word for word: PASS

- 30.21: P4.3: The Bible states two propositions about whether the men with Saul heard the voice, one requiring the negation of the other. (7.7.105)
- replaced: "Acts states that the men with Saul heard the voice, and in another place that they did not"

## 43. 31.4 restates 2.6 and 34.2: PASS

- 31.4: P4.1: The more evidence supports how events usually go, the more evidence for a miracle claim we need before we should believe it. (2.6)
- 31.4: P4.2: To need more evidence for a proposition is not to hold that it cannot be true. (34.2, P3)
- replaced: "which makes a miracle unlikely, not impossible. (2.6)"

## 44. 29.2 restated line without 'So': PASS

- 29.2: P8.4.1: Dying for a religion is no more likely if it is true than if it is false. (2.10, C2)
- replaced: "P8.4.1: So dying"

## 45. Intro: unlikely: PASS

- intro: A proposition is unlikely when the evidence for its negation is stronger than the evidence for it. (1.16)

## 46. Intro: any one of: PASS

- intro: Where the parentheses say "any one of," each of the sections or lines named is enough by itself.

## 47. Intro: more than one ground: PASS

- intro: The conclusion rests on more than one ground, and each is enough by itself.
- intro: Part III covers Christianity: the Bible on its own terms, where it states propositions that cannot all be true; the Bible against the evidence, from creation to prophecy; what Christianity requires, from the resurrection to the Trinity; the arguments Christians give for their faith; the arguments against Christianity that do not succeed; and the conservative and liberal readings of the Bible.

## 48. Part III note: PASS

- intro: Quotations of the Bible are from the English Standard Version, with the Hebrew or Greek where the wording matters. "The Bible" is the Bible as we have it, in its manuscripts and the editions printed from them. (1.28) Words given as Jesus's are the words the Bible gives him.

## 49. 30.24: PASS

- 30.24: ### 30.24 The argument that legend could not grow within two generations does not show that the resurrection happened
- 30.24: P2: The argument is that, in the writing of ancient history, legend took more than two generations to wipe out the core of what happened, that the Gospels were written within two generations of Jesus, and so that their accounts of the resurrection are not legend. (Sherwin-White 1963; Craig 2008)
- 30.24: P3.1: In 1665 and 1666, within his lifetime, reports of miracles done by Sabbatai Zevi, who was proclaimed the Messiah, spread through the Jewish communities of Europe and the Near East. (Scholem 1973)
- new: not in the old text; the validator finds no issue in it

## 50. 30.25: PASS

- 30.25: ### 30.25 The argument that every natural explanation fails does not show that the resurrection happened
- new: not in the old text; the validator finds no issue in it

## 51. 30.26: PASS

- 30.26: ### 30.26 The argument that the preaching in Jerusalem needed an empty tomb does not show that the resurrection happened
- 30.26: P3: The Bible states that the first public preaching came at Pentecost, fifty days after the Passover at which Jesus died. (Acts 2:1–36; Leviticus 23:15–16)
- new: not in the old text; the validator finds no issue in it

## 52. 30.27: PASS

- 30.27: ### 30.27 Paul's conversion does not show that the resurrection happened
- 30.27: P3.2: Paul calls it a revealing in himself: God "was pleased to reveal his Son to me," in the Greek en emoi, "in me." (Galatians 1:15–16)
- new: not in the old text; the validator finds no issue in it

## 53. 30.28: PASS

- 30.28: ### 30.28 The odds that one man would fulfill eight prophecies do not show that the Bible's prophecies came from knowledge of the future
- 30.28: P1: The argument from the odds is that the chance that any man would fulfill eight prophecies of the Messiah, such as birth in Bethlehem, the entry on a donkey, and the thirty pieces of silver, is one in 10^17, and so that Jesus's fulfilling them shows that they came from God. (Stoner and Newman 1976)
- new: not in the old text; the validator finds no issue in it

## 54. 30.29: PASS

- 30.29: ### 30.29 The Dead Sea Scrolls do not show that what the Bible states is true
- 30.29: P4.1: The Masoretic Hebrew gives Goliath's height as "six cubits and a span," and a scroll of Samuel from Qumran and the oldest Greek translation give "four cubits and a span." (1 Samuel 17:4; 4QSama; Ulrich 2010)
- 30.29: P4.2: Scrolls of Jeremiah from Qumran have a shorter text, like that of the Greek translation, beside the longer text of the Masoretic Hebrew. (4QJerb; Tov 2012)
- new: not in the old text; the validator finds no issue in it

## 55. 30.30: PASS

- 30.30: ### 30.30 Isaiah's naming of Cyrus does not show that the Bible's prophecies came from knowledge of the future
- 30.30: P3.1: The Bible states that Isaiah, of the days of Hezekiah, spoke the words of Isaiah 40–55, and the evidence for its negation is stronger than the evidence for it. (26.1.5)
- new: not in the old text; the validator finds no issue in it

## 56. 30.31: PASS

- 30.31: ### 30.31 Psalm 22 does not show that the Bible's prophecies came from knowledge of the future
- 30.31: P4.2: John states of the soldiers' casting lots: "This was to fulfill the Scripture." (John 19:24)
- new: not in the old text; the validator finds no issue in it

## 57. 30.32: PASS

- 30.32: ### 30.32 Jesus's foretelling of the temple's fall does not show that the Bible's prophecies came from knowledge of the future
- 30.32: P4: Others foretold the same in those years with no knowledge of the future claimed for them: from AD 62, Jesus son of Ananias cried "a voice against Jerusalem and the holy house" until the siege. (Josephus, Jewish War 6.300–309)
- new: not in the old text; the validator finds no issue in it

## 58. 30.33: PASS

- 30.33: ### 30.33 The early worship of Jesus does not show that Jesus is God
- 30.33: P2: The argument is that Jesus was worshiped as divine within a few years of his death, by Jews who worshiped one God, as a historian of early Christian worship has shown, and that they would not have done so unless he rose and was God. (Hurtado 2003)
- new: not in the old text; the validator finds no issue in it

## 59. 30.34: PASS

- 30.34: ### 30.34 The argument that Acts ends before Paul's death does not show that the resurrection happened
- 30.34: P2: The argument is that Acts ends with Paul alive in Rome, about AD 62, and says nothing of his death or of the fall of Jerusalem, so that Acts, and Luke before it, and Mark before Luke, were written before AD 62, too soon for legend, and so that what they report happened. (Acts 28:30–31; Robinson 1976)
- 30.34: P3.2: Where Mark, which the writer of Luke copied, has "when you see the abomination of desolation," Luke has "when you see Jerusalem surrounded by armies." (Mark 13:14; Luke 21:20; 26.2)
- new: not in the old text; the validator finds no issue in it

## 60. 30.35: PASS

- 30.35: ### 30.35 The number of the New Testament's manuscripts does not show that what it states is true
- new: not in the old text; the validator finds no issue in it

## 61. 30.20 answers Glueck: PASS

- 30.20: P2: The argument from archaeology is that finds confirm people and places named in the Bible, that "no archaeological discovery has ever controverted a Biblical reference," and so that the Bible can be trusted in what it reports. (Strobel 1998; Glueck 1959)
- 30.20: P5: Finds also stand against what the Bible states about the past, as at Jericho, Ai, Arad, and Gibeon, so that the claim that no find has gone against it is false. (20.1.2–20.1.5)

## 62. 30.14 Pliny: PASS

- 30.14: P5: Pliny the Younger, about AD 112, reports that Christians sang "a hymn to Christ as to a god," and does not report that he rose. (Pliny, Letters 10.96)

## 63. 30.14 Suetonius: PASS

- 30.14: P6: Suetonius reports that Claudius expelled from Rome the Jews who made disturbances "at the instigation of Chrestus," and does not report that anyone rose. (Suetonius, Claudius 25.4)

## 64. 30.7 McDowell's ratings: PASS

- 30.7: P3.4: The evangelical scholar who has studied their fates most fully rates the martyrdom of Peter, Paul, James the son of Zebedee, and James the brother of Jesus at the highest probability, that of Thomas as more probable than not, and that of Andrew as more plausible than not, and of the rest writes that "we simply don't know what happened to them." (McDowell 2015; McDowell 2017)

## 65. 30.1 Habermas's count: PASS

- 30.1: P6: That the tomb was empty is not among the facts that nearly all scholars grant: in the survey of one of the argument's authors, about a quarter of the scholars writing on it judge that the arguments oppose it. (Habermas 2005)

## 66. 30.4 Hosea 11:1: PASS

- 30.4: P5.2: Matthew states that the flight to Egypt fulfilled "Out of Egypt I called my son," and Hosea states it of Israel, in the past: "When Israel was a child, I loved him, and out of Egypt I called my son." (Matthew 2:15; Hosea 11:1)

## 67. 30.4 cites 7.7.86: PASS

- 30.4: P5.3: The Bible states two propositions about the words "they took the thirty pieces of silver," one requiring the negation of the other. (7.7.86)

## 68. 7.25: PASS

- 7.25: ### 7.25 By the Bible's own test of a prophet, the words it gives Jesus about when the end would come are words that the LORD has not spoken
- 7.25: P1: The Bible states a test of a prophet: "when a prophet speaks in the name of the LORD, if the word does not come to pass or come true, that is a word that the LORD has not spoken." (Deuteronomy 18:22)
- new: not in the old text; the validator finds no issue in it

## 69. 7.24 letters: PASS

- 7.24: P2.9: The Bible states the same nearness in the letters: "the appointed time has grown very short," "the coming of the Lord is at hand," "the Judge is standing at the door," and "The end of all things is at hand." (1 Corinthians 7:29; James 5:8–9; 1 Peter 4:7)

## 70. 7.10 David's census: PASS

- 7.10: P2.7.2.1: The Bible states that David asked what they had done: "I have sinned, and I have done wickedly. But these sheep, what have they done?" (2 Samuel 24:17)

## 71. 7.10 the boys and the bears: PASS

- 7.10: P2.8.1: The Bible states: "some small boys came out of the city and jeered at him, saying, 'Go up, you baldhead!'" and "he cursed them in the name of the LORD. And two she-bears came out of the woods and tore forty-two of the boys." (2 Kings 2:23–24)

## 72. 7.10 answers Lewis: PASS

- 7.10: P2.3.4: That the condemned keep themselves there, so that "the doors of hell are locked on the inside," does not make the two agree: the Bible states that they are sent and thrown there, "Depart from me, you cursed, into the eternal fire," and "he was thrown into the lake of fire." (Lewis 1940; Matthew 25:41; Revelation 20:15; 7.2)

## 73. 7.7.115: PASS

- 7.7.115: #### 7.7.115 The Bible states two propositions about when God made the beasts of the field, one requiring the negation of the other
- new: not in the old text; the validator finds no issue in it

## 74. 7.24 Matthew 10:23: PASS

- 7.24: P2.8: The Bible states the same nearness in other words of Jesus: "you will not have gone through all the towns of Israel before the Son of Man comes." (Matthew 10:23)

## 75. 16.1.3 John 14:14: PASS

- 16.1.3: P1.6: The Bible states the promise in Jesus's words, to those who ask in his name: "If you ask me anything in my name, I will do it." (John 14:14)
- 16.1.3: P1.6.1: That "in my name" limits it to what God already wills does not make the two agree: a promise kept only where what is asked was already willed adds nothing to what would happen unasked. (1 John 5:14; 7.2)

## 76. 26.1.4: PASS

- 26.1.4: #### 26.1.4 The Bible states, in Jesus's words, that Moses wrote the books of the law, and the evidence for its negation is stronger than the evidence for it
- 26.1.4: P2.2: Genesis names the city of Dan, and the Bible states that the city was named Dan after Moses's death: "they named the city Dan," and "the name of the city was formerly Laish." (Genesis 14:14; Judges 18:29)
- new: not in the old text; the validator finds no issue in it

## 77. 26.1.5: PASS

- 26.1.5: #### 26.1.5 The Bible states that Isaiah, of the days of Hezekiah, spoke the words of Isaiah 40–55, and the evidence for its negation is stronger than the evidence for it
- 26.1.5: P2.2: They speak of Jerusalem's cities as ruined and of the people as in Babylon: "I will raise up their ruins," and "Go out from Babylon." (Isaiah 44:26, 48:20)
- new: not in the old text; the validator finds no issue in it

## 78. 27.1.5: PASS

- 27.1.5: #### 27.1.5 The Bible states, in Jesus's words, that Jonah lived three days and three nights in a great fish, and the evidence for its negation is stronger than the evidence for it
- 27.1.5: P2.1: The story most told of a sailor who lived inside a sperm whale, James Bartley in 1891, was found on checking to have no support: the ship's crew list has no such man, and the captain's wife wrote that "there is not one word of truth in the whale story." (Davis 1991)
- new: not in the old text; the validator finds no issue in it

## 79. 34.13: PASS

- 34.13: ### 34.13 That those who stop believing were never truly Christians does not answer the arguments of this book
- 34.13: P5.1: The Bible speaks of some who fall away who "have once been enlightened, who have tasted the heavenly gift, and have shared in the Holy Spirit." (Hebrews 6:4–6)
- new: not in the old text; the validator finds no issue in it

## 80. 34.14: PASS

- 34.14: ### 34.14 That the method of this book cannot itself be shown by evidence does not show that it is wrong
- new: not in the old text; the validator finds no issue in it

## 81. 34.8 Isaiah 55:8: PASS

- 34.8: P3.3: The reply that God's ways are higher than ours, "my thoughts are not your thoughts, neither are your ways my ways," is to who may judge, as "who are you" is, and the arguments judge by the Bible's own standards. (Isaiah 55:8; P1)

## 82. 5.1 Wykstra: PASS

- 5.1: P5.5: That God's purposes are hidden from us, so that we should not expect to see them, would fit any suffering whatever, so nothing would be different if it were false. (Wykstra 1984)

## 83. 30.12 rests on 26.1.5: PASS

- 30.12: P5: The Bible states that Isaiah, of the days of Hezekiah, spoke the words of Isaiah 40–55, and the evidence for its negation is stronger than the evidence for it. (26.1.5)
- replaced: "by someone other than Isaiah. (Blenkinsopp 2002)"

## 84. 30.18 rests on 26.1.4 and 26.1.5: PASS

- 30.18: P3.1: The count gives the first five books to Moses, which it is unlikely he wrote, and they tell his death and burial: "So Moses the servant of the LORD died there," and "no one knows the place of his burial to this day." (Deuteronomy 34:5–6; 26.1.4)
- 30.18: P3.3: The count gives Isaiah 40–55 to Isaiah, which it is unlikely he wrote. (26.1.5)

## 85. 31.9: PASS

- 31.9: ### 31.9 That the Bible commands what people now judge wrong does not show that it is false
- new: not in the old text; the validator finds no issue in it

## 86. 31.10: PASS

- 31.10: ### 31.10 The argument that the disciples hallucinated does not show that the resurrection did not happen
- 31.10: P2: The argument is that the disciples' sights of Jesus after his death were hallucinations, and so that he did not rise. (Lüdemann 1995)
- new: not in the old text; the validator finds no issue in it

## 87. 31.11: PASS

- 31.11: ### 31.11 That the sea Solomon made was ten cubits across and thirty around does not show that the Bible states a false proposition
- 31.11: P3.2: The Bible states that the rim was a handbreadth thick, with a brim "like the brim of a cup," so that the measure from brim to brim and the line around need not be of one circle. (1 Kings 7:26)
- new: not in the old text; the validator finds no issue in it

## 88. 31.12: PASS

- 31.12: ### 31.12 The argument that the Bible was changed by being translated from translations does not show that the Bible we have differs from what was first written
- 31.12: P3.1: The ESV is translated from the Masoretic Hebrew, as printed in Biblia Hebraica Stuttgartensia, and from the Greek New Testament of the United Bible Societies and of Nestle and Aland. (ESV Preface)
- new: not in the old text; the validator finds no issue in it

## 89. 31.7: what contradictions show: PASS

- 31.7: P4: What contradictions in the Gospels do show is that the Bible states at least one false proposition, as 7.7 concludes, not that the event they report did not happen. (7.7; C1)

## 90. 31.7: the Senate's report: PASS

- 31.7: P3.1: Survivors of the Titanic gave the inquiries of 1912 conflicting accounts of whether the ship broke in two, the Senate's report concluded that she sank intact, and the wreck, found in 1985, lies in two pieces. (United States Senate 1912; Ballard 1987)

## 91. 29.2: 117 billion: PASS

- 29.2: P6.2: About 117 billion people are estimated to have been born, of whom about 8 billion were alive in 2022. (Kaneda and Haub 2022)

## 92. 2.6: 117 billion: PASS

- 2.6: P3.1.1: About 117 billion people are estimated to have been born, of whom about 8 billion were alive in 2022. (Kaneda and Haub 2022)

## 93. 31.3: twenty canons: PASS

- 31.3: P3.1: The council's creed and its twenty canons give no list of books. (Tanner 1990)
- replaced: "The council's creed and canons give no list"

## 94. 5.2: Barker: PASS

- 5.2: P2.1.1: A preacher of nineteen years tells of five years of reading before he stopped believing. (Barker 1992)

## 95. 30.9: Resolution 181: PASS

- 30.9: P3.2: The state was declared in 1948 after the United Nations General Assembly voted in 1947 to divide the land, and was held by war. (United Nations General Assembly Resolution 181)

## 96. 30.17: Judges 2:10: PASS

- 30.17: P3.4: The Bible states that the generation after Joshua "did not know the LORD or the work that he had done for Israel." (Judges 2:10)

## 97. 30.3: Mark 3:21: PASS

- 30.3: P5: That he was not a lunatic has not been shown by the argument: the Bible states that his own family said, "He is out of his mind." (Mark 3:21)

## 98. 30.15: Mark 6:5: PASS

- 30.15: P5.3: Where a detail shamed their side, later writers changed it: where Mark has "he could do no mighty work there," Matthew has "he did not do many mighty works there." (Mark 6:5; Matthew 13:58; 26.2)

## 99. 33.3 names evidence that would change it: PASS

- 33.3: P4.1: The evidence would change if, for example, trials found that the sick who are prayed for in faith recover more often than others, if a prophecy were found that is specific, written before the event, not brought about by people who knew of it, and shown to match by independent evidence, or if checked evidence found that the dead rise. (16.1.3; 2.7; 29.2)

## 100. 7.17: Romans 9:18: PASS

- 7.17: P4.1.2: The Bible states that God chooses whom to harden: "So then he has mercy on whomever he wills, and he hardens whomever he wills." (Romans 9:18)

## 24-31. The checks, tested by planting faults

- 24. A planted fault of kind "nosection" is reported: PASS
- 25. A planted fault of kind "heading" is reported: PASS
- 26. A planted fault of kind "unused" is reported: PASS
- 27. A planted fault of kind "partial" is reported: PASS
- 29. A planted fault of kind "circular" is reported: PASS
- 30. A planted fault of kind "restated" is reported: PASS
- 31. A planted fault of kind "wording" is reported: PASS
- 28. Cutting 33.1's citation of 30.36 raises the sections that do not lead to the final conclusions from 1 to 35: PASS

## Items 1 and 2, tested as logic

- Sections that do not lead to the final conclusions: 275 of 437 before, 1 of 472 after. cited only by the other files: 1.24.
- 29.3: C1 rests on ['P1', 'P2', 'P3'] and C2 on ['P3', 'P4', 'P5']; neither cites the other, and neither 29.2 nor 5.4 or 29.4 cites the other ground: PASS

## Validator

    Christianity.md: 472 sections; 0 issues
    later-volumes.md: 255 sections; 0 issues

