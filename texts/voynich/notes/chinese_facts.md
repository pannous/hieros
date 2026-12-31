# Chinese facts  

# Theories  
./notes/theories/eighteen_chinese.md strong resonance with 4 * 18 * 5 ring  
./notes/theories/chinese_sino_tibetan.md  

- Cut by our Chinese split, the number of different syllables comes near Tang Chinese. The order of the syllables fits none of the dialect tables we have.  

# DON'T jump to conclusions when baking in assumptions  

## Word length in syllables (read_aloud.py reading, 2026-12-21)  
- Average 1.54 syllables per word: 60 % one, 30 % two, 8 % three, 2 % four or more. Longer on paragraph-first lines (1.74, 24 % hapax), first words of a line (1.78) and labels (1.93, 37 % hapax)  
## Voynich words against Chinese units (probes/syllable_ideas.py, 2026-12-21)  
- Immediate repetition of a word within a line 0.87 %; 西遊記: same character twice 0.92 %, same toneless Mandarin syllable 1.18 %. Voynich repetition is ordinary for Chinese  
- Token coverage of the top 10 / 50 / 100 types: Voynich words 12 / 32 / 42 %, Chinese characters 11 / 30 / 42 %, toned syllables 12 / 35 / 51 %, toneless syllables 16 / 49 / 70 %. Voynich words follow characters, not toneless syllables: the spelling keeps as many units apart as the characters do  
- One-syllable words (60 % of tokens, read_aloud.py): 1,532 spellings, 1,291 readings; top 50 / 100 readings cover 60 / 77 % (toneless Mandarin 49 / 70 %): a few very frequent syllables (oir = ol 󿐔󿐚 / or 󿐔󿐃, nian = daiin 󿐉󿐐󿐀󿐀󿐁, tɕəŋ = chedy 󿐌󿐏󿐆󿐉󿐗) carry more of the text than any Chinese syllable does  

# ENTROPY  
The H1 and H2 entropy rule out all non-tonal languages for good. (Stop trying them!)  

H1 and H2 entropy fit known Chinese dialects well, but other structure does NOT:  

Word boundaries are strongly linked, more than in any control. The number is how much the last letter of a word predicts the first letter of the next, above shuffled order:  

text	excess (bits)  
Voynich words	+0.178  
Tibetan syllables	+0.123  
Latin words	+0.037  
Chinese read in Hakka	+0.011  



## Where m- could be (2026-12-21)  
- No separate sign. The unread syllable-opening signs x 23, g 19, v 11, n 5, j 2, z 2 and b 0, plus m 󿐄 at the start (35) or before a vowel inside a word (58), make about 0.4 % of syllables. Chinese m- needs 3–4 %.  
- Against the Chinese average, d 󿐉 is 6 points too frequent as a syllable start and l 󿐚 3.5 points; p, t, f and the vowel start are too rare.  
- Endings of one-syllable words decide between them. m- syllables never end in -m, and they often end in -n:  

  | syllable start | ends in -n | ends in -m |  
  |---|---|---|  
  | Chinese m- | 27–32 % | 0 % |  
  | Chinese n- | 8–21 % | 0–6 % |  
  | Chinese l- | 5–9 % | 0–3 % |  
  | d 󿐉 | 43 % | 4 % |  
  | l 󿐚 | 8 % | 1 % |  

  Chinese figures: Mandarin, Cantonese, Late Middle Chinese.  
- d's endings look like a mixture of n- and m-; l looks like plain l-. daiin alone (798 tokens) carries much of d's -n.  

## Benched gallows against Chinese aspirates (from "Benched gallows against plain gallows" in facts.md)  
- How common each benched form is beside its plain gallows, against the share of aspirated stops in Chinese (西遊記, 200 000 characters):  

  | place | Voynich | Mandarin | Cantonese |  
  |---|---|---|---|  
  | t | 15 % | 34 % | 34 % |  
  | p | 14 % | 21 % | 24 % |  
  | f | 17 % | — | — |  
  | k | 9 % | 32 % | 14 % |  

  The Voynich order t > p > k is the Cantonese order. Mandarin has k ≈ t > p. The Voynich rates are about half the Cantonese ones.  

## ch 󿐌󿐏 as aspiration: onset fit (the p/f + ch counts stay in facts.md)  
- Onset fit, half-L1 against five varieties (Mandarin, Cantonese, Sino-Korean, Sino-Vietnamese, Tang):  

  | reading of ch at a word start | mean | Cantonese |  
  |---|---|---|  
  | tɕ (affricate) | 0.208 | 0.147 |  
  | zero onset | 0.303 | |  
  | h | 0.339 | |  

  Read as pure aspiration, the Chinese affricates ts/tɕ/tʂ (17–25 % of syllables) are left without a sign.  

