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

## Fuzzy phonetic alignment (2026-12-23)  
The user objected: "Did you try it with fuzzy phonetic matching? we only nail down specifics once we start to converge".  
Script: probes/isomorph_cribs.py --fuzzy, which writes the fuzzy section of isomorph_cribs.out.  

Method  
- Each Voynich syllable (canonical reading) is scored against each character with the graded similarity of sound_similarity.  
- A character's score is the best of six varieties: Hakka, Min 1604, Wu 1853, Cantonese, Tang and Dunhuang Tibetan letters.  
- Local alignment (Smith–Waterman-like) runs along the medical (60,000-character sample), Buddhist, dharani and verse corpora.  
  - A step pairs a syllable with a character, skips one character, or drops one syllable.  
- Two unit types:  
  - syllable: a word can hold several characters, which tests the open condition from weakened_ideas.md;  
  - word: one character per word, from its first readable syllable.  
- Two query types: each line, and each paragraph (which also covers windows of 8–20 words).  
- Nulls, 6 runs each:  
  - words shuffled within every line;  
  - the Chinese text shuffled.  
- Multiple testing: 16 tests, so the family threshold is z 2.73. A match must also beat the best query of every null run.  

Calibration first  
- The gap penalties were tuned on planted passages: 40 characters of each genre, written in Hakka through our key, with part of the syllables replaced at random.  
- With gaps of 1, long paragraphs drift upward by chance and no planted passage is found. With gaps of 4 (the setting used), the search finds:  

| query | planted at 30 % noise | planted at 60 % noise |  
|---|---|---|  
| paragraph, syllable units | 5/5 in every genre | 0–3/5 |  
| paragraph, word units | 5/5 in every genre | 2–5/5 |  
| line (≈ 10 syllables) | 0/5 | 0/5 |  

- So the search would find a known passage of paragraph length even at 30–60 % misreadings. A crib of one line is too short to stand out at any setting tried.  

Results  
- No real paragraph beats every null query in any genre.  
- One verse line (f68v2) beats every null query: max z +2.7 against word-shuffled text (just under 2.73) and +3.5 against shuffled Chinese.  
  - It must beat both nulls, and it does not.  
  - Its alignment pairs 或 with four different Voynich syllables, from the 或…或 repeats of the verse corpus.  
- Paragraphs, mean best score:  
  - against words shuffled: z −1.4 … +1.4 everywhere;  
  - against Chinese shuffled: up to +9.5 (Buddhist), +5.4 (verse).  
  - The second is not a crib. The Voynich's own local repeats align with any text that repeats phrases (或…或, 婆…婆), and shuffling the Chinese destroys those repeats. The word-shuffle null, which keeps that structure, shows nothing.  
- Lines show the reverse: against words shuffled z +3.6 … +12.6, against Chinese shuffled ≤ 0. Again the same local repetition, not a shared text.  
- The best alignments read as chance pairings. Examples:  
  - dharani: opos 󿐔󿐡󿐔󿐊 ᴵpU·S = 婆, os 󿐔󿐊 = 娑, pchar 󿐡󿐌󿐏󿐐󿐃 pʰaʳ = 婆, odsheo 󿐔󿐉󿐊󿐏󿐆󿐔 ᴵN·Šo = 摩;  
  - verse: chedady 󿐌󿐏󿐆󿐉󿐐󿐉󿐗 Hə·Nang = 或 不, dor 󿐉󿐔󿐃 NUʳ = 勞.  
  - Both are below the best null query of their test.  

Convergence loop (syllable units, paragraph queries, all corpora joined)  
- Per round, the best 3 % of half-A paragraphs vote for reweighting part pairs (onset, vowel, coda) against the same on word-shuffled A. Half B is the test.  

| round | A (trained) vs words shuffled | B held out vs words shuffled | B held out vs Chinese shuffled |  
|---|---|---|---|  
| 0 | −1.8 | +0.6 | +2.9 |  
| 1 | +3.3 | −1.7 | +1.9 |  
| 2 | +10.6 | +1.0 | +4.1 |  
| 3 | +3.8 | +0.1 | +4.7 |  
| 4 | +34.3 | +3.1 | +5.0 |  
| 5 | +17.7 | +0.3 | +3.7 |  

