# f2v read closely with the current key (C, 2026-12-22)  
Page chosen because its subject is fairly clear: one large round floating leaf with a notch, a single white flower, a creeping root. Water lily (Nymphaea) or a relative. 61 words, 8 lines in two blocks of 4.  

Line 6: dor chol chor chol keol chy chty | daiin o,tchor chan  
󿐉󿐔󿐃 󿐌󿐏󿐔󿐚 󿐌󿐏󿐔󿐃 󿐌󿐏󿐔󿐚 󿐢󿐆󿐔󿐚 󿐌󿐏󿐗 󿐌󿐏󿐣󿐗  
nᵈ󿐔ᶥʳ hʰ󿐔ᶥˡ hʰ󿐔ᶥʳ hʰ󿐔ᶥˡ koˡ hʰiᵝ (chty not checked)  

- **No plant name found.** Looked for 睡蓮 shuilian, 蓮 lian, 荷 he, 藕 ou, 荇菜 xingcai, 芡 qian. The words that occur only here are chckom, chokeos, chokoishe, dolody; the first word kooiin and loeees occur twice in the book. None fits.  
- **One syllable fills a third of the page.** About 22 of 61 words are ch/sh/kch/tch/pch + o/eo + r/l/nothing: chor 5×, chol 5×, cheor, cheol, shol, sho, cholo … chor is 4× and chol 3× as frequent as in the other herbal A text. 花 "flower" (chor ≈ hʰvaʳ, 花兒) or 荷 "lotus" could explain one of them, not the whole family.  
- **Line ends:** 6 of 8 lines end in -n (daiin, daiin, chodaiin, daiin, chan, cheaiin), the highest share of the 95 herbal A pages (normal 24 %). Rhyme is possible, as in Chinese herb verses; but the lines are of unequal length, and with 95 pages one of them must come first.  
- **Neighbouring lines resemble each other:** chodain in line 3, chodaiin in line 4; daiin closes lines 2, 3 and 5. Fits Timm's self-copying as well as verse.  
- (C) Not what a nearly right key would give: no name, no sentence, too few different syllables. Exchanging sounds one for one leaves this unchanged; the way signs are grouped or which signs count has to change.  

## Reader error found on this page  
- The mark for a drawing inside a line (<->, 758×) was deleted without a space: chor | dair became "chordair". Fixed in probes/voynich_corpus.py (also <~>).  
- Effect: 38,255 → 39,012 words; 671 false words gone, mostly on herbal pages; words of 7+ units fall from 1,453 to 1,067. So about a quarter of the very long, supposedly foreign words were artefacts.  
- Rechecked: table dependence (0.039 / 0.070), dary (17 of 23 at a line end or alone), d- words before a gallows (-y 71 % in A and B). Conclusions unchanged. Older probe outputs not yet rerun (TODO.md).  
- Before a drawing gap, words behave like line ends for -ly (3.4 %) and partly -ry (1.7 %), much less for -m (2.4 % against 15.4 %).  