## Where the plain affricates could be (probes/affricate_slots.py, 2026-12-21)  
Syllable onsets (every syllable, not only word starts) against 西遊記 initials, plain and aspirated apart:  

| sign | Voynich | Mandarin | Cantonese |  
|---|---|---|---|  
| ch 󿐌󿐏 alone | 12.0 % | tsʰ+tʂʰ 4.1 %, all ts/tʂ/tsʰ/tʂʰ 13.8 % | tsʰ 6.0 %, ts+tsʰ 17.7 % |  
| sh 󿐍󿐏 + s 󿐍 | 8.5 + 5.3 % | ʂ 8.1, ɕ 5.3, s 2.2 % | s 13.2 % |  
| k 󿐢 + ckh | 19.0 + 1.7 % | k 4.0, kʰ 1.9, h 4.5, + tɕ/tɕʰ/ɕ 16 % | k 8.6, kʰ 1.4, h 6.6 % |  
| t 󿐣 + cth | 11.4 + 1.7 % | t 8.1, tʰ 4.2 % | t 8.1, tʰ 4.2 % |  
| p, f, cph, cfh | 2.7, 0.8, 0.4, 0.1 % | p 4.8, pʰ 1.3, f 2.4 % | p 4.7, pʰ 1.5, f 3.5 % |  

- ch alone is three times too frequent for the aspirated affricates only, and fits plain + aspirated together.  
- The gallows have no spare form for 10–15 %: t, p and f are at or below their Chinese share; the rare forms (cph, cfh, f) add up to 1.3 %.  
- k has a surplus of 2–9 points over the velars, about the size of Mandarin tɕ (6.9 %). That fits a reading where ji/qi were still gi/ki (as in Cantonese gei), but not a sign for ts/tʂ.  
- k is followed by ee 󿐇󿐇 (i) in 14 % of cases, t in 8 %: too little for a palatal series of its own.  
- ch alone as h, by variety (initials of the same 西遊記 sample): h alone never reaches 12 % (Mandarin 4.5, Cantonese 6.6, Sino-Korean 6.8, Sino-Vietnamese 7.5, Japanese on 6.4, Tang 7.9 %). h + the aspirated affricates does: Mandarin h + ch + q + c 12.4 %, Sino-Korean h + ch 12.5 %, Sino-Vietnamese h + kh 11.5 %. So ch = "the breathy onsets" (h, tsʰ, tʂʰ, tɕʰ) fits the 12 % in three varieties.  
- In that reading the plain affricates must sit in k: Mandarin g + k + j + zh + z = 20.6 % against k + ckh 20.7 %. In Sino-Korean, plain c (ㅈ) alone is 13.8 %.  
- Whole onset map, half-L1 over ten sign groups (k, t, p, f, ch, sh/s, d, l, r, zero/ŋ):  

  | map | Mandarin | Cantonese | Sino-Korean |  
  |---|---|---|---|  
  | now: ch = all affricates, k = g/k/h | 0.212 | 0.164 | 0.256 |  
  | breathy: ch = h + aspirated affricates, k = g/k + plain affricates | **0.109** | **0.123** | **0.221** |  
  | palatal: k = g/k/h + j/q/x, ch = z/c/zh/ch | 0.143 | | |  

  The breathy map halves the Mandarin distance and wins in all three. It was chosen after seeing the shares, so it has one fitted degree of freedom. What remains off: d 11.7 % against n + m 5.9 %, l 8.9 against 5.7 %, p + f 4.1 against 7–9 %.  
- The clusters tsh 󿐣󿐍󿐏 (151 words at the start), dsh 󿐉󿐍󿐏 (138) and ksh 󿐢󿐍󿐏 (164) could spell ts/dz/tɕ. Together they are 1.2 % of words, too few to carry the plain affricates.  

## First sounds and endings on the medical books only (user's choice "dialects without the novel", 2026-12-31)  
Sources: affricate_slots.out, onset_permutations.out, coda_variants.out, sound_classes.out, syllable_ideas.out. They now read 黃帝內經, 傷寒論 and 本草 (97,099 characters); every older table in this file that names 西遊記 still has the novel in it.  

| distance of the first sounds, lower is closer | with the novel | medical books |  
|---|---|---|  
| Mandarin, ch = h + aspirated affricates | 0.097 | 0.187 |  
| Cantonese, the same | 0.113 | 0.205 |  
| Sino-Korean, the same | 0.214 | 0.266 |  

