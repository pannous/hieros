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
- At every k the Voynich start and end depend on each other a third or less as much as in the languages, and the grid is almost full. It is the most table-like text of the set, though not a pure table.  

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
- Not yet calibrated against a real table-generated text (a Llull or Trithemius page) or an agglutinative language without harmony.  
