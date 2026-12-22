# Word = table coordinates? (2026-12-22)  
Idea (user's pick): a Voynich word is a coordinate pair. The start is a row and the end is a column, chosen independently, as with Llull's wheels, Trithemius' tables, Rugg's grille table (2004), or the Chinese rhyme tables (韻鏡, where a syllable = initial row × rhyme column, also spelled by 反切 fanqie).  
Probe: probes/table_coordinates.py, table_coordinates.out.  
- Method: each word is cut into its first k and last k units (words of at least 2k units, 20,000 words per text).  
- Dependence = mutual information over the smaller entropy, minus the shuffled floor. 0 = a free table.  
- Grid fill = filled cells among the top 15 starts × top 15 ends, over what a free table fills. 1 = a free table.  

## Result (C)  
Dependence (0 = free table), with grid fill (1 = free table) in brackets:  

| text | k = 1 | k = 2 |  
|---|---|---|  
| Latin | 0.116 (0.76) | 0.204 (0.92) |  
| Arabic | 0.127 (0.98) | 0.193 (0.65) |  
| Hebrew | 0.057 (0.98) | 0.185 (0.73) |  
| Chinese syllables, pinyin | 0.116 (0.87) | 0.420 (0.55) |  
| **Voynich, glyph groups** | **0.038 (0.95)** | **0.066 (0.98)** |  
| Voynich, single EVA glyphs | 0.034 (0.93) | 0.070 (0.94) |  
| free table from the Voynich margins | 0.001 (0.99) | −0.001 (1.00) |  

- With single EVA glyphs at k = 3: Voynich 0.114 against Latin 0.237.  
- The Voynich start and end depend on each other less than in every language here (Hebrew comes closest at k = 1), and the grid is almost full. It is the most table-like text of the set, though not a pure table.  
- More languages, running words, k = 1 / k = 2: Turkish 0.104 / 0.235, Finnish 0.068 / 0.167, Basque 0.058 / 0.159, Japanese romaji 0.099 / 0.174.  

## Correction: count every word once (C, 2026-12-22)  
Much of the dependence in running text comes from frequent words repeating (a repeated word ties its start to its end). 2,500 distinct words per text:  

| text | k = 1 | k = 2 |  
|---|---|---|  
| Turkish (harmony) | 0.030 | 0.031 |  
| Finnish (harmony) | 0.030 | 0.023 |  
| magic names | 0.027 | 0.029 |  
| Arabic | 0.025 | 0.022 |  
| Basque | 0.018 | 0.010 |  
| Latin | 0.016 | 0.010 |  
| Japanese romaji | 0.014 | 0.019 |  
| Hebrew | 0.010 | 0.011 |  
| **Voynich** | **0.003** | **−0.010** |  
| free table | −0.004 | −0.002 |  

- Voynich stays the lowest and is now next to the free table; but all gaps are small, so the running-word figures above overstate the contrast.  
- Harmony does raise the dependence: Turkish and Finnish are the highest at k = 1, so the argument against a harmony language as plain spelling is supported.  
- **Magic names do not match.** In running form they looked close (0.023 / 0.046), only because a name list hardly repeats. Counted fairly they behave like a language. Their lists were extracted automatically and contain spelling variants.  
- The distinct Chinese samples (120–1,785) are too small to compare.  

## Where the dependence sits (C)  
Observed / expected counts for first unit × last unit:  
- d- and a- starts take -iin, -r, -m (1.3–2.6×) and avoid -y and -dy (0.2–0.4×).  
- ch- and sh- take -y and -dy (1.4×) and avoid -iin and -in (0.3–0.5×).  
- o-, y-, k-, t- and l- starts are free (0.7–1.3 everywhere).  

This is the known pair of onset series (chinese_sino_tibetan.md). So the text looks like two sub-tables, or two wheels, with the rest free.  

## Readings  
- (U) For a table, generator or code: Rugg-style table and grille, Llull or Trithemius tables, magic-name permutation (magic_names_sources.md, ../../magic.md). Low dependence is what a mechanism that picks slots independently produces.  
- (U) Against vowel-harmony languages (Turkic, Mongolian). Harmony ties a word's end to its start, which would raise the dependence. This also argues against the Turkic surface the d = q, r = n mapping produced (f67r1_months.md).  
- (U) For the Chinese reading it is mixed. A Chinese syllable is itself a rhyme-table cell, but pinyin syllables show more start–end dependence (0.116 / 0.420) than Voynich words. If a Voynich word = initial-row × rhyme-column, the scribe's table is freer than real Mandarin phonotactics, as if it were spelling with a fanqie-like code rather than writing sounds.  
- (C) **Fanqie is no free table.** Each character of 西遊記 was respelled by its first Unihan kFanqie pair:  
  - as speller characters: dependence 0.611, grid fill 0.11;  
  - in pinyin of both spellers: 0.091 / 0.88 at k = 1, 0.340 / 0.67 at k = 2.  
  The upper speller is chosen to match the rhyme's grade, so the two halves are strongly tied. The historical Chinese table code is far less free than Voynich words, which weakens the "fanqie-like spelling" reading above.  

## A real table cipher: Trithemius, Polygraphia III (C, 2026-12-22)  
132 columns of invented words, fixed stem + an ending that carries the letter (abra abre abri …, pasa pase pasi …). Key transcribed by J. Hermes (https://github.com/hermesj/R_Voynich_Stats; paper https://ceur-ws.org/Vol-3313/paper7.pdf, who proposes such a cipher for the Voynich). Our Latin text enciphered column after column, as Trithemius prescribes.  

| text | running k = 1 / k = 2 | distinct words k = 1 |  
|---|---|---|  
| Trithemius, 132 columns | 0.064 / 0.159 | 0.030 |  
| Trithemius, 10 columns | 0.177 / 0.344 | too few words |  
| Latin | 0.116 / 0.201 | 0.012 |  
| Voynich | 0.038 / 0.065 | 0.005 |  

- The real table cipher scores like a language, not like Voynich: each column has its own set of endings, so stem and ending are tied. Low dependence is therefore no sign of this kind of table; it would need one set of endings shared by all starts.  
- Trithemius is also about 80 years later than the parchment.  

## The two word families are a neighbour effect (C, 2026-12-22)  
- Dependence at k = 1 by word length in units (2–3 / 4–5 / 6+): Currier A 0.101 / 0.026 / 0.007, B 0.165 / 0.025 / 0.011, Latin 0.524 / 0.211 / 0.039. It sits in the short words and fades with length, in Voynich as in Latin.  
- With k or t in between, d- words no longer prefer the a-endings (-ain -ar -al -am): they take -y in 58 % (A) and 68 % (B), the same as ch- words (59 %, 69 %).  
- So d- prefers -iin/-r/-m only because a follows d directly (daiin, dar, dam), and ch- prefers -y because e/y follow ch. No two word classes, no two tables: a rule about which glyph may follow which.  
