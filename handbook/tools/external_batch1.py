import re, sys
SRC, OUT = sys.argv[1], sys.argv[2]
txt = open(SRC).read()
L = txt.split('\n')

NEW = {}
NEW['13.1'] = r'''    P2.25: The Bible states that God made plants before the sun: "plants yielding seed, and fruit trees" on "the third day," and "the greater light to rule the day" on "the fourth day." (Genesis 1:11–19)\
        P2.25.1: "The greater light to rule the day" is the sun. (Genesis 1:16)\
        P2.25.2: The account closes the third day's work, "there was evening and there was morning, the third day," before the work of the fourth day begins. (Genesis 1:13; 2.36)\
        P2.25.3: That the sun was made earlier and only appeared on the fourth day is unlikely. (P2.1.5)\
        P2.25.4: That the days overlapped is unlikely. (P2.7.3)\
    P2.26: Evidence independent of the Bible supports its negation: plants appeared billions of years after the sun. (P2.26.1, P2.26.2, P2.26.3; 1.27)\
        P2.26.1: The oldest solids in meteorites, which formed in the disk around the young sun, are about 4.567 billion years old. (Connelly et al. 2012)\
        P2.26.2: The oldest fossils of land plants, spores and fragments of the plants that made them, are about 475 million years old. (Wellman, Osterloff, and Mohiuddin 2003)\
        P2.26.3: If it were true, the oldest plants would be older than the oldest solids that formed around the sun.\
    P2.27: The evidence for it is weaker than the evidence for its negation. (11.2; P2.27.1, P2.27.2)\
        P2.27.1: The evidence for it is the Bible stating it.\
        P2.27.2: The evidence for its negation is checked evidence: the meteorites and the fossils have been dated again by others.\
    P2.28: The Bible states that the first man was made 1,656 years before the flood: "When Adam had lived 130 years, he fathered a son in his own likeness," and "Noah was six hundred years old when the flood of waters came upon the earth." (Genesis 5:3, 7:6)\
        P2.28.1: The first man is Adam: "the first man Adam." (1 Corinthians 15:45)\
        P2.28.2: The Bible gives each father's age at the birth of the next: Seth "105 years," Enosh "90 years," Kenan "70 years," Mahalalel "65 years," Jared "162 years," Enoch "65 years," Methuselah "187 years," and Lamech "182 years," when he fathered Noah. (Genesis 5:6–29)\
        P2.28.3: So the first man was made 1,656 years before the flood: 130 + 105 + 90 + 70 + 65 + 162 + 65 + 187 + 182 + 600 = 1,656.\
        P2.28.4: That "fathered" means "became the ancestor of," leaving years out, is unlikely. (P2.28.4.1; 7.2)\
            P2.28.4.1: Each father's age is given at the birth, "When Seth had lived 105 years, he fathered Enosh," and a man of 105 is not the ancestor of one born generations after him. (Genesis 5:6; 12.3, P17.1)\
        P2.28.5: By the dates of the Bible, the flood came between about 2593 and 2243 BC. (12.3)\
        P2.28.6: So the first man was made between about 4249 and 3899 BC: 2593 + 1,656 = 4249, and 2243 + 1,656 = 3899.\
    P2.29: Evidence independent of the Bible supports its negation: people lived hundreds of thousands of years before 4249 BC. (P2.29.1, P2.29.2, P2.29.3, P2.29.4; 1.27)\
        P2.29.1: The oldest known remains of our species are about 300,000 years old. (Hublin et al. 2017)\
        P2.29.2: People lived in northern Australia by about 65,000 years ago. (Clarkson et al. 2017)\
        P2.29.3: Human remains at Lake Mungo are about 40,000 years old. (Bowler et al. 2003)\
        P2.29.4: If it were true, no remains of people would be older than about 4249 BC.\
    P2.30: The evidence for it is weaker than the evidence for its negation. (11.2; P2.30.1, P2.30.2)\
        P2.30.1: The evidence for it is the Bible stating it.\
        P2.30.2: The evidence for its negation is checked evidence: the remains have been dated by more than one method, and by other laboratories.'''

