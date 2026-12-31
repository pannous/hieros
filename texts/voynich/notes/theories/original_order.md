# Original leaf order (order without binding)  
State 2026-12-21. Web sources checked this day; own tests: probes/bifolio_order.py. Physical traces: manuscript.md → Binding order.  

Pages per sheet (bifolio table): binding.md → Bifolios.  
Viewer: local clone of Voynich Viewer (github.com/writtenbyalina/voynichviewer; no licence → local use only) in texts/voynich/voynichviewer (git-ignored), branch local-annotations: our order "uruk" and our sheet notes (source UE) in data/orders.json; served by `python3 -m http.server 8408` there, open http://127.0.0.1:8408/#read/uruk/f57v  

## Known (physical)  
- Unit of writing = the bifolio: 50 of 52 surviving bifolios are in one hand and one Currier language; mixed only 57|66 (hands 1 + 5; perhaps not originally conjoint, Davis) and 85|86 Rosettes (hands 2 + 4) — probe §0/§1 agrees  
- Quires 4–7 interleave herbal A (hand 1) and herbal B (hand 2/5) bifolios: Q4 26|31, Q5 33|40 34|39, Q6 41|48 43|46, Q7 50|55 are B → the herbal stacks of two scribes were merged  
- The current order predates both numberings: quire marks (15th c., Davis 2026: added at binding) and the 17th-c. foliation both run through the present order and count the lost leaves  
- The spill stain in the upper margin came before the disorder (f32v stain much smaller than the facing f33r); the foliation is written over it  
- Q9 (f67/f68) sewn through the wrong fold: mark on f67r1, unsewn knife cuts in the other crease, "67" rewritten  
- f78v → f81r: one drawing crosses the gutter of a single bifolio that now has 79|80 inside it → 78|81 was the centre of its quire  
- 14 leaves lost: f12, f74 (stubs), Q8 centre f59–64, Q16 (f91–92), Q18 (f97–98), Q20 centre f109–110; 12 of 14 gone before the present binding (Zandbergen)  
- Cover: 18th–19th c. limp goatskin; wormholes in the outer leaves imply earlier wooden boards; sewing supports possibly 15th c.  
- Inside one hand too: the two leaves of a sheet share their spelling habit (stars < 1 in 1,000, baths 4 in 1,000), even 103|116, the outermost sheet. So the sheet was the piece of writing, not the quire: page_habit.md  

## Disputed facts  
- Bound once or twice? Davis & Layfield 2026 (conservator Zyats): one sewing only, so the 15th-c. first binding was itself the mis-binding. Davis 2025 blog and Zandbergen: bound, disbound, painted, rebound in the same order  
- Painted before or after the disorder? Paint offsets fit the current binding (33v|40r blue, 58v|65r green, 76v|83r arm, 10v|15r stain: Davis & Layfield; Zandbergen) → painting after the disorder; older claims of offsets on pages not facing now (f84v↔f78r, Pelling) are not confirmed  
- Wormholes (Dulov): 104|115, 105|114 and the Q9 parchment were wormed before entering their quires  

## Plausible (reconstructions)  
- **Q13 nesting** f76 f77 f79 f84 f78 | f81 f75 f80 f82 f83 (Pelling 2006, from pictures), i.e. bifolios 76|83 · 77|82 · 79|80 · 75|84 · 78|81. Davis & Layfield's LSA ranks it 2nd (+7.1 %) and prefer it (76r opens with an enlarged initial); their best is 77|82 · 78|81 · 75|84 · 76|83 · 79|80 (+12.1 %). Our probe: mutual nearest bifolios 75|84 ~ 78|81 and 76|83 ~ 77|82 — both adjacent in Pelling's order, only one in their best (weak alone: ≈ 1 in 5 by chance)  
- Q13 as two booklets: medical 76 80 77 82 79 83, baths 84 78 | 81 75 (Claston 2009)  
- Pharma: Q19 (f99–102) before Q15 (f88/89) by the jar drawings (Zandbergen, Pelling)  
- Q20 = two sub-quires by vellum colour (105|114 104|115 107|112 108|111 / 103|116 106|113); Davis & Layfield best 105|114 · 104|115 · 106|113 · 107|112 · 108|111 · 103|116, opening on 105r's enlarged glyph  
- Q8: original nesting 65 66 57 58 with the rosette foldout inserted later (Pelling 2022, speculative)  
- Herbal: vellum flaws suggest f35 f36 f9 f10 | f15 f16 f37 f38 (Pelling); our probe: herbal A vocabulary drifts with the current QUIRE order (p 0.015) but not with the order inside quires (p 0.13) → quires roughly kept their content, leaves inside were shuffled; herbal B shows no drift at all  
- Zodiac: March start on Pisces holds only if f70–f73 kept their order; f74 (lost) followed Sagittarius  
- Restacked by someone who could not read it (Zandbergen, Davis) vs reshuffled by the author (Claston)  

