# Weakened, not rejected (syllable_ideas.py, 2026-12-21)  
There is no hard criterion: the dialect is unknown and may be unknowable, and each test rests on one scale choice. These ideas lost support in one test; they stay open, with what would revive them.  

- Prefixes none / o- 󿐔 / qo- 󿐝󿐔 as tone marks (2026-12-21, probes/syllable_ideas.py A): the prefix barely depends on the coda (Cramér's V 0.07), while Cantonese tone class depends strongly on it (0.61: entering tone = stop coda; level tone ≈ 65 % before nasals, 31 % on open syllables). Words ending in -l 󿐚 / -r 󿐃, the candidate stop coda, carry all three prefixes (none 71 %)  
  Revives if: tone is carried by another feature (a dialect whose tone does not follow the coda), or -l/-r is not the stop coda.  
- e 󿐆 / ee 󿐆󿐆 keep homophones apart (2026-12-21, syllable_ideas.py D): e/ee minimal pairs share contexts almost like one word (median 0.83 on a per-pair scale; qokeedy/qokedy 0.97, chedy/cheedy 0.80), so they are variants of one word or one word class, not distinct words  
  Revives if: shared contexts mean one word class rather than one word (two numerals, two related verbs); a semantic test (labels, illustrations) could separate them.  
- Prefixes none / o- 󿐔 / qo- 󿐝󿐔 as grammar markers chosen by context (syllable_ideas.py E): the stem predicts the prefix with 0.40 of 1.24 bits, the previous word 0.10, the next word 0.01, line position 0.02 (all beyond a shuffled condition). The prefix belongs to the word; context adds a little  
  Revives if: the prefix marks a lexical class (like a classifier or a word-family element) rather than syntax; the 0.10 bits from the previous word are real.  
- Line-final m 󿐄 / g 󿐋 as sentence particles (syllable_ideas.py F): line-final -m words come in 273 types (top 5 only 28 %: am, dam, otam, qokam, okam), -g in 78 types; a particle would be a few types. Their rate varies by section from 8 % (biological) to 25 % (stars)  
  Revives if: the particle sits at the sentence end but the line end is not the sentence end, or the -m words are a particle fused with different words.  
- Section words read backwards (2026-12-21, probes/section_words.py). Plant words (花 hua, 菜 cai, 草, 葉 …) and sky words (星 xing, 青 qing, 天, 月 …) were turned into Voynich spellings with our mapping, with wiggle allowed.  
  - Their words lean only weakly toward their own section: p 0.08 on onset and coda, 0.29 with the vowel.  
  - 菜 cai = chey 󿐌󿐏󿐆󿐗 / shey 󿐊󿐏󿐆󿐗 leans herbal only slightly (+0.22).  
  - 花 hua = oko 󿐔󿐢󿐔 / ka … leans herbal (+0.57) but has only 25 tokens.  
  - 天 tian leans to the sky pages, but so do 根 and 冬.  

  Revives if: a common word is read finer than (onset, coda); the sections are split by page content rather than by illustration type.  
- Zodiac labels as degree qualities (masculine or feminine degrees, in runs) (2026-12-21). The t 󿐣 / k 󿐢 initials of the ring labels do not form runs in ZL order (p 0.43).  

  Revives if: the ZL label order is not the order around the ring, or the quality tables (al-Biruni, Lilly) give a different run pattern for a direct comparison.  
- Calendar names as zodiac page words or as the f67r1 ring labels (2026-12-21, probes/calendar_names.py). The test compared consonant skeletons of 15 name sets with the labels.  
  - The name sets: Arabic, Persian, Hebrew, Latin and Greek signs; Persian, Syriac-Arabic and Hebrew months; Chinese signs, solar terms, branches, animals and month numerals; Arabic lunar mansions; Turkic animals.  
  - None passes the Bonferroni threshold p < 0.0033.  
  - The Semitic sets lean the right way more often than the others. Zodiac pages: Syriac-Arabic months p 0.056, Hebrew months 0.067, Arabic signs 0.087. f67r1: Hebrew signs p 0.022, lunar mansions 0.084. Rerun on whole labels with the current key: Syriac-Arabic months p 0.013 best, Hebrew signs 0.074 (theories/f67r1_months.md, Arabic lens).  
  - Every Chinese set is at p ≥ 0.4.  
  - The lunar mansions on the zodiac pages give p 0.41.  

  Revives if: the labels name stars or degrees rather than signs and months; or the Semitic lean holds with better romanizations (consonant skeletons favour long consonant-rich names, a bias still to be checked).  

## Final y = -p, final o = -n as general readings (2026-12-21)  
- Final y read as -p everywhere: the coda fit drops from 0.265 to 0.481. Still open as a reading inside loans only (okary = ʿaqrab).  
- Final o read as nasal -n (from osarsheeeo = sartan): 0.265 → 0.292. Final eo/eeo alone: 0.273.  
- Source: facts.md → Coda variants from the zodiac loans.  

## Chinese content words by section (2026-12-21)  
- 草 cho, 花 chain, 水 shey, 根 kain, number words: no section or sequence signal once the Currier A/B spelling effect is controlled (facts.md → Numbers, planets, body and plant words by section). Leads kept open: f67r2 y- words as 月 "month"; 東 oteody and 中 okeody on the sky pages.  
- Chinese (any variety) as the language under a unit-for-letter key (2026-12-22, probes/key_fit.py): fitted by sequence on half the pages and judged on the other half, no language models the Voynich text like a real match (calibration: true language wins by 0.6–1.3 bits; Voynich: all eight within 0.25, Mandarin worst). Segmented by our own reading (o- article with a Chinese particle slot, rhymes, ng; equal inventories; `--segment syllables`) Mandarin is the worst of eight models and the Voynich row's profile across the models mirrors every Chinese text (r −0.35 to −0.90) and copies the alphabetic ones (Arabic +0.90, Hebrew +0.82); Arabic lowest by only 0.06 bit (facts.md → Same test with our reading built in).  
- Four Symbols 四象 (青龍 白虎 朱雀 玄武) as word pairs: all at chance (2026-12-23, theories/directions.md)  
- Nine palaces 九宮 on the Rosettes (2026-12-23): no colour/element order in the circle labels; only otochedy 土星 + darchedy (-chedy 星) in corner circle 1. theories/directions.md  
- 本草 herb names on the herbal pages (2026-12-23, probes/expected_pairs.py --herbs → herb_names.out): 535 two-character names and aliases spelled with our key; as neighbours on the herbal pages ×1.07 against shuffled names ×1.03–1.14, in the pages' first lines ×0.99 against ×0.90–1.05. No sign that a page names its plant as a 本草 name. 芎藭 (15 against 2.4) is a qokeedy/qokedy artefact.  
- Rare two-syllable words as medical compounds (2026-12-23, probes/rare_compounds.py → rare_compounds.out): 1099 words seen 2–9 times, candidates per syllable from the seven old dialects; a word hits when a candidate pair is attested ≥3× in 黃帝內經 傷寒論 本草. Real words hit no more than words with shuffled second syllables at any depth (2/5/25 per dialect: 48.9/58.0/61.4%% against 49.2/57.8/61.1%%); with collocations only (PMI ≥ 3) and vowel syllables at most +1.8 points (21.1%% against 19.3%%, best shuffle 20.7%%).  
- Section topic words and labels by graded sound (2026-12-23, probes/topic_labels.py → notes/topic_labels.md): the enriched words of each section fit the characters of their own subject no better than those of the other subjects (mean z +0.01, against page-draw nulls). Zodiac labels fit months, 二十八宿, 十二辰 and 二十四節氣 no better than other labels of the same syllable count (z −1.9 … −0.3). Pharma root and jar labels fit the 本草 herb names no better either (z −1.0). Strict rerun (topic_labels.py --strict, one variety at a time, rank scores, planted calibration): still no section or label set beyond noise in any variety. Pharma labels beat other labels against herb names (Tang +3.2) but not their own scrambled syllables, so the pattern is syllable inventory, not names. Tested directly (topic_labels.py --inventory, JSD against manuscript frequency and generic Chinese as baselines): the pharma labels' syllables are no closer to the herb names than other labels' or the same pages' running text (z −2.1 … +1.1, Dunhuang running text +3.0 alone), and random medical words are as close or closer; the strict-test advantage was plain syllable frequency. Revives if: a test with more power against the scrambled null (40 planted names reach only z ≤ +2.6) finds names in order.  
- Known Chinese text under the Voynich, word for character (2026-12-23, probes/isomorph_cribs.py → notes/isomorph_cribs.md): repetition-pattern windows (8–16 words, ≥3 repeats) against the medical, Buddhist, dharani and verse corpora. Real matches are no more numerous than with line order shuffled (z ≤ +2.9). No word keeps one character across matches (consistency z −0.7 … +0.7), so no sound equation for a lost dialect. Revives if: a syllable-level unit, or a text not yet in the corpora, gives consistent alignments. Fuzzy phonetic local alignment (isomorph_cribs.py --fuzzy, same day): syllable and word units, six varieties, calibrated to find a planted paragraph at 30–60 % noise. No Voynich paragraph beats word-shuffled text (z ≤ +1.4); a convergence loop overfits half A (z up to +34) while held-out half B stays at chance, and its key changes drift. Still open: cribs shorter than about 15 syllables, texts outside the corpora.  
- Copy-free decipherment (2026-12-23, probes/decipher.py → notes/decipher.md): function words by position profile, then sound, and joint context+sound mapping (Snyder/Barzilay/Knight style, PPMI+SVD+Procrustes). Voynich at chance in all four genres, but both methods fail their calibration: a planted Hakka text barely finds its own function characters (z ≤ +2.8), and context alone transfers true pairs at chance (top-10 0.00–0.06, 0.25 once; chance 0.025). Untested rather than refuted. Revives with: much larger corpora, document-level contexts, syllable units, or secure anchors (numbers, labels, months).  
- 四大 地水火風 / 五行 木火土金水 as lists in the text (2026-12-24): no gathering, no traditional order, under all five keys; a list written fewer than about 20 times could be missed. See notes/element_sets.md.  

## Carry-over shift by word ending, letter by letter (2026-12-25)  
Ring table turned for each word by a step set by the previous word's ending (y n r l other), all steps tried, forwards and backwards (`probes/ring_carry.py`). Best: only -l moves the ring (5 steps); Latin-likeness rises from -5.84 to -5.78, about as much as with stirred word order (-5.86). Output stays unreadable (f78r "GITFFME GIRFME ME"). Weakened only for one sign = one letter; carry-over in a syllable or wordy cipher is untested.  

## One word = one Latin letter, rest decoration, fixed key (2026-12-25)  
Seven rules for the carrying piece (first sign, first after qo-/o-/y-, last sign, gallows, number of signs, first+last, whole word for the 60 commonest), each with a free searched key, several pieces per letter allowed (`probes/ring_one_letter.py`). Check: Latin written the same way is brought up to real-Latin level (-3.12) every time and read 61-99 % right. Voynich stays far below with every rule (-3.66 to -4.08) and reads as runs of I S U. Weakened for Latin as the target; Bavarian/German not yet tried, and pieces worth two letters not covered.  

## Ring consonant + counted e-strokes as vowels (dot cipher), bare consonant silent or = E (2026-12-25)  
Partner session's idea (Nievergelt's dot cipher; North Italian syllabic shorthand reads a bare consonant with e). `probes/ring_dot_vowels.py`, fuzzy matching on the 400 commonest words against Latin and Megenberg's Buch der Natur (Bavarian). The ring consonants beat the same consonants stirred by only 2-6 points (Latin 25 % vs 19 %; Bavarian about level); most matches are 1-2 letter readings. By eye f78r "SCI I FI B FU F FA FI SCI" (Latin) or "SCA A FA BE FO FE FE" (Bavarian). Weakened with the ring's consonant values; the dot-vowel idea with other consonant values stays open. e-runs: 1 9176, 2 3956, 3 351, 4 6, 5 0, so five vowels by strokes alone do not fit.  

