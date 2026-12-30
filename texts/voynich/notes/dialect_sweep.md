# Sweep over all dialect tables (2026-12-23)  

Probe: probes/dialect_sweep.py → probes/dialect_sweep.out (`PYTHONPATH=. python3 dialect_sweep.py`, all cores, ~15 min).  
Asked for after "Everything always comes back to Uyghur … one more attempt to find a dialect that matches, or a now lost dialect".  

## Setup  
- Every table in data/mcpdict: 1,878 tables, all read through the generic IPA path (freq_candidates.plain).  
- Kept: at least 1,500 characters and 70 % of the old texts' character tokens. That leaves 1,433 tables; 445 are skipped.  
- 41 tables use a homophone-row layout that chinese_varieties.readings() does not parse, so readings() returned fewer than 100 characters.  
  - Examples: 莘县张鲁回族话 is written "tsɿ¹³资兹…"; 东干陕西话 has columns Cyrillic, IPA, tone, characters.  
  - These go through a fallback reader in the probe, and all 41 are named in the .out.  
  - The real fix belongs in chinese_varieties (TODO.md).  
- Inventory test, run on all 1,433 tables:  
  - graded match: the best character per Voynich syllable, averaged over tokens;  
  - overlap and ρ of the syllable shares, each against the table's readings shuffled over its characters.  
- Sequence test (sequence_fit machinery), run on 45 tables: the top 30 by graded match, every northwest / Hui / Dungan table that passed the filter, and Hakka.  
  - The bigram model is trained on half A of the medical texts, as written with our key in that dialect.  
  - It scores the Voynich stream; z is taken against 20 shuffled readings.  
  - Extra column: the same model scores half B written as Hakka with 30 % noise. This shows how far a *related* dialect still carries the signal.  

## Results  
- Positive control: Hakka (1900s 梅惠) on its own text gives z +12.0.  
- Multiple testing: the largest z expected from 45 null tables is **+2.2** per column.  
- Sequence test, best z along lines:  

  | table | z along lines | z inside words |  
  |---|---|---|  
  | 阳朔新嵅洲白话 | +2.2 | +0.5 |  
  | 平遠大柘 Hakka | +1.7 | +1.0 |  
  | 銀川 | +1.3 | +0.8 |  
  | 南宁连塘坡客家 | +1.0 | – |  
  | 蘭州 | +0.6 | – |  
  | 莘县张鲁回族 | +0.6 | +0.5 |  
  | 烏魯木齊白銀回族移民一 | +0.4 | – |  
  | 东干陕西话 (Dungan) | +0.2 | +1.1 |  
  | 沙洲 (Dunhuang) | −0.6 | – |  
  | 烏魯木齊回民 | −1.1 | – |  
  | 酒泉 | −1.8 | – |  

- Every gain along lines is negative (about −2.2 to −2.5 bits): every dialect's model predicts the Voynich worse than plain syllable frequency does.  
- Inventory: Δρ against shuffled readings lies between −0.07 and +0.06 for all 1,433 tables (median +0.01), so the inventory does not tell tables apart.  
- The top graded matches (宁都 0.986, 陆川 0.985, Hakka / Gan / She at 0.94–0.97) reflect inventory size: large southern syllable sets with stop endings come closest to any syllable. That is no sign of kinship.  
- Hui and Dungan tables are not closer:  
  - graded match 0.78–0.89, below the southern tables;  
  - z −1.1 to +0.6.  

## Calibration for a "lost dialect"  
- The Hakka-text column shows how much signal a relative keeps:  

  | relative of Hakka | z on the Hakka text (30 % noise) |  
  |---|---|  
  | other Hakka tables | +3 to +7.6 |  
  | Gan / She | +0 to +2 |  
  | Northwest Mandarin | about −2 to +0.6 |  

- So a lost dialect as close to some sampled table as two Hakka varieties are to each other would have shown up at z ≈ +3 or more.  
- A lost dialect only as close as Gan is to Hakka would stay invisible to this test.  

## Verdict  
- No table, whether northwest, Hui, Dungan or southern, beats the null maximum.  
- The best z (+2.2, a Guangxi Yue table) is exactly what 45 null tables give by chance.  
- Dunhuang (沙洲) is flat at −0.6.  
- The test can detect a Hakka-like relative, so the Voynich syllable stream does not behave like the medical texts read in any of the 1,433 sampled dialects.  
- Three possibilities remain open:  
  - the key is wrong;  
  - the genre differs;  
  - the language is not Chinese, or is a Chinese at least as far from every sampled table as Gan is from Hakka.  

## Rerun with the clean medical texts (2026-12-30)  
The numbers above were trained on the three medical books **and** the novel 西遊記. Now 黃帝內經, 傷寒論 and 本草 only; 1,422 tables scored, 456 skipped.  
- (C) Every gain along lines is still negative (about −1.7 to −2.3 bits): no table predicts the Voynich better than plain syllable frequency.  
- (C) Control: Hakka on its own text z +16.9 (was +12.0). Hakka on the Voynich −2.7.  
- (C) Highest z along lines: 信宜新宝 (Cantonese area) +2.6, 建宁 +2.6, two Hui tables from Urumqi +2.5 and +2.3; the largest expected from 45 null tables is +2.2. Before the change these four had no such lead (建宁 +0.3, the Hui table +0.4), and with only 20 shuffles z is rough.  
- (U) New: the 15 tables with few syllables (northwest, Hui, Dungan, modern Dunhuang) average z +1.1, the 30 southern ones −1.0; with the novel it was −0.1 and −0.3. The tables of a group are alike, so this is one or two observations, not 45. Open check: train on the other half of the texts, more shuffles, and give the same model a Voynich with stirred lines.  
Verdict unchanged for now: no dialect found.  

## The northwest lean checked (2026-12-30)  
`dialect_sweep.py --lean`: the same 45 tables, trained on each half of the medical texts, 60 shuffles, beside 10 Voynich texts with the words of each line stirred. Output: probes/dialect_sweep_lean.out.  

| group | half A | half A, stirred | half B | half B, stirred |  
|---|---|---|---|---|  
| 15 northwest tables | +0.9 | +0.7 | +0.8 | +0.7 |  
| 30 other tables | −1.0 | −0.9 | −0.9 | −0.7 |  

- (C) The lean is stable in both halves, but a stirred Voynich shows it just as much. It comes from which syllables the Voynich has and not from their order, so it is no sign of a northwest dialect.  
- (U) Likely reason: the northwest tables have few different syllables, the southern ones many.  
- (C) For nearly every table the real and the stirred Voynich score within half a point of each other, 信宜新宝 (+2.0 / +1.8) and 建宁 (+1.4 / +1.4) too. A z along lines from this sweep must be read beside its stirred value.  