## Unknown  
- the order of the herbal quires 1–8 (Davis & Layfield: inconclusive, perhaps no single correct sequence)  
- the position of the sections relative to each other (herbal first? bio next to zodiac?) and of the Rosettes foldout  
- why Q9 was folded the wrong way; when Q16/Q18 were removed; the original leaf count  
- whether bifolios were also flipped (Pelling: f84/f78 yes; Davis: extremely unlikely)  
- untested: parchment DNA/thickness matching, text offsets under multispectral imaging (probably invisible)  

## Order of the sheets by their spelling (user's choice "Order of the sheets", 2026-12-30, probes/page_habit.py)  
All sign choices of each sheet; the shortest way from sheet to sheet, all orders tried. The way has no direction: either end may be the first sheet.  
- (C) **Stars: 103|116 – 108|111 – 107|112 – 106|113 – 105|114 – 104|115.** The habit drifts, it does not jump about: 19.6 long, stirred at least 24.1 on average, none of 300 as short. The order of Davis & Layfield, read backwards, is place 2 of 360; it differs only in 104 and 105. The bound book is place 56.  
- (C) Baths: 75|84 – 78|81 – 76|83 – 77|82 – 79|80, 17.6 long, 2 in 100 stirred as short. Pelling's order (from the pictures) is place 4 of 60, Davis & Layfield 25, the bound book 36.  
- Along the star order: -ain of all -ain/-aiin 65, 56, 33, 22, 15, 33 %; ch of all ch/sh 53, 71, 82, 73, 85, 83 %; chedy of all chedy/cheody 97, 96, 90, 81, 86, 84 %.  
- Davis & Layfield used the words of the pages, we the choices inside the words, but it is the same text: two methods, not two witnesses. Pelling's order from the pictures is a second witness.  

### One line through the book (user's choice "Which sheet came first", 2026-12-30)  
Baths, stars, herbal and pharma pages by their leans; shortest way, both ends free:  
**herbal A – pharma A – herbal B – stars 106/113 – 104/115 – 105/114 – 107/112 – 108/111 – 103/116 – baths 79/80 – 75/84 – 78/81 – 76/83 – 77/82**  
- (C) Nothing told the search which pages belong together, and still the stars and the baths come out as two unbroken stretches (93 of 100 times when the words are drawn again).  
- (C) They meet at **103/116 and 79/80** (92 of 100). These two sheets are as close (0.78) as neighbours inside one quire, and of all bath sheets 79/80 is the one nearest to the stars.  
- (C) The other end of the stars, 106/113, lies nearest to herbal B (1.00; 103/116 1.61).  
- Shaky: the order of 104, 105, 106, and which bath sheet follows 79/80.  
- (U) If the herbal pages came first, the stars were written before the baths: 104–106 first, 103/116 last, then 79/80. If the baths came first, all runs backwards. The spelling alone gives no direction.  
- Known before: others too put the parts in the row herbal A, herbal B, stars, baths by their words (from memory, source not looked up). New is the single sheets at the joint.  
- Odd: stars and baths are given to two different hands (3 and 2, Davis), yet the drift goes on from one to the other.  