## Joint (ending + next prefix) or body as one Latin letter (2026-12-25)  
`probes/ring_joint_letters.py`, free key, Latin checks recovered (57 %, 67 % letters right, real-Latin score -3.15/-3.12). Joint stream -3.73, body stream (40 commonest) -3.81, both reading as runs of S I U. Weakened for Latin letters.  

## Milanese vowel+consonant signs across word spaces as the source of the repeats (2026-12-25)  
Latin and Megenberg written with 15 vowel+consonant signs, spaces dropped, cut after each such sign (`probes/vc_units.py --follow-ups`): neighbouring pieces repeat 0.05-0.08 % (stirred 0.40 %), far below the Voynich's 0.90 % (stirred 0.38 %). The model explains the word-boundary link but not the repeats.  

## Lossy writing (part of each word) as the source of the repeats (2026-12-25)  
Latin and Megenberg reduced to first letter, first+last, consonant skeleton, vowels only, first or last syllable, length+first letter, syllables, first letter of each syllable (`probes/lossy_repeats.py`): neighbours stay below stirred order (ratio 0.15-0.88). Only the word ending repeats a little above chance (Latin 1.20, Bavarian 1.09: agreement of case endings); the Voynich has 2.4. Weakened; a cipher word that mostly writes the ending, or a slowly changing key state, is the remaining way to get repeats.  

