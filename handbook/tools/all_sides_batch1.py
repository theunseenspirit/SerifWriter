import re, sys
MAIN_IN, LATER_IN, MAIN_OUT, LATER_OUT = sys.argv[1:5]
main = open(MAIN_IN).read()
later = open(LATER_IN).read()

def renum(text):
    out = []
    for l in text.split('\n'):
        l2 = l.replace('Polybius 31.9', '@@POLY@@').replace('Samyutta Nikaya 56.11', '@@SAMY@@')
        def rep(m):
            ch, sec = int(m.group(1)), int(m.group(2))
            if ch >= 31:
                return f'{ch+1}.{sec}'
            if ch == 30 and sec == 20:
                return '30.24'
            return m.group(0)
        l2 = re.sub(r'(?<![\w.:])(\d+)\.(\d+)(?![\d.]*\d)', rep, l2)
        out.append(l2.replace('@@POLY@@', 'Polybius 31.9').replace('@@SAMY@@', 'Samyutta Nikaya 56.11'))
    return '\n'.join(out)

main = renum(main)
later = renum(later)

R = r'''An argument shows us that its conclusion is true only if it is valid and its premises have been shown to be true by evidence or reason. (4.1)\\'''
R = 'An argument shows us that its conclusion is true only if it is valid and its premises have been shown to be true by evidence or reason. (4.1)\\'
EV = 'Something is evidence for a proposition about the world when, and only when, it is more likely if the proposition is true than if it is false. (1.7)\\'
NOVEL = 'A text can name real places and state what did not happen in them, as novels do. (2.19, P1.4)\\'

NEW30 = f'''### 30.20 Finds of archaeology that confirm people named in the Bible do not show that its miracles happened
P1: {R}
P2: The argument from archaeology is that finds confirm people and places named in the Bible, and so that the Bible can be trusted in what it reports. (Strobel 1998)\\
P3: Finds confirm people named in the Bible. (P3.1, P3.2, P3.3)\\
    P3.1: A stele found at Tel Dan in 1993, from the 9th century BC, names the "House of David." (Biran and Naveh 1993)\\
    P3.2: A stone found at Caesarea in 1961 names Pontius Pilate as prefect of Judea. (Pilate Stone)\\
    P3.3: An ossuary found in Jerusalem in 1990 is inscribed "Joseph son of Caiaphas." (Greenhut 1992)\\
P4: That a text names real people and places is no more likely if its miracles happened than if they did not. (P4.1)\\
    P4.1: {NOVEL}
P5: Finds also stand against what the Bible states about the past, as at Jericho, Ai, Arad, and Gibeon. (20.1, P2.5, P2.8, P2.11, P2.14)\\
P6: {EV}
C: Therefore, finds of archaeology that confirm people named in the Bible do not show that its miracles happened. (P1, P2, P3, P4, P5, P6)

### 30.21 The accuracy of Acts in details does not show that its miracles happened
P1: {R}
P2: The argument from the accuracy of Acts is that its writer gets many details of places, titles, and times right, and so that he can be trusted in the miracles he reports. (Hemer 1989)\\
P3: Acts gets details right. (P3.1, P3.2)\\
    P3.1: Acts calls the rulers of Thessalonica politarchs, and inscriptions from Thessalonica use the same title. (Acts 17:6; Horsley 1994)\\
    P3.2: Acts places Paul in Corinth when Gallio was proconsul of Achaia, and an inscription at Delphi dates Gallio's office to about AD 51 to 52. (Acts 18:12; Delphi Inscription)\\
P4: Acts also gets details wrong. (P4.1, P4.2, P4.3)\\
    P4.1: Acts states that Theudas rose before Judas the Galilean, and Theudas rose about forty years after him. (25.1, P2.10, P2.11)\\
    P4.2: Acts states, in Stephen's speech, that Jacob was laid in a tomb at Shechem that Abraham bought, and Genesis states otherwise. (7.7.102, 7.7.103)\\
    P4.3: Acts states that the men with Saul heard the voice, and in another place that they did not. (7.7.105)\\
P5: That a writer gets ordinary details right is no more likely if the miracles he reports happened than if they did not. (P5.1)\\
    P5.1: {NOVEL}
P6: {EV}
C: Therefore, the accuracy of Acts in details does not show that its miracles happened. (P1, P2, P3, P4, P5, P6)

### 30.22 Reports of miracles since the Bible do not show that Christianity is true
P1: {R}
P2: The argument from modern miracles is that miracles reported in our own time, many with medical records, show that miracles like those of the Bible happen, and that God acts through Christianity. (Keener 2011)\\
P3: Testimony that a miracle happened is not evidence that a religion is true. (2.9)\\
P4: A reported healing is not evidence that a religion is true. (2.24)\\
P5: Where reports of miracles since the Bible have been checked, the checks have gone against them, or have found a cure that physicians could not explain, and no more. (P5.1, P5.2, P5.3)\\
    P5.1: Reports of the miracle of the sun state that on 13 October 1917, before a crowd at Fatima, the sun spun, changed color, and came toward the earth. (Almeida 1917)\\
    P5.2: The bishop who declared the apparitions at Fatima worthy of belief wrote that "no astronomical observatory has recorded" it, though the sun shone that day on the whole half of the earth that faced it. (Bishop of Leiria 1930)\\
    P5.3: Of more than 7,000 cures reported at Lourdes, the Church has recognized about 70 as miracles, as cures that physicians could not explain. (Lourdes Medical Bureau)\\
P6: Not knowing what explains an event is not evidence. (1.11)\\
C: Therefore, reports of miracles since the Bible do not show that Christianity is true. (P1, P2, P3, P4, P5, P6)

### 30.23 That modern science arose in Christian Europe is not evidence that Christianity is true
P1: {R}
P2: The argument from science is that Christian belief in a rational God who made a lawful world was essential to the rise of modern science, and so that Christianity is to be trusted. (Stark 2003)\\
P3: That a belief has good or bad consequences is not evidence that it is true. (34.11)\\
P4: Science also advanced among those who did not hold Christianity: in Cairo, between 1011 and 1021, the Muslim Ibn al-Haytham tested by experiment how light travels, in his Book of Optics. (Al-Khalili 2015)\\
P5: That admired scientists believed a religion is not evidence that it is true. (2.12)\\
C: Therefore, that modern science arose in Christian Europe is not evidence that Christianity is true. (P1, P2, P3, P4, P5)

'''

