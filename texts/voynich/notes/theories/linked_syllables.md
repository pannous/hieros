# When Chinese linked the end of a syllable to the start of the next: what is known (web search, 2026-12-31)  

Question (user): lore in the Chinese context for a link from the end of one word or syllable to the start of the next.  
The modern dialect that does it most, Fuzhou, was tested before: fuzhou_first_sounds.md (weakened).  

## Found  
| when, where | what happens | example | written down? |  
|---|---|---|---|  
| old Chinese books, 1st millennium BC to Han (Yu Min 俞敏 1948, four kinds) | the end adapts to the next start; or the next start gains a sound from the end before it (後增音) | 納亨 read 納烹: nap + hang → nap + pang; 導服 → 禫服 | yes, by choosing another character |  
| 金日磾, a man of the Han | the -m of 金 changes the start of 日 | 日 read mì | the reading is late (Zhongyuan Yinyun, 1324), not in the older commentaries |  
| Sanskrit in Chinese characters, 3rd to 8th c. | one consonant is heard twice, as the end of one character and the start of the next | sama → 三昧 sam-muai, Śākya → 釋迦 -k k-, anā → 安那 -n n- | **yes, very common** |  
| the doctrine 連聲之法, Annen 安然, 9th c., Japan, from Tang teaching | "either the first sound of the lower character is called along with the end of the upper one, or the end sound of the upper is added again to the head of the lower": 或以下字之首響連呼上字之尾響。或成上字之尾音重加下字之首字 | 薩埵 | **a written rule** |  
| the same text | "the early translators mostly wrote the linking and not vowel length, the recent ones write length and not the linking": 上代多注連聲…近世多注短長合聲不注連聲 | | a writing habit that came and went |  
| Japan, Chinese words, before and through the Muromachi time (15th c.) | -n -m -t is copied onto a next word that starts with a vowel, w or y (renjō 連声) | 觀音 kwan-on → kannon, 三位 sam-wi → sanmi, 今日は → konnitta | in kana glosses |  
| Min today, the ending 仔 -a | takes over the consonant before it | 竹仔 tik-a → tik-ga | not dated |  
| Fuzhou, Ningde, Fu'an today | vowel, nasal or stop before decides how the next start softens | 枋 pang → mang after ŋ | church spelling leaves it out; **no source dates it** |  

