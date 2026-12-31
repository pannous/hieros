# ★ Dunhuang: Chinese in Tibetan letters, 8th–10th c.  
Real Chinese written by ear in a foreign alphabet, without tones: the situation we suppose for the Voynich text.  
- table: Zhou Jiwen & Xie Houfang, 敦煌吐蕃漢藏對音字彙: 1,400 characters, 2,521 spellings from 18 manuscripts, with the Tibetan letters and the line of each → probes/data/mcpdict/藏文唐宋西北方音.tsv  
- examples: 月 ɦgwar, 日 ʑir, 國 kog, 六 lug, 十 ɕib  

## How the old finals were written (probes/silk_road_scripts.py)  
| old final | written |  
|---|---|  
| -t | **-r 79 %**, -d 4 % |  
| -p | -b 75 % |  
| -k | -g 90 % |  
| -m | -m 90 % |  
| -n | -n 93 % |  
| -ŋ | -ŋ 71 %, open ~28 % |  

- the writers had a final -d and did not use it: -t was pronounced -r in that dialect (U); Old Uyghur spellings agree (62 % -r), so two scripts show it. -r 󿐃 as old -t stays possible  
- against: only about 5 % of running syllables are old -t, -r 󿐃 ends 15 % of Voynich words; it needs a second source  
- letter key: Tibetan spellings 3.64–3.70 bits, no better than Latin (3.60–3.68)  

→ words in the labels (月 in the Moon rings, month names in -r): dunhuang_labels.md  

## Also here  
- PT1249, vinaya text, characters and transliteration aligned (Takata 2025): probes/data/foreign_spellings/papers/PT1249_Tibetan_script_Chinese_2025.pdf , https://www.orientalstudies.ru/rus/images/pdf/journals/PPV_22_4_63_2025_15.pdf  
- Takata, Multilingualism in Dunhuang: probes/data/foreign_spellings/papers/Takata_multilingual_Dunhuang.pdf  
- Brahmi and Sogdian spellings of Chinese: probes/data/foreign_spellings/uyghur/kyoto_73222…pdf, kyoto_66751…pdf  
- print only: Takata 1988 敦煌資料による中国語史の研究 (Kyoto has only a summary online); Takata 1993 (Long Scroll)  

## ★ Where we came back to it (2026-12-22)  
(U) Not claimed: an exact match. Claimed: a dialect **similar** to it.  
| Point | Voynich | Dunhuang | Does it single out the northwest? |  
|---|---|---|---|  
| old -t as -r | ar 󿐐󿐃 or 󿐔󿐃 okar 󿐔󿐢󿐐󿐃 | 月 gwar, 日 ʑir, 一 ʔir, 八 par | **yes**, only here and in Uyghur letters |  
| n written d | d 󿐉 = nᵈ | 那 da, 奈 de | **yes**, but we took this reading from there, so it is no second witness |  
| 月 | okar 󿐔󿐢󿐐󿐃 | gwar | **yes** for the -r; the word is common everywhere, not only near the Moon |  
| -r beside -n | chedar 󿐌󿐏󿐆󿐉󿐐󿐃 chedaiin 󿐌󿐏󿐆󿐉󿐐󿐀󿐀󿐁 | -r 4 %, -n 15 % of characters | partly, a few Anhui tables too |  
| about 17-18 letters | f57v ring | Uyghur letters, the neighbours | partly |  
| share of -n, -m | 15.6 %, 2.6 % | 13.7 %, 3.2 % of running text | no, most Chinese fits |  
| 東 宮 度 星 | oteody 󿐔󿐣󿐆󿐔󿐉󿐗 okeody 󿐔󿐢󿐆󿐔󿐉󿐗 oteo 󿐔󿐣󿐆󿐔 chedy 󿐌󿐏󿐆󿐉󿐗 | toŋ koŋ do seŋ | no, fits most dialects |  
| low h2 | 1.9-2.0 | 2.16-2.51 for Chinese | no, all Chinese |  

### Endings in running text, Dunhuang sounds on our five Chinese texts  
| | open | -n | -ŋ | -k (g) | -t (r) | -m | -p (b) |  
|---|---|---|---|---|---|---|---|  
| Dunhuang | 56 % | 13.7 | 12.7 | 7.2 | 5.9 | 3.2 | 1.2 |  
| Voynich words | y, o: 26 % | 15.6 | dy 17.5 | l 15.4 ? | r 15.0 | 2.6 | ? |  

