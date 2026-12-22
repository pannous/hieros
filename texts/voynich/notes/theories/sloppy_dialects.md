# Sloppily spelled Chinese of an unknown dialect (2026-12-22)  
User: allow for misspelling; always include Min, Wu, Hakka, Cantonese and Tang; statistics before matching; split long words.  
Data: about 1,160 usable dialect and historical tables of 漢字音典 (of 1,880). Text: 黃帝內經, core varieties also 紅樓夢.  

## Syllable statistics without any key (probes/dialect_statistics.py)  
Ten measures, 0 = like Voynich, 1 = one standard deviation between languages. Long Voynich words are cut by our reading or, free of it, by the vowel rule used for the other languages. Every text keeps its best misspelling rate.  

| text, syllable by syllable | our cut A / B | vowel cut A / B |  
|---|---|---|  
| Chinese, best of 1,160 dialects | 0.59 / 0.80 | 0.26 / 0.43 |  
| Chinese, median dialect | 1.04 / 1.33 | 0.69 / 0.99 |  
| **Japanese** | **0.77 / 0.84** | **0.81 / 0.96** |  
| Hakka · Wu · Min | 1.08 / 1.32 · 1.36 / 1.15 · 1.19 / 1.33 | 0.71 / 0.99 · 1.02 / 0.78 · 0.84 / 1.07 |  
| Cantonese · Tang | 1.31 / 1.30 · 1.58 / 1.27 | 0.99 / 0.86 · 1.18 / 0.98 |  
| Basque · Turkish · Finnish · Latin | 1.3–1.9 | 1.2–1.7 |  
| Tibetan, Mongolian | 2.1–2.2 | 1.6–1.9 |  

- Splitting weakens the first result (whole words: Chinese 0.55, all others 0.9 and more): Japanese syllables come as close as a typical Chinese dialect. European syllables stay clearly further off  
- The best dialect is the best of 1,160 tries, the others had one; compare medians. Wenzhou and other southern Wu dialects are frequent among the closest  
- Misspelling needed: 2–10 % of sounds. Kinds of syllables in 4,000: Voynich 430–570 (our cut), 760–820 (vowel cut); exact Chinese 250–400  
- Withdrawn: "more kinds of words and yet more regular, so the variation follows rules" compared whole words with syllables  
- Limits: one text per non-Chinese language, no medical one; the signs count as sounds  

## Final stops and Japanese (user's questions; probes/coda_classes.py, 5 % misspelling)  
- Dialects by final stops, median distance (vowel cut A / B): **-p -t -k all kept 0.88 / 0.97**, some 0.96 / 1.07, none 1.01 / 1.18, only -ʔ 1.14 / 1.22. With our cut in signs the same but smaller (1.12 / 1.25 against 1.15 / 1.30), in our sounds slightly reversed (1.19 / 1.55 against 1.13 / 1.50)  
- The letter key fit does not prefer them: 3.868 bits against 3.815 without stops. Expected if -l/-r stand for several stops, but then no support either  
- The ten measures never look at which sounds end a syllable; that count is in chinese_sino_tibetan.md (-l/-r 30.6 % against about 13 % stops: too many for stops alone)  
- Japanese is near because of what is measured: short pieces (2.4 signs, Voynich 2.1–2.6, Chinese 3.0) and few same syllables in a row. It fails on regularity inside the syllable (h1−h2 1.6–2.8 deviations too low), and 84 % of its syllables end in a vowel, against about 34 % open ones in Voynich by our reading  
- The Japanese sample is poor: a biography full of foreign names (Hans Schmidt)  

## Letter keys: a small, steady lead for Tang and for Gan (key_fit.py --sloppy, key_fit_repeat.py)  
Fixed first: key_fit dropped every ŋ of the new readings (voŋ → vo); earlier runs with Min, Wu, Hakka are replaced.  
- **Tang (盛唐, 中唐 tables) leads** in both directions (odd → even pages, even → odd), at 0, 5 and 15 % misspelling, 6 seeds each: 3.56–3.66 bits against 3.68–3.77 for Arabic, Latin, Hebrew; other Chinese 3.72–3.92. Not with scrambled words (there Hebrew leads), so it is about the order of the signs  
- It hangs on the reconstruction: 盛唐 is 39th of 1,169 models, Unihan's Tang (another reconstruction) 300th, behind Arabic (116th), Hebrew, Latin  
- **Many of the top 40 are Gan dialects of Jiangxi and dialects of eastern Hubei**: 上栗, 安义, 都昌, 奉新, 东乡, 进贤, 樟树; 蕲春, 新洲, 鄂州, 大冶, 浠水, 团风; also 石城, 宁都 (Hakka, Jiangxi). The first (博白永安, 3.426) has only 17 letters: probably misread. By eye, no test of the grouping  
- They are not easy models in general (`control`): on disguised Cantonese and Latin the 40 do no better than others (correlation 0.02, 0.21), on Arabic a little (0.50)  
- What helps: many syllables without an initial (correlation −0.7), few in h-, many in -n  
- Key under 安义, 蕲春, 石城: o = o, a = a (or u), e = ee = e, y = n, iin and r mostly ŋ, ch = s/ts, k = t = i (a medial). The vowels and the nasal iin agree with our reading; k and t as vowels and y = n do not  
- **Not a solution:** 3.5 bits is what a real Chinese text gets under a *wrong* dialect (Cantonese text under other dialects 3.43; under its own 2.45)  

## Next  
- a second reconstruction and a second text for the Gan group; test the region with a proper dialect map  
- why k and t behave like medials: compare with "k/t/p carry no sound of their own"  
- Japanese syllables: same key fit (not run)  
