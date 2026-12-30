# Wrong genre? Sequence test trained on Buddhist, dharani and verse text (2026-12-23)  

Question (user, after the grammar showed formulaic parallel text): the sequence test trained on medical prose and a novel; Dunhuang and Uyghur Chinese was mostly Buddhist. Does a matching genre wake up a variety?  

Texts: zh.wikisource raw pages in probes/data/buddhist/ (fetch.py, README.md).  
- buddhist: 心經, 金剛經, 阿彌陀經, 7.9k characters  
- dharani: 大悲咒, 楞嚴咒 (with short mantras), 往生咒, 4.7k characters (準提咒 and 消災咒 pages not found)  
- verse: 千字文, 詩經 (verse lines only, no commentary), 離騷, 九歌, 36.9k characters  
- medical: the old default, 789k characters  

Probes: `sequence_fit.py --genre=…` (outputs sequence_fit.<genre>.out), `genre_patterns.py` (genre_patterns.out).  

## Sequence test: z per variety (inside words / along lines)  
| variety | medical | buddhist | dharani | verse | all |  
|---|---|---|---|---|---|  
| Min 1604 | +0.1 / −1.1 | −2.0 / −1.3 | +0.8 / +2.0 | +0.2 / +0.3 | −0.6 / −0.3 |  
| Min today | +0.0 / −0.7 | −0.3 / −0.4 | +0.5 / +2.9 | −0.3 / +0.4 | −0.6 / +0.5 |  
| Wu 1853 | +0.2 / +0.0 | −0.9 / −1.5 | −2.1 / −2.0 | +0.1 / −0.9 | +0.0 / −1.3 |  
| Tang | −0.0 / +0.4 | −0.1 / −0.5 | +1.0 / +0.8 | +0.4 / +2.9 | +1.0 / +2.0 |  
| Cantonese | −0.6 / −1.0 | −0.7 / −0.6 | +0.3 / +0.5 | +0.9 / −0.7 | +0.9 / +0.0 |  
| Hakka | −0.3 / −0.4 | −0.5 / −0.3 | −1.0 / −0.7 | −0.4 / −0.3 | −0.4 / −0.0 |  
| D Dunhuang Tibetan letters | +0.4 / −0.2 | +0.6 / −0.0 | +0.4 / +0.5 | +1.6 / +2.2 | +2.1 / +3.3 |  
| U Old Uyghur letters | −1.9 / −2.0 | +2.0 / +1.2 | +0.5 / +1.1 | +2.3 / +4.1 | +1.2 / +2.4 |  
| 沙洲 today | −0.5 / −0.5 | +0.2 / +0.6 | −1.2 / −2.5 | +0.4 / +1.2 | +0.6 / +1.4 |  
| 酒泉 today | −0.4 / −1.2 | −0.4 / −1.1 | −1.6 / −2.1 | +0.1 / +0.6 | −0.1 / −0.6 |  
| 张掖 today | −1.5 / −0.8 | −1.4 / −1.0 | −0.3 / −0.4 | +0.3 / +0.8 | −0.5 / +0.6 |  
| 蘭州 today | −0.7 / +0.3 | +0.4 / +1.0 | +1.2 / +0.7 | +0.1 / +0.8 | +0.3 / +1.2 |  

## Calibration: the genre's held-out half written as Hakka, Hakka row z at 0 / 30 / 60 / 90 % noise  
| genre | 0 % | 30 % | 60 % | 90 % |  
|---|---|---|---|---|  
| medical | +12.5 | +9.4 | +4.9 | +0.9 |  
| buddhist | +24.0 | +16.4 | +5.1 | −0.0 |  
| dharani | +12.1 | +9.2 | +2.5 | −0.8 |  
| verse | +16.3 | +12.5 | +5.2 | +0.4 |  
| all | +23.8 | +15.1 | +4.8 | −0.6 |  

Null spread: on the same Hakka-encoded text, the wrong varieties scatter up to ±4–6 in the small genres (Min today +5.9 under buddhist, 沙洲 −4.3 under dharani). So |z| ≤ 4 in the small genres is noise.  

- The test can see in every genre: a true key with ≤ 30 % wrong syllables gives z +9 to +16, and the small formulaic texts work as well as 789k characters of prose.  
- No variety comes close in any genre. The highest is U along lines under verse (+4.1), then D under all (+3.3). Both are inside the null spread.  
- (weak hint) D and U move from flat or negative under medical to +1…+4 under verse and all. U goes from −2.0 to +4.1 along lines. The direction fits "the Voynich is formulaic, not prose", but no single cell is significant. This is weakened, not rejected.  

## Does the genre itself show the Voynich line patterns?  
z against shuffles. A line is a phrase between punctuation and a word is a character; the Voynich uses its own lines and words. X X and frames are shuffled inside lines, openings by line order.  