- (C) **The first sounds fit clearly worse.** t 󿐣 opens 13.2 % of the words; t and tʰ open 12.3 % of the syllables in the novel (的 他 道 大 頭), 6.4 % in the medical books (Mandarin and Cantonese alike). Words without a first sound are too rare instead: 12.9 % against 19 to 22 %.  
- (C) **Why t 󿐣 is too frequent (2026-12-31, one-off count, front marks o, qo, y taken off, cth with t):** its share is no fixed number. Zodiac 27 %, circles 18 %, herbs 16 %, stars 14 %, baths 12 %, pharma 9 % of the words; k 󿐢 goes 19, 16, 18, 22, 24, 24 %. The Chinese share also doubles with the subject (12.3 % with the novel, 6.4 % medical). So 13 against 6 % does not speak against t = t/tʰ; it does not speak for it either.  
- (C) What does speak against two separate consonants k and t: okaiin / otaiin, okal / otal and so on have the same neighbours and places (4,885 words, 0.05, 0.03, 0.00; minimal_pairs.out). Swap search: with t free, the best maps make it s in Cantonese, Sino-Korean and Tang, ts in Sino-Vietnamese, k in Mandarin; no agreement (onset_permutations.out).  
- (C) **k 󿐢 and t 󿐣 as one sound (2026-12-31, key_compare.out, 12 varieties without Old Mandarin):** the dialect comparison cannot tell. Match 0.850 with two sounds, 0.850 with both k, 0.846 with both t; overlap minus shuffled -0.010, -0.009, -0.010. Currier A and B apart give the same picture (B: both t loses a little, 0.840 against 0.845). So giving up the difference costs nothing, but one sound does not fit better either: allowed, not shown.  
- (C) The order of the maps stays: ch as h + aspirated affricates still beats the two others.  
- (C) All 3.6 million swaps: our map falls from rank 17,106 to 158,159 (Mandarin), 1,746 to 13,197 (Cantonese), 485 to 1,598 (Tang, still the best). Its joint distance is 0.32 to 0.39 (before 0.24 to 0.35).  
- (C) Endings: best variant still one of l, r = stop -t/-k and the other open, mean distance 0.137 (0.114). Stops are 20 % in Cantonese medical text, 12 to 13 % in the novel, which suits -l 󿐚 = stop (15 %).  
- (C) **-dy 󿐉󿐗 = ng fits only on average:** 17.8 % of all words against 17.2 to 18.8 % in five varieties. Currier A alone has 7.2 %, B 23.8 %.  
- (C) -dy as an open ending instead makes the fit worse (0.300 against 0.266), since nothing else is left for -ng.  
- (C) The same syllable twice running: Voynich 0.90 %, characters 0.52 % (novel 0.92), toneless Mandarin 1.07 % (1.18).  
- (U) Which first sound goes with which ending: no steady signal (gain -0.018 to +0.007 with our map).  

## Coda variants from the zodiac loans (probes/coda_variants.py, 2026-12-21)  
Coda distance (half-L1, mean of five varieties; lower is closer). Baseline 0.265.  

| variant | mean | note |  
|---|---|---|  
| final y = -p everywhere | 0.481 | final y is 23 % of word ends; Chinese -p is 0–1.5 % |  
| final d = -k | 0.268 | neutral: only 1.6 % of words |  
| final d = -t (pooled with l/r) | 0.281 | T/L/R is already 31 % against 0.7–6 % |  
| final eo/eeo = -n | 0.273 | |  
| final o = -n | 0.292 | |  

- No ending variant improves the whole-corpus fit.  
- The main misfit stays the same: -l/-r (31 %) against open endings (EVA 34 % against Chinese 50–64 %).  
- y = -b/-p limited to loans cannot be seen in this test (loans are 6 % of y-final words).  
- Final -l/-r, the main misfit (gap 6):  

  | variant | Mandarin | Cantonese | Sino-Korean | Sino-Viet | Tang | mean |  
  |---|---|---|---|---|---|---|  
  | baseline (-l/-r = consonant) | 0.333 | 0.250 | 0.248 | 0.244 | 0.248 | 0.265 |  
  | final l/r = open | **0.038** | 0.140 | 0.140 | 0.145 | 0.146 | 0.122 |  
  | final r open, l = stop -t/-k | 0.188 | 0.101 | 0.102 | 0.100 | 0.095 | 0.117 |  
  | final l open, r = stop -t/-k | 0.185 | **0.099** | 0.100 | 0.097 | **0.093** | **0.115** |  

  With -l and -r read as open endings, the EVA codas match Mandarin almost exactly: open 64.2 % against 63.7, N 15.4 against 18.5, NG 17.8 against 17.1. With one of them read as the entering stop, they match the southern varieties and Tang at about 0.10.  

## Final y 󿐗 as -i (2026-12-21)  
- EVA words ending in y but not dy: 22.8 % of all words. Before the y: ey 5.5 %, eey 4.5 %, ch/sh/benched + y 5.7 %, ky 1.9 %, ly 1.3 %, ty 1.1 %; ay and oy are almost absent.  
- Syllables of 西遊記 that end in -i/-y (vowel i and glide together): Mandarin 22.2 %, Cantonese 21.1 %, Sino-Korean 18.4 %, Sino-Vietnamese 15.7 %.  
- Glides alone (ai, ei, ui, oi …): Mandarin 7.7 %, Cantonese 14.4 %.  
- So final y as -i matches the Mandarin and Cantonese share to within 1–2 points. The ᵑ reading had no such match (-dy already takes the whole -ng share, 17.8 % against 17.1–17.7 %).  