## Words of a line sorted (table or list order) (2026-12-25)  
Partner's idea. Up/down/equal of neighbouring words inside a line by length, gallows, e-strokes, final y, qo-, alphabet (`probes/line_order.py`): all within 1-3 points of stirred order. Not sorted.  

## Open/close markers around filler (Milan 1483 trick) (2026-12-25)  
Runs of 3+ near-copies (window 3 lines, `probes/copy_runs.py`): no word stands before or after them notably often; the best lifts (oiin 6.3, chedar 3.7) rest on 4-16 cases. Weakened. Same probe: new words are 57 % of the first line of a paragraph, then flat at 39-44 % from line 2 on (a new paragraph brings new words, then the pool stays steady).  

## Ring alphabet laid along the zodiac (Liber Runarum model) (2026-12-25)  
Partner's idea. First sign after the prefix in labels and circle text of the 12 zodiac pages (`probes/zodiac_first_signs.py`): every page is dominated by t, k, ch, a; the over-represented signs (Pisces d, Aries d/s, Taurus sh/a, Gemini r, Cancer o/r/l, Leo y, Virgo e, Libra e, Scorpio s, Sagittarius y/f) do not run along the ring order o l d r v x k m f … y c. Weakened on small counts (3-10 per sign).  

## Herbal formula (name + "calidus et siccus in gradu") at the start of herbal pages (2026-12-25)  
Partner's idea. Words at places 2-8 of the first line of herbal pages against later lines (`probes/herbal_formula.py`, prefix forms merged): only p-words stand out (A: pchy 9×, pchor, pchol, pchey, py; B: pchedy 6×), which is the known first-line habit of p, plus sh- words in A (shey 11× lift 4.9, shor 11× 2.8, shy 10× 2.2). No fixed set of words repeated page after page. Weakened as a fixed word formula; the sh- words stay candidates.  