NEW31 = f'''## Arguments against Christianity that do not succeed

### 31.1 The argument that Jesus did not exist does not show that Christianity is false
P1: {R}
P2: The argument is that Jesus did not exist, but is a figure of myth made into a man of history by later writers, and so that Christianity is false. (Carrier 2014)\\
P3: That Jesus did not exist is unlikely. (P3.1, P3.2, P3.3, P3.4, P3.5; 1.16, P1)\\
    P3.1: Paul, writing within about twenty-five years of Jesus's death, states that he met James, "the Lord's brother." (Galatians 1:19)\\
    P3.2: Josephus calls James "the brother of Jesus who was called Christ." (Josephus, Antiquities 20.200)\\
    P3.3: Tacitus reports that Christus was put to death under Pontius Pilate. (Tacitus, Annals 15.44)\\
    P3.4: Nearly all historians of the period, believers or not, hold that Jesus existed. (Ehrman 2012)\\
    P3.5: The evidence offered for it is that the early sources say little of his life, and that is alike whether he lived or not, since few people of his time left any trace.\\
C: Therefore, the argument that Jesus did not exist does not show that Christianity is false. (P1, P2, P3)

### 31.2 The argument that Christianity copied gods who died and rose does not show that it is false
P1: {R}
P2: The argument is that Christianity took its story of Jesus from older gods who died and rose, such as Osiris, Tammuz, and Adonis, and so that it is false. (Frazer 1890)\\
P3: That the story of Jesus was taken from such gods has not been shown. (P3.1, P3.2)\\
    P3.1: Historians of religion have judged "dying and rising gods" to be a category made by modern comparison, not found in the ancient sources. (Smith 1987)\\
    P3.2: The scholar who argues most fully that some ancient gods died and rose finds no evidence that the death and resurrection of Jesus was made from their myths. (Mettinger 2001)\\
P4: Where a belief came from does not change whether it is true, as who makes an argument does not change whether its premises are true. (34.7, P4)\\
C: Therefore, the argument that Christianity copied gods who died and rose does not show that it is false. (P1, P2, P3, P4)

### 31.3 The argument that the Council of Nicaea chose the books of the Bible does not show that the Bible cannot be trusted
P1: {R}
P2: The argument is that the emperor Constantine and the Council of Nicaea, in 325, chose which books went into the Bible to suit their own ends, and so that the Bible cannot be trusted. (Brown 2003)\\
P3: That the Council of Nicaea chose the books of the Bible is unlikely. (P3.1, P3.2, P3.3, P3.4, P3.5; 1.16, P1)\\
    P3.1: The council's creed and canons give no list of books. (Tanner 1990)\\
    P3.2: Which books belonged was not yet settled at the time of the council. (Metzger 1987)\\
    P3.3: The first list of exactly the twenty-seven books of the New Testament is in a letter of Athanasius, in 367. (Athanasius, Festal Letter 39; Metzger 1987)\\
    P3.4: Christians hold different books to be the Bible: Protestant Bibles have 66 books, Catholic Bibles 73, and the Ethiopian Orthodox Bible 81. (7.5, P1)\\
    P3.5: The claim is made in a novel, and no ancient source states it. (Brown 2003)\\
C: Therefore, the argument that the Council of Nicaea chose the books of the Bible does not show that the Bible cannot be trusted. (P1, P2, P3)

### 31.4 The argument that miracles cannot happen does not show that the resurrection did not happen
P1: {R}
P2: The argument is that miracles cannot happen, since nothing happens against the order of nature, and so that the resurrection did not happen. (Spinoza 1670)\\
P3: That miracles cannot happen is a proposition about the world, since it could be true and could be false. (P3.1)\\
    P3.1: A proposition about the world is a proposition that could be true and could be false. (1.6, P3)\\
P4: That miracles cannot happen has not been shown. (P4.1)\\
    P4.1: The evidence against a miracle claim is evidence of how events usually go, which makes a miracle unlikely, not impossible. (2.6)\\
C: Therefore, the argument that miracles cannot happen does not show that the resurrection did not happen. (P1, P2, P3, P4)

### 31.5 That Christians have done great wrongs is not evidence that Christianity is false
P1: Some who believed that Christianity is true did great wrongs: in 1204 the knights of the Fourth Crusade sacked Constantinople, a Christian city. (Phillips 2004)\\
P2: Some who did not believe that God exists did great wrongs: about 18 million people passed through the labor camps of Stalin's Soviet Union from 1929 to 1953. (Applebaum 2003)\\
C1: So great wrongs are done alike by some who believe that Christianity is true and by some who do not. (P1, P2)\\
P3: The consequences of believing a proposition follow from the believing. (34.11, P1)\\
P4: Believing a proposition does not depend on whether it is true. (1.4)\\
C2: So that those who hold Christianity have done great wrongs is no more likely if it is false than if it is true. (C1, P3, P4)\\
P5: {EV}
C: Therefore, that Christians have done great wrongs is not evidence that Christianity is false. (C2, P5)

### 31.6 That believing Christianity is comforting is not evidence that it is false
P1: {R}
P2: The argument is that religious beliefs are illusions, born of the wish for a protecting father, and so that they are false. (Freud 1927)\\
P3: That a belief fulfills a wish does not show that it is false, as Freud himself held that an illusion need not be false. (Freud 1927)\\
P4: Believing a proposition does not depend on whether it is true. (1.4)\\
P5: The comfort of believing is not evidence. (1.10)\\
C: Therefore, that believing Christianity is comforting is not evidence that it is false. (P1, P2, P3, P4, P5)

### 31.7 That the Gospels contradict one another in details does not show that the resurrection did not happen
P1: {R}
P2: The argument is that the Gospels contradict one another about the resurrection, and so that it did not happen.\\
P3: Accounts of an event that did happen can contradict one another in details. (P3.1)\\
    P3.1: Survivors of the Titanic gave the inquiries of 1912 conflicting accounts of whether the ship broke in two, and the wreck, found in 1985, lies in two pieces. (United States Senate 1912; Ballard 1987)\\
C1: So that accounts contradict one another in details does not show that the event they report did not happen. (P3)\\
C: Therefore, that the Gospels contradict one another in details does not show that the resurrection did not happen. (P1, P2, C1)

### 31.8 That most leading scientists do not believe in God is not evidence that Christianity is false
P1: Leading scientists disbelieve religions that contradict each other alike: of members of the National Academy of Sciences surveyed in 1998, about 7% believed in a personal God. (Larson and Witham 1998)\\
P2: A proposition and its negation cannot both be true. (1.0, A2)\\
C1: So leading scientists' disbelief is alike whether a religion is true or false. (P1, P2)\\
P3: If something is alike whether a proposition is true or false, then it is no more likely if the proposition is true than if it is false. (1.4, P4)\\
C2: So their disbelief in Christianity is no more likely if it is false than if it is true. (C1, P3)\\
P4: That a religion is true is a proposition about the world. (2.1)\\
P5: {EV}
C: Therefore, that most leading scientists do not believe in God is not evidence that Christianity is false. (C2, P4, P5)

### 31.9 That these arguments against Christianity do not succeed does not show that it is true
P1: {R}
P2: An argument can fail for a true conclusion as for a false one.\\
C1: So that an argument fails does not show whether its conclusion is true or false. (P1, P2)\\
P3: The arguments against Christianity in this chapter do not succeed. (31.1, 31.2, 31.3, 31.4, 31.5, 31.6, 31.7, 31.8)\\
C: Therefore, that these arguments against Christianity do not succeed does not show that it is true. (C1, P3)

'''

