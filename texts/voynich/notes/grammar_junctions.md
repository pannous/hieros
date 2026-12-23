# Grammar without a key (2026-12-23)  
User: "Is there anything we can learn from the grammar at all? Without a Rosetta Stone?" Probe: probes/grammar_junctions.py (+ .out). Controls: Latin words, classical Tibetan syllables, Chinese classics read in Hakka. All are cut into chunks of 10 units and shuffled within the chunk.  

## 1. Junctions: the end of one word predicts the start of the next  
| text | MI(last letter → next first letter), excess over shuffled |  
|---|---|  
| Voynich words | **+0.178 bits** |  
| Tibetan syllables | +0.123 |  
| Latin words | +0.037 |  
| Chinese (Hakka) syllables | +0.011 |  

- Voynich drivers: -y|qo- ×3436 (1.8× chance), -r|a- (3.0×), -s|a- (4.7×), -o|l- (4.1×), -n|o-, -n|ch-  
- Tibetan drivers: its grammar. The nominaliser pa after -n/-s/-d, ba after vowels, -l, -r; gyi after -g  

## 2. Allomorph pairs: two forms of one word, chosen by the preceding ending  
Distance between the preceding-ending distributions of one-letter pairs (JSD: 0 = same, 1 = disjoint):  
- Tibetan: gyi/kyi 0.98, su/tu 0.97, gyis/kyis 0.93, du/su 0.90, pa/ba 0.62; median over all pairs 0.28  
- Voynich: highest l/y 0.43 and r/y 0.42 (single glyphs standing alone), then dol/qol 0.12, al/ol 0.11; median 0.044  
- (U) The Voynich word boundary is strongly tied, more than in Tibetan, but **not by alternating grammatical forms**. No pair behaves like pa/ba or gyi/kyi. The tie is a general preference (after -y comes qo-) of the kind a scribe's spacing habit, a cipher's word-building rule or a phonetic liaison would give. Tibetan-type case suffixes with sandhi are not seen.  

## 3. okar 󿐔󿐢󿐐󿐃 (一箇, numeral + classifier)  
- 140×, middle of the line on average (0.53), 11 line-initial, 8 line-final  
- before it: 101 different words (qokar 6, chedy 4, daiin 4); after it: 93 different (ar 12, ol 6, chdy 5, otar 5)  
- (U) No word order can be read from this: okar has no fixed neighbour on either side. "ar" after it is the most frequent pair, and ar is a common short word everywhere.  

## Next steps that would teach grammar without a key  
- word classes by shared neighbours (distributional clustering), checked against sections: function words spread evenly, content words cluster  
- positional slots: what only begins or ends a line or paragraph (sentence-final particles in Tibetan, verbs in SOV order)  
- numerals: the f49v/f57v signs never occur inside running words, so numeral phrases in the text must be number words, which first need a reading  

## Correction: the number signs are ordinary letters (user, 2026-12-23)  
The f49v/f57v number signs are common letters inside words, apart from v 󿐛 and x 󿐜. Only 󿑩 󿑪 󿑫 󿑀 never occur in words. So a number written inside a word cannot be told from spelling. The places to look are one-letter words.  
- Without f57v, f49v and f66r (the single-letter column), one-letter words are: s 󿐊 341, y 󿐗 287, o 󿐔 181, l 󿐚 175, r 󿐃 151, d 󿐉 51. Almost all stand inside paragraphs. s gathers in herbal and pharma (1.8×, 2.0×), l in the recipe pages (1.9×).  
- What follows them mostly completes a common word: s|aiin 59 (saiin), r|aiin 25 (raiin), o|l 21 (ol), s|ar, s|or. They behave like the first letter of a word split off by an uncertain space, not like counts. The words after a count would form a small closed set of units, and here the following words are as varied as after ar or or (distinct share 0.45–0.71 against 0.50–0.73).  
- The rare one-letter words (f x t p c) come from f66r: a list, not running text.  
- (U) No numeral phrases are visible in the running text so far.  
