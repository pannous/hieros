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

## Strict rerun: one variety at a time, ranks instead of raw similarity (2026-12-23)  
Asked for after the power problem above.  
Command: `topic_labels.py --strict`; the section is appended to topic_labels.out.  
Each of Hakka, Min 1604, Wu 1853, Cantonese, Tang and Dunhuang letters is reported on its own, with no best-of-six.  
Planted matches go through our key in the same variety, with 30 % of syllables replaced by noise.  

### A  Section topic words  
- Score: the expected number of a subject's characters among a word's 15 best-fitting characters, out of a pool of about 1,500 (ties broken at random).  
- A first version used a word's mean rank over all 40 subject characters. Planted words were invisible there (planted z no better than real), so it was replaced.  
- Calibration: 8 of the 25 enriched words replaced by planted subject characters.  
  - Hakka finds them well (planted z +2.7, +5.0 in the herbal rows).  
  - In the other varieties planted z is mostly +0.2 to +2.5.  
  - The score has some power, but not much.  

| variety | mean z over the 6 sections |  
|---|---|  
| Hakka | +0.08 |  
| Min 1604 | −0.20 |  
| Wu 1853 | −0.53 |  
| Cantonese | +0.14 |  
| Tang | +0.23 |  
| Dunhuang letters | −0.16 |  

- (C) No variety shows section topic words sounding like their subject. The best single cell is herbal B in Tang, +2.4, among 36 cells.  

### B  Labels  
- Score: a name's best label fit, ranked among all names of the same length. The pools: the 1,500 most frequent characters, the 3,000 most frequent medical bigrams, and the 1,000 most frequent trigrams. Score 0.5 = chance.  
- Two nulls:  
  - other labels: labels of other kinds, matched in syllable count;  
  - scrambled: the group's own syllables shuffled across its labels. This keeps the syllable inventory and destroys any names.  

| test | Hakka | Min | Wu | Cantonese | Tang | Dunhuang |  
|---|---|---|---|---|---|---|  
| zodiac × months, z other | +1.6 | −2.5 | +0.2 | +0.6 | −0.9 | −0.6 |  
| zodiac × 二十八宿, z other | +0.5 | +3.1 | +0.1 | +0.8 | −1.8 | −0.3 |  
| zodiac × 十二辰, z other | +0.6 | +0.9 | +0.7 | +1.4 | +0.5 | +0.1 |  
| zodiac × 二十四節氣, z other | −0.6 | +2.2 | +0.6 | −0.5 | +1.3 | −2.6 |  
| root/jar × 本草 herb names, z other | +1.8 | +1.0 | +2.3 | +2.4 | +3.2 | +0.1 |  
| root/jar × 本草 herb names, z scrambled | −1.6 | −0.5 | −1.6 | −0.2 | −0.2 | +0.2 |  

Calibration: 40 planted herb names replace 40 root and jar labels.  

| variety | planted mean rank | planted in top 5 % | z other | z scrambled |  
|---|---|---|---|---|  
| Hakka | 0.778 | 50 % | +2.5 | +0.6 |  
| Min 1604 | 0.664 | 35 % | +2.9 | +1.5 |  
| Wu 1853 | 0.670 | 10 % | +2.4 | −0.1 |  
| Cantonese | 0.729 | 32 % | +1.6 | −0.6 |  
| Tang | 0.748 | 35 % | +4.4 | +2.0 |  
| Dunhuang letters | 0.764 | 52 % | +5.7 | +2.6 |  

- (C) The root and jar labels fit herb names better than other labels do, in Tang (+3.2), Cantonese (+2.4), Wu (+2.3) and Hakka (+1.8). This is about as strong as 40 planted names.  
- Against their own scrambled syllables, the advantage disappears (−1.6 to +0.2). So it comes from which syllables the pharma labels use, not from names in order.  
- The scrambled null has little power, though: 40 planted names reach only z −0.6 to +2.6 against it. So "no names" is weak evidence, not a firm negative.  
- Calendar sets: Min 二十八宿 +3.1 and Min 二十四節氣 +2.2 stand out among 30 cells, but Min months is −2.5. With about 30 tests, a maximum around +2.5 is expected by chance.  
- For single-character sets the scrambled null is undefined: a label's best fit to one character depends only on which syllables it holds.  

### Verdict  
- The negative now holds per variety and with rank scores. No section and no label set prefers its own subject in any variety beyond the noise.  
- The label test can see about 40 planted names among 224 labels against other labels, but hardly against scrambled labels.  
- The one standing pattern: pharma labels share their syllable inventory with herb names. That is a lead worth a direct test: compare the syllable distribution of the pharma labels with that of the herb names, against the other labels.  