# insert 30.20-30.23 before the renumbered 30.24
i = main.index('### 30.24 The common arguments for Christianity do not show that it is true, even together')
main = main[:i] + NEW30 + main[i:]

# update 30.24 P1 and P5
a1 = 'the argument from the unity of the Bible, and claims that the Bible foretold modern science.\\'
b1 = 'the argument from the unity of the Bible, claims that the Bible foretold modern science, finds of archaeology that confirm people named in the Bible, the accuracy of Acts in details, reports of miracles since the Bible, and the rise of modern science in Christian Europe.\\'
assert main.count(a1) == 1; main = main.replace(a1, b1)
a5 = 'the argument from the unity of the Bible, and claims of foretold science each do not show what they conclude. (30.1, 30.2, 30.3, 30.4, 30.5, 30.6, 30.7, 30.8, 30.9, 30.10, 30.11, 30.12, 30.13, 30.14, 30.15, 30.16, 30.17, 30.18, 30.19)\\'
b5 = 'the argument from the unity of the Bible, claims of foretold science, finds of archaeology, the accuracy of Acts, reports of miracles since the Bible, and the rise of science each do not show what they conclude. (30.1, 30.2, 30.3, 30.4, 30.5, 30.6, 30.7, 30.8, 30.9, 30.10, 30.11, 30.12, 30.13, 30.14, 30.15, 30.16, 30.17, 30.18, 30.19, 30.20, 30.21, 30.22, 30.23)\\'
assert main.count(a5) == 1; main = main.replace(a5, b5)

# insert the new chapter 31
j = main.index('## Conservative and liberal Christianity')
main = main[:j] + NEW31 + main[j:]

# introduction
ai = 'the arguments Christians give for their faith; and the conservative and liberal readings of the Bible.'
bi = 'the arguments Christians give for their faith; the arguments against Christianity that do not succeed; and the conservative and liberal readings of the Bible.'
assert main.count(ai) == 1; main = main.replace(ai, bi)

open(MAIN_OUT, 'w').write(main)
open(LATER_OUT, 'w').write(later)
print('ok')