- The trained half rises, as overfitting does. The held-out half does not: its mean stays at chance against word-shuffled text.  
  - The single best held-out paragraph spikes in some rounds (max z +5.5 in round 4, +7.5 against shuffled Chinese in round 5).  
  - The spikes do not persist into the next round.  
- Against shuffled Chinese it was already +2.9 before any learning, from the repetition effect above.  
- The chosen paragraphs stay put (32–36 of 42 kept), but the key changes drift with no direction:  
  - boosted: l~ŋ, N~v, ŋ~b, Kʰ~th, tʰ~g, r~kh, pʰ~∅;  
  - cut: H~t, kʰ~h, N~dz, S~n.  
  - That is the signature of fitting noise, not of converging on a dialect.  

## Verdict (fuzzy)  
Fuzzy sound matching does not find a known text either. The search is sensitive enough to recover a planted paragraph with 30–60 % misreadings, but no Voynich paragraph aligns with these corpora better than shuffled text. The key does not converge: learned changes help the half they were trained on and not the other half.  
- What it does not exclude: cribs shorter than about 15 syllables, a text outside these corpora, a key wrong by more than the similarity tables allow, or units other than our syllables.  

## Rerun without the novel (2026-12-30)  
Medical corpus = the three medical books only. The verdicts above do not change.  

| medical, exact patterns | real | words shuffled | lines shuffled | Chinese shuffled |  
|---|---|---|---|---|  
| windows of 8 or more | 456 | 322 (z +4.3) | 409 (z +1.6) | 122 (z +10.0) |  
| windows of 16 or more | 201 | 134 (z +3.2) | 183 (z +0.9) | 64 (z +6.8) |  

- Shuffled lines match almost as often as the real order, so this is repetition inside lines, not a shared text.  
- A word keeps its character in 0.341 of the cases, shuffled 0.368 (z −1.3).  
- Fuzzy: no medical line or paragraph beats every null query. The one verse line does again (39.8 against 37.5; before 40.7 against 38.7).  
- Convergence loop, **open**: against shuffled words the held-out half now rises over the rounds, mean z +1.8, +2.6, +3.7, +2.8, +4.2, +10.1 (before: +0.6, −1.7, +1.0, +0.1, +3.1, +0.3).  
  - Against a find: each z rests on only 3 shuffled runs, so it is rough; the max z does not rise steadily (0.0, 0.1, 1.3, 7.5, 1.3, 3.3); the boosted sound pairs have no direction (a~∅, ŋ~b, tʰ~z, l~d).  
  - To decide: the same loop with other random starts and more shuffled runs.  

## Convergence loop repeated with controls (2026-12-30)  
`isomorph_cribs.py --loop`: four random halves, 12 stirred versions behind every z. Output: probes/isomorph_cribs_loop.out. Mean z of the held-out half over the four starts:  

| text | round 0 | round 3 | round 5 |  
|---|---|---|---|  
| real Voynich, real Chinese | −0.6 | **+1.7** (+1.0, +2.0, +2.0, +1.9) | +1.2 (+1.6, −0.2, +0.9, +2.3) |  
| Voynich with stirred words | +0.3 | −0.2 | −1.1 |  
| Chinese shuffled | −0.6 | +0.2 | +0.4 |  
| Chinese with all repeats, characters given each other's sounds | −0.4 | −0.6 | +0.5 (one start +2.4) |  

- (C) The +10.1 of the single run was luck: no start comes near it.  
- (U) A small lean remains, and repeated phrases alone do not explain it, since the text with exchanged sounds keeps every repeat. Highest control in round 3: +1.2.  
- Against it: the lead is 0.02 to 0.06 points of score; the four halves overlap, so they count as little more than one observation; round 3 was picked after seeing the numbers, and in round 5 a control reaches +2.4.  
- Sound changes learned in three of the four real starts: i~ɛ, lʰ~th, rʰ~v. i~ɛ is a natural neighbour, the other two are not.  
- To decide: many more texts with exchanged sounds, to see how often luck reaches +1.7 over four halves.  