## Cardinal directions (2026-12-21)  
Candidate spellings under the current key; sky = zodiac, cosmological and astronomical pages (11.6 % of all tokens).  

| Chinese | spelling | tokens | on sky pages |  
|---|---|---|---|  
| 東 dōng | t + (e)ody: oteody, otody, teody, qotody | 106 | 36.8 % |  
| 中 zhōng | k + (e)ody: okeody, qokeody, keody, okody | 120 | 26.7 % |  
| 天 tiān (earlier) | oteey | 141 | 30.5 % |  
| 地 dì | oty, ty | 130 | 13.1 % |  
| 西 xī | shey, shy, sy | 391 | 7.2 % |  
| 北 běi | opchey, opy, pchey | 64 | 9.4 % |  
| 南 nán | dain, dan, odain | 223 | 3.6 % |  

- Control for the shared ending: ch + ody is 8.4 % sky, sh + ody 6.1 %. The lean belongs to t/k + o, the known ote-/teo- sky family (teos 70 %, teo 48 % sky), not to -ody.  
- Placement in the Rosettes: the nine circles form a 3 × 3 grid, like the Chinese nine palaces (九宮: centre + eight directions). Direction words do not sit in the matching circles: the centre (5) has opy ×2 and opchees (北?), and okody (中?) is in circles 2 and 7. Only 6–29 labels per circle.  
- f85r2 and f86v3 have four paragraphs marked N/E/S/W by page position. Their first words are paragraph-initial gallows forms (f86v3: tchedy, tshedal, toeeedchy, tchol), so they cannot be read as direction names.  

