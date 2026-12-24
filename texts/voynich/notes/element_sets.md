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
