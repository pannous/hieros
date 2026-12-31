# Endings as tone marks? (2026-12-23)  

Source: probes/tone_endings.py → probes/tone_endings.out. Tones come from chinese_varieties.tones(); entering syllables get their own category (入). The comparison is Voynich syllables (prefixes left out) against six old varieties reading the old texts, token weighted. Old Mandarin is left out because it lost the stop endings and has no tones in its table.  

Voynich endings by share of syllables: open 34.6 %, y 17.2 %, dy 12.4 %, l 10.9 %, r 10.7 %, iin 8.0 %, in 3.2 %, m 2.0 %, d 1.1 %.  

| measure | Voynich endings | Chinese tones | Chinese codas |  
|---|---|---|---|  
| (c) the vowel predicts it (I/H) | 0.282 | 0.08–0.20 (mean 0.13) | 0.13–0.29 (mean 0.23) |  
| (b) the onset predicts it | 0.097 | 0.10–0.33 | 0.16–0.24 |  
| (a) sorted share profile, distance | — | 0.05–0.34 | 0.08–0.30 |  

- (c) is the discriminator, and it points to codas. The vowel before the ending predicts it as strongly as a vowel predicts a coda in Min 1604 (0.289) and Min today (0.267). That is above every variety's vowel → tone value. Examples: a + iin (daiin 󿐉󿐐󿐀󿐀󿐁), e + dy (chedy 󿐌󿐏󿐆󿐉󿐗).  
- (b) The endings depend on the onset less than either tones or codas do in Chinese. Only Tang tones are as low (0.096). The yin/yang split by onset voicing, which ties tone to onset, leaves no trace in the endings.  
- (a) The share profiles don't settle it. Wu tones are close (0.05) but Tang tones are far (0.34), and the codas range from 0.08 to 0.30.  
- Caveat: the vowel and the ending come from the same written string, so a spelling convention (a + iin) would raise (c) whatever the sounds are.  
- Medical books only, without the novel (2026-12-31): the vowel predicts tones 0.10–0.21 (mean 0.14) and codas 0.15–0.36 (mean 0.23), so (c) still points to codas. In (b) both go up (tones 0.21–0.40, codas 0.14–0.37), so the Voynich endings (0.097) depend on the first sound even less than any Chinese variety; the low Tang tones came from the novel.  
- Verdict: "endings = tone marks" is weakened, not rejected. The endings behave like codas. The -l/-r stop/open hint is compatible with either reading, because the entering tone is a coda property.  