### New idea: -r = old -t and -l = old -k (C)  
- then ol 󿐔󿐚 = 浴 jog and dol 󿐉󿐔󿐚 = 木 (ɦbog, mo), both already our candidates, and okar 󿐔󿐢󿐐󿐃 = 月 gwar  
- it explains why both letters exist and both are common; it is the "south" option of beliefs.md with -r closed as well  
- **against:** -r and -l together end 30 % of words, old -t, -k and -p only 14 % of syllables. A related dialect does not cure that, since every Chinese dialect has about this share. So some -r and -l must be something else, for instance 兒 or open syllables  
- **tested 2026-12-31** (probes/sound_shares.py --stops → sound_shares_stops.out, medical books only):  
  - **The share fits after all, for -l and -r together.** The 14 % above came from texts with the novel. In the medical books -p -t -k are 15 to 21 % (Hakka 20.8, Cantonese 20.9, Dunhuang 18.0, Min 15.8 and 16.3, Tang 14.9). The Voynich has -l 10.9 + -r 10.7 = 21.6 % of the syllables in our cut (30 % of the words).  
  - Vowels: in Chinese -t follows the vowels of -n and -k those of -ŋ (pairing +0.03 to +0.89 in six varieties). With -r as -t and -l as -k the Voynich gives +0.19 to +0.22 in every part: right direction, small. It rests on -r taking a more often than -l (B 67 against 45 %), and a or o also follows the sign before (small_word_al_ol.md), so it is weak support.  
  - The balance moves as in real books: -k for every -t 0.7 to 1.8 in Dunhuang readings; -l for every -r 1.2 in A, 2.0 in the baths, 1.0 in the stars, 0.6 in herbal B.  
  - **Against two separate sounds:** between al and ar, ol and or the next word chooses: r before a-, l before k- (small_word_al_ol.md). -t and -k are part of the word and do not do that.  
  - **Against stops at all:** -l and -r almost never follow e 󿐆 (under 1 %), while Chinese -t is common after e and i (一 日 七 必 結 節). The words with these vowels would have to be written differently.  
  - Standing: -r = -t beside -l = -k is weakened; one merged stop written -l or -r by the next sound stays open and now has the right size; the rule holds in all words, -r before a, o, y and -l before the rest (small_word_al_ol.md).  

## Original spellings as varieties (2026-12-23)  
User: "rather use original material with unknown phonetics" than reconstructions. So the Tibetan-letter table (Zhou & Xie, 1435 characters, the most-cited spelling each) and the Old-Uyghur-letter table (886 characters) are now varieties D and U in freq_candidates.py, read letter by letter (`letters()`):  
- prefix and superscript letters drop out of the onset (brtan 旦 → tan, bzaŋ 藏 → zaŋ); a root with subscript r/l counts as the liquid (klu 樓 → lu, kʰri 立 → ri)  
- the a-chung ɦ inside a rhyme only separates vowels  
- final -r/-l is its own ending class, "liquid", which fits our -r and -l at full value: 一 ʔir = ol 󿐔󿐚 1.0, 月 ɦgwar = okar 󿐔󿐢󿐐󿐃 1.0  
- final -g -b -d -s (Tibetan) and -q -h (Uyghur) mark a stopped syllable  

| test | Dunhuang letters | Uyghur letters | best other |  
|---|---|---|---|  
| graded match (best character per syllable) | 0.91, 79 % coverage | 0.80, 49 % coverage | Hakka 0.95, Min today 0.92 |  
| overlap / ρ against shuffled readings | 0.336 / +0.19 vs 0.341 / +0.20 | 0.353 / +0.21 vs 0.335 / +0.18 | all flat |  
| sequence test z (inside words, along lines) | +0.4, −0.2 | −1.9, −2.6 | Hakka text at 60 % noise: +6.0 |  
| held-out topics, automatic | fails (ratios 0.90–0.97) for the pooled varieties | | |  

- Dunhuang gaps both ways are the same as before: its labial syllables are missing in the Voynich (聞 bun, 方 bwaŋ, 萬 ban, 凡 bam). We have no word for m/b-, and the old reading is m written b.  
- The held-out hand list (semi-blind) gave recipes A 2.83, but on 102 tokens, beating 80 % of shuffled controls. Herbal A 1.11 was already there before. Neither is evidence.  
- (U) Verdict: the original spellings do not rescue the sequence signal. Either the key misreads more than about 60 % of syllables, or the text is not Chinese read this way.  

## Modern northwest dialects and d = n/m/b (2026-12-23)  
User popup: "d = n/m/b test", "Modern NW tables". Added 沙洲 (Dunhuang today), 酒泉, 张掖 and 蘭州 as test-only varieties (freq_candidates.NORTHWEST_TODAY, not dictionary columns).  

| variety | graded match | below 0.6 | sequence z (inside words, along lines) |  
|---|---|---|---|  
| Dunhuang, Tibetan letters (9th–10th c.) | 0.91 | 6 % | +0.4, −0.2 |  
| Dunhuang today (沙洲) | 0.85 | 14 % | −0.5, −0.5 |  
| Jiuquan today | 0.80 | 22 % | −0.4, −1.2 |  
| Lanzhou today | 0.80 | 19 % | −0.7, +0.3 |  
| Zhangye today | 0.77 | 35 % | −1.5, −0.8 |  

- The modern northwest fits worse than the old Tibetan-letter spellings: it lost the -r (old -t) and merged its codas. The sequence test is flat for all of them.  
- d = n/m/b (the "d also b-" variant) gives the best graded match of all variants: 0.860 against 0.853 canonical. The gain is in Min 1604 (+0.026), Min today (+0.017) and Lanzhou (+0.030), but only +0.001 for the Dunhuang letters themselves, and the distribution test is flat (Δρ +0.003). It is harmless to allow, but it is no evidence.  
