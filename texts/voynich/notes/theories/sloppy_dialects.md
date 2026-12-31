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
- The ten measures never look at which sounds end a syllable; that count is in chinese_sino_tibetan.md (-l 󿐚 / -r 󿐃 30.6 % against about 13 % stops in 西遊記, 15–19 % in 黃帝內經: too many for stops alone)  
- Japanese is near because of what is measured: short pieces (2.4 signs, Voynich 2.1–2.6, Chinese 3.0) and few same syllables in a row. It fails on regularity inside the syllable (h1−h2 1.6–2.8 deviations too low), and 84 % of its syllables end in a vowel, against about 34 % open ones in Voynich by our reading  
- The Japanese sample is poor: a biography full of foreign names (Hans Schmidt)  

### Why the final stops show so little (coda_classes.py endings)  
1. **Few syllables have one.** 黃帝內經, share of syllables:  

| dialect | -p | -t | -k | together | -n -ŋ -m |  
|---|---|---|---|---|---|  
| Cantonese | 1.6 % | 7.0 % | 10.5 % | 19 % | 32 % |  
| Hakka (Meixian) | 1.5 % | 11.8 % | 5.6 % | 19 % | 32 % |  
| Min (Taiwan; -ʔ 3.6 % besides) | 0.8 % | 8.6 % | 5.4 % | 15 % | 32 % |  
| Tang | 1.4 % | 5.9 % | 7.3 % | 15 % | 30 % |  
| Wu (Shanghai) | 0 | 0 | 0 | 0 (-ʔ 19 %) | 24 % |  
| Beijing | 0 | 0 | 0 | 0 | 32 % |  

2. **The measures count signs, not sounds.** Cantonese against Beijing: 十 sap / ʂʅ (3 / 2 signs), 國 gwok / kuo (4 / 3), but 六 luk / liou (3 / 4); much of the difference cancels out.  
3. **Sloppy spelling can merge the stops.** If -p -t -k were all written l 󿐚 (Korean has -l < -t): 十 sap, 一 jat, 六 luk → sa󿐚, ja󿐚, lu󿐚. Illustration, not a reading.  
4. **The key allows one sound per sign**, but the signs stand in several places:  
   - l 󿐚: start 13 % (lchedy 󿐚󿐌󿐏󿐆󿐉󿐗), end 55 % (dal 󿐉󿐐󿐚, chol 󿐌󿐏󿐔󿐚, okal 󿐔󿐢󿐐󿐚), rest in the middle or alone  
   - r 󿐃: start 5 %, end 76 % (dar 󿐉󿐐󿐃, chor 󿐌󿐏󿐔󿐃)  
   - l- at the start and -t/-k at the end cannot both be found by this key  

- So the weak effect does not speak against a southern dialect; it does not speak for one either  
- ★ l 󿐚 ends 15.4 % of words, r 󿐃 15.0 %. Together they are twice the stops of Tang or Min (15 %), **either one alone has the right size**. This agrees with our "south" option (l 󿐚 = stop, r 󿐃 = open syllable with a mark). Only a match of size, counted per word, not per syllable  
- ★ **Dialects that said -r or -l where others say -t** (final_liquids.py)  
   - Old northwest: in the Dunhuang table (Chinese in Tibetan letters, 8th–10th c.) no syllable of the text ends in -t, 8.2 % end in -r/-l: 月 ɦgwar, 日 ʑir; -k and -p stay: 國 kog, 六 lug, 十 ɕib. User: this was the pronunciation, not a spelling habit. Agreed: Tibetan has a final -d and writes the other stops as -g, -b, so a heard -t would have become -d. (Sino-Korean -l < -t is a parallel)  
   - Alive today: 都昌左里 (Duchang, Gan, Jiangxi) has -l in 98 % of the old -t words: 月 ȵiol, 日 ȵil, 一 øil, 八 pal, 七 dʑil; 10.2 % of all syllables. The only one of 756 tables with enough of these words  
   - **The same table is 7th of 1,169 in the letter-key fit** (3.542). Suggestive, not proof: the other Gan tables near the top have no -l, and that key fit does not give l 󿐚 or r 󿐃 a sound of its own at the word end  
   - Size: 8–10 % against 15 % each for final l 󿐚 and r 󿐃; one of them could be this ending only with a second use besides  
- Next test: a key in which l 󿐚 and r 󿐃 have separate sounds at the start and at the end of a word, and the ending frequencies against -p -t -k -n -ŋ -m of each dialect  

