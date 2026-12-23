# Grammar without a key (2026-12-23)  
User: "Is there anything we can learn from the grammar at all? Without a Rosetta Stone?" Probe: probes/grammar.py (+ .out). Controls: Latin words, classical Tibetan syllables, Chinese classics read in Hakka. All are cut into chunks of 10 units and shuffled within the chunk.  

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

## Deeper (2026-12-23, user: "dig deeper"). Probe: probes/grammar.py (+ grammar.out)  
### Word order is nearly free, and repetition is not avoided  
| text | one-sidedness of frequent adjacent pairs, excess over shuffled | a word repeated right after itself, × chance |  
|---|---|---|  
| Latin words | +0.60 | 0.0× |  
| Tibetan syllables | +0.67 | 0.2× |  
| Chinese characters | +0.52 | 0.3× (despite reduplication) |  
| Voynich words | **+0.18** | **1.0×** |  

- In all three languages a frequent pair occurs almost only in one order (in castris, never castris in). In the Voynich, A B and B A are nearly equally common.  
- Real text avoids a word directly after itself; the Voynich repeats at exactly chance (qokeedy qokeedy, dy dy).  
- (U) Inside a line, the order of the words carries little information. This is unlike any prose in the calibration, Chinese included, which has the strictest order of all. It fits a list or table (ingredients, names), a code whose "words" are not words, or generated text.  

### The line is the unit  
- line-start favours s-/d-/t- words: sor 5.3×, sol 4.9×, sain 4.8×, saiin 3.9×, dshedy 7.5×, tchedy 6.5×, tol 5.5×. It avoids chedy 0.12×, shedy 0.14×, chey 0.15×.  
- line-end favours the endings -am 5.9× (520 tokens, 12 % of lines), -g 5.7×, -m 5.0×, -an 3.0×, -y 1.5×. It avoids -o 0.29×, -ey 0.38×, -eedy 0.40×.  
- paragraph-start: gallows words tchedy 15×, tol 9×, pchedy 7.5×. Paragraph-end: -m 4.8×, -am 3.2×.  
- (C) A line behaves like a sentence or verse: a marked opener and a marked closer (-am/-m/-g). In Chinese that slot is the sentence-final particle (也 矣 焉), in Tibetan the final -o particle before the shad. Untested: whether -am is one word-like particle or a line-filling habit of the scribe.  

### Word classes from neighbours alone  
The method works on Latin: prepositions and conjunctions form one class (in et cum atque ex ut se ab), ablatives another (his castris quibus tempore suis).  

| Voynich class | tokens | section spread (1 = even) | line-first / line-last | members |  
|---|---|---|---|---|  
| short words | 5432 | **1.04** | 7 % / 10 % | ol aiin ar or s dar y al |  
| qok- words | 4701 | 0.88 | 8 / 7 | qokeey qokeedy qokain qokedy qokaiin dal qokal |  
| d/ch/sh + ol/or/aiin | 3638 | 0.81 | 13 / 11 | daiin chol dain chor shol sho oty dol |  
| ch/sh + edy/ey | 3432 | 0.90 | 4 / 6 | chedy shedy chey shey cheey cheol |  
| ok-/ot- words | 2201 | 0.97 | 5 / 10 | okaiin okeey otaiin okal chdy otal |  
| s-words, openers | 871 | 1.00 | **27** / 8 | r saiin sar sol okeol sain sor |  
| -y closers | 782 | 0.91 | 7 / **23** | dy chy cheo ody otchy om |  
| t-/k- gallows openers | 397 | 0.86 | **24** / 10 | qotchy shody sal otor tchedy kchol |  

- The classes follow spelling shape: words that look alike share neighbours. In Latin that would be agreement. In the Voynich, neighbours share endings only mildly (same ending 1.16× chance, Latin 1.04×; ending→ending MI excess +0.044, Latin +0.086) and starts more (+0.030, Latin +0.015).  
- The short-word class is spread evenly over all sections, like function words. The ch/sh-edy class leans to sections (bath, B).  
- The strongest class order is s-word openers before short words, 3.4× more often than the reverse (sor ol, saiin ar).  

### Slots inside the word  
- The start of a word predicts its ending about as strongly as in Latin (MI excess +0.18, Latin +0.23). Prefix and ending do not combine freely, so a word is one fused unit, not prefix + stem + suffix chosen independently.  

### What we can deduce (U)  
1. The grammar is carried by the line and by word shape, not by word order. Lines open with s-/d-/gallows words and close with -am/-m/-g/-y.  
2. Inside the line, words behave like an unordered list with fixed-form items. There are no Tibetan case allomorphs and no Chinese-type strict order.  
3. If it is Chinese, then the "words" are not running syntax but entries, such as a list, a table or formulas. Or the spaces do not mark words.  
