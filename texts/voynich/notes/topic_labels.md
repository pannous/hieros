# Topic words and labels by meaning, with graded sound matching (2026-12-23)  
Copy-free tests: no Chinese text needs to lie under the Voynich, only shared subject matter.  
Probe: probes/topic_labels.py → probes/topic_labels.out.  
Each Voynich syllable is scored against each character by graded similarity (sound_similarity), taking the best of Hakka, Min 1604, Wu 1853, Cantonese, Tang and Dunhuang letters.  
Prefixes and unreadable pieces are dropped (isomorph_cribs.units).  

## A  Section topic words  
- Voynich: the 25 words most enriched in each section, by log-odds within one Currier language (section_keywords.log_odds; at least 5 tokens on 3 pages).  
- Chinese subjects, 40 characters each:  
  - herbal: enriched in 本草 against 傷寒論 + 黃帝內經 (味主名治生谷平毒…);  
  - recipes: enriched in 傷寒論 (兩汗升二三湯去服…);  
  - sky: a fixed list of 天日月星辰… and the mansions;  
  - bath: a fixed list of 水浴湯洗沐… and body words.  
- Statistic: the fit to the section's own subject minus the mean fit to the other three subjects, so words that are easy to match cancel out.  
- Null: 200 draws of the same number of pages from the section's language pool, with the enrichment recomputed.  

| section | own subject | excess | null | z |  
|---|---|---|---|---|  
| herbal A | herbal | −0.033 | +0.026 ± 0.041 | −1.4 |  
| herbal B | herbal | +0.100 | +0.017 ± 0.051 | +1.6 |  
| pharma A | herbal | +0.069 | +0.019 ± 0.036 | +1.4 |  
| recipes B | recipes | −0.021 | −0.045 ± 0.052 | +0.5 |  
| bath B | bath | −0.015 | −0.010 ± 0.038 | −0.1 |  
| sky | sky | −0.039 | +0.047 ± 0.048 | −1.8 |  

- (C) No signal: mean z +0.01.  
- Herbal A words fit the bath list best (0.853), and the sky words fit the bath list too (0.817). The graded similarity reaches 1.00 for most short words against some character of any 40-character list, so the subjects hardly separate.  
- Pairs that look good by eye (all fit 1.00, none tested beyond the table):  
  - herbal: kchy 󿐢󿐌󿐏󿐗 Kʰiⁿ 鬼, shy 󿐊󿐏󿐗 Šiⁿ 辛, cthol 󿐌󿐣󿐏󿐔󿐚 tʰUˡ 毒;  
  - bath: qokal 󿐝󿐔󿐢󿐐󿐚 (qo)Kaˡ 骨, dal 󿐉󿐐󿐚 Naˡ 脈, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗 (qo)KEng 經, oly 󿐔󿐚󿐗 ᴵliⁿ 淋;  
  - sky: sheey 󿐊󿐏󿐆󿐆󿐗 ŠEⁿ 辰, shol 󿐊󿐏󿐔󿐚 ŠUˡ 朔.  

## B  Labels against the names their pictures suggest  
- Labels with a readable syllable: 267 zodiac nymph labels (Lz); 224 plant, root and jar labels (Lf 194, Lc 40, Lp 3; the herbal pages carry only 3 plant labels).  
- Score: the mean over the names of the best-fitting label.  
- Null 1: labels of other kinds, one per label with the same syllable count. Without that matching, longer labels from the radial lists and diagrams fit better and every test came out strongly negative.  
- Null 2: invented names of the same lengths from the medical text's characters. A character shared by half of the names (月) is kept.  

| test | score | other labels | z | invented names | z |  
|---|---|---|---|---|---|  
| zodiac × months 正月…十二月 | 0.831 | 0.854 | −0.9 | 0.743 | +2.5 |  
| zodiac × 二十八宿 | 0.961 | 0.974 | −1.2 | 0.957 | +0.2 |  
| zodiac × 十二辰 | 0.950 | 0.955 | −0.3 | 0.956 | −0.2 |  
| zodiac × 二十四節氣 | 0.724 | 0.765 | −1.9 | 0.677 | +1.1 |  
| plant/root/jar × 本草 herb names (535) | 0.679 | 0.693 | −1.0 | 0.681 | −0.2 |  

- (C) No label set prefers its own names. Month names fit labels better than invented names do (+2.5), but they fit the other kinds of labels just as well (−0.9). Their syllables 四 六 五 二 … + 月 are simply common Voynich shapes (shekal, olkar, ykary).  
- Single-character sets (二十八宿, 十二辰) sit at the ceiling (0.95+): among 267 labels some label fits almost any character. With this statistic they have no power.  
- The best pairs are in the .out file, e.g. olkar 󿐔󿐚󿐢󿐐󿐃 ᴵl·Kaʳ 六月, ykary 󿐗󿐢󿐐󿐃󿐗 ŋ·Ka·riⁿ 五月, opalor ar 󿐔󿐡󿐐󿐚󿐔󿐃 󿐐󿐃 白露, ofakal 󿐔󿐠󿐐󿐢󿐐󿐚 ᴵfa·Kaˡ 鱉甲. None stands out against the controls.  

## What this does and does not rule out  
- The graded similarity is too generous for short words: with six varieties and wiggle room, most Voynich syllables find a perfect match among any 40 characters. Tests by meaning need a stricter score (one variety at a time, or a rank among all characters instead of the best fit) to have power.  
- Earlier tests with a coarse edit distance were at chance too (weakened_ideas.md → Chinese content words by section; dunhuang_labels.md).  