### The other Currier B sheets on this line (night shift 2026-12-30, probes/page_habit.py --sheets → page_habit_sheets.out)  
Which sheet of baths or stars has the most similar spelling, and how often it stays the nearest when the words are drawn again:  
| sheet | nearest | how often | distance |  
|---|---|---|---|  
| **f76r, the text page that opens the baths** | **stars 103/116** | 64 % | **0.66** |  
| **rosettes sheet, text pages** f85r1, f86v5, f86v6 | **stars 106/113** | 90 % | 0.72 |  
| rosettes sheet, pages with drawings | stars 106/113 | 59 % | 0.86 |  
| herbal 26/31 | stars 106/113 | 66 % | 1.09 |  
| herbal 34/39 | stars 106/113 | 62 % | 1.17 |  
| herbal 50/55 | stars 107/112 | 54 % | 1.15 |  
| herbal 33/40 | stars 106/113, 107/112 | 38, 36 % | 1.32 |  
| herbal 57/66 | stars 106/113 | 94 % | 1.45 |  
| **herbal 41/48** (hand 5) | **baths 78/81** | 80 % | 0.81 |  
| herbal 43/46 | stars 106/113, baths 78/81 | 38, 34 % | 1.13, 1.10 |  
| herbal 94/95 (hand 3) | baths 78/81, stars 106/113 | 40, 26 % | 0.95 |  
| f66r (hand 5) | baths 76/83 | 58 % | 1.52 |  

- (C) **f76r lies in the region of the joint:** it is as near to the star sheet 103/116 (hand 3) as to the bath sheets of its own hand 2. Which is nearest depends on how the other pages are grouped: 103/116 0.66 before 79/80 0.82, or 103/116 and 75/84 both 0.80.  
- (C) The rosettes sheet belongs with the stars 106/113, the other end.  
- (C) **Herbal B is no single step of the line.** Five sheets lie near the stars 106/113 and 107/112, three (41/48, 43/46, 94/95) near the baths 78/81 as well. "Herbal B" as one point was an average.  
- (U) So the line is a likeness, not a proved order in time: herbal sheets may have been written at different times beside the stars and the baths.  
- Against sheets as one piece: f76r is nearest to 103/116, but the rest of its own sheet (f76v, f83) is 1.14 to 1.31 away from it, farther than five other sheets.  

### 103/116 and 79/80 side by side (user's choice, 2026-12-31, probes/page_habit.py --joint → page_habit_joint.out)  
- (C) **No common wording in general.** Of all pairs of a star sheet and a bath sheet these two share runs of three words neither more nor less than others (2.0 times chance; all pairs 1.4 to 2.5), and single words rather less (62 per 100; 103/116 with the other baths 68 to 75). No line runs on from one to the other. The longest run in both is five words: f103r.20 shckhy qokaiin shey qokaiin shedy, f80r.30 chcthy qokain shedy okaiin shey.  
- (C) **But the water frame of the baths is on 103/116, and almost only there among the stars.** Frame: shey 󿐊󿐏󿐆󿐗 (or chedy, olshedy …) + qokain 󿐝󿐔󿐢󿐐󿐀󿐁 (or another ok-, ot- word with a) + chckhy 󿐌󿐏󿐌󿐢󿐏󿐗 (or shckhy, chcthy …).  

| sheet | words | frame | expected in stirred lines | chckhy words per 1,000 |  
|---|---|---|---|---|  
| **stars 103/116** | 1,538 | **6** | 1.1 | **37** |  
| stars 108/111 | 2,264 | 1 | 0.6 | 23 |  
| stars 107/112, 106/113, 105/114 | 5,281 | 0 | 0.2 | 11, 8, 2 |  
| stars 104/115 | 1,792 | 1 | 0.0 | 6 |  
| baths 79/80 | 1,549 | 5 | 1.4 | 38 |  
| baths 75/84, 76/83, 77/82, 78/81 | 4,699 | 12 | 2.1 | 30, 31, 20, 21 |  