## Letter keys: a small, steady lead for Tang and for Gan (key_fit.py --sloppy, key_fit_repeat.py)  
Fixed first: key_fit dropped every ŋ of the new readings (voŋ → vo); earlier runs with Min, Wu, Hakka are replaced.  
- **Tang (盛唐, 中唐 tables) leads** in both directions (odd → even pages, even → odd), at 0, 5 and 15 % misspelling, 6 seeds each: 3.56–3.66 bits against 3.68–3.77 for Arabic, Latin, Hebrew; other Chinese 3.72–3.92. Not with scrambled words (there Hebrew leads), so it is about the order of the signs  
- It hangs on the reconstruction: 盛唐 is 39th of 1,169 models, Unihan's Tang (another reconstruction) 300th, behind Arabic (116th), Hebrew, Latin  
- **Many of the top 40 are Gan dialects of Jiangxi and dialects of eastern Hubei**: 上栗, 安义, 都昌, 奉新, 东乡, 进贤, 樟树; 蕲春, 新洲, 鄂州, 大冶, 浠水, 团风; also 石城, 宁都 (Hakka, Jiangxi). The first (博白永安, 3.426) has only 17 letters: probably misread. By eye, no test of the grouping  
- They are not easy models in general (`control`): on disguised Cantonese and Latin the 40 do no better than others (correlation 0.02, 0.21), on Arabic a little (0.50)  
- What helps: many syllables without an initial (correlation −0.7), few in h-, many in -n  
- Key under 安义, 蕲春, 石城: o 󿐔 = o, a 󿐐 = a (or u), e 󿐆 = ee 󿐆󿐆 = e, y 󿐗 = n, iin 󿐀󿐀󿐁 and r 󿐃 mostly ŋ, ch 󿐌󿐏 = s/ts, k 󿐢 = t 󿐣 = i (a medial). The vowels and the nasal iin agree with our reading; k and t as vowels and y = n do not  
- **Not a solution:** 3.5 bits is what a real Chinese text gets under a *wrong* dialect (Cantonese text under other dialects 3.43; under its own 2.45)  

## Next  
- a second reconstruction and a second text for the Gan group; test the region with a proper dialect map  
- why k and t behave like medials: compare with "k/t/p carry no sound of their own"  
- Japanese syllables: same key fit (not run)  

## Under our key: no dialect stands out once matching is graded (freq_candidates.py --dialect-fit, sound_similarity.py, 2026-12-23)  
The old texts were read in each variety and every character was scored against each of our syllable classes by one similarity: onset × medial × vowel (distance in height, backness, rounding) × coda × ending, kept from 0.35 up. A match found only after stripping qo counts 0.9, after o 0.8. Result in probes/dialect_fit.out.  
- Wu 1853 has the best rank correlation (ρ +0.22) and Min 1604 the best overlap (0.359); Hakka, Min today and Old Mandarin follow close behind; Tang, Cantonese and Mandarin come last.  
- Every variety scores the same with its readings shuffled over its characters (±0.01). Under our key the frequency of words carries no dialect signal; only the syllable inventory does. With graded matching Hakka and Min today leave no Voynich syllable without a candidate (0 %), so the 'none' share no longer separates them.  
- Medical books only, without the novel (2026-12-31, now in dialect_fit.out): every variety fits a little worse (overlap 0.31–0.35), Wu 1853 best (0.350, ρ +0.25), Min 1604 next (0.345), Tang last (0.310). All but one still do no better than with shuffled readings; the exception, the Old Uyghur letters (+0.012), covers only 46 % of the text. So no dialect wins.  
- The earlier yes/no-pattern run put Hakka and Min today first by a small margin; that edge disappears with graded vowels.  
- The key-free letter test above, where Tang led, is still the only dialect result that is not shaped by our own key.  

## What each variety lacks, in both directions (dialect_fit.out, gap lists, 2026-12-23)  
Voynich side: the best character per frequent Voynich syllable, averaged over tokens.  
- Min today 0.92, nothing frequent below 0.6. Hakka 0.90, which lacks ə + ŋ (Šeng, Heng, Keng; best siuŋ 0.54). Tang and Cantonese 0.86, which lack -ian (Nian, Kian), because 年 見 are Tang nen ken and Cantonese nin gin, with no i medial. Wu 0.83, which merged -n into -ŋ (Kian, Kuan). Old Mandarin and Mandarin lack every -l (stop) syllable.  
Variety side: frequent syllables of the old texts that no Voynich syllable written at least 20 times comes near.  
- The same two holes in every variety:  
  - stopped p- and t- syllables: 八 百 伯 paˀ, 得 的 直 tiˀ, 不 pəˀ (1.5–3 % of text);  
  - labial syllables with -n or -ŋ: 聞 文 問 bun/vun/ɱun, 半 般 pan, 方 房 paŋ/hŋ, 萬 晚 van.  
- Either a labial onset hides behind another glyph, or the stopped ti/pa syllables are written in a way our key reads otherwise. Matches the known rarity of p/f.  
- Key wiggles per variety: for every Voynich syllable written at least 50 times, the best character, and which part of it misses, weighted by tokens.  
  - Min today needs only two: e/ee read as i (63 % of what is missing: 生 升 sing for shedy) and d as l (27 %: 年 lian; Min merges n and l).  
  - Hakka: aiin as -ien (a → e 30 %: 年 ŋien, 見 kien), edy as -uŋ/-in (26 %), uan without the u (12 %).  
  - Tang and Cantonese: aiin without the i medial (50 %: Tang nen ken, Cantonese nin gin).  
  - Wu: a as ɑ and -n as -ŋ.  
  - Old Mandarin and Mandarin: half of what is missing is the stop.  
- Both ways: no frequent Voynich syllable lacks a good character in every variety; all but three (KEUˡ, Nuan, pᵊ) fit one variety perfectly. The question is therefore one variety, not the union.  
