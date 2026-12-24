# The four elements (四大 地水火風) and the five (五行 木火土金水)  
User 2026-12-24: find plausible spellings with our keys and look for them in the same line or paragraph; try several spellings.  
Script: `probes/element_sets.py --key NAME`, output `probes/element_sets.{canonical,min,hakka,tang,south}.out`.  

## Best-sounding spellings (canonical key; mean fit over seven varieties)  
| character | spellings | fit |  
|---|---|---|  
| 地 | oteey, qoteey, teey (tEⁿ) | 0.97 |  
| 土 | cthor, otor, tor, ctho (tU, tʰU) | 0.94 |  
| 火 | chor, cho, choy (HU) | 0.89 |  
| 水 | s, os, sh (S) | 0.84 |  
| 金 | qokeey, okeey, keey (KEⁿ) | 0.84 |  
| 風 | chody, choy (HUng) | 0.59 |  
| 木 | d, dl, do (N, NU) | 0.56 |  

## Tests  
- Together, spellings mixed freely: no set gathers in lines or paragraphs beyond shuffled text (best: 地水火風 in lines, Hakka, z +1.3).  
- In the traditional order, every, every second or every third syllable: at chance over all sets and varieties.  
- One fixed spelling each, up to 12 candidates per character, every combination, in 8 syllables, a line or a paragraph: within the range of shuffled text, except two cells for 地水火風.  

## The two outliers are artifacts  
- min key, 8 syllables (score 4.7, shuffled at most 2.7): 5 windows, but only 3 places (f7r.2, f20r.8, f57r.3), because windows overlap; the orders all differ. Nearest to a list: f7r.2 otchy cheody oeeees cheodaiin (地 風 水 火).  
- hakka key, line (score 4.4, shuffled at most 3.4): 9 lines, but in 7 of them 火 and 地 are the two halves of one word (chcthy = H·tʰiⁿ).  

## Power  
- 地水火風 planted 20 times (30 % of the syllables replaced) stands out clearly in 8 syllables (6.4 against at most 2.8 shuffled); planted 5 times it does not. The order test sees 5 copies in four of seven varieties.  
- So a list repeated often in our spelling is excluded; one written a few times is not. The key must also be roughly right.  

## Every single place, with its surroundings (user: "I want a single repeat … investigate each of these candidates")  
`probes/element_sets.py --places`, output `probes/element_places.{canonical,min,hakka,tang,south}.out`: about 800 places for 四大 and 1000 for 五行 (Min key 247 and 650); the first 100 of each are printed with their lines, numeral, repeated neighbours and companions (organs, colours, directions, seasons, qualities). At most 6 syllables from one member to the next.  

Candidates kept open, best first:  
| place | words | structure | against it |  
|---|---|---|---|  
| **f1v.8-9** 火金土水木 | kechy chol ky chol cthol chody chol daiin / shor okol chol dol ky | all five members are whole short words; 五 (Dunhuang letters 'goo') = kechy or kol just before; chol returns between them: X a X b c X | chol is one of the commonest words: if it is the frame it is not 火; the order is not a traditional one |  
| f81r.6-8 地水火風 | oteey … dshees okain chcthy otey okain / pchedy | traditional order; okain twice; eses (四?) before | 火 is only half of chcthy; 風 = pchedy is a common line opening |  
| f89v1.5-6 水火木金土 | opolsy qopol … dor … qockhy … cthol | counting order (水火木金土, 洪範); octhody / cthody twice | 水 and 火 are loose fits; spread over two lines |  
| f13r.7-9 木火土金水 | d … okchor … torchy kchky … shey | generating order; oldy before and after | 木 = a lone d; spread over three lines |  
| f25v.5-7 木火土金水 | dol … qokcho … qotoral … chkey … shckh | generating order | spread over three lines |  
| f10v.1-3 水土金火木 | sheo … cthor … ckhy … chodaiin … dsho | daiin beside several members | daiin is everywhere; 木 = half of dsho |  

- **Headings:** in f1v.8 the word before the set, kechy (Kə·Hiⁿ), can itself be read 五行 (Dunhuang letters gu·heŋ), directly before chol ky chol cthol. The same heading stands beside f7r.7-8 (qokechy, f7r.9; 木土火水金: dshoy otchol chotchy deeeese keey) and, as keor chey, beside f14r.10-11 (f14r.12; 土木水金火: qotchor dol shey ykeeyky; but chey is also the 火 there). All three use the Dunhuang sounds. For 四大 the word sheet (ŠE·t) and chees oteey (f41r.4) fit.  
- Against it: the vowel is loose (Kə for gu, Hiⁿ for heŋ), and the heading was part of the ranking, so these places were partly chosen for it. kechy, okechy and qokechy occur 25 times in the book; the other places are the next thing to read: f30r.4 f32v.1 f68r3.5 f70r2.13 f85r1.4 fRos.39 f86v4.4 f89r1.8 f99v.26 f103r.8 f103r.27 f104r.14 f104v.37 f107v.4 f108r.2 f108r.36 f108r.43 f111r.32 f111r.41 f111v.8 f113v.4 f115v.14 f115v.29.  
- Only as a note: shuffled text gives places as good as the first ones (f1v.8: 1 to 4 per shuffled text, depending on the key). A single real list would stand among the first 100 in 20-48 % of the cases, so a true one may also lie further down.  
- The earlier tests in this note asked whether lists are frequent. They say nothing about a single list.  