- (C) The chckhy words fall along the star order, step by step: 37, 23, 11, 8, 2, 6. The baths have 20 to 38. That is a second sign, by a word and not by a spelling, that 103/116 is the end of the stars next to the baths. It comes from the same text, so it is no independent witness.  
- Caution: the frame was known from the baths before, but its loose form was set while looking at these sheets.  
- (C) The older list of the frame (notes/water_frame.md, made 2026-12-30 with other rules, before this question) says the same: 6 of its 8 star lines are on 103/116, which holds 14 % of the star words.  
- The six places: f103r.22 shedy qotar chcthy · f103r.25 shey qokain chckhey · f103v.34 shey qokaiin checkhy · f116r.30 shey qokain chcthy · f116r.34 qolchey okaiin shckhy · f116r.40 shey qokain shckhy.  
- (U) So the last star pages may speak of the same treatment as the baths.  

### Other bath words on 103/116 (user's choice, 2026-12-31, same probe)  
Bath words = at least 1.7 times as common in the baths as on the other five star sheets, spellings joined (e/ee, k/t, ch/sh, l/r, ain/aiin, q-), so a likeness in spelling hardly counts. How common they are on each star sheet, against the other five:  
| 103/116 | 108/111 | 107/112 | 106/113 | 105/114 | 104/115 |  
|---|---|---|---|---|---|  
| **1.87** | 1.03 | 1.11 | 1.03 | 0.86 | 0.91 |  

- (C) Without the chckhy words still 1.73. So the water frame is not alone: 103/116 shares part of the bath vocabulary, and it is a jump, not a slow drift: the next sheet, 108/111, has nothing of it.  
- Shared (per 1,000: 103/116, baths, other stars): chedy/shey words 113, 112, 64 · chckhy 27, 15, 5 · lchedy, lshey 23, 22, 9 · qoky, oty 18, 18, 6 · oly, aly 6, 8, 1 · olshedy, olchey 7, 16, 3.  
- Not shared: dal/dar/dol 9, 25, 7 · olkeedy 4, 13, 6 · olkain 1, 6, 3 · dy 1, 8, 1 · solchedy, oldy, olky 0 against 2 to 3 in the baths.  
- (U) A shared subject would bring names of things; what is shared are the commonest word families. So it may be the same way of writing rather than the same treatment.  

### Whole sheet or some paragraphs? And the bath words that are missing (user's choices, 2026-12-31)  
- (C) **The whole sheet.** Bath words against the star pages outside it: f103r 1.73, f103v 1.99, f116r 1.91; the other twenty pages 0.63 to 1.45 (highest f111v), the baths 2.40. 36 of 38 paragraphs of f103 and f116 are above 1. No group of paragraphs stands out.  
- (U) A subject would come and go with the recipes. So this is a way of writing, held through a whole sheet, and not a treatment described there.  
- (C) **dal, dar, dol, dy are no bath words.** They are as common in the herbal and pharma pages (23 to 31, dy 6 to 13 in 1,000) as in the baths (25, 8); only the star pages lack them (8, 1). So the stars avoid d- words, 103/116 included.  
- (C) **Real bath words, rare everywhere else:** sol, sar, sal, sor 󿐊󿐔󿐚 󿐊󿐐󿐃 󿐊󿐐󿐚 󿐊󿐔󿐃 14 in 1,000 (elsewhere 3 to 8), olkeedy 󿐔󿐚󿐢󿐆󿐆󿐉󿐗 13 (0 to 7), olkain 󿐔󿐚󿐢󿐐󿐀󿐁 6 (0 to 3), solchedy 󿐊󿐔󿐚󿐌󿐏󿐆󿐉󿐗 3 (0 to 1). They are the ones 103/116 does not share. (Taken back below: spellings with ol.) sol is one of the candidates for 水 "water" in f75r_page.md, which this fits; the olk- words are in ol_bathe.md.  