NEW['15.1'] = r'''    P2.7: The Bible states, in Jesus's words, that the mustard seed is the smallest of all the seeds on earth: "a grain of mustard seed, which, when sown on the ground, is the smallest of all the seeds on earth." (Mark 4:31)\
        P2.7.1: Matthew gives it in the same terms: "It is the smallest of all seeds." (Matthew 13:32)\
        P2.7.2: It is given as a premise of the parable, which compares the kingdom of God to a seed that is the smallest and becomes "larger than all the garden plants." (Mark 4:30–32; 2.36)\
        P2.7.3: That Jesus meant the smallest seed his hearers sowed is unlikely. (P2.7.3.1; 7.2)\
            P2.7.3.1: Mark compares the grown plant only with "all the garden plants," but the seed with "all the seeds on earth," and so gives the narrower measure to the plant and the wider to the seed. (Mark 4:31–32)\
    P2.8: Evidence independent of the Bible supports its negation: orchid seeds are smaller than mustard seeds. (P2.8.1, P2.8.2, P2.8.3; 1.27)\
        P2.8.1: A seed of black mustard is about 1 to 2 millimeters across and weighs about 1 to 2 milligrams. (USDA GRIN)\
        P2.8.2: Orchid seeds are as short as about 0.05 millimeters and as light as about 0.3 millionths of a gram. (Arditti and Ghani 2000)\
        P2.8.3: If it were true, no seed on earth would be smaller than a mustard seed.\
    P2.9: The evidence for it is weaker than the evidence for its negation. (11.2; P2.9.1, P2.9.2)\
        P2.9.1: The evidence for it is the Bible stating it.\
        P2.9.2: The evidence for its negation is checked evidence: the seeds have been measured and weighed by many others.\
    P2.10: The Bible states, in the LORD's words, that the ostrich leaves her eggs on the ground for a foot to crush: "she leaves her eggs to the earth and lets them be warmed on the ground, forgetting that a foot may crush them." (Job 39:14–15)\
        P2.10.1: It is spoken by the LORD: "Then the LORD answered Job out of the whirlwind and said." (Job 38:1)\
        P2.10.2: It is given with a reason: "because God has made her forget wisdom and given her no share in understanding." (Job 39:17; 2.36)\
        P2.10.3: "The ostrich" is the bird that outruns horses: "When she rouses herself to flee, she laughs at the horse and his rider." (Job 39:13, 39:18)\
        P2.10.4: That the verses tell of eggs pushed out of the nest is unlikely. (P2.10.4.1; 7.2)\
            P2.10.4.1: The verses speak of "her eggs," and the hen that sits on the nest keeps her own eggs and pushes out those of other hens. (Job 39:14; Bertram 1992)\
    P2.11: Evidence independent of the Bible supports its negation: the ostrich guards and sits on her eggs. (P2.11.1, P2.11.2, P2.11.3; 1.27)\
        P2.11.1: Wild ostriches lay in a shared nest, and one hen guards it and then sits on it, helped by the male. (Bertram 1979)\
        P2.11.2: The hen that sits on the nest knows her own eggs and keeps them. (Bertram 1992)\
        P2.11.3: If it were true, ostriches would leave their eggs on the ground unguarded.\
    P2.12: The evidence for it is weaker than the evidence for its negation. (11.2; P2.12.1, P2.12.2)\
        P2.12.1: The evidence for it is the Bible stating it.\
        P2.12.2: The evidence for its negation is checked evidence: the nesting of wild ostriches has been watched over many seasons, and tested again by others. (Bertram 1992; Melgar et al. 2022)'''

NEW['16.1'] = r'''    P2.10: The Bible states that men lived more than 900 years: "all the days that Adam lived were 930 years," and "all the days of Methuselah were 969 years." (Genesis 5:5, 5:27)\
        P2.10.1: The ages are given as counts, the years before a son's birth and the years after summing to the whole: Adam fathered Seth at 130 and lived 930 years. (Genesis 5:3–5; 2.36)\
        P2.10.2: Each is closed as a life is closed: "and he died." (Genesis 5:5, 5:27; 2.36)\
        P2.10.3: That bodies could live longer before the flood is unlikely. (P2.10.3.1; 7.2)\
            P2.10.3.1: Nothing but the ages themselves supports it, and the Bible gives ages of hundreds of years after the flood too, as Arpachshad's, born "two years after the flood," who lived 35 years before he fathered Shelah and "403 years" after. (Genesis 11:10, 11:12–13)\
    P2.11: Evidence independent of the Bible supports its negation: the longest human life whose length has been verified is 122 years. (P2.11.1, P2.11.2, P2.11.3; 1.27)\
        P2.11.1: The longest human life whose length has been verified from records is Jeanne Calment's, who died in 1997 at 122. (Robine and Allard 1998)\
        P2.11.2: In adults, the yearly risk of dying doubles about every eight years of age. (Gompertz 1825)\
        P2.11.3: If it were true, the human body could live more than seven times as long as the longest life whose length has been verified.\
    P2.12: The evidence for it is weaker than the evidence for its negation. (11.2; P2.12.1, P2.12.2)\
        P2.12.1: The evidence for it is the Bible stating it.\
        P2.12.2: The evidence for its negation is checked evidence: Calment's age was checked against census and civil records, and checked again by others after it was challenged. (Robine et al. 2019)'''