## The lead tested directly: pharma label syllables against herb-name syllables (2026-12-23)  
Asked for by the coordinator.  
Command: `topic_labels.py --inventory`; the section is appended to topic_labels.out.  

### Method  
- Two sides are compared:  
  - the 224 root and jar labels (Lf, Lc, Lp);  
  - the syllables the 535 本草 herb names give when our key is read backwards: each character is spread over the syllables that fit it best in the variety.  
- Each side is divided by its own baseline:  
  - label syllables by their frequency in the whole manuscript (controls plain frequency);  
  - herb syllables by what all medical characters give, weighted by frequency (controls what generic Chinese does through the key).  
- Statistic: Jensen–Shannon divergence of the two adjusted distributions, over the 148–171 syllables seen at least 30 times in the manuscript.  
  - A first run included the rare syllables. Their tiny baselines blew up the smoothed shares, so that run was discarded.  
- Three controls:  
  - other labels: zodiac, star and other labels, one per pharma label with the same syllable count (200 draws);  
  - running text: words from the running text of the same pharma pages, matched the same way (200 draws);  
  - random words: the herb names replaced by 50 sets of 535 random two-character words from the medical corpus, herb names left out. The last column does the same for all other labels.  

### Results  
Positive z = closer to the herb names.  

| variety | JSD pharma × herbs | z other labels | z running text | z random words (pharma labels) | z random words (other labels) |  
|---|---|---|---|---|---|  
| Hakka | 0.344 | −0.4 | −0.1 | −3.4 | −1.8 |  
| Min 1604 | 0.494 | +0.7 | −1.1 | −10.7 | −8.8 |  
| Wu 1853 | 0.606 | −1.5 | −2.1 | −3.8 | −7.1 |  
| Cantonese | 0.404 | +1.1 | +0.9 | −1.2 | +1.7 |  
| Tang | 0.418 | +0.5 | +0.9 | +0.3 | −2.1 |  
| Dunhuang letters | 0.386 | +0.8 | +3.0 | −19.1 | −21.4 |  

- (C) Once manuscript frequency is controlled, the pharma labels' syllables are no closer to the herb names than other labels' are (z −1.5 to +1.1), nor than the running text of their own pages (−2.1 to +0.9).  
  - The one exception, Dunhuang against running text (+3.0), is a single cell among 12.  
- (C) It is not specific to herb names. Random medical words are as close or closer, for the pharma labels and for every other label alike (mostly strongly negative z in both columns).  
- The herb advantage in the strict B test (pharma labels beat other labels, e.g. Tang +3.2) therefore came from plain syllable frequency, which that test did not control.  
- Driving syllables (enriched on both sides, seen at least 3 times in the labels): few and rare, mostly r/l syllables. Herb characters are the ones whose best-fitting syllable this is; a blank cell means no herb character has it as its best.  

| variety | our syllable | example EVA | glyphs | in labels | herb characters |  
|---|---|---|---|---|---|  
| Tang | rUˡ | otolarol | 󿐔󿐣󿐔󿐚󿐐󿐃󿐔󿐚 | 5 | 蜀 續 |  
| Tang | ra | okoraldy | 󿐔󿐢󿐔󿐃󿐐󿐚󿐉󿐗 | 15 | 石 夕 若 酢 麝 |  
| Hakka | la | darolaly | 󿐉󿐐󿐃󿐔󿐚󿐐󿐚󿐗 | 6 | 藜 蓼 蠟 |  
| Hakka | NU | odory | 󿐔󿐉󿐔󿐃󿐗 | 7 | 木 母 幕 莫 目 鶩 |  
| Hakka | pʰU | opchosam | 󿐔󿐡󿐌󿐏󿐔󿐊󿐐󿐄 | 3 | 蒲 朴 輔 瓠 符 勃 |  
| Dunhuang | Na | dararda | 󿐉󿐐󿐃󿐐󿐃󿐉󿐐 | 21 | 麥 |  
| Dunhuang | ruan | yorain | 󿐗󿐔󿐃󿐐󿐀󿐁 | 4 | (none) |  
| Cantonese | rU | darolaly | 󿐉󿐐󿐃󿐔󿐚󿐐󿐚󿐗 | 9 | (none) |  

- These counts are too small to carry anything. The full per-variety lists are in topic_labels.out.  

### Verdict  
The lead is closed. The pharma labels do not share a syllable inventory with herb names beyond what plain frequency explains, and herb names are not special against random medical words.  