## The two opening series alternate (name + number, ingredient + quantity) (2026-12-25)  
Gallows/bench words (G) against d/s/r/l/p/bare words (D) (`probes/two_series.py`): neighbour pairs GG 44.8 % GD 22.0 % DG 20.4 % DD 12.9 %, stirred inside the line 42.1 / 22.5 / 22.3 / 13.1. No alternation; G words cluster slightly. D words gather at line ends (52 % of last words, 32 % in the middle, 40 % first).  

## Lull-style columns (beginnings x endings combined freely) as against copy-and-alter (2026-12-25)  
Partner's idea. Squares = two beginnings x two endings with all four words within two neighbouring lines (`probes/squares.py`): Voynich 194, stirred in paragraph 144, in page 116 (1.67 x); Timm's copy-and-alter sample 130 / 112 / 90 (1.45 x), and per word Timm has twice as many squares. Squares come with any local pool; they do not separate the two models.  

## Chant melodies written one letter per pitch as the content (2026-12-25)  
Partner's find: melodies in letters (GregoBase responsories, word = notes over one Latin word) repeat neighbours like the Voynich (equal neighbours 1.03 % against 0.84 %, pool per line, low h2). But letters are not tied to word places (`probes/positional_ties.py`, words of 3+ letters, information the letter gives about first/middle/last place): Voynich 0.73 bits (󿐝 q 99 % first, 󿐁 n 99 % and 󿐄 m 96 % last), Latin prose 0.18, chant 0.02 (no letter above 24 % at either end), stirred 0.00. Near twins are also ten times too rare. Melody could only be a layer under some fixed word frame, not the text itself.  

## One Voynich word = one Chinese syllable (2026-12-25)  
Chinese syllables written in letters show almost no link between the end of one syllable and the start of the next (`probes/syllable_contact.py`, share of the possible: pinyin 0.4 %, jyutping 0.3 %, kTang 0.7 %), while Voynich words show 5.8-7.0 %, like syllables inside Latin (8.6 %) and Bavarian (5.3 %) words, Tibetan 4.0 %. The Voynich link could still come from a cipher rule (ending carries into the next opening) laid over Chinese, or from tone sandhi written out; untested.  

## The line-start marks y/d/s before ch/sh as a key sequence (ring order down the page) (2026-12-25)  
The marks put before ch/sh words at line start (probes/line_marks.py, 522 lines: y 240, d 236, s 46) do not run in any order down a page: the next mark is equal in 46 % (marks shuffled within the page 44-50 %), steps yy 92, dy 75, dd 67, yd 57. With only three marks there is no sequence in which a ring order could show; d and y stand far apart on the ring (places 2 and 14), s is not on it. The mark leans weakly on the word's ending and the hand.  