NEW['19.1'] = r'''    P2.7: The Bible states that Arameans lived in Isaac's lifetime: Isaac "was forty years old when he took Rebekah, the daughter of Bethuel the Aramean of Paddan-aram, the sister of Laban the Aramean." (Genesis 25:20)\
        P2.7.1: The Bible names Laban so again: "Jacob tricked Laban the Aramean," and "God came to Laban the Aramean in a dream by night." (Genesis 31:20, 31:24)\
        P2.7.2: The Bible gives Laban the Aramaic tongue: "Laban called it Jegar-sahadutha, but Jacob called it Galeed," and the ESV notes that the name is Aramaic for "the heap of witness." (Genesis 31:47; 2.36)\
        P2.7.3: That "Aramean" is a later name, put in by a copyist for the people of that land, does not make the two agree: the Bible we have states it, and gives Laban an Aramaic name for the heap. (P2.7.2; 1.28; 7.2)\
        P2.7.4: By the dates of the Bible, Isaac died about 1671 BC or earlier. (P2.7.4.1)\
            P2.7.4.1: By the dates of the Bible, Abraham died about 1776 BC or earlier, and Isaac about 1671 BC or earlier. (12.2)\
    P2.8: Evidence independent of the Bible supports its negation: Arameans first appear about 1100 BC. (P2.8.1, P2.8.2, P2.8.3; 1.27)\
        P2.8.1: The earliest certain mention of Arameans is in the inscriptions of the Assyrian king Tiglath-pileser I, about 1100 BC. (Younger 2016)\
        P2.8.2: The oldest writing in Aramaic is from about the 10th to the 9th century BC. (Beyer 1986)\
        P2.8.3: If it were true, Arameans would be named in records from before 1671 BC.\
    P2.9: The evidence for it is weaker than the evidence for its negation. (11.2; P2.9.1, P2.9.2)\
        P2.9.1: The evidence for it is the Bible stating it.\
        P2.9.2: The evidence for its negation is checked evidence: the Assyrian inscriptions and the Aramaic inscriptions have been read and dated again by others.'''

NEW['20.1'] = r'''    P2.10: The Bible states that, about forty years after the Exodus, the king of Arad fought Israel and Israel destroyed his cities: "When the Canaanite, the king of Arad, who lived in the Negeb, heard that Israel was coming by the way of Atharim, he fought against Israel," and "they devoted them and their cities to destruction." (Numbers 21:1–3)\
        P2.10.1: The Bible places it after Aaron died "in the fortieth year": "And the Canaanite, the king of Arad, who lived in the Negeb in the land of Canaan, heard of the coming of the people of Israel." (Numbers 33:38–40)\
        P2.10.2: The Bible lists him among the kings Israel defeated: "the king of Hormah, one; the king of Arad, one." (Joshua 12:14; 2.36)\
        P2.10.3: By the dates of the Bible, the Exodus was about 1446 BC. (12.1)\
        P2.10.4: So the king of Arad fought Israel about 1406 BC: 1446 − 40 = 1406.\
    P2.11: Evidence independent of the Bible supports its negation: there was no city at Arad about 1406 BC. (P2.11.1, P2.11.2, P2.11.3; 1.27)\
        P2.11.1: The name Arad is written at Tel Arad, on Hebrew ostraca of the Iron Age found there. (Aharoni 1981)\
        P2.11.2: Excavation found Tel Arad's Early Bronze city abandoned about 2650 BC, and the site empty until the Iron Age. (Amiran 1978; Herzog 2002)\
        P2.11.3: If it were true, there would be a city at Arad about 1406 BC.\
    P2.12: The evidence for it is weaker than the evidence for its negation. (11.2; P2.12.1, P2.12.2)\
        P2.12.1: The evidence for it is the Bible stating it.\
            P2.12.1.1: That Canaanite Arad lay at Tel Malhata does not make the two agree: Tel Malhata has no remains between the 16th and the 10th centuries BC. (Beit-Arieh 2015; 7.2)\
        P2.12.2: The evidence for its negation is checked evidence: Tel Arad was dug for many seasons by two expeditions, and its layers have been examined again since. (Amiran 1978; Herzog 2002)\
    P2.13: The Bible states that Gibeon was a great city about forty years after the Exodus: "Gibeon was a great city, like one of the royal cities, and because it was greater than Ai." (Joshua 10:2)\
        P2.13.1: It is given as the reason for a king's fear: "he feared greatly, because Gibeon was a great city." (Joshua 10:2; 2.36)\
        P2.13.2: The Bible states that Israel entered Canaan after "forty years in the wilderness." (Joshua 5:6)\
        P2.13.3: By the dates of the Bible, the Exodus was about 1446 BC. (12.1)\
        P2.13.4: So Gibeon was a great city about 1406 BC: 1446 − 40 = 1406.\
    P2.14: Evidence independent of the Bible supports its negation: there was no city at Gibeon about 1406 BC. (P2.14.1, P2.14.2, P2.14.3, P2.14.4; 1.27)\
        P2.14.1: El-Jib is Gibeon: jar handles found there are inscribed with the name Gibeon. (Pritchard 1962)\
        P2.14.2: Excavation at el-Jib found the great pool and the remains of the Iron Age city. (Pritchard 1962)\
        P2.14.3: It found no building, wall, or floor of the Late Bronze Age, and from that age only pottery in a few tombs. (Pritchard 1962; Pritchard 1976)\
        P2.14.4: If it were true, a great city of about 1406 BC would have left buildings at el-Jib, as the Iron Age city did.\
    P2.15: The evidence for it is weaker than the evidence for its negation. (11.2; P2.15.1, P2.15.2)\
        P2.15.1: The evidence for it is the Bible stating it.\
            P2.15.1.1: That the city of about 1406 BC lies in a part of the mound not yet dug is unlikely. (P2.15.1.1.1; 7.2)\
                P2.15.1.1.1: Nothing but the Bible stating it supports it, and the excavator, who looked for Joshua's city, found remains of its age only in tombs. (Pritchard 1962)\
        P2.15.2: The evidence for its negation is checked evidence: the excavation ran for five seasons, and its finds have been published and examined by others.'''

