# Repetition-pattern cribs (2026-12-23)  

Question: can a lost dialect be pinned down without any sound table?  
Method: find stretches of Voynich text whose repetition pattern matches a stretch of a known Chinese text.  
- A window becomes its repetition pattern: each word is replaced by the index of its first occurrence, so daiin chol daiin shy → 0 1 0 2.  
- One Voynich word is compared with one Chinese character.  
- If a known text sat under the Voynich, every word would land on the same character every time it aligns, whatever the dialect.  

Script: probes/isomorph_cribs.py → isomorph_cribs.out.  
- Windows are 8–16 words long and need at least 3 repeats.  
- Voynich windows run along a paragraph.  
- Corpora: medical classics, Buddhist sutras, dharani (大悲咒, 楞嚴咒 …) and verse.  

## Results  
Matches are plentiful, but they come from how often words repeat, not from a shared text.  

Number of matching Voynich windows, against nulls.  

| genre | match type | real | words shuffled | lines shuffled | Chinese shuffled |  
|---|---|---|---|---|---|  
| medical | ≥ 8 words | 701 | 491 (z +6.1) | 647 (z +2.0) | 97 (z +31) |  
| medical | ≥ 16 words | 314 | 229 (z +3.7) | 304 (z +0.3) | 54 (z +20) |  
| dharani | ≥ 10 words | 72 | 24 (z +6.4) | 54 (z +2.8) | 28 (z +4.0) |  
| verse | ≥ 8 words | 132 | 88 (z +2.4) | 130 (z +0.2) | 20 (z +14) |  

- Shuffling the Chinese text, or the Voynich words, destroys the local repeats. Those nulls only show that both texts repeat words nearby.  
- The fair null shuffles the order of lines but keeps every line intact. Against it the real text is at most z +2.9 (dharani, 11 words), which is the alternation of line openings already known (grammar.md).  

The decisive test: does a word keep its character?  
- Measure: across all matches, the share of a word's alignments that fall on its commonest character.  

| genre | real | lines shuffled | z |  
|---|---|---|---|  
| medical | 0.342 | 0.344 | −0.2 |  
| buddhist | 0.836 | 0.763 | +0.7 |  
| dharani | 0.690 | 0.727 | −0.7 |  
| verse | 0.593 | 0.571 | +0.7 |  

- No word sticks to one character more than chance allows.  
- Examples: aiin 󿐐󿐀󿐀󿐁 lands on 佛 化 囉 無 相 陀; ol 󿐔󿐚 on 孝 我 槃 相 迦 陀; daiin 󿐉󿐐󿐀󿐀󿐁 on 六 是 海 濁.  
- A curiosity, not evidence: s y s y 󿐊 󿐗 󿐊 󿐗 = 商量商量. Any A B A B fits it.  

## Verdict  
The test found no crib, so it yields no sound equations for a lost dialect.  
- No known text in these corpora lies under the Voynich word for character.  
- This says nothing about texts not in the corpora (a lost text, a different genre).  
- It also leaves open a unit other than one word per character, for example syllables split inside words.  
- Entry in theories/weakened_ideas.md.  
