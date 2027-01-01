# Expected pairs and clusters (U question, C tests, 2026-12-23)  
Probes: probes/expected_pairs.py (Chinese compounds → our spellings) and probes/pair_attraction.py → most_attracted (the Voynich's own pairs).  

## 1. Chinese medical compounds, spelled with our key (C)  
- The 80 most frequent strongly attracted pairs of 黃帝內經 + 傷寒論 + 本草 (帝曰, 黃帝, 陰陽, 主治, 寒熱, 桂枝, 甘草, 太陽 …), 47 of them spellable. Each was searched as two neighbouring words and as one written word.  
- **No signal:** compounds ×1.17 above expected, random character pairs ×1.08. A written cluster exists for 74 % of the compounds and for 71 % of the random pairs.  
- **Cause:** the key maps too many characters onto the same frequent words. k covers k, ts and tɕ, so 桂, 之, 取, 知, 主, 足 all land on qokeey/okeey/qoky. The best "hits" are just qokeey qokeey repeats. The key is too coarse to tell compounds apart this way. A finer key (or one dialect only) would be needed.  

## 2. The Voynich's own compounds (C)  
The most attracted neighbour pairs (at least 6×, up to 62× above expected) are of two kinds.  
- **Split words: the second part is an ending standing alone.** o l (26×, written as one word ol 562×), s aiin (60, saiin 127), r aiin (25, raiin 64), or aiin (57, oraiin 34), d aiin (8, daiin 849), r ain (13), sar ain, or ain, cheo r (cheor 94), dair al (dairal 5), ar am (aram 11), l keedy, l keey. So aiin/ain/air/al/ar/am and free l can stand as separate units after a short word. This fits our reading of them as rhymes/syllables (ain uan, aiin ian, -l/-r = open + mark): the scribe sometimes leaves a gap inside a two-part word.  
- **Real word pairs, bound to one section:**  
  | pair | n | above expected | where |  
  |---|---|---|---|  
  | shey 󿐊󿐏󿐆󿐗 qokain 󿐝󿐔󿐢󿐐󿐀󿐁 | 17 | ×8.6 | baths 9, recipes 8 |  
  | qol chedy | 15 | ×8.1 | baths 11 |  
  | qokain chckhy | 11 | ×10.9 | baths 8 |  
  | sheedy qokeedy | 9 | ×13.8 | baths 6 |  
  | daiin cthor | 8 | ×8.6 | herbal only |  
  | otol chol | 7 | ×8.4 | herbal only |  
  | chol cthol | 6 | ×10.6 | herbal only |  
  | qotain chedy, qotal chedy, qotal shedy | 6–7 | ×8–9 | baths/recipes |  
  These are the candidates for fixed two-word terms. The bath ones pair a sh-/ch- word with a qo-k/t- word. The herbal ones pair ch-/d- words with benched cth- (aspirated tʰ).  
- (U) Next: give each real pair a dialect homonym table and look for two-character terms of baths (water, hot, wash) and herbals (root, leaf, taste) that fit.  

## Pairs as constraints on the eyeballed words (2026-12-23)  
Like Sudoku cells: two guesses should meet more often than chance where Chinese puts the words together. Observed vs expected by frequency:  
- 各一 "one of each": okal/qokal 󿐔󿐢󿐐󿐚 + ol/or 󿐔󿐚/󿐔󿐃: 14 vs 8.6, ×1.6, mild support  
- 天地: oteey/qoteey 󿐔󿐣󿐆󿐆󿐗 + oty/qoty 󿐔󿐣󿐗: 3 vs 1.0; the reverse order 0  
- 無毒 "not poisonous" (40× in the 本草): dor/dol/do + otol 󿐔󿐣󿐔󿐚: 0 vs 0.6, so not both  
- 紅花 safflower: chody/cheody + char 󿐌󿐏󿐐󿐃: 0 vs 0.4  
Small numbers; none is proof.  

## Neighbours beyond the joining rules, against Chinese judged the same way (2026-12-31)  
User's choice "Two-syllable words". Source: probes/pair_attraction.py --beyond-rules → pair_attraction_beyond_rules.out. The first words of all pairs are dealt again; a pair is bound when it comes at least 5 times and stands 4 deviations above that. Chinese: 黃帝內經 (same length) by its Cantonese sound, so homophones are merged.  

| kept fixed while dealing | Voynich: bound pairs (share of all joints) | Voynich, spelled loosely | Chinese by ear |  
|---|---|---|---|  
| section | 105 (2.8 %) | 119 (4.8 %) | 635 (25.0 %) |  
| + last sign and next opening | 10 (0.2 %) | 12 (0.5 %) | 376 (12.6 %) |  
| + next ending | 0 | 0 | 62 (1.5 %) |  

- (C) **Between spaces there are almost no fixed two-word terms.** Loosely = qo- o-, k t, ch sh, e ee, i ii alike. Merging these spellings does not bring them back.  
- (C) Most of the 105 are one word with a gap in it: s aiin 56, or aiin 54, o l 21, r aiin 22, r ain 13.  
- (C) qol chedy, qotal chedy, qotal shedy (section 2) are the joining rule -l → -edy, no terms.  
- (C) What stays: **shey qokain 󿐊󿐏󿐆󿐗 󿐝󿐔󿐢󿐐󿐀󿐁** 17 times, 6.5 expected, turned round 6. The words around it change every time (before it 17 times something else; after it chedy three times).  
- (C) Small: **qotchy qokchy** 󿐝󿐔󿐣󿐌󿐏󿐗 󿐝󿐔󿐢󿐌󿐏󿐗 5 (0.8), **otedy okedy** 󿐔󿐣󿐆󿐉󿐗 󿐔󿐢󿐆󿐉󿐗 5 (1.1): the same word with t and then with k (t_or_k.md).  
- (C) Not the fault of one book: beyond last sign and next opening 傷寒論 has 495 bound pairs (20.7 %), 本草 198 (19.7 %) though it is less than half as long. 黃帝內經 with its set phrases is the lowest.  
- (U) If the text is Chinese, its two-syllable words must stand inside one written word, or the spelling is so free that pairs do not come back.  

### Inside one word (2026-12-31, probes/piece_freedom.py --chinese → piece_freedom_chinese.out)  
Voynich words cut after l, r, y (front mark off), the halves against neighbouring syllables of Chinese books by ear, 2,431 pairs each, drawn at random.  

| | bound pairs, join kept | bound pairs, dealt freely |  
|---|---|---|  
| Voynich halves | 1 (0.2 %) | 11 (3.8 %) |  
| 黃帝內經 | 8 (2.1 %) | 16 (4.4 %) |  
| 傷寒論 | 13 (3.1 %) | 38 (11.3 %) |  
| 本草 | 31 (9.4 %) | 54 (25.5 %) |  

- (C) The halves do not bind either; what they have is mostly the joining rules (kal+y, kol+dy, ar+al).  
- The Chinese numbers are the least one would expect: they come from any neighbours, real two-syllable words bind more.  
- (U) So the way out "the pairs are inside the word" is closed for this cut. Left for plain Chinese: another cut, or a spelling so free that no pair looks the same twice.  

### How free must the spelling be? (2026-12-31, probes/pair_attraction.py --freedom → pair_attraction_freedom.out)  
Every word or syllable gets 1, 2, 3 … 12 spellings, picked by chance, the n-th used 1/n as often as the first. About 31,000 units each; last sign and next opening kept.  

| text | spellings | bound pairs | different words | bits | occur once |  
|---|---|---|---|---|---|  
| **Voynich** | | **10** | **7,058** | **10.2** | **68 %** |  
| 黃帝內經, syllables | 1 | 370 | 437 | 7.2 | 12 % |  
| | 12 | 34 | 3,247 | 10.2 | 25 % |  
| Latin syllables | 1 | 364 | 867 | 7.5 | 19 % |  
| | 12 | 18 | 4,562 | 10.5 | 39 % |  
| Bavarian syllables (Megenberg) | 1 | 285 | 2,868 | 8.7 | 46 % |  
| | 4 | 43 | 5,633 | 10.3 | 51 % |  
| Latin words (Bible) | 1 | 147 | 7,953 | 10.2 | 61 % |  
| | 2 | 47 | 10,032 | 10.9 | 67 % |  
| | 6 | 12 | 13,407 | 11.9 | 73 % |  
| Bavarian words (Megenberg) | 1 | 171 | 5,712 | 9.1 | 66 % |  
| | 3 | 34 | 8,027 | 10.3 | 68 % |  
| | 4 | 16 | 8,638 | 10.6 | 68 % |  

- (C) No language as it stands has so few pairs. The gap is not only a gap to Chinese.  
- (C) Syllables, Chinese or European, never reach the Voynich: with enough bits they still have too few different words, too few that occur once, and too many pairs.  
- (C) Closest is **Bavarian by whole words with three or four spellings each**: bits, different words and once-only words fit almost exactly, pairs 34 or 16 against 10.  
- Against it stands the inside of the word: the signs are far too easy to guess for letters of a European word (facts.md). So this fits only if a written word stands for a whole word by some code or number, not letter by letter. (U)  

### Every other cut inside the word (2026-12-31, probes/piece_freedom.py --cuts → piece_freedom_cuts.out)  
- (C) 14 places to cut, with and without the front mark, against made-up words with the same local sign rules: 0 to 16 bound pairs of halves, at most 3 % of the words (made-up 0 to 2). The most, after the first o 󿐔, are only o+l, sho+l, cho+l, qo+keedy.  
- So no cut gives halves that know each other. The word is a chain of signs, each tied to its neighbours only.  

### The ten pairs that are left, read line by line (2026-12-31)  
User's choice "Where the 10 pairs stand".  

| pair | places | what it is |  
|---|---|---|  
| qotchy qokchy 󿐝󿐔󿐣󿐌󿐏󿐗 󿐝󿐔󿐢󿐌󿐏󿐗 | 5 | the same word again, t → k |  
| otedy okedy 󿐔󿐣󿐆󿐉󿐗 󿐔󿐢󿐆󿐉󿐗 | 5 | the same word again, t → k; three times it goes on: okedy otedy okedy |  
| qokar okar 󿐝󿐔󿐢󿐐󿐃 󿐔󿐢󿐐󿐃 | 6 | the same word again, qo- → o-; f95r2.6 qokar okar qokar |  
| ol olaiin 󿐔󿐚 󿐔󿐚󿐐󿐀󿐀󿐁 | 6 | the word begins again and goes on |  
| ol oiin 󿐔󿐚 󿐔󿐀󿐀󿐁 | 5 | the same, with a changed sign |  
| chl l 󿐌󿐏󿐚 󿐚 | 5 | four of them on one page, f116r |  
| y cheey 󿐗 󿐌󿐏󿐆󿐆󿐗 | 7 | five at the line start: the front mark y- with a gap; four of these go on with a qo- word |  
| **shey qokain** 󿐊󿐏󿐆󿐗 󿐝󿐔󿐢󿐐󿐀󿐁 | 17 | two different words |  
| **okar chdy** 󿐔󿐢󿐐󿐃 󿐌󿐏󿐉󿐗 | 5 | two different words, twice in one line (f33v.6) |  
| **chey okaiin** 󿐌󿐏󿐆󿐗 󿐔󿐢󿐐󿐀󿐀󿐁 | 5 | two different words, on five different pages; the sister of shey qokain |  

- (C) Seven of ten are one word: said again with a change, begun again, or cut by a gap. Only three join two different words, and one or two of ten are expected by chance.  
- (C) So the few bound pairs are mostly changed copies. Over the whole text such copies are only a small surplus, see "The next word as a changed copy" below.  

### Lists, recipes, names and rule-made text (2026-12-31, probes/pair_attraction.py --lists → pair_attraction_lists.out)  
User's choice "Do lists have pairs?". Same test; beside each text five Voynich stretches with as many joints.  

| text | joints | bound pairs | Voynich, as long | different words, once |  
|---|---|---|---|---|  
| cookery book, 1460 | 22,817 | 217 | 4 to 8 | 2,247, 52 % |  
| cookery book, 16th c. | 30,076 | 189 | 8 | 4,417, 57 % |  
| recipes from many books, mixed spelling | 30,076 | 159 | 11 | 4,732, 58 % |  
| Latin Bible | 30,076 | 139 | 14 | 7,262, 62 % |  
| Caesar | 27,448 | 69 | 6 to 10 | 7,730, 61 % |  
| Macer, herbs in verse | 13,047 | 45 | 1 to 3 | 3,830, 56 % |  
| names and litanies, Liber Juratus | 5,066 | 10 | 0 to 2 | 3,774, 74 % |  
| **Timm, text made by a rule** | 9,632 | 12 | 0 to 4 | 2,082, 55 % |  
| invented names, Ars notoria | 1,239 | 0 | 0 | 1,180, 96 % |  

- (C) Nothing long enough to judge is as free as the Voynich. Recipes, the nearest kind of list, are far away; even many books in mixed spelling keep 159.  
- (C) Closest by ratio: Timm's copying rule and the magic names, both without meaning in the words. Timm's pairs are changed copies as well (cheedy eedy, chedy edy), like seven of the Voynich ten.  
- Too short to say anything: Ars notoria. Not on disk: a star table or any table of numbers.  

### Chinese by whole words (2026-12-31, probes/pair_attraction.py --whole-words → pair_attraction_whole_words.out)  
The syllables that form fixed pairs are written as one word (黃帝 woŋdai, 三陵 sanliŋ), once, twice or three times over, then spelled in several ways. 黃帝內經 by Cantonese ear:  

| | bound pairs | different words | bits a word | words that occur once |  
|---|---|---|---|---|  
| **Voynich** | 10 | 7,058 | 10.2 | **68 %** |  
| syllables | 387 | 437 | 7.2 | 12 % |  
| joined once, one spelling | 276 | 1,779 | 8.8 | 19 % |  
| joined once, 6 spellings | 11 | 5,877 | 10.9 | 41 % |  
| joined twice, 3 spellings | 12 | 6,091 | 11.0 | 38 % |  
| joined twice, 4 spellings | 4 | 7,078 | 11.3 | 43 % |  
| joined three times, 2 spellings | 6 | 5,472 | 10.9 | 32 % |  

傷寒論 and 本草 go the same way.  

- (C) Better than single syllables (twelve spellings, 34 pairs): whole words with three spellings are as free as the Voynich and nearly as rich in different words.  
- Mind the circle: the pairs were joined because they are pairs, so fewer of them must be left. Only the other columns are evidence.  
- (C) What does not fit: the Voynich has more words that occur once (68 against 38 to 43 %) and at the same time fewer bits, so a few very common words beside a great many single ones. An equal number of spellings for every word cannot give that; spelling that is fixed for common words and open for rare ones was not tried.  

### The next word as a changed copy (2026-12-31, probes/pair_attraction.py --changed-copies → pair_attraction_changed_copies.out)  
User's choice "Changed copies". Copy = the next word is the same but for one sign. Expected = any first word of the same page with the same last sign before the same opening, so joining rules and the page's lean are taken out.  

| next word | Voynich A | Voynich B | Timm's rule-made text | Chinese by ear (three books) |  
|---|---|---|---|---|  
| any one sign changed | 396 / 356 | 669 / 562 | 636 / 554 | 1.05, 1.05, 1.18 times |  
| **q 󿐝 put on or taken off** | 9 / 5 | **82 / 47** | 6 / 8 | |  
| o 󿐔 put on or taken off | 14 / 9 | 30 / 23 | 37 / 26 | |  
| k 󿐢 and t 󿐣 | 16 / 11 | 50 / 41 | 4 / 3 | |  
| l 󿐚 and r 󿐃 | 33 / 24 | 15 / 11 | 19 / 20 | |  
| ch 󿐌󿐏 and sh 󿐊󿐏 | 23 / 22 | 17 / 16 | 9 / 12 | |  
| the same word | 95 / 89 | 190 / 149 | 98 / 125 | 0.80 to 0.95 times |  

- (C) Changed copies are real but few: some 150 more than expected in 30,000 joints, one joint in 200. They do not carry the text.  
- (C) **One change stands out: q.** In Currier B a word comes again with or without its q 1.75 times as often as expected, also after the rule "qo- follows -y" is taken out: qokeey okeey 7, okeey qokeey 6, okeedy qokeedy 7, okedy qokedy 6, qokar okar 6, qokain okain 5. Put on 40 times, taken off 42: no order. Two or more words apart the effect is nearly gone (1.16 to 1.27).  
- (C) So q changes nothing that would hinder saying the same word again; it looks like a mark on the word, not a part of it. (Condition: that such neighbours are one word.)  
- k and t shrink to 66 against 53 once the joining rules are held (t_or_k.md had 72 against 51 in stirred lines).  
- The same word twice is above chance in B at every distance from 1 to 4 (1.20 to 1.27): a lean of the line, not a doubling. Chinese by ear does not show this.  
- Timm's rule does not show the q effect; there d, ch and o fall off the front (286 against 201), hardly ever put on.  

### Numbers written out (2026-12-31, probes/pair_attraction.py --numbers → pair_attraction_numbers.out)  
User's choice "Numbers as text". The planet table is reckoned, not a copy of an old one: mean places of the seven planets, day after day. About 30,000 joints each.  

| text | bound pairs | different words | bits a word | words that occur once |  
|---|---|---|---|---|  
| **Voynich** | 10 to 15 | 7,058 | 10.2 | **68 %** |  
| planet table, sign, degree and minute apart, Italian / German / Chinese by ear | 113 / 49 / 133 | 60 | 5.4 | 0 % |  
| the same, Latin number words | 61 | 32 | 4.5 | 0 % |  
| the same, Chinese syllables | 3 | 10 | 3.0 | 0 % |  
| planet table, the whole place as one number up to 9,999, one word | 0 | 9,537 | 13.0 | 14 % |  
| numbers up to 9,999 drawn at random, small ones commoner, one word | 2 | 5,837 | 9.3 | 48 % |  

- (C) Small numbers cannot be the text: far too few different words, and in a table they even form pairs, because the planets come back to the same steps.  
- (C) Large numbers, each written as one word, are as free as the Voynich and have about as many different words. For the drawn numbers the freedom is no finding, chance has no pairs.  
- (C) What is missing are the many words that occur once (48 against 68 %), as with Chinese by whole words.  
- The Voynich's own count moves between 10 and 15 with the dealing, since several pairs lie just at the limit (or aiin 54 against 35).  
- Older measures of spelled numbers (h2, length, start and end): spelled_numbers.md.  

### The magic names closer (2026-12-31, probes/litany_twins.py --shape → litany_twins_shape.out)  
User's choice "Magic names closer". About 5,000 words each (Ars notoria 1,200). Benches ch, sh, cth … count as one sign.  

| text | signs a word | h2 | 12 commonest endings (last two signs) | link ending → next first sign / stirred | same word next |  
|---|---|---|---|---|---|  
| **Voynich A / B** | 3.9 / 4.4 | **2.29 / 2.12** | **74 / 83 %** | **0.20 / 0.07, 0.28 / 0.05** | **1.0 / 1.1 %** |  
| names, Liber Juratus | 7.5 | 3.34 | 59 % | 0.16 / 0.11 | 0 |  
| invented prayers, Ars notoria | 7.8 | 2.94 | 69 % | 0.19 / 0.16 | 0 |  
| Latin herbal, Macer | 5.8 | 3.28 | 54 % | 0.21 / 0.04 | 0 |  
| Latin Bible | 5.4 | 3.27 | 58 % | 0.09 / 0.05 | 0 |  
| Timm, made by a rule | 4.3 | 2.06 | 93 % | 0.04 / 0.03 | 1.0 % |  

- (C) The names are free between words like the Voynich, but inside they are Latin: long, hard to guess, many endings. They never say a name twice in a row. As a model weakened again (first: likeness fades along the row, ping_pong.md).  
- (C) Timm's rule gives the easy inside, the short words and the doubled words, but not the link from an ending to the next word.  
- (C) So no text here has all three at once: easy inside, free pairs, and a strong link across the space.  

### Common words steady, rare words freely spelled (2026-12-31, probes/pair_attraction.py --rare-free → pair_attraction_rare_free.out)  
User's choice. Chinese by whole words (joined twice), the commonest words always written alike, every other word in many ways.  

| | bound pairs | different words | bits a word | occur once | share of the 100 commonest |  
|---|---|---|---|---|---|  
| **Voynich** | 10 | 7,058 | 10.2 | 68 % | 45 % |  
| 黃帝內經, 300 steady words, 6 spellings for the rest | 50 | 7,206 | 10.2 | 57 % | 45 % |  
| the same, 12 spellings | 50 | 8,609 | 10.3 | **69 %** | 45 % |  
| 黃帝內經, 100 steady, 12 spellings | 37 | 10,233 | 10.9 | 63 % | 45 % |  
| 傷寒論 (18,700 joints only), 100 steady, 25 spellings | 20 | 7,258 | 10.7 | 69 % | 45 % |  

- (C) **All word counts of the Voynich can be had from a Chinese medical book this way**: different words, bits, single words and the weight of the common words.  
- (C) What stays too high are the fixed pairs, 50 against 10: they sit between the steady common words (hojyu keibaakjyut, 35 times against 8). The Voynich's common words are as free as its rare ones.  
- Two numbers were chosen freely here (how many steady words, how many spellings), so the fit of the counts alone is weak evidence.  

### Is q only a mark? (2026-12-31, probes/pair_attraction.py --merged → pair_attraction_merged.out)  
User's choice. q 󿐝 taken off everywhere (5,319 words), beside other first signs taken off as controls.  

| | different words | bound pairs | link ending → next first sign | page habit | same word next, found / expected |  
|---|---|---|---|---|---|  
| as written | 7,058 | 11 | 0.201 | 0.146 | 282 / 218 (1.29) |  
| **q off** | 6,614 | 15 | 0.155 | 0.143 | 373 / 265 (**1.41**) |  
| o- off | 6,448 | 8 | 0.155 | 0.145 | 324 / 244 (1.33) |  
| d- off | 6,734 | 10 | 0.156 | 0.140 | 314 / 260 (1.21) |  
| y- off | 6,730 | 10 | 0.191 | 0.142 | 297 / 226 (1.31) |  
| ch- off | 6,618 | 6 | 0.190 | 0.136 | 329 / 243 (1.35) |  
| t read as k | 6,384 | 13 | 0.200 | 0.153 | 353 / 255 (1.38) |  
| q off and t read as k | 5,996 | 16 | 0.154 | 0.149 | 497 / 329 (**1.51**) |  

- (C) Doubled words gain a little more by taking q off than by taking off another sign, most of all together with t = k. Pairs and page habit do not get clearer.  
- (C) So q as a mere mark is possible, not shown. A quarter of the link between words goes with it, as with o- or d-.  

### What are the words that occur once? (2026-12-31, probes/pair_attraction.py --singles → pair_attraction_singles.out)  
User's choice. Common = the 500 commonest words, or for "one sign changed" words that occur ten times or more. Made up = new words from the text's own rules for which sign follows which two.  

| | number | one sign changed | two common words together | both possible | new |  
|---|---|---|---|---|---|  
| **Voynich** | 4,805 | 23 % | 15 % | 18 % | **44 %** |  
| made up by the Voynich's sign rules | 4,805 | 18 % | 17 % | 11 % | 53 % |  
| 黃帝內經 by ear, whole words | 328 | 20 % | 59 % | 9 % | **12 %** |  
| made up by its sign rules | 328 | 14 % | 27 % | 23 % | 36 % |  
| 傷寒論 / 本草 by ear, whole words | 98 / 94 | 46 / 60 % | 46 / 32 % | 7 / 7 % | 1 / 1 % |  

- (C) **A rare Voynich word is mostly a common one changed or joined**: lkeshdy, okchop, cphoaiin (one sign changed), otarokar, tolkol, dolsheey (put together).  
- (C) Chinese by whole words leans the same way: its rare words are built from common syllables, more than made-up words are (88 against 64 %; Voynich 56 against 47 %). Condition: Chinese syllables are few and the words were joined by us, so its share must be high.  

| where | words | occur once |  
|---|---|---|  
| first word of a paragraph | 717 | 49 % |  
| rest of the first line | 6,127 | 21 % |  
| first word of a later line | 3,358 | 17 % |  
| last word of a later line | 3,347 | 22 % |  
| **inside a later line** | 21,381 | **9 %** |  

- (C) Six of ten once-only words stand in first lines or at a line's edge, where only four of ten words stand. The stock of words inside the lines is much smaller than 7,058 suggests.  

### Only the inside of the lines (2026-12-31, probes/pair_attraction.py --inside → pair_attraction_inside.out)  
User's choice. Left out: first lines of paragraphs, the first and the last word of every line. 21,381 words remain.  

| 21,381 words each | different words | bits a word | occur once | the 100 commonest | words that make 80 % | bound pairs |  
|---|---|---|---|---|---|---|  
| whole Voynich, a sample | 5,019 | 10.1 | 68 % | 45 % | 1,162 | |  
| first lines and edges (13,575) | 4,818 | 10.7 | 72 % | 35 % | 2,103 | 1 |  
| **inside the lines** | 3,715 | 9.4 | 64 % | 53 % | **596** | 4 |  
| the same, loosely spelled (k t, ch sh, e ee, qo- o- alike) | 2,484 | 8.1 | 62 % | 70 % | 215 | 5 |  
| Chinese syllables by ear | 402, 411 | 7.2, 7.3 | 11, 10 % | 81, 80 % | 97, 101 | 238, 314 |  
| Chinese words, joined once | 1,556, 1,016 | 8.8, 8.6 | 27, 10 % | 55, 55 % | 331, 291 | 174, 219 |  
| Chinese words, joined twice | 2,465, 1,408 | 9.6, 9.2 | 30, 10 % | 45, 45 % | 674, 482 | 80, 80 |  

(黃帝內經, 傷寒論; 本草 is shorter, see the .out)  

- (C) The calm core has the size of a stock of **Chinese words of one to four syllables**, not of single syllables: bits, the weight of the 100 commonest and the 600 words that make 80 % all lie between "joined once" and "joined twice".  
- (C) Not solved by the core: words that occur once (64 %) and the missing pairs (4).  

### Why are the common words free? (2026-12-31, probes/pair_attraction.py --common → pair_attraction_common.out)  
User's choice. The 100 commonest words inside the lines among themselves, every ordered pair expected five times or more. Spread = how far found and expected lie apart; 1 = pure chance.  

| | nothing kept | joining rules kept | pairs judged |  
|---|---|---|---|  
| **Voynich** | 4.9 | **1.2** | 93 |  
| **Voynich, Currier B alone** | 6.0 | **1.1** | 69 |  
| 黃帝內經, syllables / joined once / joined twice | 11.7 / 6.2 / 5.1 | 6.9 / 4.2 / 2.6 | 512 / 113 / 39 |  
| 傷寒論, the same | 23.5 / 6.6 / 6.6 | 8.8 / 9.3 / 3.2 | 457 / 117 / 35 |  
| 本草, syllables / joined once | 127 / 5.0 | 12.8 / 14.0 | 246 / 45 |  

- (C) **At first sight the common words do seek and avoid each other, as strongly as Chinese words**: chedy qokain 18 (6 expected), ol chedy 22 (10), but ol qokain 0 (6), chedy aiin 0 (6).  
- (C) **The last sign and the next opening explain all of it.** With these two held, hardly more than chance is left. In Chinese it stays far above chance: zi ji 0 (18 expected) in 傷寒論, whatever the sounds.  
- (C) So in the Voynich the word itself does not matter for what follows, only its last sign. A common word there has no company of its own, as a real word or syllable has.  
- What is left at the top: shey qokain 13 (6), or aiin 41 (28), aiin okal 10 (5), chedy qokeey 18 (11).  
- Way out for a real text: one Voynich spelling stands for many different words, so that their company evens out. Chinese by ear already joins all homonyms of a syllable and still keeps 7.  

### The word after next, and further on (2026-12-31, probes/pair_attraction.py --distant → pair_attraction_distant.out)  
User's choice "Two words further on". The 100 commonest words, every ordered pair in a line, expected from the words of the same page. Spread 1 = chance; in brackets the same page with its words dealt again.  

| words apart | 1 | 2 | 3 | 4 |  
|---|---|---|---|---|  
| **Voynich B** | 10.2 (0.9) | **1.0 (1.0)** | **1.0 (0.9)** | 0.6 (0.7) |  
| Voynich A (few pairs) | 2.9 (0.7) | 0.6 (0.4) | 0.4 (0.3) | 0.8 (0.1) |  
| 黃帝內經, syllables | 24.3 (0.9) | 7.7 (1.1) | 3.4 (0.9) | 2.3 (1.1) |  
| 黃帝內經, words joined once / twice | 7.0 / 4.6 | 2.9 / 3.3 | 1.6 / 2.0 | 1.3 / 1.3 |  
| 傷寒論, words joined once / twice | 5.2 / 5.7 | 5.5 / 2.9 | 2.5 / 0.7 | 2.4 / 0.9 |  

- (C) **From the second word on nothing is left in the Voynich, not a trace.** Chinese keeps its order over two words at least (by ear kei … jyut 120 times where 13 are expected, so … wai 60 where 13 are).  
- (C) With the joining rules held, the next word is at chance too (see above). So the order of the common words inside a line tells nothing except which ending meets which opening.  

### Which common words share pages (2026-12-31, probes/pair_attraction.py --pages → pair_attraction_pages.out)  
User's choice "Words on the same page". Clumping: how unevenly a word is spread over the pages of its section; 1 = evenly. Kept = the page's own share of endings (and openings) is taken as given.  

| | as it stands | ending kept | ending and opening kept | by chance |  
|---|---|---|---|---|  
| Voynich A | 1.58 | 1.30 | 1.10 | 0.9 |  
| **Voynich B** | 1.83 | 1.41 | **1.25** | 0.9 |  
| 黃帝內經, words joined once | 2.34 | 2.06 | 1.81 | 0.9 |  
| 傷寒論, words joined once | 1.94 | 1.72 | 1.56 | 0.95 |  
| 本草, words joined once | 1.43 | 1.43 | 1.31 | 0.9 |  

- (C) **The page does tell something, unlike the order.** In B a part stays when the page's endings and openings are given; it is about as much as in 本草, less than in the other two books.  
- What gathers most in B: qokeey 27 times on f103r, qokain 26 on f80r and 24 on f111v, qokaiin 13 on f77r, okedy 16 on f108r and 14 on f84v, qol 12 on f75v and f78v.  
- (C) But the words that go together are **alike in form**: okedy okeedy, okedy qokey, shedy shey, qokedy qokey, qokeedy qokeey. In 黃帝內經 they belong together by meaning: 陰 陽 (jam joeŋ), 寒 熱 (hon jit), 岐伯 曰 (keibaak jyut). A subject would do the second; the first looks like a habit of the page (page_habit.md).  

### Reading down and in other orders (2026-12-31, probes/pair_attraction.py --down → pair_attraction_down.out)  
User's choice "Read down the page". Common words compared at every distance from 2 to 60 words, and with the word at the same place in the lines below.  
- (C) **No other reading order shows up.** Voynich B stays at 0.5 to 1.6 at all distances, dealt pages at 0.5 to 1.3. Same place in the lines below: 0.8 to 1.4, once 1.8 six lines down.  
- Chinese by ear keeps traces up to about 20 words on.  
- (C, 2027-01-01) The same with a count that free spelling cannot blur, over all words (probes/piece_freedom.py --orders → piece_freedom_orders.out; same two words again, found / chance on the page): Voynich next word 2.19, every other distance up to 30 words 0.96 to 1.09, lines below 0.96 to 1.12. Tang poems: next word 2.11, others 1.00 to 1.10; written in columns, the 2.11 shows up at once in the line below. So the Voynich is not written in columns. Every other line backwards would give 1.44 at the next word and every second word first 1.24 to 1.35 at four and five words on; the Voynich shows no such second peak.  

### One sign per word (2026-12-31, probes/pair_attraction.py --one-sign → pair_attraction_one_sign.out)  
User's choice. Does one part of each word form its own row? Thousandths of a bit above the same line in other orders.  

| | next word | two on | three on |  
|---|---|---|---|  
| Voynich B, first sign | 58 | 10 | 0 |  
| Voynich B, ending | 44 | 6 | 0 |  
| Voynich B, a 󿐐 or o 󿐔 | 10 | 5 | 1 |  
| Voynich B, ch 󿐌󿐏 or sh 󿐊󿐏 | 2 | 4 | 3 |  
| 黃帝內經 by ear, rime | 171 | 55 | 28 |  
| 黃帝內經 by ear, first consonant | 33 | 12 | 7 |  

- (C) **No part is a running row of letters.** A small trace lasts two words, then it is gone; only ch or sh keeps a little.  

### A word as a code number of up to three digits (2026-12-31, probes/pair_attraction.py --places → pair_attraction_places.out)  
User's question: is there a reason to say that a word is 1, 2 or 3 digits? One digit = 3.3 bits.  

| | bits | digits' worth |  
|---|---|---|  
| all words | 10.2 | 3.1 |  
| inside the lines | 9.4 | 2.8 |  
| inside, loosely spelled | 8.1 | 2.5 |  

| place, inside the lines | digits' worth | values that cover 95 % | digit place |  
|---|---|---|---|  
| front mark (none, o, qo, y) | 0.4 | 3 | 1.0, 10 |  
| middle | 1.7 | 385 | 1.0, 10 |  
| ending | 1.3 | 17 | 1.0, 10 |  

- (C) The size fits three digits; that is an upper limit and says nothing about how it is written.  
- (C) The three places are not three equal digits. Front and ending are free of each other as in a code (0.08 bits), front and middle (0.56) and middle and ending (1.28; 0.42 by chance) are not.  
- Agrees with "One decimal digit per word slot" in weakened_ideas.md, which cut the word finer.  