NEW['22.1'] = r'''    P2.7: The Bible states that Asa had an army of 580,000 men from Judah and Benjamin: "Asa had an army of 300,000 from Judah, armed with large shields and spears, and 280,000 men from Benjamin that carried shields and drew bows." (2 Chronicles 14:8)\
        P2.7.1: So his army was 580,000 men: 300,000 + 280,000 = 580,000.\
        P2.7.2: That eleph means here a unit of far fewer men is unlikely. (P2.7.2.1; 7.2)\
            P2.7.2.1: The same book uses eleph for a thousand in counts that add hundreds to it and sum them. (P2.1.3.1)\
        P2.7.3: Asa reigned from about 911 to 870 BC. (Thiele 1983)\
    P2.8: Evidence independent of the Bible supports its negation: all the people of the land were about 400,000 at their most, a century after Asa. (Broshi and Finkelstein 1992; P2.8.1; 1.27)\
        P2.8.1: If it were true, Judah and Benjamin alone would have held 580,000 fighting men in Asa's reign, more than all the people of the land at their most.\
    P2.9: The evidence for it is weaker than the evidence for its negation. (11.2; P2.9.1, P2.9.2)\
        P2.9.1: The evidence for it is the Bible stating it.\
        P2.9.2: The evidence for its negation is checked evidence. (P2.3.2)\
    P2.10: The Bible states that Jehoshaphat had 1,160,000 mighty men of valor, besides those in the fortified cities: "Adnah the commander, with 300,000 mighty men of valor," and "These were in the service of the king, besides those whom the king had placed in the fortified cities throughout all Judah." (2 Chronicles 17:14–19)\
        P2.10.1: The Bible gives the commanders and their men: Adnah 300,000, Jehohanan 280,000, and Amasiah 200,000, of Judah, and Eliada 200,000 and Jehozabad 180,000, of Benjamin. (2 Chronicles 17:14–18)\
        P2.10.2: So they were 1,160,000 men: 300,000 + 280,000 + 200,000 + 200,000 + 180,000 = 1,160,000.\
        P2.10.3: That eleph means here a unit of far fewer men is unlikely. (P2.10.3.1; 7.2)\
            P2.10.3.1: The same book uses eleph for a thousand in counts that add hundreds to it and sum them. (P2.1.3.1)\
        P2.10.4: Jehoshaphat reigned from about 870 to 848 BC. (Thiele 1983)\
    P2.11: Evidence independent of the Bible supports its negation: all the people of the land were about 400,000 at their most, a century after Jehoshaphat. (Broshi and Finkelstein 1992; P2.11.1; 1.27)\
        P2.11.1: If it were true, Judah and Benjamin alone would have held more than 1,160,000 fighting men in Jehoshaphat's reign, nearly three times all the people of the land at their most.\
    P2.12: The evidence for it is weaker than the evidence for its negation. (11.2; P2.12.1, P2.12.2)\
        P2.12.1: The evidence for it is the Bible stating it.\
        P2.12.2: The evidence for its negation is checked evidence. (P2.3.2)'''