### The "real bath words" are spellings (user's choices, 2026-12-31; page_habit_joint.out, last table)  
- (C) **olkain, olkeedy = lkain, lkeedy.** Per 1,000 words the baths have olk- 16 to 39 and lk- 4 to 7, the stars olk- 5 to 19 and lk- 14 to 43. Together the same: baths 23 to 46, stars 27 to 54. Word by word: -kain 37 olk and 9 lk in the baths, 20 and 68 in the stars; -key, -kedy 71 and 10, 47 and 97. The baths write o before l where the stars leave it out.  
- (C) **sol is mostly s + ol.** 23 of 37 sol in the baths open a line, bare ol opens one only 5 times in 222. It is the known s- put before the first word of a line. Later in the line sol, sar, sal, sor have 5.9 per 1,000, hardly more than the herbal A and pharma pages (4). So sol as 水 "water" is weakened.  
- (U) So all words that seemed to belong to the baths contain ol: ol, qol, sol, olk-, solchedy. It is one habit, not five words.  
- **The stars avoid only the short d- words.** dal, dar, dol, dor 4 to 15 against 12 to 39 in the baths, dy 1 against 2 to 13. daiin, dain, dair are as common as in the baths (11 to 33, 12 to 27).  
- (C) The stars have al and ar instead (18 to 32, baths 4 to 7), which looks like the same word without d. But they stand in different places: dal and dar mostly after -y, al and ar after -r and -n. And star pages with fewer dal do not have more al (correlation 0.08). So not shown. Joined forms (chedal, chedar) do not make up for it either.  

### The paragraphs with the frame, by eye, and the third word (user's choices, 2026-12-31; probes/gallows_frames.py --words)  
- (C) On both sheets the frame stands inside runs of lines that nearly all have a chckhy word: f116r.40–44 qokain shckhy · qokchy chckhy · qokain sheckhy · teey chcphy · qokain shckhy; f80r.41–44 shedy checkhy · qokain checthy · qokar checkhy · qokain shckhy. Nearest to each other: f116r.42 **qokain sheckhy qokain** and f80r.42 **qokain checthy qokain**.  
- (C) By eye they seemed to come once in a line, as a step or a dose would. Counted, they do not: lines with 0, 1, 2 of them 1497, 290, 36, by chance 1500, 285, 39.  
- (C) What stands before chckhy (380 places in stars and baths): qokain, okain 79 times, 3.7 times chance; dain 2.7, sain 2.8, olkain 3.3 times. So it follows the ending -ain, not the word qokain. After it nothing stands out (okal 2.8, oky 2.3 times).  
- (U) So chckhy is not tied to "pour" by meaning. No new Chinese word for it comes out of this; 去 and 氣 stay weakened.  

## Own negative  
- Davis & Layfield's "inner faces of a bifolio are closest" is not reproduced with tf-idf cosine (z +0.2); even recto/verso of one leaf are not closer than random same-section pages (z −1.3): single herbal pages are dominated by their plant, so page-level adjacency is invisible to vocabulary (probe §2)  

## Sources  
- https://www.voynich.nu/descr.html · https://www.voynich.nu/extra/sp_origin.html · https://www.voynich.nu/q13/index.html  
- https://manuscriptroadtrip.wordpress.com/2025/01/19/voynich-codicology/  
- Davis & Layfield, Digital Medievalist 19 (2026): https://journals.openedition.org/digitalmedievalist/2331  
- Pelling: https://ciphermysteries.com/the-voynich-manuscript/voynich-codicology · …/2013/05/30/evidence-of-bifolio-reordering-in-the-voynich-manuscript · …/2016/03/24/glen-claston-on-quire-13-from-2009 · …/2022/12/20/quire-20-order-from-chaos-part-1-evidence · …/2022/12/22/quire-20-order-from-chaos-part-2-suggestions · …/2022/12/29/what-happened-to-voynich-q8-and-q14 · …/2026/12/06/did-davis-and-layfields-singulion-analysis-accidentally-prove-the-voynich-is-enciphered  
- unverified: Zyats et al. in Clemens (ed.) 2016 pp. 23–37 (not online)  