## d- as a hiatus breaker before vowel-like bodies (2026-12-25)  
Before a-/o- bodies d- stands after -y, -l, -o in 25-26 % and after -r, -s, -d in 3-7 % (probes/break_sign.py), which looked like a consonant put between two vowels. But every d- word follows the endings the same way whatever comes after the d (partner's rivals table: after -l da- 1.47, other d- words 1.47; after -r 0.56 / 0.46), and the high bare share after -r/-s is largely the loose space (r aiin = raiin). Italian d eufonica fits poorly: it hangs on small words before the gap, not on the following word.  

## Ring reading of the bare bodies (marks, prefixes and hiatus d- taken off) (2026-12-25)  
probes/ring_bodies.py: bodies spelled with the ring (line before) give e.g. chedy SSBR, kaiin FUP, shol SUA, keedy FSBR. Forward 21.4 %, backward 21.7 % of 1,070 body kinds within one letter of a common Latin Bible word, while rings with the letters stirred among the signs give 9-29 %. Nothing readable by eye in f1r.1-10 or f75r.1-10.  

## Backward ring from o = A with off-ring signs as extra vowel signs (Mantua 1401 style) (2026-12-25)  
Mantua key of 1401: a reversed Latin alphabet under the plain one, extra signs only for vowels, among them 4 = e, 8 = 9 = o (partner). probes/ring_vowel_homophones.py gives every off-ring sign (a e i n s q ch sh) its best vowel under each of the 34 ring placings, scored by Latin letter-pair likelihood (3,000 commonest words). Backward turn 0 (o A, l U, d T, r S/G, k O, t I, y D, c C) ranks 20th of 34 (-3.31 per pair); the line-before reading 8th (-2.93); best forward turn 10 (-2.60), Latin itself -2.24. The best fit is vowel soup: daiin MIUUI, chedy UUME, ol IL. Every backward placing mirrors a forward one, so the pairing of backward 0 with forward 1 was 1 in 17 anyway (partner).  

## The f57v ring lists the free-standing signs, the parts of fixed groups are left out (2026-12-25)  
Hand-chosen groups (probes/bound_signs.py) split ring from non-ring signs at 16 of 19, but the groups were picked with the ring in view. Scored blind by how freely each sign picks its neighbours (partner, probes/sign_freedom.py): best cut 13 of 19, chance 36 %; with ch/sh as single signs 14 of 21, chance 39 %. q, n, i, h are truly bound, but e and a are as free as k and d, so their absence from the ring needs another reason (e-runs and a/i-runs are rival fillers of one slot, probes/slot_rivals.py).  

## One word = one CV syllable from the free choices (core ring sign + ending family / e-count) (2026-12-25)  
probes/ring_cv.py: after taking off qo-/o-/y- and the line-start mark, consonant = first ring sign of the body, vowel = a -> A, o -> O, e/ee/eee -> E/I/U; syllables joined per line. Best of 34 placings backward turn 9 (-3.13 per letter pair, Latin itself -2.24); line before ranks 15th (-3.44). Eyeballed f1r.1-12: AACANONOTOCONO, SESOFMSOUSBASOFO; nothing readable.  

One word = one letter, with the shift carried over from the previous word's ending (2026-12-25, `probes/ring_one_letter.py`): the word's core sign (after qo-/o-/y-) is paired with the class of the previous ending (-y/-o/-d, -n/-r/-s, -l, other, or only "-y/-o/-d or not"), and a free key is searched for every pair, so any carry-over shift (Isidore's next letter, a ring turn) lies inside the key. Latin and Bavarian (Megenberg) targets, lines forwards and backwards. Check: Latin and Bavarian written this way come back to real-text level (Latin -3.14 against -3.12, Bavarian -2.92 against -2.91, 56-97 % of letters right). Voynich gains almost nothing over the plain core sign (Latin -3.78/-3.73 backwards against -3.83; Bavarian -4.00 against -4.11; real texts -3.12 and -2.91) and reads as vowel soup (Latin "SESESISTEN…", Bavarian "NNINEINIIIEIN…"). Weakened for one letter per word with an ending-driven shift; a syllable or whole-word key with carry-over is untested.  

The letter sits at the space (2026-12-25, `probes/ring_one_letter.py "across the space"`, out: `probes/ring_one_letter_space.out`): the previous word's ending class together with the next word's first sign writes one letter (free key, 78 pieces). Latin and Bavarian written this way come back near real level (-3.20, -3.12; 45 %, 68 % of letters right). Voynich: Latin -3.73 (backwards -3.71) against -3.12, Bavarian -3.95 against -2.91, about as poor as the core sign alone; reads "TISUTISSESTSEIUU…". Weakened; the full last sign + first sign pair (500+ pieces) was too big for the search.  