| text | lines | words/line | X X | X _ X | X a X b | same opening d1 | d2 |  
|---|---|---|---|---|---|---|---|  
| Voynich, whole first word | 4360 | 8.6 | +0.5 | +4.2 | +5.9 | +0.8 | +2.9 |  
| Voynich, first letter | 4360 | 8.6 | +0.8 | +5.2 | +5.3 | **−5.7** | +11.4 |  
| medical (corrected 2026-12-30) | 44615 | 4.5 | −17.2 | +15.4 | +16.5 | +101.9 | +161.0 |  
| buddhist | 1572 | 5.0 | −3.9 | +12.5 | +15.8 | +9.6 | +4.5 |  
| dharani | 977 | 4.8 | −11.0 | +11.2 | +5.2 | +12.7 | +13.2 |  
| verse | 8841 | 4.1 | +4.9 | +7.5 | +13.8 | +52.6 | +71.3 |  

- (C) All four Chinese genres have the A B A and X a X b frames, the medical books too (或緩或急, 一逆一從, 如炙如火). The frames do not tell the genre and do not speak against a medical text. Dharani has them because of doublings like 薩婆薩婆, 摩囉摩囉, 呼嚧呼嚧, 度盧度盧.  
- The medical books avoid plain X X doubling (−17), as dharani do (−11); the Voynich is at chance (+0.5).  
- (U) No Chinese genre alternates its line openings. All show runs instead: the same opening on neighbouring lines (d1 positive), from refrains, repeated stanzas and litany formulas. The Voynich ABAB opening pattern (d1 −5.7, d2 +11.4) is at the letter level. The fair comparison, initials instead of characters, is below.  

## Fair comparison: the first sound of each line  
Each Chinese line's first character is replaced by the initial consonant of its reading. This is the same coarsening as the Voynich first letter. Hakka (K) and Dunhuang Tibetan letters (D) give the initials.  

| text | same opening initial d1 (K) | d2 (K) | d1 (D) | d2 (D) |  
|---|---|---|---|---|  
| Voynich, first letter | **−5.7** | +11.4 | | |  
| medical (corrected 2026-12-30) | +38.3 | +47.9 | +42.4 | +49.4 |  
| buddhist | +2.7 | +2.4 | +3.7 | +3.1 |  
| dharani | +7.2 | +8.6 | +6.0 | +7.3 |  
| verse | +14.0 | +18.5 | +16.2 | +18.3 |  

- (C) No Chinese genre alternates its line-opening sound either. Verse, dharani and Buddhist text repeat it on neighbouring lines (d1 positive), and so do the medical books, most of all.  
- The Voynich avoids the same first letter on the next line and favours it two lines on. None of these Chinese genres does that, whether read in Hakka or in Dunhuang spelling.  
- Corrected 2026-12-24: the Voynich lines do not alternate either; they only avoid the opening letter of the line above (notes/grammar.md). No Chinese genre does that. It looks like a writing habit at the left margin, not two kinds of line.  

## Verdict  
The genre matters for the patterns, not for the key. All four genres share the Voynich's X a X b frames. A Buddhist, dharani or verse model gives no variety a significant fit, although the test detects a true key at 30 % noise with z ≥ 9 in every genre. Old Uyghur and Dunhuang Tibetan letter readings drift slightly upward under verse, but stay inside the noise.  

## Rerun without the novel (2026-12-29)  
The "medical" column above was trained on the three medical texts **and** the novel 西遊記. In `sequence_fit.py` "medical" is now 黃帝內經, 傷寒論 and 本草 only; the old mix is `--genre=medical_novel`. z on the medical texts alone (inside words / along lines): Tang +2.2 / +1.0, Min 1604 +0.7 / −1.1, Min today −1.1 / −1.5, Wu −0.4 / −1.3, Cantonese −2.1 / −2.4, Hakka −2.6 / −3.3, Dunhuang +0.4 / −0.4, Old Uyghur −1.9 / −1.1, the four northwest dialects of today −0.8 to +1.1. Still no variety near the +18 of a true key with 30 % errors.  

## Line patterns rerun without the novel (2026-12-30)  
The medical rows in the two pattern tables above were wrong, for two separate reasons.  

- **The novel** 西遊記 brought the doubling: 個個, 哥哥, 爺爺, 看看. Alone it has X X +43 and X _ X −8; the medical books alone have X X −15 to −17 and X _ X +14 to +15.  
- **An error in the script** gave "at chance" for the line openings. The medical phrases were drawn as a random sample, which scrambles their order, and the measure compares neighbouring lines. The medical books in text order give +102 to +129; the same lines scrambled give −0.2. The script no longer samples.  

What changes  
- "The frames mark liturgical and verse text, not prose" is withdrawn. A medical text is as possible as the others on this point.  
- What stays: the Voynich avoids the opening letter of the line above (−5.6). All four Chinese genres repeat it. A Chinese phrase is about 4–5 characters and not a written line, so this compares phrases with lines.  