- Direction words next to each other (probes/directions.py; each page's words shuffled among its lines, 1,000 times): Chinese pairs directions constantly (東南, 西北, 東西, 南北), so direction syllables should neighbour each other. They do not. 東南 11 vs 9.5, 西北 19 vs 19.0, 南北 8 vs 6.4, 東西 12 vs 18.3 (below chance); all pairs 137 vs 141. Lines with ≥ 3 different directions: 107 vs 122. The one surplus, 東中 33 vs 21.8 (p 0.014), is the k/t twin habit (okedy next to otedy), not directions.  
- Syllable spellings used: 東 t + əŋ/oŋ/uaŋ (otedy, oteedy, tedy …), 南 nᵈ + an/am/uan (dain, dam, dan), 西 s/ʂ + (ə/e)iᵝ (shey, sheey, shy), 北 p(ʰ) + (ə)iᵝ (opchey, cphy, opy), 中 k + əŋ/oŋ/uaŋ (okedy, okeedy, keedy).  

## Swapping the onset signs (2026-12-22, probes/onset_permutations.py)  
All 10! = 3.6 million one-to-one maps of the onset sign groups (k t p f ch sh/s d l r y) to consonant classes, each word read as one syllable (onset × coda), against 200k characters of 西遊記 in five varieties.  

| variety | current map: joint distance (rank of 3.6 M) | best map | pairing gain current / best / codas shuffled |  
|---|---|---|---|  
| Mandarin | 0.246 (17,106) | 0.170 | −0.003 / −0.006 / 0.000 |  
| Cantonese | 0.242 (1,746) | 0.206 | −0.016 / −0.004 / 0.000 |  
| Sino-Korean | 0.294 (4,767) | 0.254 | −0.015 / −0.005 / 0.000 |  
| Sino-Vietnamese | 0.351 (22,729) | 0.277 | +0.004 / −0.004 / +0.001 |  
| Tang | 0.243 (485) | 0.213 | −0.002 / +0.002 / 0.000 |  

- Our map is in the best 0.01–0.6 % of all maps, but the winners differ by variety and scramble classes (Mandarin best: k = TS, t = S, ch = T, sh/s = K). Dozens of maps tie within 0.002: frequencies alone cannot tell k, t, p apart.  
- Which onset goes with which ending carries no Chinese signal under any map (pairing gain ≈ 0, same as with endings shuffled among words).  
## Swapping the gallows by meaning (2026-12-22, probes/stop_permutations.py)  
Frequencies cannot tell k 󿐢 t 󿐣 p 󿐡 f 󿐠 apart, so each of the 24 assignments to the classes K T P F was scored by whether 28 expected words, fixed before looking (sky 天斗東宮光北度極道, herbal 根莖皮苦甘毒治主枝節子, bio 腹胎體骨肚頭膽胞), land in their section (one-syllable words; onset + coda class).  
- No assignment works: best mean log2 enrichment −0.03 (k = F, f = K: driven by the rare, herbal-heavy f), current map 15th of 24 (−0.28). Chance is 0.  
- The 天 test per gallows (same frame, sky share; base 11.6 %): oteey 30 % vs okeey 15 %; otody 61 % vs okody 71 %; oteody 51 % vs okeody 33 %. The sky lean belongs to the o-…(e)ody frame with either k or t; p and f hardly occur in these frames.  
- (C) Lead, found after looking: oteody/oteeody 󿐔󿐣󿐆󿐔󿐉󿐗 stand in the circle text of 7 of the 12 zodiac pages (f70v1, f70v2, f71r, f72r3, f72v1, f72v3, f73v): 18 of 53 tokens = 34 % on zodiac pages, base 3.4 % (10×). okeody/okeeody: 16 %. With k and t swapped, oteody = koŋ = 宮 gōng "house, palace", the word every Chinese zodiac sign name ends in (白羊宮, 金牛宮 …). With the current map it is toŋ (東 / 同 / 通).  

## Two-consonant words and compounds (2026-12-22, probes/expected_words.py)  
32 items fixed before looking (-m words in two spellings, herbal formulas, recipe weights and forms, sky compounds, bath words), each under the current map and with k ↔ t swapped; share in the expected section, one-sided binomial.  
- p < 0.05: 4 of 32 under either map (chance 1.6). Hits: 煎 jiān "decoct" = kaiin 󿐢󿐐󿐀󿐀󿐁 in recipes 48 % (base 37 %, p < 0.001; with k↔t, taiin 54 %); 湯 tāng = tedy in bio 39 % (base 16.5 %; with k↔t, kedy 49 %) but not in recipes (32 % vs 37 %); 宮 = (o)ke(e)ody on sky pages (the earlier lead, not independent); 寒 hán = chain in herbal 58 % (11/19, p 0.037).  
- kaiin and -edy are Currier-B words, and B fills the bio and recipe pages: these hits are likely the language split, not meaning.  
- Every compound is absent: 性寒, 味苦, 主治, 冬至, 北斗, 黃道, 太陽, 太陰, 子宮, 溫泉 never occur as adjacent words (0–1 times). Under this key the text has no Chinese two-word terms.  
- -m words: kam 42 % herbal (n.s.), dam 9 % sky, -m as -n fails; ɣɛm, sim, dem do not occur.  
- Rerun under all 24 gallows maps (user: the spellings were written for the current map), open syllables allowed the -l/-r mark (道 = to/tol/tor …): every gallows map gives 2–4 hits of 32; the current map is among the best (4). The compounds stay absent under every map: 性寒 0, 太陽 0, 太陰 0, 溫泉 0, 冬至 ≤ 1, 子宮 ≤ 1, 主治 ≤ 3, 北斗 ≤ 3, 月經 ≤ 3, 味苦 ≤ 5, 黃道 ≤ 5 tokens in 37k words. In a Chinese herbal 主治 would stand in nearly every entry.  

## Key fitted by sequence, judged on held-out pages (2026-12-22, probes/key_fit.py)  
A many-to-one key (Voynich unit → one sound letter of the language, word break allowed) fitted on the odd pages by a letter-trigram model of each language, scored on the even pages as the likelihood of the Voynich units themselves (trigram bits of the mapped text + bits to recover each unit from its letter). Models: 西遊記 read in five Chinese varieties (Unihan), Caesar (Latin), Arabic and Hebrew Wikipedia articles on astronomy, medicine, alchemy and Kabbalah. Calibration: 紅樓夢 and the second halves of the alphabetic texts, disguised by random substitution, solved the same way.  

| text solved | Mandarin | Cantonese | Sino-Korean | Sino-Viet | Tang | Latin | Arabic | Hebrew |  
|---|---|---|---|---|---|---|---|---|  
| **Voynich** | 4.005 | 3.943 | 3.892 | 3.920 | 3.787 | **3.751** | 3.864 | 3.766 |  
| disguised Mandarin | **2.249** | 3.079 | 3.235 | 2.966 | 3.140 | 3.688 | 3.682 | 3.555 |  
| disguised Cantonese | 3.218 | **2.180** | 3.328 | 3.111 | 3.203 | 3.632 | 3.856 | 3.632 |  
| disguised Sino-Korean | 3.332 | 3.329 | **2.289** | 3.270 | 3.426 | 3.500 | 3.824 | 3.608 |  
| disguised Sino-Viet | 3.351 | 3.246 | 3.280 | **2.288** | 3.270 | 3.541 | 3.894 | 3.608 |  
| disguised Tang | 3.538 | 3.359 | 3.408 | 3.456 | **2.353** | 3.650 | 3.817 | 3.604 |  
| disguised Latin | 4.702 | 4.657 | 4.525 | 4.573 | 4.625 | **2.788** | 4.480 | 4.189 |  
| disguised Arabic | 4.941 | 4.916 | 4.735 | 4.854 | 4.828 | 4.709 | **3.174** | 4.424 |  
| disguised Hebrew | 4.944 | 4.856 | 4.746 | 4.864 | 4.843 | 4.601 | 4.507 | **3.273** |  

(bits per unit on held-out text, lower = better)  
- The method works: every disguised text picks its own language, by 0.6–1.3 bits, and even the Chinese dialects tell each other apart.  
- Voynich has no winner: all eight within 0.25 bits, Latin/Hebrew/Tang best, Mandarin worst. Its own trigram model reaches 2.49 bits on the held-out half, so the best language leaves 1.26 bits unexplained; a true match leaves ~0.  
- The Mandarin key found dy = ng, iin/in/m = n, sh = sh, a = a without help, like our key, but its score is the worst of the eight.  
- Assumption: one Voynich unit = one sound letter (EVA units with ch, sh, qo, iin, dy, ee, eo as units). A verbose or otherwise re-segmented spelling could hide any language from this test alike.  
- Rerun with a faster exact fitter (each unit takes its best letter, all letters weighed at once; 47 s): the table repeats within 0.05 bits on the calibration rows, but the Voynich row wanders by ±0.1 between runs (Latin 3.71 → 3.86, then Hebrew best at 3.78). Voynich differences below ~0.15 bits are noise.  

### Same test with our reading built in (2026-12-22, `key_fit.py --segment syllables`; user: use the o- article, the combining vowels and ng)  
Every language cut into syllables of onset + rime with a break after each. Voynich by read_aloud: o-/qo-/q- before an onset is the article and stands as its own word (󿐔󿐣󿐐󿐀󿐀󿐁 otaiin → `o- · t =ian`); edy/eedy/ody/aiin/ain/g and dy after a consonant are one rhyme (󿐢󿐆󿐆󿐉󿐗 qokeedy → `qo- · k =uaŋ`); ch after a consonant aspirates it; final y/l/r/m/iin/d are codas. Chinese as initial + final (莊 zhuang → `zh =uang`), with the function characters 之 其 而 以 於 也 者 的 了 是 as one unit each, a slot for the article; Latin, Arabic, Hebrew as consonants + vowel-with-following-consonants. Every model and solved text cut to the same 66 most frequent units (the smallest inventory), the rest pooled. A first run that split Arabic ال al- off as an article twin and let Arabic/Hebrew/Latin keep 200 units against Mandarin's 56 favoured Arabic by 0.09–0.13 bits in three seeds; equalizing (user) halves that lead.  

| text solved | Mandarin | Cantonese | Sino-Korean | Sino-Viet | Tang | Latin | Arabic | Hebrew | profile r with Voynich |  
|---|---|---|---|---|---|---|---|---|---|  
| **Voynich** | 3.474 | 3.385 | 3.347 | 3.381 | 3.344 | 3.292 | **3.228** | 3.295 | |  
| disguised Mandarin | **3.194** | 3.275 | 3.286 | 3.258 | 3.287 | 3.330 | 3.551 | 3.455 | −0.90 |  
| disguised Cantonese | 3.276 | 3.240 | 3.255 | **3.204** | 3.339 | 3.338 | 3.558 | 3.477 | −0.78 |  
| disguised Sino-Korean | 3.342 | 3.271 | **3.158** | 3.273 | 3.317 | 3.326 | 3.481 | 3.442 | −0.50 |  
| disguised Sino-Viet | 3.311 | 3.269 | 3.286 | **3.254** | 3.355 | 3.372 | 3.523 | 3.441 | −0.79 |  
| disguised Tang | 3.305 | 3.370 | 3.332 | 3.316 | **3.117** | 3.299 | 3.452 | 3.388 | −0.35 |  
| disguised Latin | 3.365 | 3.480 | 3.362 | 3.401 | 3.305 | **2.907** | 3.286 | 3.158 | +0.52 |  
| disguised Arabic | 3.640 | 3.639 | 3.438 | 3.523 | 3.344 | 2.912 | **2.408** | 2.687 | +0.90 |  
| disguised Hebrew | 3.769 | 3.718 | 3.658 | 3.670 | 3.288 | 2.964 | 2.834 | **2.557** | +0.82 |  

(profile r: correlation of the Voynich row with each calibration row across the eight models, each row centred)  
- Syllable units blunt the method for Chinese: the varieties separate by under 0.1 bit and disguised Cantonese is taken for Sino-Vietnamese. Chinese is still told from the alphabetic languages clearly (Chinese texts score 0.2–0.5 bits worse under Arabic/Hebrew).  
- Our reading does not make the text look Chinese. Mandarin is the worst model of the eight (3.47), the Chinese columns are the Voynich row's highest, and the row's profile is the mirror image of every Chinese text (r −0.35 to −0.90) and the copy of the alphabetic ones (Arabic +0.90, Hebrew +0.82, Latin +0.52). Under these models the Voynich text behaves like an alphabetic, Semitic-looking text, not like Chinese syllables.  
- Arabic is lowest again but only by 0.06 bits over Latin and Hebrew, inside the noise; no identification. Caveat: abjad 'syllables' are consonant clusters, which may resemble Voynich rimes for reasons of spelling, not language.  
- Under the Mandarin key o- = 是- (the copula/demonstrative slot) and qo- = the rime -er (兒/二/耳 in 西遊記); curious, not evidence.  
- Letter mode with the same equal-inventory rule (23 units each): Voynich 3.72–3.94, Hebrew/Arabic/Korean/Tang tied at the top (3.72–3.74), Mandarin and Cantonese worst; profile r Arabic +0.56, Hebrew +0.58, Mandarin −0.64, Cantonese −0.74.  

## Key fit on medical classics, whole syllables, hidden characters (2026-12-22)  
- **Chinese trained on 黃帝內經**, calibrated on 傷寒論 + 神農本草經 (zh.wikisource; `key_fit.py --chinese technical`; user: a herbal may not score well against novels). Syllable mode: every disguised text, all five Chinese varieties included, picks its own language. Voynich: Arabic 3.224, Sino-Vietnamese 3.259, Latin 3.271, Cantonese and Sino-Korean 3.305, Mandarin 3.361, Hebrew 3.287, Tang 3.391. Against the novel-trained models the Chinese columns gained 0.08–0.12 bits (Mandarin −0.11, Sino-Vietnamese −0.12; Tang +0.05) while Latin, Arabic, Hebrew moved ≤ 0.02 and disguised Latin got worse under the medical Chinese models (Mandarin 3.37 → 3.47). The gap to the best language shrank from 0.12 to 0.035 bits, inside the seed noise: a tie, not a win. Profile r with Mandarin −0.90 → −0.50, with Arabic +0.90 → +0.54. Letter mode: Tang 3.705, Arabic 3.707, Latin 3.750, the rest 3.80–3.91; changes against the novels within the ±0.1 noise.  
- **Southern readings and Old Mandarin, three seeds** (user: which variety; `key_fit_varieties_seed{1,2,3}.out`; Old Mandarin approximated as Mandarin with -n back to -m where Tang has -m: 三 sam, 心 xim, 南 nam, 本 ben). Voynich, seeds 1/2/3: Arabic 3.215/3.218/3.211 (best every time), Latin 3.278/3.272/3.277, Sino-Vietnamese 3.264/3.298/3.301, Hebrew 3.28–3.30, Cantonese 3.31–3.35, Sino-Korean 3.32–3.35, Old Mandarin 3.37–3.39, Mandarin 3.38–3.39, Tang 3.39–3.40. No Chinese variety pulls ahead: the southern readings with -p/-t/-k/-m (Sino-Vietnamese first) are the best Chinese, 0.05–0.09 bits behind Arabic; restoring -m to Mandarin does not help. (U) The Arabic lead is not pursued: Arabic is ruled out by its h2 (3.60 against Voynich 2.21) and by the Voynich word structure; a small key-fit lead does not outweigh that. Calibration: every text picks its own language except that Mandarin and Old Mandarin take each other (they differ only in -m).  
- **Whole syllables** (each Voynich syllable one unit onto whole syllables of the language; `--segment whole`): fails its calibration, also after leaving out the abjads (300 types cover only 52–64 % of them) and adding a frequency-rank start: every disguised Chinese text picks Tang. The key search cannot handle 300 units; no reading of the Voynich row.  
- **Hidden characters, phonetics learnt** (probes/hidden_characters.py; user: we don't know the phonetics of the time): an HMM over the 1,000 most frequent characters of 黃帝內經 (bigram transitions), each character's Voynich syllable learnt by EM on the odd pages, scored on the even pages. Fails its calibration: Chinese spelled through Mandarin readings loses 0.38 bits against plain syllable frequencies (overfitting: 300,000 spelling probabilities from 23,000 syllables), while Latin gains 0.54. The reason it cannot work: whole Chinese syllables carry almost no order information at this size; the Mandarin-spelled text's own bigram model is worse than its unigram (7.57 vs 7.47 bits), Latin's is 1.37 bits better, Voynich's 0.48 better. What tells Chinese apart in the working tests is inside the syllable (which rime goes with which initial), and that needs the phonetics; take the phonetics away and the order of whole syllables is too weak a signal for 38,000 words.  
- Voynich syllables (as we cut them) are more predictable from their neighbour than Chinese syllables are (0.48 bits vs none), though the article o-/qo- before an onset is part of that.  

## Numbers, planets, body and plant words by section (2026-12-21)  
- **Numbers** under the current key: 一 y (295), 二 ar/or (397/378; also "and", 而 ér is its homophone), 三 sain/saiin (62/119), 四 sy/shy, 五 o (193), 六 ol (552), 七 chy (145, ch = q), 八 pa (none), 九 ko/keo (13), 十 shy/shey. Pairs of these words come at most 2.3× their expected rate (or+ar 9 against 3.9). Short words in general cluster with short words, so this is no number signal.  
- **Section words** (herbal = H+P 35.3 %, bio 16.5 %):  
  - cho 󿐌󿐏󿐔 (草 cǎo "herb") 68 % herbal; chain 󿐌󿐏󿐐󿐀󿐁 (花 huā) 58 % herbal (19 tokens). But every ch-o word leans the same way (chol 67 %, chor 84 %, chody 63 %): this is the Currier A spelling of the herbal pages, not meaning.  
  - shey 󿐊󿐏󿐆󿐗 (水 shuǐ "water") 30 % in the bath pages, against shedy 51 %: below its own family.  
  - kain 󿐢󿐐󿐀󿐁 (根 gēn "root"): 6 % herbal, the opposite of the prediction.  
- **f67r2** (12 sectors, 12 moon or planet faces, red outer ring): 7 of the 12 red items start with y- (ykshy, ykecho, ykeody, ykchy, ykar, ykees …). Word-initial y is rare elsewhere (y- opens 2.9 % of syllables). Middle Chinese 月 "moon, month" is ŋjwot, and y = ŋ-: possibly a month word in front of each sector. Lead, not tested.  

# Facts about Marco Polo  
see ./notes/theories/marco_polo.md  
Pietro d'Abano (a spa town) was a physician-astrologer in Padua and met Marco Polo in Venice around 1300–1303. In his Conciliator (a book reconciling medical and philosophical opinions) he records Polo's descriptions, outside "Il Millione".  
Polos passed through Persia and stayed in Tabriz around 1293–94. That is the court where Rashid al-Din later had Chinese medicine translated. Giovanni Dondi, who built the astrarium (an astronomical clock), wrote on Abano's district's hot springs.  
Unihan has no Min readings, so Sino-Vietnamese is the nearest stand-in we have.  
Southern ports are where Europeans actually lived:  
Franciscan bishops sat in Zaiton (Andrew of Perugia, 1320s).  
A Genoese family's tombstone survives in Yangzhou (Katerina Vilioni, 1342).  
Teachers and informants after the Polos would most likely be from there.  
Marco claims long stays in the south: Hangzhou (Quinsai), Yangzhou, Fujian. These are Wu and Min areas, not northern Mandarin.  


## Position of the signs, Chinese reading (table in facts.md)  
  The stops and affricates (gallows, ch, sh) almost never end a word; the endings are y, m, iin/in, r, l and partly s. That is the Chinese pattern (stop initials; codas -i, -n, -ŋ, -m and, in the south, l/r-like stops), and it holds for every swap among k/t/p.  
The commonest 400 cover 93.3 %, 1,300 cover 98.7 %. 68 % of the words have one syllable, 26 % two, 5 % three or more. As many syllables of Chinese medical texts: Tang 1,063 different (400 cover 93.7 %), Cantonese 867 (95.6 %). The same words cut at random: 4,890 (81.7 %). Limits: 12 % of the pieces are a bare l, y, s or ch without a vowel; if these stay with their neighbour there are 3,793 different (84.2 %). Pieces without a vowel are normal in Chinese (user: zi, shi): in Mandarin readings of medical texts si/shi 2.7 %, zi/zhi 5.4 %, ci/chi 1.2 %, er 1.9 % of all syllables; a bare s makes up 2.8 % of ours. Where they stand: s last 70 %, alone 26 %; l first 61 %, middle 31 %; y first 82 % (that is the front mark y-, no syllable); ch first 97 %, often before a second bench (chckhy, chcthy). A piece tells 0.41 bits about the next (random cuts 0.28, Chinese 0.9 to 1.0).  

Chinese and dialects: already measured, look here before measuring again. Syllable counts, endings and starts: chinese_facts.md. Sound shares, with the unwritten vowels: sound_shares.md (bare l, s, ch, d 13 % of syllables, about the size of the missing i 14 %; so zi, shi, er would fill the gap). All dialect tables: dialect_sweep.md, theories/sloppy_dialects.md. A lost dialect: key_search.md, isomorph_cribs.md. New on 2026-12-26 (`probes/vowelless_dialects.py`, 1,386 tables): our bare s 2.9 %, ch/sh 2.3 %, l 4.1 %; in the middle dialect s + ɿ 1.9 %, ts + ɿ 6.3 %, er/l 0 %; s is reached by 474 tables, ts by 901, l only by 4 (highest: 8.6 % in a misread table). Open contradiction: chinese_facts.md finds no link between neighbouring Chinese syllables (Voynich 0.48 bits), free_spellings.py finds 0.9 to 1.0 (Voynich 0.41); the methods differ.  