- Yu Min and Shi Xiangdong 施向東 both take this as a habit of spoken Chinese itself, not only of Sanskrit. (A reader's comment under the article doubts part of the Sanskrit examples.)  
- No source found for a foreigner who wrote such links for Chinese around 1400, nor for Dunhuang texts in Tibetan letters. The most likely places: Takata 1988; Klöter 2011 for Min in Manila about 1600; Chen Zeping 陳澤平 1987 on Fuzhou.  

## Against the Voynich  
- **Copying does not fit.** In 連聲 and renjō the same sound stands on both sides of the joint. In the Voynich the next word starts with the sign the last one ended in *less* often than chance: A 164 times for 289 expected, B 442 for 647. Only l 󿐚 in B is at chance (181 for 181).  
  The strong pairs are different signs: y.q 󿐗.󿐝, s.a 󿐊.󿐐, r.a 󿐃.󿐐, n.ch 󿐁.󿐌󿐏, l.k 󿐚.󿐢.  
- **An added front sound fits better in form** (Yu Min's third kind, Fuzhou, Cantonese 啊 = ya, wa, na, ga after different endings; the last from general knowledge). qo- 󿐝󿐔 after -y, o- 󿐔 after -n and -r: the ending decides which front piece comes, the word behind it stays the same. That is also what o_joins_words.md shows.  
- Size: ordinary Chinese has a link of 0.3 to 0.7 %, the Voynich 5.8 to 7.0 %. So the writer must have written the linking on purpose or by ear, all the time, as "the early translators" did.  

## The stop at the line end  
A contributor to the project cyphersolver (issue 1520; not reviewed, and the owner could only repeat the Voynich half) measured medieval verse: the link between words falls to 14 % at the end of a verse line in Old Occitan, and to about nothing in 41 French, Latin and Italian verse manuscripts; in prose it stays at 94 to 99 %. The Voynich falls to about 0.  
So the stop at the line end is what **verse or chant** does: a breath at each line. That would weaken our argument "speech would run on" (ping_pong.md). Still against: no rhyme at the line ends, and the link also stops at a drawing.  

## Sources  
- Annen, 悉曇十二例, T2703: https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&useid=2703_&nonum=1 (read in the original)  
- Yu Min's four kinds, as told by Lai Guolong 2008: https://cccp.uchicago.edu/archive/2008_IFBSD/Guolong_Lai_2008_IFBSD.pdf  
- Shi Xiangdong on Sanskrit spellings: https://yifertw.blogspot.com/2011/03/blog-post_9097.html  
- Gao 2011, Great Compassion Mantra: https://ccsndb.ncl.edu.tw/nclccs/pdf/01_029_003_01_03.pdf  
- Unger 2026 on renjō: https://www.jstage.jst.go.jp/article/lij/3/0/3_89/_pdf/-char/en  
- Min 仔: https://www.researchgate.net/publication/333580045 (search excerpt only); Fuzhou spelling: https://cdo.wikipedia.org/wiki/幫助:Ciŏng-iông_tĕ̤k (search excerpt only)  
- Verse and the line end: https://github.com/dbourdeau/cyphersolver/issues/1520  

## Does the link stop at the end of a verse line? (user's choice, 2026-12-31): yes, in every verse text tried (probes/across_lines.py --verse)  
Link from the last letter of a word to the first of the next, in millibits above chance. Same number of joints inside and across.  
| text | inside the line | across its end |  
|---|---|---|  
| **Voynich A** | 128 | **-10** |  
| **Voynich B** | 248 | **10** |  
| Latin verse, Vergil | 99 | 8 |  
| German verse, Nibelungenlied | 106 | 4 |  
| Sanskrit verse, Hitopadesha | 465 | 10 |  
| Chinese verse: Tang, Wu, Hakka, Cantonese, Min | 33, 23, 15, 21, 35 | 2, 0, 3, 5, 15 |  
| Sanskrit prose, same book, cut into lines | 359 | 355 |  
| German prose, Megenberg, cut into lines | 47 | 48 |  
| Latin prose, Caesar, cut into lines | 21 (too few joints to tell) | 47 |  
| Chinese medical prose, ends at the commas: Tang, Min, Wu, Hakka, Cantonese | 52, 36, 27, 19, 17 | 26, 21, 14, 12, 20 |  

- (C) In prose the link runs on over a line end that only the width of the page makes. In verse it stops. The Voynich behaves like verse.  
- (C) Only Sanskrit, which writes its linked sounds, has a link as strong as Currier B.  
- (U) This does not make it verse: there is no rhyme, and the lines fill the width of the page. It says that a Voynich line is a unit of its own when it is written, as a verse, a list entry or a line enciphered by itself.  

## Chinese spells link like the Voynich, ordinary Chinese does not (user's choice "verse or chant lines", 2026-12-31; probes/across_lines.py --once, --verse)  
Link from the last sound of a word to the first of the next, millibits above chance. "Pairs once" = every pair of neighbours counted a single time, so repeats cannot make it.  
| text | inside the line | pairs once | across the line end |  
|---|---|---|---|  
| **Voynich A** | 137 | **112** | -10 |  
| **Voynich B** | 247 | **190** | 10 |  
| **Chinese spells**: Tang, Min, Cantonese, Hakka, Wu | 401, 352, 318, 260, 229 | **109, 85, 84, 72, 19** | 93, -3, 53, 34, 83 |  
| Chinese verse, same order | 32, 36, 20, 15, 22 | **3, 1, 4, 2, -1** | 3, 15, 5, 3, 0 |  
| Sanskrit verse, prose | 520, 380 | **516, 340** | 10, 355 |  

- (C) The spells are the first Chinese text found with a real joining rule. In plain verse nothing is left once each pair counts once.  
- (C) Reason: the spells write Indian words. A cluster is split over two characters, so the end of the first is chosen to suit the start of the second: Tang -n before d, -t before l (r), Hakka -m before p, 揭囉 kat-la for gra.  
- (U) So, only if the text is Chinese: joining this strong points to foreign words written in Chinese syllables, or to a Chinese spoken with linked sounds, not to plain prose or verse.  
- Against: about two thirds of the spells' link is repetition, in the Voynich only a fifth; the spells are short (about 800 to 1,400 different pairs, some lines in two versions); Wu shows little; the link across the line end is small but not gone in four of five.  
- The kinds of rule are set side by side in the next section.  

## The rule of the spells: same place in the mouth; the Voynich beside it (C, 2026-12-31, probes/across_lines.py --places, --rules)  
Every pair of neighbours once, found / expected by chance.  
| spells | -ŋ before k, g | -n before t, d, n | -m before p, b, m | -t before l |  
|---|---|---|---|---|  
| Tang | 25/14 | 67/40 | 17/7 | 29/14 |  
| Hakka | 18/10 | 74/49 | 24/8 | 34/16 |  
| Cantonese | 21/14 | 34/21 | 18/8 | 33/14 |  
| Min | 17/9 | 43/28 | 9/3 | 8/6 |  
| plain verse, Tang | 309/299 | 446/456 | 49/60 | 35/26 |  

- (C) In the spells an ending seeks a start made at the same place in the mouth, as Indian words do inside (ṅk, nt, mp). In plain verse nothing of it, except a little for -t before l (35/26).  

Our older key has -y 󿐗 = ŋ, -n 󿐁 = n (2026-12-21, from other reasons). Voynich, A · B:  
| | before q 󿐝 | before k 󿐢, t 󿐣 | before ch 󿐌󿐏 | before sh, s 󿐊 | before d 󿐉 | before l, r |  
|---|---|---|---|---|---|---|  
| **-y 󿐗 (ŋ)** | 429/286 · 2206/1386 | 337/190 · 456/421 | 491/595 · 936/1260 | 332/393 · 646/857 | 429/383 · 583/450 | 25/48 · 916/679 |  
| **-n 󿐁 (n)** | 118/123 · 233/507 | 23/81 · 28/154 | 269/255 · 752/461 | 170/169 · 416/314 | 171/164 · 121/164 | 6/20 · 44/249 |  

- (C) **In B the two endings part the starts between them:** -y takes q and shuns ch, sh; -n takes ch, sh and shuns q, k, t. In A -y takes q, k, t, and -n only shuns k, t.  
- (U) Likely only if the text is Chinese in our key: -y = ŋ before k-sounds and -n = n before sounds at the teeth (ch as ts, sh as s) is the rule of the spells. It needs t 󿐣 to be a k-sound too, as in the belief that k and t are one or two close sounds.  
- Against: -r 󿐃 behaves like -n (shuns q, k, t, seeks ch, sh), so the rule is not one of nasals alone; -n should then seek d 󿐉 (nd) and does not; -y seeks l- in B, while -ŋ shuns l in the spells; q 󿐝 may be only a mark; ch is breath (h) in our key, not ts.  

## Foreign names in Chinese join by the same rule, plain words do not (user's choice, 2026-12-31; probes/across_lines.py --names, foreign_names.txt)  
About 190 foreign names written from memory before the count (drugs, places and peoples, sky, Buddhist); 55 of them stand in our own books. Joints inside the names at the same place in the mouth (ŋ+k, n+t, m+p, t+l), every joint once; chance = the second syllables dealt anew.  
| | drugs | places, peoples | Buddhist | all names | plain medical words |  
|---|---|---|---|---|---|  
| Tang | 9 / 5.5 | 9 / 4.5 | 19 / 9.1 | **36 / 19** | 86 / 82 |  
| Cantonese | 11 / 5.4 | 9 / 4.2 | 17 / 8.0 | **36 / 17** | 42 / 42 |  
| Hakka | 9 / 5.9 | 10 / 4.9 | 18 / 9.7 | **36 / 20** | 91 / 89 |  
| Min | 7 / 4.2 | 5 / 2.5 | 13 / 6.1 | **24 / 12** | 83 / 82 |  
| Wu | 1 / 0.9 | 2 / 1.9 | 3 / 2.7 | 6 / 6 | 50 / 59 |  

- (C) All names together: about twice chance in Tang, Cantonese, Hakka and Min, no deal of 2,000 as good. Plain medical words: chance.  
- (C) Examples: 曼陀 man-da, 旃檀 tɕan-dan, 三菩 sam-bu, 占婆 Champa, 僧伽 saṅ-gha, 康居 kʰaŋ-kɨ, 勃勒 -t-l-, 必栗 -t-l-, 忽鹿 -t-l-.  
- (C) Wu shows nothing: it has lost the difference between -n, -ŋ, -m and between -t, -k. So if the Voynich follows this rule, Wu is a poor candidate. (U)  
- So the rule belongs to foreign words of every kind, not to spells alone. A book full of foreign drug, star and place names would show it as a spell does.  
- Against: the list is from memory and small; sky names are too few (6) to tell. Such a joint is a third of a name at most, and the Voynich link runs through the whole text.  

## Can the joints give us the sounds? No (night shift, 2026-12-31, probes/across_lines.py --values)  
Every ending and start of the Voynich was given a place in the mouth so that its joints look most like those of the spells (116,340 ways for each dialect).  
- (C) **The check fails:** with the sounds of one dialect's spells hidden and another's table as guide, 0 to 2 of 7 endings and 0 to 2 of 5 starts are found again. The tables of the spells are too small. So no key can be read from this, and ch 󿐌󿐏, d 󿐉 and -r 󿐃 stay open.  
- (C) The likeness of the best way is no better than stirred joints in A (9 to 13 of 40 as good) and a little better in B (1 to 4 of 40).  
- (C) What every best way has in common needs no sounds: **the Voynich has two camps.** Endings -y 󿐗 and -o 󿐔 on one side, -n 󿐁, -r 󿐃 and -s 󿐊 on the other, -l 󿐚 by itself; starts q, k, t, l, r go with the first, ch 󿐌󿐏 and sh 󿐊󿐏 with the second.  
- (U) The spells have a rule of four places (ŋk, nt, mp, tl), the Voynich more a rule of two. That weakens the likeness in kind; the likeness in size stays. Two camps would suit "ends in a vowel or not", as in the reading of -y and -o as vowels (o_joins_words.md).  

## One word, several spellings inside one spell (night shift, 2026-12-31; 大悲咒 with its Sanskrit, probes/data/buddhist/dabei.raw, 84 lines, read by eye)  
| Sanskrit | line | written | Tang | in Tibetan letters (Dunhuang) |  
|---|---|---|---|---|  
| śvarāya | 3 | 爍缽囉耶 | ɕɑk ? lɑ ja | ɕag ? la ja |  
| | 11, 32 | 室佛囉(耶) | ɕit vut lɑ ja | ɕir bur la ja |  
| | 58 | 室皤囉夜 | ɕit bɑ lɑ ja | ɕir ba la ja |  
| | 79 | 爍皤囉夜 | ɕɑk bɑ lɑ ja | ɕag ba la ja |  
| (a)valokite | 3 | 婆盧羯帝 | bɑ lu kˠət tej | ba lo kar te |  
| | 11, 78 | 婆盧吉帝 | bɑ lu kʲit tej | ba lo kjir te |  

- (C) **The start of each syllable stays, the ending and the vowel change:** ɕak / ɕit for ś, vut / bɑ for va, kət / kit for ki. 耶 and 夜 for ya are the same sound with two characters.  
- (C) Why the joints fit: 漫哆囉 man-t.. = mantra, 勝羯囉 ɕiŋ-kat-la = śaṅkara, 悉殿都 sit-den-tu = sidhyantu, 謹墀 kin-ɖi = (nara)kindi, 者吉囉 tɕa-kit-la = cakra, 薩婆 in Tibetan letters sar-ba = sarva.  
- (U) So foreign words in Chinese syllables bring both things the Voynich has: endings that suit the next start, and one word with changing endings (qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁, qokain 󿐝󿐔󿐢󿐐󿐀󿐁, qokal 󿐝󿐔󿐢󿐐󿐚, qokar 󿐝󿐔󿐢󿐐󿐃). Likely only if the text is Chinese.  
- Against: two words out of about fifty vary; most words are written the same way each time (娑婆訶 14 times, 摩訶, 悉陀夜). A pattern seen by eye, not counted against chance.  
- For the counts above: the spell texts hold some lines of plain Chinese (the translation beside 大悲咒, the opening verses of 楞嚴咒). That can only make the spells' link look weaker.  

## Words exchanged in the same frame: the spells keep the start, the Voynich only follows its joining rules (night shift, 2026-12-31, probes/across_lines.py --spelling)  
Two places with the same neighbours but another word in the middle (爍皤囉 / 室皤囉). How often do the two words share the start, how often the ending? Spells = 大悲咒, 楞嚴咒, 往生咒.  

| text | exchanges | same start (chance) | same ending (chance) |  
|---|---|---|---|  
| spells, Tang | 75 | 44 % (18) | 56 % (51) |  
| spells, Cantonese / Hakka | 75 | 43 % (16) / 43 % (18) | 47 % (45) / 47 % (45) |  
| spells, Wu / Min | 59 / 58 | 42 % (22) / 36 % (14) | 49 % (50) / 36 % (38) |  
| medical books, five dialects | 8212 to 8982 | 16 to 20 % (the same) | 27 to 40 % (the same) |  
| Voynich A | 1137 | 14 % (7) | 25 % (23) |  
| Voynich B | 3353 | 20 % (11) | 36 % (27) |  
| Voynich A, joining rules held | | 14 % (12) | 25 % (24) |  
| Voynich B, joining rules held | | 22 % (21) | 39 % (37) |  

- (C) In the spells the start of the syllable stays more than twice as often as by chance (Wu just under), the ending is free: the 大悲咒 table above holds for the long spell too. Plain medical Chinese shows nothing of the kind.  
- (C) The Voynich looked the same at first, but the surplus is the joining rules: against words from other frames with the same two touching signs almost nothing is left. **No sign that exchanged Voynich words are one word in several spellings.**  
- Limits: only 58 to 75 exchanges in the spells, some of them different words or two versions of one text; the rules were not held there (too few). The spells are compared by the class of the first consonant, the Voynich by the first sign.  

## The spells link only inside a group of Indian words, not from group to group (night shift, 2026-12-31, probes/across_lines.py --groups)  
In 大悲咒 and 楞嚴咒 a 。 closes every one to three Indian words (南無薩怛他。蘇伽多耶。阿囉訶帝。). Every pair of neighbours once, millibits above chance; inside is measured on as many pairs as there are across, mean of 20 draws [lowest, highest].  

| spells | pairs across | link inside a group | link across the 。 |  
|---|---|---|---|  
| Tang | 437 | 102 [62, 137] | 16 |  
| Cantonese | 446 | 88 [23, 142] | -46 |  
| Hakka | 445 | 78 [31, 126] | -38 |  
| Min | 290 | 63 [-13, 120] | 6 |  
| Wu | 321 | 59 [-28, 146] | -44 |  

- (C) The joining comes from splitting Indian words over several characters (man-tra), not from one word leaning on the next. Where a group ends, the link ends.  
- (C) The Voynich link also stops at a border, but its stretch is the whole line, 8 to 10 written words, against four or five characters in the spells. Sanskrit verse does what the Voynich does: linked through the whole half verse (516), nothing across its end (10).  
- (U) So, only if the text is Chinese: with foreign words as in the spells, a Voynich word would be a piece of a foreign word and the pieces would have to run on through the line without a break. A Chinese spoken with linked sounds fits the long stretch better.  
- Limits: few pairs, wide ranges; for Min and Wu the inside link itself is unsure at this size. The texts hold a little plain Chinese (opening verses of 楞嚴咒). Joints between two Indian words inside one group are not split off.  

## Can a Voynich line hide breaks, like the 。 of the spells? Few, in Currier B (night shift, 2027-01-01, probes/across_lines.py --breaks)  
At a break the next word starts freely, so all starts turn up there, also those the ending avoids. The most avoided start therefore limits how many words with that ending can stand before a break (found/expected; limit = the largest share that gives so few in 1 of 20 cases).  

| Currier B, ending | share of the joints | most avoided start | limit | limit if the next word starts as at a line start |  
|---|---|---|---|---|  
| -y 󿐗 | 45 % | a 󿐐 93/664 | 17 % | 15 % |  
| -n 󿐁 | 18 % | k 󿐢 12/121 | 16 % | 7 % |  
| -r 󿐃 | 15 % | q 󿐝 157/566 | 32 % | 6 % |  
| -l 󿐚 | 14 % | q 󿐝 262/552 | 53 % | 14 % |  
| all words, Currier B | | | **24 %** | **11 %** |  
| all words, Currier A | | | 38 % | 21 % |  

- (C) The link is even along the line. Currier B, 1st to 7th joint: 284 245 200 233 227 233 264; Currier A: 132 117 135 118 150 117 125 (millibits). No place where it regularly stops.  
- (C) Breaks inside the line that work like the line end: in Currier B at most one word in nine, about one a line.  
- (C) Breaks after which the next word starts like any word inside the line: at most one in four (B). The spells break after about 22 % of their characters (445 pairs across the 。 against 1514 inside, each once), so this kind is **not excluded**, only pushed to the edge: it would need every avoided joint to be a break. For -y and -n, 63 % of the words, the limit is 16 to 17 %.  
- (U) So, only if the text is Chinese: the line is probably said in one go, which suits linked speech or chant better than short groups as in the spells.  
- Lines are cut at the drawings (known breaks).  
- Limits: these are upper limits, not a count of breaks. Currier A has fewer words and leaves more room. If words before a break had an ending of their own, the limit per ending still holds. p and f are left out of the line starts (they open paragraphs).  

## Where the rules are broken: everywhere alike, no place of a pause (night shift, 2027-01-01, probes/across_lines.py --strays, 25 lines written out per hand)  
Joints found at most a quarter as often as expected: in Currier B -y a-, -n l-, -s q-, -n k-, -o sh-, -n r-, -s d- (182 of 20,486 joints), in Currier A -n k-, -y a-, -r k-, -r t- (53 of 9,257). If they were pauses, they would gather somewhere. Found/expected from the endings and starts of the same place:  

| | first joint | in between | last joint | star pages | bath | herbal |  
|---|---|---|---|---|---|---|  
| Currier B | 28/166 | 111/849 | 43/223 | 114/721 | 26/189 | 24/168 |  
| Currier A | 8/51 | 34/151 | 11/57 | 10/36 | – | 30/173 |  

- (C) 13 to 19 % of what chance would give in B, 16 to 28 % in A (few cases), at every place and on every kind of page. The surplus before the last word in B (24 % of them, 13 % of all joints) comes mostly from words in a- (am, ar, al), which like the line end; what is left (43 against about 32) is weak.  
- (C) No word is behind them: -y a- is ar 21 of 260, aiin 19 of 366, al 9 of 185.  
- (U) So the exceptions look like slips or free choices, not like pauses.  
- (C) The pages with most of them (f115v 11, f112r 9, f105v 8) only hold more words in a- and l-. Against each page's own endings and starts they are usual: 11/31, 9/27, 8/27, with 15 % as the mean of Currier B. Over the 49 pages long enough the differences are just those of chance (spread 50, even rule 49). **One joining rule holds on all pages of Currier B**, as found before with the page-key idea (weakened_ideas.md). Currier A has too few cases to tell.  

## The spells link like the Voynich, but they have fixed pairs and the Voynich has none (night shift, 2027-01-01, probes/pair_attraction.py --spells → pair_attraction_spells.out)  
Pairs of neighbours at least 5 times and 4 deviations above chance, with the last sound and the next start kept, by ear. Beside them five Voynich stretches with as many joints. Same measure as expected_pairs.md.  

| dialect | joints | spells | each group once | verse | medical | Voynich, same size |  
|---|---|---|---|---|---|---|  
| Min | 1675 | 19 | 6 | 5 | 9 | 0 0 0 0 0 |  
| Wu | 1793 | 12 | 2 | 4 | 3 | 0 0 0 0 0 |  
| Hakka | 3521 | 36 | 9 | 14 | 36 | 0 0 0 0 1 |  
| Cantonese | 3643 | 24 | 8 | 8 | 35 | 0 0 0 0 1 |  
| Tang | 3508 | 18 | 6 | 5 | 18 | 0 0 0 0 1 |  

- (C) Chance gives none. The spells repeat pieces of Indian words (Cantonese po lou 13 times, 4 expected; saam miu = 三藐 9; Tang bɑt tu = 勃陀 or 跋陀 15). With every group counted once they are as bound as Chinese verse, still not as free as the Voynich.  
- (C) So the spells share **one** of the two big Voynich habits, the joining, and lack the other, the freedom between words.  
- (U) If a Voynich word were one piece of a foreign word, as a character is in the spells, the pieces of one name would return together. They do not. Only if the text is Chinese: this speaks against "foreign words, one piece per written word". Left open: a very free spelling of the pieces (expected_pairs.md, 'freely spelled') or foreign words that hardly ever return.  
- Limits: with each group once only 2 to 9 pairs, some of them plain Chinese from the opening verses of 楞嚴咒 (一切). Those rows have a third fewer joints; Voynich stretches of that shorter size also give 0 or 1.  

## 8,545 spells of the Buddhist canon: the link sits inside double sounds and is gone at the word gap (user's choice "fetch more spells", 2027-01-01)  
Source: CBETA XML, volumes T19 to T21 (github.com/cbeta-org/xml-p5, non-commercial, local only), passages marked as dhāraṇī, 363,571 characters, mostly Tang (不空 2,423 spells), read out by `probes/spell_corpus.py`. The edition marks double sounds (娑嚩 二合 = sva), gaps between words, and the ends of numbered groups.  

**Link** (probes/across_lines.py --canon; millibits above chance, every pair once, 1,900 pairs each, mean of 20 draws):  

| | inside a double sound | side by side, no gap | at a gap | at a group end |  
|---|---|---|---|---|  
| Tang | **256** | 66 | 16 | 3 |  
| Cantonese | **235** | 49 | 8 | 3 |  
| Hakka | **171** | 42 | 7 | 8 |  
| Min | **142** | 35 | 4 | 6 |  
| Wu | **130** | 18 | 11 | 4 |  
| Voynich A / B, between written words | | | **111 / 185** | |  

**Fixed pairs** (probes/pair_attraction.py --canon; about 30,000 joints, every group once; Voynich of that size: 10 to 13):  

| Min | Wu | Hakka | Cantonese | Tang |  
|---|---|---|---|---|  
| 225 | 177 | 327 | 233 | 229 |  

- (C) The joining of the spells is the spelling of consonant clusters: two characters for one sound. At a gap between words nothing is left. The Voynich has its link exactly **at** the gap, as strong as the spells have it inside one sound.  
- (C) The few-pairs result of the short spells holds at full size: about twenty times as many fixed pairs as the Voynich, with 不空 alone as well (Tang 203, Cantonese 242).  
- (U) So, only if the text is Chinese: the spells are no model for the Voynich as it is spaced. What could still save them: the Voynich gaps are not word gaps but stand between the pieces of one sound, and the pieces are spelled so freely that no pair returns.  
- Limits: 72 to 90 % of the characters have a dialect reading (spell characters such as 嚩 read as their plain twin); a broken reading ends a run. The gaps are those of the printed edition. The same spell stands in several books, hence every pair and group once.  

## Songs with filler sounds written in: no link, and the fillers return as fixed phrases (user's choice "chant with filler sounds", 2027-01-01, probes/across_lines.py --fillers → across_lines_fillers.out)  

Old songs whose singing sounds were written down among the words (聲辭合寫), from 樂府詩集: the dance song 公莫舞 (book 54) and the court songs 上邪, 晚芝, 艾如張 (book 19). 21 stanzas, 687 characters, 186 different.  

- 公莫舞: 吾不見公莫時**吾何嬰**公**來嬰**姥時**吾哺聲**何為茂時為**來嬰**當恩吾明月之土轉起**吾何嬰**土**來嬰**轉去**吾哺聲** …  
- 晚芝: 幾令吾幾令諸韓亂發正令吾 / 幾令吾諸韓從聽心令吾 … 韓**微令吾**  

| | link (pairs once) | pairs that return 5 times or more | commonest word |  
|---|---|---|---|  
| songs, five dialects | -49 to 9 | 16 to 18 | 8 % |  
| Chinese verse, same size | -5 to 21 | 7 to 10 | 5 to 7 % |  
| Currier A / B, same size | **123 / 225** | 0.3 / 0.1 | 4 % |  

- (C) The fillers are ready phrases (令吾 23 times, 來嬰 15, 何來 10, 哺聲 7, 尊盧 7). They do not change with the sound before them: 來嬰 stands after 公, 土 and many others alike. So they bring more returning pairs, not fewer, and no link.  
- (U) Only if the text is Chinese: written filler sounds of this kind do not explain the Voynich. A filler that changes with its neighbour, as 啊 = ya, wa, na, is another matter (next section).  
- Limits: very short, one small piece only; songs of Han to Song times read with much later sounds, so a link of their own day could be hidden. 玉音法事, the Taoist hymn book with filler sounds in its notation, is online only without the sung part.  

## Min as it is spoken, written down with its changed sounds: linked nearly like Currier A, but the pairs return (user's choice "linked speech written down", 2027-01-01, probes/across_lines.py --spoken → across_lines_spoken.out)  

The first running Chinese text found in which the writer notes the first sounds as they change after the syllable before: 200 everyday sentences of Matsu (Fuzhou Min) in Latin letters, 馬祖福州話口語速成, 2013 (https://www.matsu.idv.tw/attach/matsu-0f814d64e33fe2b91a8b09ca596a22d7.pdf). 1,778 syllables, 400 different, 1,513 joints. Tones left out.  

- 好食其乇啦: hǒ **l**ieh **l**ǐ nóh la. Alone: hǒ **s**ieh **k**ǐ …; the vowel before turns s into l.  
- 暝菜野厚: mǎng **j**ǎi ia hiâu. Alone: … **tsh**ǎi; here ng turns tsh into j.  
- 儂客: noěyng **ng**áh (the book's own example). Alone: **kh**áh; after ng a kh becomes ng.  

| about 1,500 joints | link (pairs once) | pairs that return 5 times or more |  
|---|---|---|  
| Matsu as spoken | **107** | 18 |  
| the same sentences in dictionary sounds | -13 | 19 |  
| Currier A | **129** (103 to 158) | 2.3 |  
| Currier B | **226** (185 to 293) | 2.1 |  

- (C) The change of sound alone makes the link: the same sentences have none without it. It stands between ordinary syllables, not inside double sounds as in the spells.  
- (C) The returning pairs are not touched by it: 18 or 19, as in any Chinese, against 2 in the Voynich.  
- (U) Only if the text is Chinese: speech written as it is heard explains the joints of Currier A in strength, about half of Currier B. It does not explain why no pair returns; that is step 4.  
- Against it, from before (theories/fuzhou_first_sounds.md): with the line start as the plain form, three kinds of ending hold only 56 % (A) and 72 % (B) of the Voynich joints.  
- Limits: a modern primer, small, one dialect; the primer repeats its phrases because it teaches them; whether an old writer would note such changes is open.  

### Groups of four spellings in the Voynich: there to see, but joining them brings no pairs back (user's choice "look for groups of four", 2027-01-01)  
Two choices of two make four: k or t, ch or sh, one or two e, one or two i. None of them depends much on the neighbours (minimal_pairs.out).  

| choice | words, running text |  
|---|---|  
| front mark off: k or t, one or two i | okaiin 󿐔󿐢󿐐󿐀󿐀󿐁 204 otaiin 󿐔󿐣󿐐󿐀󿐀󿐁 141 okain 󿐔󿐢󿐐󿐀󿐁 136 otain 󿐔󿐣󿐐󿐀󿐁 94 / qokain 󿐝󿐔󿐢󿐐󿐀󿐁 279 qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁 265 qotaiin 󿐝󿐔󿐣󿐐󿐀󿐀󿐁 79 qotain 󿐝󿐔󿐣󿐐󿐀󿐁 60 |  
| ch or sh, one or two e | chedy 󿐌󿐏󿐆󿐉󿐗 494 shedy 󿐊󿐏󿐆󿐉󿐗 425 sheedy 󿐊󿐏󿐆󿐆󿐉󿐗 82 cheedy 󿐌󿐏󿐆󿐆󿐉󿐗 57 |  
| the same | chey 󿐌󿐏󿐆󿐗 337 shey 󿐊󿐏󿐆󿐗 269 cheey 󿐌󿐏󿐆󿐆󿐗 176 sheey 󿐊󿐏󿐆󿐆󿐗 144 |  
| the same | cheol 󿐌󿐏󿐆󿐔󿐚 165 sheol 󿐊󿐏󿐆󿐔󿐚 104 sheeol 󿐊󿐏󿐆󿐆󿐔󿐚 13 cheeol 󿐌󿐏󿐆󿐆󿐔󿐚 9 |  
| ch or sh, k or t | chckhy 󿐌󿐏󿐌󿐢󿐏󿐗 136 chcthy 󿐌󿐏󿐌󿐣󿐏󿐗 79 shckhy 󿐊󿐏󿐌󿐢󿐏󿐗 59 shcthy 󿐊󿐏󿐌󿐣󿐏󿐗 32 |  
| k or t, one or two e | qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗 307 qokedy 󿐝󿐔󿐢󿐆󿐉󿐗 276 qotedy 󿐝󿐔󿐣󿐆󿐉󿐗 87 qoteedy 󿐝󿐔󿐣󿐆󿐆󿐉󿐗 76 / otedy 󿐔󿐣󿐆󿐉󿐗 140 okedy 󿐔󿐢󿐆󿐉󿐗 109 okeedy 󿐔󿐢󿐆󿐆󿐉󿐗 105 oteedy 󿐔󿐣󿐆󿐆󿐉󿐗 90 |  
| k or t, one or two e | qokeey 󿐝󿐔󿐢󿐆󿐆󿐗 303 qokey 󿐝󿐔󿐢󿐆󿐗 108 qoteey 󿐝󿐔󿐣󿐆󿐆󿐗 43 qotey 󿐝󿐔󿐣󿐆󿐗 23 |  
| only two | daiin 󿐉󿐐󿐀󿐀󿐁 817 dain 󿐉󿐐󿐀󿐁 211 / chol 󿐌󿐏󿐔󿐚 379 shol 󿐊󿐏󿐔󿐚 179 / chor 󿐌󿐏󿐔󿐃 208 shor 󿐊󿐏󿐔󿐃 95 |  
| only one | ol 󿐔󿐚 532 / or 󿐔󿐃 366 / ar 󿐐󿐃 331 / dar 󿐉󿐐󿐃 286 / al 󿐐󿐚 216 / dal 󿐉󿐐󿐚 214 |  

- (C) Words with a tall sign have 6 to 16 spellings in real use, counted by weight and with the front marks qo- o- y-; words without one have 1 to 4. Over all words 2.9. 34,956 words: 7,058 written forms, 4,572 after joining.  
- (C) The model says: join the right spellings and the returning pairs come back, in 黃帝內經 from 16 to 157. In the Voynich the same joining (k t, ch sh, e ee, i ii, front marks) gives 12 instead of 10 (theories/expected_pairs.md, "spelled loosely"). So **these** groups are not the spellings of one syllable, or the text has no returning pairs at all.  
- (C) The commonest short words (ol, or, ar, al, dar, dal) have no such group: one spelling only. In the model every syllable varies.  
- (U) Left: groups made by other signs, above all the endings (-l -r -n -y), which decide the joining and were not joined in that test.  

### A second writer of the same dialect does not link (user's choice "more spoken Min texts", 2027-01-01, same probe and .out)  
Five pieces on the seasons and a farewell on 攀講馬祖 (https://voiceofmatsu.com/dong-zhi/ and 霜降, 寒露, 秋分, 老艄你去點所囉？), prose and sayings in the same Latin spelling: 1,549 syllables, 1,294 joints.  

| | link (pairs once) | returning pairs |  
|---|---|---|  
| everyday sentences (primer) | 109 | 18 |  
| essays on the seasons | **8** | 10 |  
| the same in dictionary sounds | -9 | 16 |  

- 霜降無降霜: Soung **k**ǒung mò **k**ǒung soung. By the rule of the primer k after a vowel falls away (mò **ǒ**ung); this writer puts the plain sound. Changed sounds stand only in some set words: 儂家 nǔng **ng**a (家 alone **k**a).  
- (C) So the link is not in the dialect but in the writer: who writes down speech by ear links, who spells syllable by syllable does not. A linked text would be one written down from speaking.  
- No longer text was found: the school books (http://www.matsudialect.org/pocket/table.html, https://majuua.net/article) give sound files or Chinese signs only; the newer school books are large picture PDFs with few sentences.  
- The links of joint 1 to 5 above count every return of a pair and are too high at these sizes (the essays give 173 for joint 1, 8 over all); use only the links with pairs once.  

## What kind of writing removes the returning pairs but keeps the link? Gaps set by feeling and two to four spellings (user's choice "why no returning pairs", 2027-01-01, probes/pair_attraction.py --cuts → pair_attraction_cuts.out)  

黃帝內經 in Fuzhou Min with the changed sounds written. New against the earlier tests (theories/expected_pairs.md): the gaps do not follow the syllables or the real words; every second, third or fourth written word holds two syllables, by chance. On top one to four spellings for each word. 29,336 joints, as in the Voynich.  

- one syllable a word: sɛiʔ Zai uoŋ na ʒaŋ ŋi liŋ niŋ ŋyoʔ (Z = ts, ʒ = the changed ts)  
- two syllables now and then: sɛiʔ Zai uoŋ na ʒaŋ **ŋiliŋ niŋŋyoʔ** i **nɛiŋŋyoŋ**  

| words of two syllables | spellings | returning pairs | different words | bits a word | occur once |  
|---|---|---|---|---|---|  
| **Voynich** | | **10** | **6,941** | **10.2** | **68 %** |  
| none | 1 | 328 | 579 | 7.8 | 12 % |  
| none | 4 | 74 | 1,842 | 9.5 | 17 % |  
| every fourth | 1 | 137 | 5,879 | 9.7 | 67 % |  
| every fourth | 2 | 64 | 7,164 | 10.4 | 71 % |  
| every fourth | 4 | 12 | 8,510 | 11.1 | 72 % |  
| every third | 1 | 105 | 7,063 | 10.2 | 66 % |  
| every second | 2 | 12 | 11,510 | 11.8 | 69 % |  

傷寒論 goes the same way (13,336 joints).  

- (C) First plain Chinese that has the three word counts of the Voynich at once: a syllable a word, two syllables in every third or fourth. The many words that occur once, which free spelling alone never gave (12 spellings: 25 %), come from the chance gaps.  
- (C) The pairs become few as well, but not in the same setting: where the counts fit, 64 to 105 pairs are left; where 12 are left, there are too many different words.  
- (C) The link stays whatever the gaps and spellings are, but it is far too strong here (about 900 against 156), because every sound changes by rule. Real Matsu speech has 107 (1,500 joints).  
- (C) Against it stands the inside of the word: the two syllables of a written word should know each other, and no cut of the Voynich words gives halves that do (expected_pairs.md, "Every other cut inside the word").  
- (U) Likely only if the text is Chinese: written by ear, the gaps set by feeling, every word in a few spellings.  
- Limits: how often two syllables stand together and how many spellings there are were tried out, not known; three counts fitted with two free settings is not proof.  

### The halves of such words hide as well, once every syllable has four spellings (user's choice "look inside the words", 2027-01-01, probes/piece_freedom.py --linked → piece_freedom_linked.out)  
The made-up Chinese words are cut as the Voynich words were: after unit 1, 2, 3, before the last 1, 2, 3, after the first of each common sign. Two syllables in every third word:  

| | bound pairs of halves, lowest to highest over all cuts | most words in them |  
|---|---|---|  
| **Voynich, 14 cuts, with and without front mark** | **0 to 16** | **3 %** |  
| Chinese, 1 spelling a syllable | 0 to 52 | 11 % |  
| Chinese, 2 spellings | 0 to 29 | 7 % |  
| Chinese, 4 spellings | 0 to 20 | 5 % |  

With two syllables in every second word: 78, 34, 13 pairs at most.  
- (C) The objection "the halves should know each other" holds only against steady spelling. With four spellings a syllable they are nearly as well hidden as in the Voynich, even when cut exactly between the syllables (3 to 6 pairs).  

### One setting brings link, pairs and word counts close together (user's choice "link as loose as real speech", 2027-01-01, probes/pair_attraction.py --loose, --best-loose → pair_attraction_loose.out, _best_loose.out)  
Now only a third of the first sounds is written as changed, two syllables stand in every sixth word, every syllable has four spellings.  

| | joints | returning pairs | link | different words | bits a word | occur once |  
|---|---|---|---|---|---|---|  
| **Voynich** | 29,632 | **10** | **156** | **6,941** | **10.2** | **68 %** |  
| 黃帝內經 | 29,336 | 16 | 154 | 7,175 | 10.8 | 75 % |  
| **Currier A / B** | 9,190 / 20,442 | **0 / 8** | **122 / 195** | **3,234 / 4,809** | **9.8** | **69 / 68 %** |  
| 傷寒論, the same setting | 13,336 | 6 | 162 | 3,887 | 10.4 | 69 % |  

Example (the number marks the spelling, Z = ts, C = tsh): sɛi2ʔ Zai0 uo0ŋta0 Ca0ŋ i3 si3ŋ li2ŋ yo0ʔ i0.  

- (C) The first Chinese text of this search that has all five at once. The setting was chosen on 黃帝內經; the second book was not used for it and fits as well.  
- (C) Close sounds written with one sign (p = ph, t = th …) do not help: link and bits go down, pairs up.  
- (C) Still wrong: the inside of the word is harder to guess, 2.7 to 2.8 bits a sign after two known signs, Voynich 2.10 (A) and 1.89 (B). Part of it is length: 3.3 signs a word here, 4.1 and 4.6 in the Voynich.  
- (U) Likely only if the text is Chinese: written by ear, syllable by syllable, mostly one syllable a word, each in about four spellings, the next first sound now and then written as it changes.  
- Limits: four settings for five numbers, so a good fit alone proves little. The spellings are numbers put on the vowel, picked by chance; a real writer would need real letters for them, and the Voynich signs must still show such groups of four. The single-syllable reading with up to 12 spellings was weakened (weakened_ideas.md) for too few words that occur once; the sixth of double words mends that.  

### Free spelling cannot be the reason for the missing pairs (2027-01-01, probes/piece_freedom.py --returns → piece_freedom_returns.out)  
Counting fixed pairs is unfair to free spelling: every pair is split over many written forms until none is frequent enough to be seen. A fairer count: take two joints of the same page or section; how often are they the same two words, against chance with the touching sounds held? If the scribe picks the spelling by chance, real and chance matches shrink alike, so **this number stays the same however many spellings there are**.  

| equal joints, found / chance | section held | page held |  
|---|---|---|  
| **Voynich** | **1.21** | **1.13** |  
| Currier A / B | 1.25 / 1.18 | 1.14 / 1.12 |  
| 黃帝內經, 1, 2, 4, 8 spellings a syllable | 1.95, 1.93, 1.93, 1.89 | 1.42, 1.41, 1.41, 1.38 |  
| the same, every sixth word two syllables | 1.94, 1.95, 1.93, 1.95 | 1.41, 1.41, 1.41, 1.40 |  
| 傷寒論, 1, 2, 4, 8 spellings | 2.06, 2.03, 2.01, 1.99 | 1.52, 1.51, 1.49, 1.50 |  

Odd and even leaves agree (Voynich 1.16 and 1.24).  

- (C) The order between Voynich words is weak in itself, not hidden by free spelling. Above chance the Chinese books have four to five times as much (0.9 to 1.1 against 0.2).  
- (C) So the setting with four spellings hit the 10 pairs only because it splits them too finely to be seen. Its fit of link and word counts stays, its explanation of the pairs falls.  
- Limits: two medical books, one dialect, the spelling picked by chance for every syllable. A text with little order between its words by nature is not ruled out.  

With the place alone held, so that the joining rules count as well, free spelling changes as little (黃帝內經 3.76, 3.70, 3.71, 3.60); the Voynich has 2.43.  

### No joining of signs brings the pairs back (user's choice "join the endings too", 2027-01-01, probes/piece_freedom.py --joinings → piece_freedom_joinings.out)  
Two signs at a time are read as one, or one sign is dropped; 24 commonest signs, every pair tried, the best kept, learnt on the odd leaves and judged on the even ones. Control: 黃帝內經 with four spellings a syllable, made with two marks (' and :).  

| | as written | the right marks undone | best joinings of the search |  
|---|---|---|---|  
| Chinese control, equal joints found / chance | 1.82 | 1.94 | 2.04 |  
| **Voynich** | **1.24** | | **1.28** |  

| Voynich, joined | found / chance |  
|---|---|  
| k 󿐢 = t 󿐣 | 1.21 |  
| ch 󿐌󿐏 = sh 󿐊󿐏 | 1.24 |  
| k = t, ch = sh, e = ee, in = iin | 1.20 |  
| l 󿐚 = r 󿐃 | 1.19 |  
| n 󿐁 = r 󿐃 = l 󿐚 | 1.13 |  
| found by the search: k = t, o 󿐔 dropped, r = s 󿐊, iin = in | 1.28 |  
| eight steps more (1,038 words left) | 1.10 |  

- (C) The search finds the planted marks: the first ten steps in the control are all right. In the Voynich it finds nothing of the kind. So the scribe did not write one syllable with exchangeable signs, neither inside the word nor at the end, as long as one sign stands for the other everywhere.  
- (C) The first step the search takes by itself is k = t, as supposed before; it brings no order back.  
- Limits: step by step, so a rule that needs several joinings at once can be missed; joinings that hold only beside certain signs were not tried.  

### No kind of Chinese text is as loose by nature; Tang poems come nearest (user's choice "Chinese without returning pairs", 2027-01-01, probes/piece_freedom.py --kinds → piece_freedom_kinds.out, probes/pair_attraction.py --poems → pair_attraction_poems.out)  
Fuzhou Min, one syllable a word. New texts: 唐詩三百首 (18,025 characters) and the star song 步天歌 (2,705), zh.wikisource.  

| equal joints, found / chance, section held | touching sounds held | place alone held | the same without the 30 commonest words |  
|---|---|---|---|  
| **Voynich** | **1.21** | **2.43** | **2.34** |  
| **Tang poems** | 1.67 | **2.06** | **3.34** |  
| 紅樓夢 | 1.75 | 3.26 | 6.45 |  
| older verse (詩經, 離騷, 九歌, 千字文) | 1.76 | 2.60 | 11.92 |  
| star song | 2.14 | 3.64 | 12.19 |  
| 黃帝內經 | 1.97 | 4.21 | 13.58 |  
| 8,545 spells | 1.39 | 3.56 | 10.58 |  
| sutras | 1.77 | 16.42 | 33.55 |  
| the same words dealt anew | 1.0 | 1.0 | 0.4 to 2 |  

| 16,022 joints | fixed pairs |  
|---|---|  
| **Voynich stretches** | **0 to 5** |  
| **Tang poems** | **56** |  
| 紅樓夢 | 123 |  
| older verse | 128 |  
| 黃帝內經 | 220 |  

- (C) Tang poems avoid returning phrases and have a quarter of the pairs of a medical book, but still ten times as many as the Voynich.  
- (C) The low 1.39 of the spells is no likeness: a pair that returns often makes up most of its own group of touching sounds, and so hides in the chance. With the place alone held they have far more order than the Voynich.  
- (C) For the same reason the first column is too low for every Chinese text; the real distance to the Voynich is larger than it shows.  
- Limits: Min only; lines of verse run on into the next; 4 to 13 % of the characters have no reading and stand as themselves.  

## A sound added between two words, as in 啊 = ya, wa, na (user's choice "What makes the word link", 2026-12-31; probes/word_edges.py added → word_edges_added.out)  
Rule planted: a syllable that starts with a vowel gets y or w after a vowel, the nasal again after a nasal, nothing after a stop; medical books only, kept in the whole line. Link end → next start, millibits:  
| text | as in the dictionary | with the added sound |  
|---|---|---|  
| Min (15 % start with a vowel) | 22 | 271 |  
| Hakka (13 %) | 11 | 248 |  
| Wu (14 %) | 21 | 181 |  
| Cantonese, Tang (0 to 1 %: the sources already write a first sound) | 14, 36 | 19, 36 |  
| **Voynich A**, and without o-, qo- | 130 | 90 |  
| **Voynich B**, and without o-, qo- | 240 | 142 |  

- (C) One small habit on a seventh of the syllables lifts plain Chinese to the size of the Voynich link. Nothing exotic is needed for the size.  
- (C) But o- 󿐔 and qo- 󿐝󿐔 hold only 31 % (A) and 41 % (B) of the Voynich link. The rest sits in the words behind them (after -y rather k, t; after -n, -r rather ch, sh), and an added sound does not explain that.  
- (U) In kind it agrees in one point: something is put between two vowels (qo- after -y). It differs in another: Chinese repeats the nasal after a nasal, the Voynich writes o-.  
- (C) As with Fuzhou, a match in size is no match in kind.  

## All joining rules between neighbours (user's choice, 2026-12-31, probes/minimal_pairs.py --rules → minimal_pairs_rules.out)  
Every ending against every neighbour; control: the same body on the same page with its other endings. A clean rule is strong next door and absent at the mirror place and two words away.  

| next word begins with | Currier B: more often before it, seen (expected) | less often |  
|---|---|---|  
| a- 󿐐 | -ar 218 (110), -r 207 (127), -or 80 (37), -s 82 (34) | -l 40 (111), -al 24 (55) |  
| k- 󿐢 | -l 88 (54), -ol 86 (45), -y 101 (64) | -r 5 (39), -dy 40 (83) |  
| l- 󿐚 | -y 288 (216), -l 52 (32) | -dy 184 (242), -or 2 (17) |  
| d- 󿐉 | -al 85 (56) | -ar 23 (50) |  
| o- 󿐔 | -aiin 464 (368) | -y 387 (476) |  
| sh- 󿐊󿐏 | -or 69 (40) | -y 109 (167) |  

- (C) B: 55 of 577 cells pass |z| 4 (chance 0.04), 33 are clean, 31 of them of the kind "ending – next first sign", 2 tie an ending to a neighbour's ending. A: 18 of 415, among them -or before ch- 180 (130), -ol before d- 201 (146), -y before k- 78 (47), t- 41 (24).  
- (C) So the word fits itself to the **first sign of the next word**, hardly to anything behind it. (Ending and next sign are tied; which of the two gives way cannot be told from counts.) The pairs r–a, l–k were known (small_word_al_ol.md); new is that the whole set is clean.  
- (C) The same sign pairs are liked **inside words**: rank agreement 0.60 in B and 0.75 in A over 84 pairs, with the word after next only 0.16 and 0.15 (one-off count).  
- (U) Two causes fit: a habit of the script that does not care about the space, or spaces that cut some words in two (r|a, s|a, l|k, o|l, o|r; see cipher_facts.md, "Loose spaces"). -y before l- is liked over the space (+0.5) but not inside words (-2.6), so the space is not meaningless everywhere.  