NEW['28.1'] = r'''    P2.10: The Bible states that Babylon, once the Medes were stirred up against it, would never be inhabited: "Behold, I am stirring up the Medes against them," and Babylon "will be like Sodom and Gomorrah when God overthrew them. It will never be inhabited or lived in for all generations." (Isaiah 13:17, 13:19–20)\
        P2.10.1: "Babylon" is the city of the Chaldeans: "Babylon, the glory of kingdoms, the splendor and pomp of the Chaldeans." (Isaiah 13:19)\
        P2.10.2: "Never ... for all generations" rules out any time when it is lived in after it is overthrown. (Isaiah 13:20)\
        P2.10.3: That the prophecy is of a Babylon still to come is unlikely. (P2.10.3.1; 7.2)\
            P2.10.3.1: It names the Medes as the ones stirred up against the city of the Chaldeans, and the Bible states that when Belshazzar was killed, "Darius the Mede received the kingdom." (Isaiah 13:17, 13:19; Daniel 5:30–31)\
        P2.10.4: That it was fulfilled slowly, as Babylon fell into ruin over centuries, does not make the two agree: the Bible states that it would be overthrown "like Sodom and Gomorrah when God overthrew them," and never lived in after. (Isaiah 13:19–20; P2.10.2; 7.2)\
    P2.11: Evidence independent of the Bible supports its negation: Babylon was lived in for centuries after it was taken in 539 BC. (P2.11.1, P2.11.2, P2.11.3; 1.27)\
        P2.11.1: Astronomers at Babylon kept diaries of the sky and of the city's events from 652 BC to 61 BC. (Sachs and Hunger 1988; Sachs and Hunger 1996)\
        P2.11.2: One of these diaries records the death of Alexander the Great, who died at Babylon in 323 BC. (Sachs and Hunger 1988; Arrian, Anabasis 7.25–28)\
        P2.11.3: If it were true, no one would have lived in Babylon after 539 BC.\
    P2.12: The evidence for it is weaker than the evidence for its negation. (11.2; P2.12.1, P2.12.2)\
        P2.12.1: The evidence for it is the Bible stating it.\
        P2.12.2: The evidence for its negation is checked evidence: the diaries are tablets that others have read again, and they agree with the Greek histories of the same events, as of Alexander's death at Babylon.'''

def sec_bounds(num):
    s = next(i for i, l in enumerate(L) if l.startswith(f'### {num} '))
    e = next(i for i in range(s+1, len(L)) if L[i].startswith('#'))
    return s, e

for num, block in NEW.items():
    s, e = sec_bounds(num)
    c = next(i for i in range(s, e) if L[i].startswith('C: '))
    p2 = next(i for i in range(s, e) if L[i].startswith('P2: '))
    lines = block.split('\n')
    # last line of block must end with a backslash
    if not lines[-1].endswith('\\'):
        lines[-1] += '\\'
    labels = [re.match(r'^    P2\.(\d+):', l).group(1) for l in lines if re.match(r'^    P2\.\d+:', l)]
    nums = [int(x) for x in labels]
    # existing top-level count
    existing = [int(m.group(1)) for i in range(s, e) for m in [re.match(r'^    P2\.(\d+):', L[i])] if m]
    assert nums[0] == max(existing) + 1, (num, nums[0], max(existing))
    assert len(nums) % 3 == 0 and nums == list(range(nums[0], nums[0]+len(nums))), num
    triples = [f'P2.{nums[k]}–P2.{nums[k]+2}' for k in range(0, len(nums), 3)]
    if num == '16.1':
        old = '(any one of P2.1–P2.3, P2.1–P2.3, P2.4–P2.6)'
        assert old in L[p2]
        L[p2] = L[p2].replace(old, '(any one of P2.1–P2.3, P2.4–P2.6, P2.7–P2.9, ' + ', '.join(triples) + ')')
    else:
        m = re.search(r'\(any one of ([^()]*)\)\\$', L[p2])
        assert m, (num, L[p2])
        last = m.group(1).split(', ')[-1]
        assert last == f'P2.{nums[0]-3}–P2.{nums[0]-1}', (num, last)
        L[p2] = L[p2][:m.end(1)] + ', ' + ', '.join(triples) + L[p2][m.end(1):]
    L[c:c] = lines

# title
assert L[0] == '# Introduction'
L[0:0] = ['# A Handbook of Religious Argument: Christianity', '']
open(OUT, 'w').write('\n'.join(L))
print('ok')
