# Sloppily spelled Chinese of an unknown dialect (2026-12-22)  
User: misspelling must be allowed for, Min, Wu and Hakka always included, statistics before matching.  
Data: 1,104 usable dialect and historical tables of 漢字音典 (1,880 files; the rest are too small or not readable by the loader). Text: 黃帝內經.  

## ★ Word statistics without any key (probes/dialect_statistics.py)  
Ten measures (kinds of words, words used once, top-10 share, length, entropy, start–end tie, repeated and near-same neighbours); 0 = like Voynich, 1 = one standard deviation off.  

| text | distance |  
|---|---|  
| Voynich A, B (against their mean) | 0.10 |  
| **Chinese, 1 syllable = 1 word, 15 % of sounds misspelled** | **0.55 typical, 0.37 best dialect** |  
| the same, 30 % / 50 % / 0 % misspelled | 0.61 / 0.83 / 1.21 |  
| Min (Taiwan) / Hakka (Meixian) / Wu (Shanghai), best setting | 0.63 / 0.65 / 0.75 |  
| Tibetan syllables | 0.90 |  
| Latin, Turkish, Finnish, Basque, Japanese cut into syllables, best setting | 0.99–1.11 |  
| Chinese, 2 syllables = 1 word | 1.00 |  
| Trithemius cipher | 1.15 |  
| Arabic, Hebrew, Latin, Turkish as whole words | 1.65–2.4 |  

- Not an effect of short words: without the two length measures the order stays (0.53 against 0.86 and more)  
- Exactly spelled Chinese has far too few kinds of words (222–259 in 4,000; Voynich 1,440); misspelling supplies them  
- The dialect cannot be told: the best 15 lie within 0.36–0.42 and are spread over Shanxi, Gansu, Sichuan, Guizhou and Canton  
- Left over: Voynich has more kinds of words (1,440 against about 880) and is at the same time more regular inside the word (h1−h2 1.5–1.6 against 1.1). Random slips destroy regularity, so the variation in Voynich follows rules  
- Limits: 15 % is the best of the levels tried; one Chinese text; no medical text in Latin or Arabic; the scale of the distance comes from a set of texts that is mostly Chinese  

## Letter keys with the same misspelling (probes/key_fit.py --sloppy, key_fit_sloppy_*.out)  
One sign or sign group = one sound, on the corpus with the drawing-gap fix, 12 languages with Min, Wu, Hakka.  
- Calibration: disguised texts are still recognised at 15 % misspelling (12 of 12, Mandarin and Old Mandarin close) and 30 % (11 of 12). A Chinese text under the *wrong* dialect still fits better than under Latin, Arabic or Hebrew, so a missing dialect would show as "some Chinese"  
- Voynich: no such lead. Best Chinese against best other: 3.736 / 3.731 (0 %), 3.641 / 3.642 (15 %), 3.710 / 3.666 (30 %); the disguised texts reach 2.1–3.9 under their own language  
- By syllable parts of our reading (key_fit_syllables_sloppy_*.out): Arabic a little ahead (3.217 against 3.265; 3.252 against 3.262); at 15 % this version confuses the dialects itself, so it says little  

## Together  
The words are built like sloppily written Chinese syllables, but a key "one sign = one sound" does not turn their order into Chinese. Ways out: several spellings per sound chosen by rule (position, neighbour), signs that carry no sound, or a text that is not running prose (lists, names).  
