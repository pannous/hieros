# Held-out topic prediction (2026-12-23)  

Source: probes/heldout_topics.py → probes/heldout_topics.out. Odd folios train, even folios test (fRos counted as f86); Currier A and B scored apart.  
Prediction from the Chinese side only. A Voynich word is predicted for a topic when the top 3 candidates of one of its syllables include a topic character, using six old varieties and the similarity matrix with no section shares. The prediction list is frozen before scoring.  
Score: the topic share of the predicted words' tokens on even pages divided by the base share. Controls: random words of matched frequency (200) and readings shuffled over characters (30). Old Mandarin is not used.  

## Automatic topic characters (blind): herbal = 本草, pharma and recipes = 傷寒論, each the 60 characters most over-represented against the other classics  

| topic | lang | words | ratio | above random | above shuffled |  
|---|---|---|---|---|---|  
| herbal | A | 265 | 0.97 | 1 % | 10 % |  
| herbal | B | 318 | 0.98 | 71 % | 90 % |  
| pharma | A | 265 | 0.93 | 31 % | 7 % |  
| recipes | A | 265 | 0.97 | 52 % | 47 % |  
| recipes | B | 340 | 0.92 | 0 % | 0 % |  

The predicted words are not more typical of their topic than chance; herbal A is even below matched random words.  

## Calibration: the same pipeline on the classics written with our key as Hakka (300-character pages)  

| noise | herbal (本草) ratio, above random | recipes (傷寒論) ratio, above random |  
|---|---|---|  
| 0 % | 1.20, 100 % | 1.01, 100 % |  
| 30 % | 1.14, 100 % | 1.01, 80 % |  
| 60 % | 1.07, 98 % | 1.00, 93 % |  

This is an upper bound, because the topic characters come from the same texts. Even so, the pipeline finds the herbal topic at 60 % noise. In the Voynich herbal pages it finds nothing (0.97 in A, 0.98 in B). Recipes is weak even in the calibration.  

## Hand list (notes/topic_readings.md, semi-blind: written looking at all pages; its 55 source words left out)  

| topic | lang | words | ratio | binomial p | above random | above shuffled |  
|---|---|---|---|---|---|---|  
| herbal | A | 185 | 1.12 | 3e-8 | 100 % | 100 % |  
| bath | B | 91 | 1.12 | 0.02 | 84 % | 87 % |  
| recipes | B | 20 | 1.29 | 0.02 | 96 % | 87 % |  
| pharma | A | 68 | 0.99 | 0.5 | 68 % | 87 % |  
| herbal | B | 216 | 0.98 | 0.6 | 32 % | 23 % |  

Herbal A transfers to other words, but probably through the spelling: the predicted words share syllables with the source words (chy, cthy, sho, oty …), and a syllable's topic lean is a fact about the Voynich text, not about Chinese.  

## Typical words on odd pages: do the Chinese-predicted ones hold up better on even pages?  

No consistent difference. For example, pharma A gives 1.87 for predicted words against 2.45 for the rest (automatic list), and herbal B gives 3.22 against 1.64 on only 4 words (hand list).  

## Without the novel (2026-12-31): the blind test loses its power for herbal  

Characters now come from the medical books only (heldout_topics.out). The tables above are the first run of 2026-12-23, with the novel.  

| list, topic | lang | with the novel (rerun) | medical books only | above random / shuffled |  
|---|---|---|---|---|  
| blind, herbal | A | 1.00 | 1.01 | 0 % / 0 % |  
| blind, recipes | A | 0.95 | 1.05 | 100 % / 100 % |  
| blind, recipes | B | 0.97 | 0.94 | 0 % / 0 % |  
| hand, herbal | A | 1.11 | 1.11 | 100 % / 100 % |  
| hand, herbal | B | 1.11 | 1.14 | 93 % / 63 % |  
| hand, bath | B | 0.93 | 1.04 | 90 % / 100 % |  
| real Chinese (Hakka, no noise), herbal | | 1.13 | 1.02 | 100 % / 90 % |  
| real Chinese (Hakka, no noise), recipes | | 0.99 | 1.04 | 100 % / 100 % |  

- Real Chinese itself now reaches only 1.02 for herbal. So the failure of the blind herbal prediction no longer speaks against Chinese: the test cannot see it.  
- Recipes goes up in A and down in B, so it says nothing either way.  
- The bath words of the hand list come back from 0.93 to 1.04 (chance about 1 in 5): no proof, but no longer a failure.  

## Verdict  

- This is weakened, not rejected (one failed test). The only blind prediction fails for herbal, 0.97–0.98; the calibration of 1.07–1.20 that made this count against Chinese needed the novel (see the section above), so this is now an open result.  
- Caveats:  
  - The calibration uses the same texts it predicts.  
  - Voynich herbal pages may not share 本草's vocabulary (e.g. drug names against descriptions).  
  - The automatic lists include common characters (一, 生, 甘), so predictions cover 265–340 words, which dilutes them.  
