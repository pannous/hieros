# "alphabet" under the f57v ring alphabet — what is NOT there (probes/alphabet_spell.py)  
- 'abc' = EVA ldr: 0 occurrences (ld+r never occurs)  
- a?ab?e, a?b?c?d: 0; a??ab: only koltoldy (f8r6)  
- 󿐃 (EVA r) read as l (ring slot 11, ≈ 󿑏): al?ab / a?l?ab = 0; no ring letter ever fills the l slot of a?ab  

## Reading A vs B as latin — what fails (probes/ring_sign_profile.py)  
- A: 󿐛=d and 󿐜=e sit on near-absent signs (12 and 32 tokens of 154k); e is the commonest letter in Latin/German/Greek → A cannot be the text's spelling alphabet  
- A: 󿐃=c/γ is 75% word-final; Latin c is rarely final, Greek γ never  
- B: 󿐔=F impossible as the commonest glyph (12.9%; F/φ is ~1%)  
- both: 󿐢 (5.8%) = f (A) or H (B), both rare letters; 󿐠 = N (B) only 0.24% though n is common  

## Ring order in the text (probes/alphabet_groups.py, 2026-12-20) — only relevant to the calendar/number reading  
- the 6 triads (qi) are no more alike in context than random triads: mean similarity 0.279, random ≥ in 57%; only k–p (0.66) are close, as gallows  
- 十八界 shape (18 dhatu: 6 senses × organ/object/consciousness), probes/alphabet_groups.py: the columns (1st, 2nd, 3rd member of each triad) are no more alike than random (0.268, p 0.92); three consecutive sextets (6 organs | 6 objects | 6 consciousnesses) 0.357, p 0.19 — only the gallows k p t sitting together in the middle sextet  
- zodiac labels do not count through the alphabet around the ring: Spearman ρ of label position vs ring index of first/second/last sign = +0.08 / −0.02 / −0.16 (26 rings, noise)  

## Numbering runs in ring order outside f57v (probes/alphabet_runs.py, 2026-12-20)  
- runs of ≥3 ring-successive signs: only "o l d", at chance (word starts 15 vs 12.9 shuffled, isolated glyphs 1 vs 0.8, labels 2 vs 1.1); no list counts through the alphabet  
- isolated-glyph pairs 52 vs 32.9 shuffled, but the excess is "o l" (split "ol"), not numbering  
- herbal template crib (probes/phonetic_angles.py template()): no word recurs at the head of herbal pages the way 味/性/毒 would; the most widespread head words are just the commonest words (daiin on 50 pages, enrichment 0.9), the best enrichment is shey 2.1 on 12 pages  
- zodiac labels as day numbers 初一…/十一…/廿一… (probes/month_isomorph.py days(), decade prefixes + unit suffixes over every ring order, direction and start, against shuffles): 9 of 10 signs at chance; only Leo (f72v3) p 0.01, not significant over 10 signs, and its best reading shows no clean decades  
- verse (probes/phonetic_angles.py verse()): no section has a fixed words-per-line count (the commonest count covers 15–29% of lines), and line ends rhyme no more on alternate lines (i/i+2) than on adjacent ones  
- label heads (label_heads()): herbal and pharma labels have no more concentrated endings or starts than the running text; their endings are less concentrated (pharma 40% vs 67%)  
- recipe formulas (formulas()): no word pair is shared by more than 4 paragraph openings or closings in any section; no fixed 上為細末 / 每服 … formula  
