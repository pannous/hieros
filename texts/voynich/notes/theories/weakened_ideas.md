# Weakened, not rejected (syllable_ideas.py, 2026-12-21)  

**⚠️ Fact number one: one Voynich word carries too little for one whole word of a European language.** About 10 bits a word, h2 about 2.2 (Latin 3.3), two or three real choices per word and the same few endings over and over. No key, shift, ring or gap count changes that. An idea that reads one word as one Latin, German or Hebrew word is not worth a run.  

**⚠️ Fact number two: one Voynich word is not simply one syllable or one letter either; there are far too many different words (user, 2026-12-26).** 39,018 words, **8,247 different ones**, 5,746 of them only once (all text, ZL transcription; don't count again). Chinese has about 400 syllables without tones and about 1,300 with them (Mandarin), some 3,800 in the Tang rhyme books. The commonest 400 Voynich words cover only 64 % of the text, 1,300 cover 78 %, 3,800 cover 89 %. So a syllable reading has to say why one syllable is written in many ways (free signs, filler, a shift carried over from the word before), and a reading by joined words has to say which parts are joined.  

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
- Source: chinese_facts.md → Coda variants from the zodiac loans.  

## Chinese content words by section (2026-12-21)  
- 草 cho, 花 chain, 水 shey, 根 kain, number words: no section or sequence signal once the Currier A/B spelling effect is controlled (chinese_facts.md → Numbers, planets, body and plant words by section). Leads kept open: f67r2 y- words as 月 "month"; 東 oteody and 中 okeody on the sky pages.  
- Chinese (any variety) as the language under a unit-for-letter key (2026-12-22, probes/key_fit.py): fitted by sequence on half the pages and judged on the other half, no language models the Voynich text like a real match (calibration: true language wins by 0.6–1.3 bits; Voynich: all eight within 0.25, Mandarin worst). Segmented by our own reading (o- article with a Chinese particle slot, rhymes, ng; equal inventories; `--segment syllables`) Mandarin is the worst of eight models and the Voynich row's profile across the models mirrors every Chinese text (r −0.35 to −0.90) and copies the alphabetic ones (Arabic +0.90, Hebrew +0.82); Arabic lowest by only 0.06 bit (chinese_facts.md → Same test with our reading built in).  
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
Control with real running Chinese and a scribe's word breaks (night shift 2026-12-29, same probe): the 444 words of the sutras in Uyghur letters share 0.048 bits across the word break (1.8 % of the possible), like Latin words (median of 40 stretches as long 0.056), while 444-word Voynich stretches give a median of 0.179 (0.050 … 0.347). A foreigner writing Chinese with word breaks of his own did not make the Voynich link. Small sample: the sutras lie at the bottom edge of the Voynich range, not outside it.  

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

One word kind = one syllable, Latin or Bavarian (2026-12-25, `probes/ring_one_letter.py syllable`, out: `probes/ring_one_letter_syllable.out`): words reduced to kinds (word_kinds.py merges), the 60 commonest kinds paired one-to-one with the 60 commonest syllables (start by frequency rank, then swaps, 6 starts × 200,000 steps; many-to-one keys collapse onto I·A·I and beat real text, so they were dropped), scored by syllable triples. Check: syllables written the same way are read back 100 % right in Latin (-5.71) and 88 % in Bavarian (-6.96). Voynich: Latin -7.04 (backwards -7.00), Bavarian -7.49 (-7.48), as poor as unsorted; reads "QUI·BI·BI·ES·O·O·O" / "GE·EZ·EZ·HAIZT·SI·SI·SI". Weakened for both.  
Ray n of the f67v1 sun wheel carries ring sign n of f57v (2026-12-25, quick check by C, no probe file): for all 34 ways of laying the 17 ring signs on the 17 rays (start × direction), count the rays whose words contain their ring sign. The best layings reach 8 of 17 against a typical 6, with five layings tied. No laying stands out; weakened.  
The bench adds H, Latin's 18th letter (2026-12-25, `probes/ring_syllables.py`, out: `probes/ring_syllables_aspirate.out`): h, a breathing mark in Latin grammar, is written in the Voynich only joined (99.7 % inside ch, sh, ckh, cth …), so ch = H, sh = SH, cth = TH, ckh = CH, cph = PH, with the ring letters elsewhere. Latin letter-trigram score (real Latin −3.58): with e/i/a/o vowels and y = -us −4.95 against −4.75 without the H; with dot vowels and ring endings −6.48 against −6.33. Slightly worse both times. Reads "IAHUSN FAL AR AMAM SHOL SHOR THRES" (f1r); one eye-catcher, "SHEBUS PHEBUS FEBUS" on f78r (Phoebus), is a rhyme of the same ending, not text. Weakened.  

The carried-over shift moves the whole next word (2026-12-25, `probes/shift_reach.py`, out: `probes/shift_reach.out`): if the previous word's ending set an Isidore-style shift for the next word, every sign of that word would depend on it equally. Net bits shared with the previous ending (page-shuffled control), words of 4+ signs with no prefix: first sign 0.159, second 0.100, third 0.064, fourth 0.040, but the last sign only 0.010 (second-last 0.028). With a prefix the body carries 0.02-0.03 at every place; the prefix itself 0.064. The link sits at the word start and fades inward, like a joining rule (sandhi, an article that follows the next sound), not a shift of all letters. Still open: a shift that applies only to the first letter or the first piece (autokey on the opening), or one that the prefix absorbs.  

A piece is a syllable of a Latin word (2026-12-25, `probes/piece_freedom.py`, out: `probes/piece_freedom.out`; partner's question and corrections): Voynich words of exactly two pieces (prefix off, cut after l, r, y), first half at least two signs, against two-syllable words of the Latin Bible with first syllables of at least two letters, 2,431 tokens each. Mutual information between the halves as a share of the second half's entropy, net of re-dealing the second halves: keeping the signs at the join, Voynich 0.4 %, Latin 7.5 %; plain re-deal, Voynich 3.3 %, Latin 26.9 %. Commonest Voynich pairs kal+y, dal+y, kal+dy, al+y, ar+al; Latin au+tem, su+per, eo+rum. On word types (1,527 each, every pair once) the measure is swamped by sparsity and both come out at or below zero, so types cannot decide. On tokens the Voynich halves combine almost freely, as in a list code or a number notation (tens + units), not as Latin syllables do. Latin cut as stem + case/verb ending instead (22 endings) is still 6.5 % / 17.5 %, and a common Latin stem takes 6 of 22 endings, a common Voynich first half 39 of 354 second halves (al 76, chol 51, dal 45): the Voynich second half is mostly a whole word, so two-piece words look like a short piece put before almost any word, freer than stem + ending. Provisional until a second measure on types agrees.  

The ring as a key that turns by one place per ray (2026-12-25, `probes/eyeball_lists.py --moving-key`, out: `probes/eyeball_moving_key.out`; read by eye only, no scores): the 17 rays and 12 rim labels of f67v1, each read with the f57v ring as a 17-letter table turned by one more place per item (forwards and backwards, starting at the own-line and at the line-before reading, the fixed table beside it). Nothing readable in any of the six versions, e.g. ray 4 chockhey chockhy = OROCOON OROCON, ray 15 okeeodaiin saii dairal = CLACECT RCT ECTFCD. As with the fixed table, nearly every word ends in the same few letters. Weakened together with the plain shift; the moving key was the last simple rule that would tie ray number to ring place.  

Key variants speak back like q → 17 (2026-12-25, `probes/key_echo.py`, out: `probes/key_echo.out`, read: `probes/key_echo_read.out`; U request): q got place 17 because the ring goes on from place 17 to place 1 (󿐔 o) and the text goes on from 󿐝 q to 󿐔 o in 97 % of cases. The same echo for every ring step, in four variants (17 places; 18 with 󿑫 split into i n; 18 with f and p apart; 17 with homes taken from the echo):  
  - The text repeats the ring order only at its start, o → l (23 % of o's followers) and l → d (11 %), and at y → ch (11 %). Every other step (d → r, r → v … c → @172) occurs at 0 %. In the split variant i → n (51 %) and n → y join in, but iin is one pen run and n is almost always word-final (94 followers in all), so this says little.  
  - Caution for q itself: o is the commonest sign, so any sign followed by o points to place 17 (q, s, x, n all do). q stands out only in how strongly it is followed by o.  
  - The key page read with each variant, own line and line before (by eye): gibberish. The inner f57v ring, also a row of single signs, reads A E B D I AR C P T L O S B G F B D R unshifted and U D A C G UP B O S I N R A F E A C P shifted: no alphabet in order and no word.  

A list of prohibitions, as in the commandments (2026-12-25, `probes/negation_lists.py`, out: `probes/negation_lists.out`; U: "see negations, whatever the language"): one short word in front of every item ("non … non …") is absent. No run of 3 neighbouring lines opens with the same word anywhere in the manuscript. Neighbouring lines share their first word 19 times, fewer than the same lines shuffled within their page (30): the writer avoids repeating the word that opened the line before. The 57 words of the f67v1 rays are all different (partner, ping_pong.md). A short word recurring 3+ times inside one line before different words is rare (mostly or, aiin, ol, ar, the free pieces; one refrain: f68v1.1 shes … shes … shes … shes). If a negation exists, it is fused into the word or hidden by the habit of varying.  

A negation fused into the word, "X … non-X" (2026-12-25, `probes/fused_negation.py`, out: `probes/fused_negation.out`; U choice): words up to 3 apart in one line with the same body and a different front mark (qo, o, y, d, s or none). They occur 1.30× as often as in lines shuffled within the page (545 against 418), but identical words repeat nearby even more often (1.48×, 882 against 598). So a mark contrast is no stronger than plain repetition, and nothing marks it out as a negation. By eye: the marked word usually comes first and the bare one right after it: ychor chor, ytal tal, otchy tchy, ochedy chedy, okol kol (y → bare 20 against 8 the other way, o → bare 40 against 28). Partner: this order is mostly the start-mark rule. Without the first word of each stretch it is y 7/4, o 26/24, d 36/28, s 3/6, qo 17/28 (mark first / bare first), so no clear order is left; only qo- leans to the bare copy first. That is a doubled word with a mark on the first copy. qo ↔ o stand against each other 1.6–1.9× chance. d ↔ s are rarer than chance (0.4–0.9): they are line-start marks of one kind and never contrast inside a line.  

Every word varies against the word above it (2026-12-25, `probes/mark_above.py`, out: `probes/mark_above.out`; partner's question): paragraph text, bits a word shares with the word directly above (same position in the line before), given the left word's last sign, minus the same with "above" taken from another line of the page. Line start: mark +0.051, body's first sign +0.039. Inside the line: mark +0.002, body's first sign +0.002, nothing. Only the line start looks up. So the rule is "the nearest sign already written chooses the opening": the sign to the left inside a line, the one above at a line start. There is no wider habit of varying across lines.  

The carried shift is a fixed step on the ring (2026-12-25, `probes/ring_step_carry.py`, out: `probes/ring_step_carry.out`): distance on the f57v ring from a word's last sign to the next word's first sign (front mark off or kept; 17 and 18 places, noted homes), against the same signs paired at random within the page. No single distance stands out. +1 ("write the next letter") is below chance (0.83–0.87) and −1 is near chance; the ratios spread from 0.7 to 1.5 and follow particular sign pairs, not one step. The ending picks the next opening, but not by counting on the ring.  

The user's 17.md sign table read as plain letters (2026-12-25, `probes/eyeball_lists.py --schema`, out: `probes/eyeball_schema.out`; by eye only): rare forms joined to their common sign (a with o, g and j with d, z with k, b with y), i kept as the vowel i, e and h as breathing marks, ch/sh as one unit. Read on the f67v1 rim labels and rays, the f57v labels, the f70v2 zodiac labels and the f101v labels, shifted and unshifted. Nothing readable. Shifted, nearly every word opens U and runs U-consonant-U (otar UMUC, otal UMUA, okal UFUA). Unshifted, nearly every word opens A (otar ANAD, otal ANAB, araarar ADAADAD). The o-/a- signs make a quarter of all signs and swamp any reading. This repeats the earlier result with the user's new homes; o/a needs more than one value (or none, as a mark) before letters can show.  

The inner f57v ring as Jupiter's 4×4 magic square (2026-12-25, C, inline check; U asked to close the gaps of the number reading): with 󿐔 = 1 and s = 12, the inner ring's 17 single signs hold every number 1–16 except 10 and 11, the content of the medieval Jupiter square (4 14 15 1 / 9 7 6 12 / 5 11 10 8 / 16 2 3 13). Neighbours in the ring that are also neighbours in the square: 3 of 24 row/column pairs (3-13, 7-6, 4-14), or 5 of 32 if rows and columns wrap around. Shuffled rings give 2.9 and 4.4 on average, and reach the real count 57 % and 46 % of the time. At chance.  

## Autokey ring: the last letter of a word sets the shift of the next (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --autokey` → `eyeball_autokey.out`): 󿐔 o, 󿐐 a, 󿐆 e, 󿐏 h, 󿐀 i read as marks without a letter; the other signs as ring places (user's 17.md table); each word's table moved back by the ring place of the last letter of the word before it; forwards and backwards; line start unshifted or one back. Lists: f67v1 rim and rays, f57v, f70v2 zodiac labels, f101v.  
- Result by eye: consonant clusters only, no Latin skeleton. otal 󿐔󿐣󿐐󿐚 → mab / nb, okol → gb / fa, f67v1 rim damamm → ciii / bggg. The repeated labels (otal, otaldy, okol) keep a repeated reading only where the word before is the same, so the carry adds noise, not words.  
- Weakens: an autokey carry from the last letter. Still open: carry from the ending *class* (-y, -l, -r, -in) rather than its ring place, and o/a as vowels with the carry.  

## Stop form sets the table of the next word (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --ending-carry` → `eyeball_ending_carry.out`): 󿐔 o, 󿐐 a, 󿐆 e, 󿐀 i kept as plain vowels, 󿐏 h silent, the other signs from the ring (user's 17.md table). After a word ending in -y or -am the next word is read with the shifted table (Isidore's line before), otherwise unshifted; and the other way round.  
- Result by eye: nothing Latin. f70v2 otal / otar / otaldy → onab / onad / onabcs (shifted) or omaa / omac / omaabr (unshifted); f67v1 rays like "sgeees tofeer oaofeer". Most labels stand alone, so the carry seldom acts there; in the rays it changes single letters, not words.  
- Weakens: an ending-class carry with literal vowels. Together with the autokey test above and ring_step_carry: no carried shift found so far gives words.  

## Words written backwards, front mark dropped (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --mirror` → `eyeball_mirror.out`): each word reversed, so the stop ending (-y, -dy, -am) comes first; the written front mark (qo, o, y) dropped; vowels plain; consonants from the ring (user's 17.md table), shifted and unshifted.  
- Result by eye: no Latin. Unshifted, the zodiac labels fall into a small "ban" family: otal 󿐔󿐣󿐐󿐚 → ban, otar → dan, otalar → daban, otalam → iaban, otaldy → scban, otal arar → ban dada. Shifted, they give cam / aam / rm. f67v1 rays unshifted: "seteg scoet sget", "riiacoeeg iiao badiac".  
- The reversed stop endings make the readings start with s/r (y → S or R), a front no Latin word list would show this often.  
- Weakens: plain mirror writing of the word with the ring table.  

## Inner f57v ring as a known onomancy sphere (C, 2026-12-25)  
- Test (`probes/sphere_ring.py` → `sphere_ring.out`; rows collected by the 16 session in `probes/sixteen_spheres.py`): 16 sphere rows (England 10th–11th c. to Fludd 1624, Vienna Cod. 2352 maius/minus), each cut to Isidore's 17 letters (v as u) and laid on the outer ring unshifted and shifted. The inner ring, with aiin left out, shares a sign at places 3 12 15 (󿐚 l) and 4 16 (󿐃 r).  
- Result: no row and no shift keeps either group. Every small-number row puts a = b = f on 3, so its neighbours are equal where the inner ring never repeats a neighbour. The large-number row shares only pairs (6 12, 7 13, 8 10).  
- Weakens: the inner ring as a copy of a known sphere. Open: a private table of the same kind (any 17-number row fits that by choice).  

## Signs read by their place in the word: final r = ring place 12, final y = -us (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --positional` → `eyeball_positional.out`): the front mark (qo, o, y) dropped; 󿐔 o and 󿐐 a inside the word as O and A; a final 󿐃 r read as ring place 12, the second r of the ring, drawn differently (shifted N, unshifted O); final 󿐗 y / 󿐉󿐗 dy as the Latin endings -us / -bus; the rest from the ring (user's 17.md table), shifted and unshifted.  
- Result by eye: Latin-shaped endings by construction, but no Latin stems. Shifted, the f70v2 zodiac labels give otar → man, oty → mus, oky ody → fus bus, otaldy → maabus, otalar → maaan; f101v odor → bon, orar → can; f67v1 rays "feseus seobus sefus", "sosfeus sosfus". Unshifted: gob, tus, teobus, totgeus.  
- The short words (man, mus, bon, can) come only from the shortest labels, where any table gives a real-looking syllable. The a-runs (maaab, maaan) stay unreadable: the doubled 󿐐󿐚 al gives "aa" or "ab" in every reading.  
- Weakens: position-dependent values for o/a, r and y with the plain ring table.  

## Shift carried over the line break (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --line-carry` → `eyeball_line_carry.out`): the line above sets the shift of the next line, either by the ring place of the first sign of the word above (the nearest written sign, see mark_above.py) or by the last sign of the line above; applied to the first word only or to the whole line. Vowels plain, the rest from the ring (user's 17.md table). Lists: f67v1 rim and rays, f57v, f70v2 zodiac labels, f101v.  
- Result by eye: no words. Most rays end in 󿐗 y, so the last-sign rule gives nearly every ray the same shift (+14), and the readings are as gibberish as the fixed table: f67v1 rays "omebea beofa bema", "bobmea bobma". The first-sign rule gives f70v2 otal labels oaal… / oaalm / oaalman. Short Latin-looking pieces (ora from oty, odata from okala, odar from otar) appear only in one variant each and do not repeat on the same word.  
- Weakens: a ring shift carried from the line above. The line-start dependence (mark_above.py, +0.05 bits) stays a fact about which marks open a line, not a key shift.  

## Ring step inside the word: each sign read by its distance from the sign before (C, 2026-12-25, user's choice)  
- Test (`probes/eyeball_lists.py --ring-step` → `eyeball_ring_step.out`): the first sign by its own ring place, every later sign by its ring distance from the sign before it (an Alberti disk turned by the last sign, inside the word); 󿐔 o and 󿐐 a counted as place 1, e h i as marks; distance forwards and backwards; letters plain and one back (Isidore's line before).  
- Result by eye: consonant clusters, no Latin. Doubled signs become a fixed letter (distance 0 = A or U), so the doubled 󿐐󿐚 al of the otal labels gives runs like anibub / umgata / ugmtat; f67v1 ray 16 chockhey chockhy → tctll tctll. Short pieces like air (oty, backwards) and ane (oty, forwards) come from the shortest labels only.  
- Weakens: an in-word moving key by ring distance. Together with the carried shifts between words: no form of turning the ring gives words so far.  

## o/a as syllable dividers, pieces read from the ring or by Isidore's letter names (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --dividers` → `eyeball_dividers.out`): 󿐔 o and 󿐐 a read as breaks, q dropped; the pieces between them from the ring (user's 17.md table, e and i as vowels), shifted and unshifted; and the same pieces spelt with Isidore's letter names (el, em, en, be, ce, de …).  
- Result by eye: plain ring gives one or two consonants per piece (otal 󿐔󿐣󿐐󿐚 → ·m·a / ·n·b, otaldy → ·m·abr / ·n·bcs), too short to read. With letter names the unshifted pieces look German by construction (consonant + e): otar → en·de, okal → ge·be, otalar → en·be·de, dolaram → ce·be·de·i; shifted: otar → em·ce, oty → emer.  
- The German look (ende, gebe) is an artefact: every Isidore name of a stop is consonant + e, so any consonant string reads like German or Dutch syllables. No label gives a word that fits its picture.  
- Weakens: o/a as plain dividers, and letter-name spelling of the pieces. Open: o/a as dividers with each piece read as one syllable (a lookup, not letter by letter).  

## Other shifts of the ring: -2, -1 (the letter after), +2, forwards and backwards (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --shift-sweep` → `eyeball_shift_sweep.out`): vowels plain, consonants from the ring (user's 17.md table) moved by -2, -1 or +2 places (0 and +1 were read before), each word also reversed.  
- Result by eye: no Latin. f70v2 otal / otar / otaldy → opad / opaf / opadeu (-2), ooac / ooae / ooacdt (-1), olau / olab / olauap (+2); reversed: dapo / fapo, paualo. The a-heavy labels give vowel runs (ooacae, oeauaau) under every shift.  
- Weakens: any fixed shift of the ring from -2 to +2 with plain vowels. The shift is not where the fault lies; the o/a problem stays.  

## Vowels dropped like a scribe's abbreviation: consonant skeleton beside Latin words (C, 2026-12-25, night shift)  
- Test (`probes/eyeball_lists.py --skeleton` → `eyeball_skeleton.out`): each item read with the ring (user's 17.md table), shifted and unshifted, forwards and backwards; all vowel letters and marks dropped; the most common Vulgate words (data/latin) with the same consonant skeleton listed beside it.  
- Candidates by eye. Shifted and backwards gives the most Latin-looking list, because t 󿐣 = M at the start of ot- lands at the end: oty → rm (eorum, aurum), otar → cm (cum), otaldy / otody → rbm (uerbum, urbem, orbem), oteosal → nm (enim, anima, unum), odor → cb (Iacob); f67v1 ray 22 opcheey chso cheey chedaly → rs ns rs rbs (oris nos oris orbis).  
- Against: a skeleton of two or three consonants matches some Latin word almost always, so single hits say nothing; the same label (otar, otaldy) has to give the same word in every picture, and the zodiac labels sit beside naked figures, not words like verbum or cum. No line gives a sentence.  
- Weakens: plain vowel dropping with the ring. Keep in mind: the shifted, backwards ring makes Latin-like -m endings from the ot- front; if o/a ever get a reading, recheck this direction first.  

## Shifted ring read backwards: Latin endings, no sentences (C, 2026-12-25, night shift; partly weakened, keep watching)  
- Test (`probes/eyeball_lists.py --mirror-ring` → `eyeball_mirror_ring.out`): front mark (qo, o, y) dropped, word reversed, every sign from the shifted ring (o/a = U, their ring letter; or A), e/h silent; with and without the final 󿐗 y dropped as a stop mark.  
- What looks Latin (o/a = U, final y dropped): f70v2 otar → **cum**, otody → bum, otald / otaldy → baum, otalar → cuaum, oteosal → aunum, otarar → cucum; f67v1 rim ochodare → **cubus**; rays cheody → **bus**, chockhey chockhy → fsus fsus, otechodor → cubusm; f101v odor → cub, otol / ytal / otoly → aum.  
- Why it happens: reading backwards turns the commonest Voynich *openings* into Latin's commonest *endings*: ch-/sh- (󿐅 c = S) → -s, cho-/sho- → -us, (o)ta-/(o)to- (󿐣 t = M) → -um, -dy- (󿐉 d = B) before o → -bus. The Voynich endings become the openings: -l → a(u)-, -r → cu-, -n → p-, -dy → b-.  
- Against: no item reads as a word that fits its picture; most stems are not Latin (baum, aum, fsus, aubs); the rays give no sentence ("sf bus fs", "si uns s aubs"). The ending look may be an artefact: any table that gives c = S and t = M would do it.  
- Status: weakened as a full reading; the mapping ch → -s, o → u, t → m, d → b reversed is the most Latin-looking piece found so far and should be rechecked whenever o/a, e or the i-runs get a better value.  

## Mirror lead, part 2: values for the Voynich endings, which become the Latin word starts (C, 2026-12-25, user's choice)  
- Test (`probes/eyeball_lists.py --mirror-starts` → `eyeball_mirror_starts.out`): the reversed shifted ring above (c = S, o/a = U, t = M, d = B, k = F), with the ending signs tried four ways: as their sound (󿐚 l = L, 󿐃 r = R, i-run + 󿐁 n = IN, final 󿐗 y silent or E), as their ring letter (l = A, r = C, iin = P), and as Latin prefixes (l = AD, r = RE, iin = IN, y = E).  
- Best by eye, sounds with y silent: f70v2 otar → rum, otal / otaly / otol → lum, otaldy / otald → blum, otalar → rulum, otarar → rurum, oteosal → lunum; f67v1 rim ochodare → **rubus**, odor → rub; rays "sf bus fs", "fsus fsus", "lufrum nr rub", daiin → niub. Prefix variant: otar → reum, otaldy → ebadum, otal → adum.  
- Against: the labels give Latin-shaped endings with no Latin stem (lum, blum, rulum, luf, buf); 󿐢 k = F makes -uf, a form Latin hardly has; the rays read as fragments, never a clause; one label (otal) gets the same non-word in every picture.  
- Status: weakened in all four variants. The open piece is the k/f/p row: -uf and -if would have to be -us/-um-like for the endings to keep working.  

## Verbose cipher: one Voynich word = one Latin letter (C, 2026-12-25, night shift)  
- Test (`probes/verbose_letters.py` → `verbose_letters.out`): each word gives one ring letter (user's 17.md table), from its first sign, its last sign before the stop y, or the two added as ring places (the shift carried inside the word); unshifted and shifted; lines left to right and right to left. Lists read by eye, then the longest Latin words in all lines beside the same words shuffled inside each line.  
- By eye: f67v1 rim (12 labels) → ccgactgacgctgtba / gaaccaabscagbcnp / lcgcetgbulceiaop …; rays → strings like "mcbfssmbssmfbsfsf…", "osfeaeraeedefeerlel…". No word.  
- Longest Latin words over the whole manuscript: 5–6 letters in every variant (manus, manuum, sumus, eorum, uirgo, dedit), and the shuffled-word control gives the same lengths (causam, currum, sabama). At chance.  
- Weakens: word-to-letter readings by first, last or summed ring place.  

## One letter per word space: ending + next opening on the ring (C, 2026-12-25, night shift)  
- Test (`probes/verbose_letters.py --junction` → `verbose_junction.out`): each word space gives one letter, the ring place of the last sign of a word (before the stop y) combined with the first sign of the next (sum, or either difference); unshifted and shifted; lines both ways. f67v1 rays by eye, then the longest Latin words in all lines beside the same lines with the word order shuffled.  
- By eye: the rays give 1–4 letters each (er, ra, f, e, uab, re, gel, arp, tcep …), no word. Longest over the corpus: 5–7 letters, once each (puellam f72r3.1, altare, aereas, eritis, cetera, ternum), and the shuffled control gives the same (stipula, uuluam, ibimus, parate, multae). At chance.  
- Weakens: the junction letter (ending carried into the next opening) as a plain ring sum or difference.  

## Final 󿐁 n spills into the next word (2026-12-25, probes/n_spill.py)  
Idea (user): n is ring place 14 = P (shifted) but stands almost only at word ends; maybe it belongs to the next word.  
Test: the final n (or the whole i-run + n) moved before the next word, read with the 17.md table, shifted and unshifted, vowels plain or from the ring; readings counted as whole Latin words (3+ letters).  
- Not one Latin word starting with p in any variant. The spilled P lands before ch/sh/o/d: pnoa, pnac, pofer, pbaic, pn.  
- Share of Latin words barely moves (0.4 → 0.4 %, 1.7 → 1.5 %). The only rise (unshifted, ring vowels, -iin spilled: 0.6 → 1.4 %) is ana / vana / ada / ira, the stumps of daiin / aiin once -iin is cut off: an artefact, not text.  
- A run-together longest-word check cannot see the spill at all, because it only moves a letter across a space.  
Still open: n as a separate word or sign (P = "per/pro" sigla), or the spill backwards (n to the front of the same word when read right to left = daiin → pob, already seen without Latin).  
- Caveat (user, 2026-12-25): scored one Voynich word = one Latin word, which the low entropy rules out; the verdict covers only that reading, not the idea with words joined.  

## Alberti disk: every line its own ring shift, forwards or backwards (C, 2026-12-25, night shift, probes/alberti_shift.py)  
Alberti (1467) turns the disk every few words and signals the new setting with a capital (method 1) or a hidden enciphered number (method 2). Test: best of 17 shifts × 2 directions per line, scored by letters in whole Latin words.  
- Real 9.6 %, signs shuffled within the line 7.5 %, but whole words shuffled across lines 9.2 %: the small lift is the repeated words inside a line, not a line setting.  
- Best lines are repeats: cthar cthar → MEOS MEOS, col col col → SVA SVA SVA, ckheody ckhody → PATER PATER.  
- Caveat (user, 2026-12-25): scored one Voynich word = one Latin word, which the low entropy rules out; the verdict covers only that reading, not the idea with words joined.  

## 󿐀 i / 󿐀󿐀 ii as shift markers (up/down) in the letter distribution (C, 2026-12-25, user's idea, probes/letter_distribution.py)  
The marker is dropped and moves the next sign one place (or run length) up or down the ring. Compared only as letter shares, against Vulgate, Hildegard's Physica, Megenberg, Hebrew, Arabic.  
- No rule brings the shares closer: distance to the Vulgate 0.457 without markers, 0.453–0.485 with. The key's gaps stay (E, D, L, O at 0, U 24 %, h 13 %), the markers only move P (from -in) to R/O.  
- Side find: without E the keyed text sits closest to the consonant scripts (Hebrew 0.30 shifted, Arabic 0.30 unshifted, Latin and German 0.44–0.47). That is the missing E, not a language signal.  

## First 9 ring signs as units 1-9, zodiac labels numbered around the circle (C, 2026-12-25, user's idea, probes/zodiac_numerals.py)  
Idea: ring places 1-9 (o l d r v x k m f/p) are ordinary signs = units, from place 10 the ring turns to ligatures = tens (Greek/Hebrew letter numerals); the 15/30 zodiac labels per sign = days, so the units sign should step +1 from label to label.  
- 26 label runs, 289 labels: step +1 between neighbours 13/224 (first sign after the prefix), 17/112 (second), 33/224 (last); shuffled order gives as many in 29-73 % of runs. No count around the circle.  
- Only neighbours repeating the same sign stand out (step 0, p = 0.02): copy-and-alter.  
- The labels hardly vary their units sign (ok-/ot- + al/ar), so a day count would have to sit elsewhere (tens signs, e-count, endings).  

## The gaps of the key carry the vowels: e = E, o/a split into O/A or U/O, rest on the ring (C, 2026-12-25, user's choice, probes/gap_vowels.py)  
Whole words, marks kept, lines joined and cut into Vulgate words, forwards and backwards, against shuffled word order.  
- Filling the gaps brings the letter shares near Latin (distance 0.38 → 0.25 for shifted, e = E, a = O), but the coverage falls with it (16.4 → 11.7 %).  
- Forwards the real order always beats shuffled by 1-2 points (16.1 against 14.0-14.2 %), backwards never. The gain is the -y → qo- coupling across the space: SVO (y + qo-) 3330 against 2110 shuffled, CVI (-r + ai-) under the shifted key: a known junction habit of the script, not Latin.  
- Still worth one look: every forward key gains in real order, so the junction letters are where the key meets the script's grammar.  

## i-run words as apothecary weights in the recipes (C, 2026-12-25, user's choice, probes/recipe_weights.py)  
292 recipe paragraphs (f58, f103-f116) against 247 herbal ones, word order shuffled inside the paragraph as control.  
- Weights would close the items; in the recipes the i-run words avoid line ends (7.7 % against 20.9 % shuffled) and favour line starts (29.2 % against 21.0 %). Paragraph ends are at chance (22.6 / 21.5 %); the paragraph-end pile-up is in the herbal (25.9 / 16.9 %).  
- Run lengths i 40 %, ii 58 %, iii 2 %: Roman weights would use iii and iiij often; this is a fixed spelling unit, not a count. ss-like words are rare (44 in 11,626).  
- Candidate only (no control yet): the lone signs s 󿐊 and r 󿐃 stand before an i-run word about half the time, unit + number in form (like ʒ + numeral).  

## Zodiac labels as numbers: 9 units + 8 tens, or tens + e/i count (C, 2026-12-25, user's choice, probes/zodiac_numerals.py --tens)  
289 labels, 26 runs, four readings (sum with r = 4 or r = 30, tens + e-count, tens + i-count), against shuffled order and random label sets.  
- No ±1 steps (best 9-13 pairs, p 0.06-0.97), values not inside 1-15 / 1-30, not more distinct than random. Values jump 0-200 (Pisces, r = 30: 24 71 24 80 67 80 9 84 …).  

## Labels as names through the key (C, 2026-12-25, user's choice, probes/label_names.py)  
1,016 labels, six readings (shifted / unshifted / filled mirror key, forwards and mirrored, multi-word labels joined), 159 names (signs, months, planets, weekdays, stars, astrolabe stars, ~60 herbal plants), normalized edit distance.  
- Mean best distance 0.503 against 0.509-0.512 with signs shuffled; 23 pairs within 0.25 against 20-27; 0 exact.  
- Closest: opchdain 󿐔󿐡󿐌󿐏󿐉󿐐󿐀󿐁 → altcair ~ altair (fRos), opal 󿐔󿐡󿐐󿐚 → vioa ~ viola (Leo), sachy 󿐊󿐐󿐌󿐏󿐗 → rosr ~ rosa (f102v2). The repeats are made by the key (o…ain → "a…air"); the zodiac labels sit nowhere near their own sign's names or stars.  

## Shift carried from word to word, on joined lines (C, 2026-12-25, night shift, probes/carry_joined.py)  
Redo of the autokey / ending-carry ideas under the joined-words rule: key shifted with e = E, the word before sets the shift, line joined and cut into Vulgate words; control = same rule after shuffling the words (carry broken).  
- No carry: 16.5 % against 14.9-15.0 % (lift +1.5, the y → qo junction).  
- Last ring sign of the word before: lift -0.8 / -0.1. Progressive ±1 per word: -0.2 / -0.3.  
- Ending class (y1 n2 r3 l4 m5): lift +1.8 but coverage down to 12.5 %; lines unreadable (f1r.1 → IVS rnrfvadgcpcnntpbc… GAD rcdev). Backwards +0.5.  
- No carry rule beats reading without a carry.  

## Lone s / r before an i-run word as unit + number (ʒ + numeral) (C, 2026-12-25, user's lead, probes/recipe_weights.py --units)  
- The pairing is real: in the recipes lone s 󿐊 is followed by an i-run word 19/34 = 56 %, lone r 󿐃 19/40 = 48 %, average 20 %; no paragraph shuffle in 1000 reaches it. Herbal: s 28 % against 16 % (p < 0.001), r 29 % (p = 0.05).  
- But it is a split word, not a quantity: saiin 󿐊󿐐󿐀󿐀󿐁 and raiin 󿐃󿐐󿐀󿐀󿐁 stand as one word 37× and 41× in the recipes, split "s aiin" 12×, "r aiin" 13×. After a lone s/r the next word starts with a in 62-65 % (all words: 9 %); the i-run words after them are nearly all a-words (aiin, ain, air).  
- The same junction after -r words: or, ar → a-word 47-55 %. After -l (ol, chol) the i-run word does not start with a (daiin, chaiin...).  
- Kept as fact for the joined-words rule: a lone s / r is usually the detached first sign of the next word; -r / -s + a- is where the space is unreliable.  

## Units up to a hard ending (-y/-n/-m) read as one Latin word each (C, 2026-12-25, follow-up of the soft/hard ends fact, probes/space_reliability.py)  
Soft-ended words (-r/-s/-l/-o) joined to the next until a hard ending; each unit read through four keys, forwards and mirrored, matched as one Vulgate word.  
- Real units hit Latin no more than units from shuffled order: shifted e = E 101 vs 124 (mirrored 243 vs 293, mostly res 189 from -dy… units), unshifted 46-85 vs 50-94.  
- Longest hits are single: renvm, noctes, iacet, stent, voces. The units themselves (fact) stand; the key does not read them.  

## Scribe words inside a hard-ended unit as the syllables of one Latin word (C, 2026-12-25, night shift, probes/unit_syllables.py)  
- Pieces per unit 1 / 2 / 3 / 4: 64.9 / 21.5 / 8.1 / 3.4 %, mean 1.58; Latin syllables per word 38.3 / 31.1 / 20.4 / 7.6 %, mean 2.05.  
- Random cuts at the same rate give the same shape (64.7 / 22.4 / 8.3 / 2.9 %, mean 1.55): the piece count only mirrors how often a word ends hard. German (1.42) sits near both, so that says nothing.  
- Commonest two-piece units: or aiin, s aiin, qol chedy, ol shedy, chol daiin, qokal shedy: an -l/-r piece + ch/sh-edy or aiin, more like prefix + body than syllable + syllable.  

## -an/-ain/-aiin ending as the shift for the next word (night shift, 2026-12-25)  
- Idea: the ending of one word is a number, and that number shifts the next word along the ring.  
  - Numbers from the user's aiin = 2 + 30: an 12, ain 22, aiin 32 (taken mod 17).  
  - Second variant: count the minims of the ending (n 2, in 3, iin 4).  
- Test: `probes/carry_joined.py` (extended), lines joined and cut into Vulgate words, against the same rule with the words shuffled.  
- Result: no gain over no carry at all (16.5 %, lift +1.5).  
  - numeral: 15.3 %, lift +1.3; read backwards 14.5 %, lift +1.2.  
  - minims: 13.7 %, lift +1.1; read backwards 13.9 %, lift +1.1.  
- Eyeballed sample lines (f1r, f38v, f75r, f103r): only stray CVM / FVI, nothing readable.  
- Caveat: the shift used only the key "shifted, e = E". Gallows and e/h stay unshifted.  

## Abjad reading: ring signs write only consonants, vowels left out (night shift, 2026-12-25)  
- Idea, after the Hebrew letters behind the ring: as in Hebrew, only consonants are written.  
- Test: `probes/consonant_skeleton.py`. Each line is read through the shifted or unshifted key, every vowel is dropped, and the line is joined, optionally reversed, and cut into the consonant skeletons of Vulgate words (3+ consonants). Control: the same line with its words shuffled.  
- Results:  

  | key, direction | real | words shuffled |  
  |---|---|---|  
  | shifted, forwards | 46.8 % | 47.2–47.6 % |  
  | shifted, line backwards | 52.6 % | 49.2–49.5 % |  
  | unshifted, forwards | 43.1 % | 43.6–44.1 % |  
  | unshifted, line backwards | 51.7 % | 51.7–52.1 % |  

- The only lift (shifted, backwards, +3) most likely comes from the known -y → qo- junction (R·T reversed gives TR), as in the gap_vowels test.  
- Eyeballed sample lines (f1r, f38v, f75r, f103r): skeletons only (CBS, FTR, BSCM), no Latin sentence.  
- Caveat: 3-consonant skeletons are so loose that half of any line is covered. A test with a stricter vocabulary may still be worth a try.  

## Ring signs as Hebrew letters, lines read backwards (night shift, 2026-12-25)  
- Idea, after hebrew.md: each ring place takes the Hebrew letter behind Isidore's Greek list, by position or by value.  
  - o, a are read as the vowel letters ו and א, i as י, n as נ; e/h are dropped as pointing.  
  - Hebrew runs right to left, so a left-to-right copy would turn each line backwards.  
- Test: `probes/hebrew_reading.py`. Lines are joined, read both ways, and cut into words of a Hebrew text (probes/data/hebrew.txt, 1,992 words of 3+ letters). Control: the same line with its words shuffled.  
- Results: no lift for any key in either direction.  

  | key | forwards | words shuffled | backwards | words shuffled |  
  |---|---|---|---|---|  
  | by position | 21.2 % | 21.6–21.8 % | 18.0 % | 17.8–17.9 % |  
  | by value | 20.4 % | 20.6–20.7 % | 13.2 % | 14.3–14.4 % |  
  | by position, p = kaf | 21.6 % | 22.0 % | 17.9 % | 17.8–18.0 % |  

- Eyeballed: only stray אור, שני, רבו, no sentence.  
- Caveats:  
  - The reference text is modern Hebrew (Wikipedia on astronomy), not biblical or medieval.  
  - The mapping of e/h, o/a and k (vav or zayin) is a guess.  

## Ring autokey: each ring sign is the step from the previous one (night shift, 2026-12-25)  
- Idea: the scribe steps around the ring from the sign he just wrote, across word boundaries. Each ring sign then encodes its distance from the ring sign before it, so the ending of one word sets the start of the next.  
- Decoding: Isidore's letter at (place − previous place + offset) mod 17, with offset 0 or ±1 (Isidore's shift). e and i pass through as E and I, h is dropped.  
- Test: `probes/autokey_ring.py`. Lines are read forwards or backwards, joined, and cut into Vulgate words. Control: the same line with its words shuffled, which breaks the chain.  
- Result: no lift.  

  | offset, direction | real | words shuffled |  
  |---|---|---|  
  | +1, forwards (best) | 11.2 % | 10.9–11.0 % |  
  | 0, forwards | 6.7 % | 6.8–7.0 % |  
  | 0, backwards | 9.6 % | 10.3–10.4 % |  
  | −1, forwards | 7.2 % | 7.9–8.0 % |  

- Eyeballed: only repeats like VIIS and SVI (from daiin), no sentence.  
- Caveat: this is still letter for letter, which axiom zero (the entropy) already speaks against.  

## Greek numeral value of the word before as the shift (night shift, 2026-12-25)  
- Idea: each word is a Greek letter-numeral (ring values; an/ain/aiin 10/20/30). Its sum, mod 17, shifts the ring letters of the next word.  
- probes/carry_joined.py: forwards 7.8 % Latin coverage against 7.9-8.1 % with the words shuffled; backwards 7.5 % against 7.4-7.6 %. No carry at all gives 16.5 %.  
- The sample lines read as letter salad. A carried word value breaks the text instead of helping it.  

## Words as numbers: code list, name totals mod 30, gallows only, fixed word + numeral (C, 2026-12-25, user's choice, probes/word_numbers.py)  
- **Code list** (words = numerals pointing into a numbered vocabulary):  
  - Every value should then have one spelling. Real words have 5.3 spellings per value; the same signs dealt out at random give 3.5–3.7.  
  - Only 49 of the values 1–99 are in use, against 63–73 at random.  
  - The user withdrew the idea for the same reason: numbers have a quite different entropy from the Voynich text.  
- **Name totals mod 30** (onomancy): the zodiac label totals reduced by 30 cover no more residues than random labels do; on 10 of 12 pages they cover fewer.  
- **Gallows only:** k and t make up nearly all the gallows. Read in pairs or on the ring, they give runs like AAAABAAA and FFFFMFF, with nothing readable.  
  - User's objection (the deeper reason): no position in the word holds the whole alphabet. q stands only at the start, gallows in the middle, and n m y at the end, so any one position only samples a part of the alphabet. A carrier with all the letters would have to combine positions, and that is the weakened one-word-one-letter idea again.  
- **Fixed word + numeral:**  
  - The words most often followed by a small a-word are s (109/309), or (107/373), r, ar, sar, otar, and oteos only in 7th place (10/25).  
  - These are word ends in -s / -r, where a gap cuts a word: s aiin = saiin, or aiin = oraiin (notes/theories/small_words.md).  
  - So "oteos aiin" is most likely a cut "oteo saiin", not "… 30". The day-count lead is weakened.  

## Progressive key inside each word, restarting with every word (night shift, 2026-12-25, probes/progressive_word.py)  
- Idea: the n-th ring letter of a word moves n (or 2n) places on Isidore's ring, forwards or back, with the word read forwards or written backwards. A key that restarts with every word would be easy to write fluently. It would also explain the fixed endings, since the last letters always get the largest shift.  
- Seven of the eight variants fall below their control (the letters of each word shuffled before decoding).  
- The one lift is -2n read forwards: 10.4 % against 7.6-7.7 %. Even that stays far below the plain key without any shift (16.5 %).  
- The samples are letter salad. The only words are short chance hits: SIT, NOS, IBO, VIA.  

## Long labels read through the ring key (C, 2026-12-25, user's lead, probes/long_labels.py)  
- Idea: labels have no word before them, so they show the default form (o- 58 % against 23 % in running text; qo-, ch- and sh- almost gone). Only the 112 labels with 9 or more signs were read: forwards through the shifted ring with the front o- dropped, and mirrored through the filled key.  
- Nothing readable came out. The Latin hits are short chance words: SCIO, VINO, VIDE, AVRA, DOTE.  
- Structure seen by eye: most long labels are a short core plus a chain of small a-words, not longer content. Examples: otar ar aly, oaiin ar ary, oteos arar, dair ar yteey chdy, ykaraiin airal. Single long words mostly end in -aiin (oeeodaiin, olkalaiin, opaldaiin).  
- So the length of a label comes from its endings. The core is still o + t/k + a little.  

## Cisiojanus as the model for the low-entropy text or the zodiac labels (C, 2026-12-25, user's choice, probes/cisiojanus.py)  
- Text: Grotefend's common Latin Cisiojanus, one syllable per day, saints' names cut short (data/cisiojanus/latin_grotefend.txt).  
- h2 on samples of its own length (1,121 characters):  
  - Cisiojanus 3.19, as high as Latin prose (3.11);  
  - Voynich 1.89 and spelled-out Italian numbers 2.03.  
  - The shortened names are still Latin letter sequences, so the Cisiojanus does not give the Voynich's low entropy.  
- Zodiac pages: each page's figure labels (in ZL order) were lined up beside the syllables of the month written on the page. My split gives 30-32 syllables per month.  
  - No match by eye. The Cisiojanus repeats (Aug. "Steph Steph" on days 2-3; Thomas on Dec. 21 and 29) do not show as repeated labels.  
  - The label repeats there are (ykey on Dec. 26 and 29, otaly twice in Nov.) fall on different syllables.  
  - Caveat: ZL order need not be day order.  
- Prior art: Nick Pelling proposed a Cisiojanus crib for the zodiac pages (ciphermysteries.com, 2009-12-17, "Voynich Cisioianus cipher crib…?").  

## Spaces at random positions (night shift, 2026-12-25, probes/junction_spacing.py)  
- Measure: junction information, the mutual information of the last sign of a word and the first sign of the next, within a line, above shuffled word order.  
  - Voynich +0.180 bits (reproduces the +0.178 in statistics.md); Latin with its own spaces +0.037.  
  - With spaces at random: Latin +0.52, Hebrew numbers +1.70, Italian numbers +1.52.  
- So Voynich spaces are not random. The "random spaces" versions of the spelled-number model (spelled_numbers.md) put far too much information across the spaces; their good fit on the other measures does not carry over to this one.  
- Calibration: Latin prose with extra false spaces reaches the Voynich value when about a third of all spaces are false cuts (11 % → +0.067, 20 % → +0.099, 27 % → +0.127, 34 % → +0.166).  
  - The carry-over between words is about as strong as if roughly one Voynich space in three fell inside a word.  
  - This fits the known unreliable spaces (lone s / r detached from the next word).  

## Spelled-out numbers read directly through our keys (C, 2026-12-25, user's request, probes/number_eyeball.py)  
- The 400 commonest words were read through the ring keys (shifted, unshifted) and three filled mirror keys, and matched against number words (Latin, Italian, German, English up to 100; Hebrew romanized) by edit distance ≤ 1 or by consonant skeleton.  
- 93 words get a hit, but only from short chance matches across five languages and five keys at once. Examples: -aiin → "ino" ~ uno; okar/qokar → "cot", skeleton ct = acht; sheky → "ten"; dar → "cad", skeleton cd = echad.  
- No single key and language gives a run of numbers, and the commonest words (daiin, ol, chedy) give nothing. Nothing reads as spelled-out numbers by eye.  

## One decimal digit per word slot (2026-12-25)  

- Test: if every slot of the word grammar were a decimal place, each slot would have about 9 fillers, a Benford-like curve and no dependence on its neighbours (probes/numeral_slots.py).  
- Result: only the prefix (7 fillers) and the final (8) are digit-sized. Five slots have only 1-3 fillers. There is no Benford curve, and strong dependence inside the start block and inside the end block (up to 0.68 bits).  
- What survives: two nearly independent blocks (MI 0.07-0.09), i.e. a two-coordinate word. Details in spelled_numbers.md.  

## Benford's law on the word edges, both directions (2026-12-25)  

- Test (user's idea): if words are numbers, the leading digit at the word start (or at the word end when read right to left) should follow Benford (1 30 %, 2 18 %, 3 12 % … 9 5 %). probes/numeral_slots.py, benford_both_ways.  
- Without a sign-to-digit map, the frequency-ranked shares at both edges look Benford-like (0.14-0.42 off). But the first and last letters of Latin prose look just as Benford-like (0.10-0.31 off). The ranked test cannot tell numbers from words.  
- A test with the ring's Greek values as the digit map was invalid and has been removed. The key has no sign for 6, 8 and 9, so their 0 % came from the key, not from the text.  
- So Benford can only be tested once a sign-to-digit map covers all nine digits. The edge test above cannot reject or support numbers.  
- Caveat (user): false word breaks ("vier undzwanzig") move the leading digit away from the word edge.  

## Several digit words in one Voynich word, or one digit word per Voynich word (2026-12-25)  

- Several per word: digit roots should come back inside the word (vier, vier-zig). Shared part 0.14 against 0.30-0.60 in German and Italian numbers. probes/shared_roots.py.  
- One per word: digit words follow in a fixed order, 0.78 bits from one word to the next in German; Voynich 0.05. probes/top_number_words.py.  
- What survives: one word = one whole value from a flat range. Details in ping_pong.md, the sections "If the words are numbers".  

## The -y ending as Isidore's shift carried to the next word (night shift, 2026-12-25)  

- Idea: the ending chooses the next word's opening (gallows after -y, bench after -n/-r/-l; spelled_numbers.md). Perhaps -y means "read the next word one ring place on".  
- Test: the stem's first f57v ring place after -y against after -n/-r/-l, with the second moved by -3 … +3 places (probes/junction_spacing.py, report_ring_shift).  
- Result: shift 0 fits best by far (distance 0.50, every other shift 1.52-1.84). After -y the same signs open the next stem, only weighted differently (k 32 % against 17 %, t 16 against 11, c 19 against 30, o 5 against 12). A reweighting, not a move along the ring.  

## Whole lines written backwards, autokey from the plaintext word before (night shift, 2026-12-26)  

- Idea: if a whole line is written backwards (word order and letters reversed), the ending that looks ahead to the next written word becomes a plaintext first letter chosen by the previous plaintext word's last letter. That is a plain autokey, easy to write fluently.  
- Test: the lists (f67v1 rims and rays, f57v, f70v2 zodiac, f101v) read from the line's end, each word reversed, through the user's sign table of 17, each word moved on by the ring place of the last letter of the word before; line start unshifted or one back (probes/eyeball_lists.py --reversed-autokey, output eyeball_lists_reversed_autokey.out).  
- Result by eye: consonant clusters only ("sgt fe pre lel", "sbcddl", "scbgd"). Many words start with s, the final -y read as a first letter. Nothing readable.  

## Ring key on the word body alone (2026-12-26, night shift)  
Idea: front marks (qo-/o-/y-) and endings (-y, -dy, -n, -r, -l) are joining forms chosen by the neighbouring words, so only the body carries the ring letters.  
Test: `probes/ring_syllables.py --bodies` (output `ring_syllables_bodies.out`) reads the first lines of f1r, f3r, f78r, f103r with fronts and endings silent, four keys (ring openings with e/i/a/o or dot vowels, benches as aspirates, only vowels shifted), word by word and run together.  
Result: open syllables in a short loop, f3r "SO SEO SO BA SM", f78r "FE FA FE SCE FE SCE F". Not one Latin word, and no word boundary shows up in the run-together text.  
Weakened, not ruled out: the body may still be a ring syllable, but then the strokes (e/ee/a/o) are not vowels, or the openings are not the ring's next letters.  

## Strokes as next-letter shifts (2026-12-26, night shift)  
Idea: the ring gives Isidore's 17 Latin letters (l A, d B, r C, v D, x E, k F, m G, f/p I, t M, s N, @170 O, @171 P, y S, c T, @172 U). The ring has no sign for many letters, so the scribe reaches them fluently with Augustus' recipe "pro a b": each stroke e (or i) after a sign moves it one letter on (ch = T, che = U, d = B, de = C).  
Test: `probes/ring_syllables.py --strokes` (output `ring_syllables_strokes.out`), o = O, a = A, n = N, h and q silent. Two variants (e and i shift / only e shifts), each word read forwards and backwards.  
Result: consonant clumps, e.g. f78r forwards "OGBS OGBS NBBS", f3r "STOC TOC BAG OMTAG TAG", backwards "SCFOSCFO". The -dy ending becomes BS everywhere. No Latin word.  
Shift one letter back (third variant, same output file): just as dense, f78r "OEBS OEBS MBS", f3r "BAG OMTAG TAG".  
Strokes on the sign after them, a shift left at a word's end carried into the next word (three more variants, same output file, 2026-12-26):  
- One letter on: "OFCS NCS TCS", no better.  
- **One letter back:** the endings turn Latin-looking, -dy = AS, -aiin = AL/AM, so f78r.5 reads "TFAS TES BOA TAS OFAS OFAM OAFAS" and f103r.2 "BAM NE TTIBS … OMTS NAA". But the words are the Voynich repeats (qokedy qokedy = OFAS OFAS), the openings stay consonant clumps (OF-, TF-, SN-), and no line makes sense.  
- Read backwards, every -dy word starts SB-.  

- Gallows as shifts too (k t p f = 1 2 3 4 letters back, carried on), word-initial o silent: the OF- clumps go, but f3r reads "STNC TOC BAG ORAG TAG", f78r "OUS OUS BAA OUS OUS". Gallows as shifts kill the letters they stood for and help nothing.  

- Shift in Augustus' full 23-letter alphabet (H, K, Q, X, Y, Z between the ring letters) instead of Isidore's 17: three variants, nearly the same output, f3r "STNC TOC BAG OMTAG TAG", f78r "OFAS NAS MTAS OMAC". The new letters (OHBS, OFZS, NZB) only make it worse.  

- Two more pen directions for every stroke key: every second word mirrored (boustrophedon by word), and the whole line from the right with the shift carried from the line's end. Nothing: f3r "SUOC COT BAG GATMO TAG" / from the right "GAT GATMO GAB COT CPTS", f78r "GAB SAFAO CAMO SATM SAN SAFO". Mirrored -dy words still start SB- or SC-.  

Weakened, not ruled out: only the endings come close, and the one-back shift alone does that. Next near misses: the shift may count along the ring signs instead of the Latin alphabet, or the gallows may need their own shift.  

## The previous word's ending as the shift key (2026-12-26, night shift)  
Idea: a tabula along the ring. The last ring letter of the word before sets the shift for every ring letter of the next word (Augustus' "pro a b", but the step is the ending's place in Isidore's 17: -y = S = 15, -l = A = 1, -r = C = 3). That is the "ending carries over into the next word" a fluent scribe could keep in mind.  
Test: `probes/ring_syllables.py --strokes`, last block (output `ring_syllables_strokes.out`), shift back and shift on, in all four pen directions (forwards, each word mirrored, every second word mirrored, whole line from the right).  
Result: letter salad, worse than the plain ring letters: f3r "STOC PLU TSD ECLNU LNU", f78r "OFBS RIDU PDU OADU ROCE". Because -y is the commonest ending, most words get the same big shift, and the repeats survive (RIDU RIDU).  
Weakened: an ending key over the whole next word scrambles it.  
Next tried: the key moves only the next word's first ring letter, which is where the junction pattern sits (same output file, eight blocks: back/on × four pen directions). The rest of the word stays plain ring letters, so it reads like the plain key with a changed first letter: f3r "STOC POC TAG EMTAG LAG", backwards "COTS EOT IAB EATMO OAT", f78r "RFBS PBS OTBS RMAC". The repeats lose their sameness only in the first letter (RFBS RFBS). No word.  
Weakened as well: the junction is not a ring shift of the next word's first letter.  

## Every ring sign a fixed number of letters away, Latin or Greek (2026-12-26, night shift)  
Idea: Augustus' recipe undone the plain way: each ring sign stands for the letter 1 or 2 places before or after its own place, in Isidore's Latin 17 or in Cadmus' Greek 17 (A B G D E Z I K L M N O P R S T F). The vowels o, a, the minims and n stay as they are.  
Test: `probes/ring_syllables.py --strokes`, last blocks (output `ring_syllables_strokes.out`), shifts −2, −1, +1, +2, forwards and the whole line from the right.  
Result: nothing. The best-looking line is +1 Latin f1r.1 "LaUTO TGaB aD aNaiin OoB OoDT UNDO T GoD OoBCT" (UNDO, GOD by chance). The -dy ending becomes a consonant pair everywhere (−1: AR, +1: CT, +2: DU), and the qokedy repeats stay repeats (oEAR oEAR).  
Weakened: a constant shift of the ring letters does not turn the text into Latin or Greek.  

## Ring signs spoken as their letter names (2026-12-26, night shift)  
Idea: one sign = one syllable keeps the low sign entropy that rules out letters. A scribe could write a rebus with the ring letters spoken by their Latin names (be, ce, de, ef, ge, el, em, en, pe, er, es, te), like "LMNO" for elemeno; vowels, minims and n as they are.  
Test: `probes/ring_syllables.py --strokes`, letter-name blocks (output `ring_syllables_strokes.out`), names shifted 0, −1, +1, forwards, each word backwards, whole line from the right.  
Result: vowel-rich pseudo-Romance, but no words: f3r "esteoce teoce beage oemteage teage", f78r "oefbees oefbees enbees emtebees"; −1 backwards "eraeo eraeo eraem eraesel". The only hits are by chance or English (bean, ace, bees).  
Weakened: plain letter names give the right look (open syllables), not the right words. Still open: Greek letter names (alpha, beta …) or only the first syllable of each name.  

## The ring's number values as Arabic letters (2026-12-26, night shift)  
Idea: o- = al-, qo- = wa-l- "and the", and each ring sign = the Arabic letter with the same number value (l 1 alif, d 2 b, r 3 j, k 7 z, p/f 20 k, t 40 m, s 50 n, y 100 q, c 200 r).  
Test: `probes/ring_syllables.py --abjad` (output `ring_syllables_abjad.out`), 558 sky labels and four sample lines, values shifted 0, −1, +1, forwards and backwards; hits against 58 star, mansion and zodiac names, compared with the same letters dealt to the signs at random.  
Result: 0-4 names per version, random keys give 1.3-2.8. The best are octhy = q-m-r "moon" (backwards) and otshey = n-s-r "Nasr" (shifted +1); both are within chance. The sample lines show nothing readable.  
Weakened: these letter values. The article idea for o- does not depend on them.  

## Neighbours on the ring change places; first syllables of the Greek letter names (2026-12-26, night shift)  
Idea: "y = x" goes one letter back, "d = e" one on; one rule for both is that neighbours swap. The vowel signs o a e i stay as they are, because shifting them breaks every word. Second idea: each ring sign is the first syllable of its Greek name (al be ga de ze io ka la mi ni pi ro si ta fi), which keeps the sign entropy low.  
Test: `probes/ring_syllables.py --neighbours` (output `ring_syllables_neighbours.out`), pairs 1-2, 3-4 … and 2-3, 4-5 …, Latin and Greek letters, forwards and each word backwards; the syllables also one back and one on.  
Result by eye: no words. Pairs 1-2 give pronounceable strings with one ending, f78r "oeat oeeat seat seet olab"; the syllables give Greek-sounding noise, f1r "kaatasini sizeaal aga amiaiin nioal niogasi".  
Weakened: these keys. The rule that vowels stay put is worth keeping: it is what makes the output pronounceable.  

## One page that reads as Chinese with our present key (2026-12-26)  
Idea: even if the whole does not read, one page might.  
Test: `probes/page_reading.py`, 202 pages, 12 varieties, medical, Buddhist and verse texts as models; the same readings dealt at random as control.  
Result: no page beats the best page of a nonsense key; by eye only single words (f103v 鍼刺, 病).  
- Rerun 2026-12-29 with the three medical texts only (the "medical" set had 西遊記 in it): best page 3.7 (f36r Tang, f1r Wu) against 5.3 for the best nonsense key. By eye: f1v in today's Jiuquan reading has 理中, 麻黃, 清涕, 相逆 (a dialect outside the core list, and no better than luck).  
Weakened: this key, not Chinese as such (theories/chinese_sino_tibetan.md).  

## The message is the change from word to word (2026-12-26, night shift)  
Idea, from the spell "marix morix vix": the scribe copies a word, keeps its ending and alters one or two signs; only the alteration carries a letter. This would be fluent and would give the fixed endings and the near-repeats.  
Test: `probes/ring_syllables.py --changes` (output `ring_syllables_changes.out`). Model of each word: the word before, the word above, or the most similar of both. Read: signs put in, signs taken out, ring signs one letter back, steps on the ring from the old to the new sign.  
Result by eye: no words. Steps on the ring look most like letters, f1r.1 "GIG E G I B A T I OT", but nothing reads.  
Count: one change tells hardly more about the next than when the words of the line are stirred (0.585 against 0.537 bits for signs put in, 0.022 against 0.017 for steps from the most similar word). A running text should lose much more by stirring.  
Weakened: changes read in the order of the words. Changes against a fixed model word per paragraph: tested next, see "One model word per paragraph".  

## The ring counted through the full 23-letter alphabet, o = A (2026-12-26, night shift)  
Idea: in the spell key S1 the signs o d t s got the letters of their own ring places 1, 3, 11, 12 (prison_charm_f116v.md). So the ring may run a b c d e f g h i k l m n …, with o = A.  
Test: `probes/ring_full_alphabet.py` (+ .out). First, best keys for texts that had no part in S1. Second, by eye, the ring in that alphabet shifted -2 to +2 and with the shift carried over from the last ring sign of the word before; forwards, each word backwards, whole line from the right.  
Result: the matches do not come back: Liber Juratus names 0, Ars Notoria names 1 (o = a), Latin 2 at best (m = h, t = l), German 1 (s = m), all within chance.  
By eye nothing reads: f1r.1 "iohpm pgob od olon sab sadp", backwards "mphoi bogp do nolo bas pdas". Final y = P gives an ending -cp / -dp that no language has.  
Weakened: the four matches of S1 look like luck, and this ring alphabet with it.  

## One model word per paragraph, every word a variation of it (2026-12-26, night shift)  
Idea: the scribe takes one word per paragraph (the first, the second, the most frequent or the most central) and varies it; what changes is the message.  
Test: `probes/model_word.py` (+ .out), 635 paragraphs of 24 words or more. The candidate is chosen from the first half and measured on the second half, beside the candidates of up to 12 nearby paragraphs in the same Currier language.  
Result: no model word. Likeness to the own first word 0.304, to first words of nearby paragraphs 0.299 (own closer in 55 %). Most central word 0.392 against 0.369 (67 %): the paragraph has a slightly own vocabulary, not a model.  
Likeness between two words of a paragraph is flat from 1 to 45 words apart (0.31), so no slow drift from word to word either. Only the first few words after the first word are closer to it (0.35).  
By eye, against the most central word: put in, one letter back, one letter on, taken out, steps on the ring, forwards and from the right: nothing reads, e.g. f1r.1 "LA TPS B P G BL". Order again tells almost nothing: 0.086 bits, stirred 0.079 (steps on the ring).  
Weakened: with this both forms of "the message is the change" are tried. Not tested: a model that changes from line to line by a rule.  

## Own ring sign or its neighbour, free choice (2026-12-26, night shift)  
Idea: Isidore's shift "for A write B" used only when the pen prefers it. A letter is written with its own ring sign or with the next one, whichever flows better after the word before. This needs no key, and the word before influences the next one by itself.  
Test: `probes/own_or_next.py` (+ .out). Every ring sign has two letters, own and before / own and after, in Isidore's 17 and in the full 22-letter alphabet; a = A/U, e = E/I, n = N/M, o = O/A, h silent. The choices that together look most like Latin are taken, forwards, each word backwards, whole line from the right. Beside it: the ring signs dealt to the places at random (100 times), and Latin really written this way.  
Result: the ring order does no better than dealt orders. Best case (each word backwards, own or the letter after): 3.47 bits a letter, dealt 3.55, 20 % of the dealt orders as good or better; in the other 11 cases 31 to 100 %. Latin really written this way gives 2.81 to 3.17, and 76 to 78 % of its letters come back, so the test would have seen it.  
By eye: Latin-looking bits, as free choices always give: f79v.29 "SCENAU TDEUMA TIB SCIENTIO NIAC", f85r2.8 "SDETNO SINAU TENTAU TEINA CO", f26v.3 "DUCUM EAMA DUC". No line makes sense, and qokedy stays the same non-word everywhere (TDIGAU, UAGIDS, ROFECP).  
**Bavarian (Megenberg) and German recipes, same test:** no better. Bavarian best case 3.60, dealt 3.67, 20 % as good or better. German recipes, forwards, own or the letter after: 3.64, dealt 3.85, 4 % as good or better; that is one case out of 36, so about what luck gives. Written this way, the two languages would give 2.59 to 3.09, and 81 to 87 % of the letters come back. By eye nothing: f80r.45 "OGAIN PECS UOGAN UECS UONAIN UEIS", f78r.4 "UOGEICT UOGECT OECT OTICT ANAD".  
**The ending before decides** (after -y, -n, -r, -l or another ending the whole next word is read as the neighbour or as its own letter; best of the 32 tables, searched one ending at a time): 10 % of the dealt orders as good or better at best (Bavarian, backwards, neighbour after -y: 4.22, dealt 4.39), 11 to 100 % elsewhere. For Bavarian and German forwards the best table is no shift at all. By eye nothing.  
Weakened: for Latin, Bavarian and German, with the ring in its written order. Choices between whole endings: tested next, see "Endings as free choices".  

## Endings as free choices, only the body carries letters (2026-12-26, night shift)  
Idea: -y, -dy, -aiin, -ar, -ol … are different ways to write any word ending, picked to suit the next word. The front marks qo-, o-, y- only follow the word before.  
Test: `probes/ending_free.py` (+ .out). Bodies read from the f57v ring (Isidore's 17 or 22 letters, o = A or o = start and l = A). At every ending the reader puts the ending that fits best out of the 16 commonest of the language, or none, and may run on into the next word. Forwards, and the whole line from the right, where the endings become word starts. Bavarian, German recipes, Latin; beside it 60 dealt ring orders and real text written this way.  
Result: 24 cases, the ring order never stands out. Best: German recipes, 22 letters, l = A, forwards: 4.24 bits a sign, dealt 4.70, 13 % of the dealt orders as good or better. All others 15 to 100 %. Real text written this way gives 2.58 to 3.24.  
By eye: German-sounding bits because the free endings bring them in: f79r.17 "FLEN ALEIN AUCK PER A", f38v.2 "PACHLEIN FEL OPHAFEF", f1r.1 from the right "SAALUF EICKPACOLL KAUF OPAH". No line makes sense.  
Limit: only 5 to 47 % of the endings of a real text come back, so with free endings even the right key would be hard to read. A writer could not read such a text back either.  
Weakened: with the ring in its written order. This also fits the count in ping_pong.md: the next word explains only 1 to 3 % of an ending, so most of the ending is not a joining form.  

## The ending (or another part of the word) carries one letter, the rest is filler: tested without any key (2026-12-26, night shift)  
Idea: only the endings, the openings, or ending + next opening are the message, one letter a word, perhaps with the shift carried over from the word before.  
Test: `probes/letter_per_word.py` (+ .out), no key needed. In a real text one letter tells about the next. No key can add to this link, and several signs for one letter cannot either. If the word before shifts the next one, the link shows one step further on ("over one": the part before tells about the part after, the middle one known).  

| | bits about the next one | over one |  
|---|---|---|  
| Voynich B: opening / ending | 0.060 / 0.049 | 0.022 / 0.013 |  
| Voynich B: front mark + opening | 0.114 | 0.038 |  
| Voynich B: joint of ending and next opening | 0.058 | 0.002 |  
| Voynich B: 60 commonest words, others by ending | 0.156 | 0.020 |  
| Latin, one letter a word, any fixed key | 0.44 | 0.43 |  
| Latin, shifted by the letter / the sign before | 0.21 / 0.61 | 0.59 / 0.39 |  
| Bavarian, any fixed key | 0.73 | 0.47 |  
| Bavarian, shifted by the letter / the sign before | 0.36 / 0.57 | 0.63 / 0.70 |  
| Latin, first / last letter of every whole word | 0.035 / 0.065 | 0.029 / 0.033 |  
| Bavarian, first / last letter of every whole word | 0.093 / 0.104 | 0.042 / 0.061 |  

Result: too little link by a factor of 3 to 10 in every single part, in A as in B. So no single part carries the letters of a running text one by one, with any fixed key or with a shift by the word before.  
What does fit: openings and endings behave like the first and last letters of whole words in a real text. That speaks for one Voynich word = a whole word or something as independent as a word.  
Limit: a filler rule that is not regular, a scrambled order, or letters taken now from one part and now from another are not covered. Opening + ending together (0.246, 379 kinds) is too thinly filled to judge.  

## One word = one syllable in many spellings, by free signs (2026-12-26, night shift)  
Idea, after fact number two: the many different words are a few hundred syllables in many spellings (free signs, filler at the front or end, several signs for one sound).  
Test: `probes/free_spellings.py` (+ .out), no key needed. Signs are dropped, shortened or put together step by step, always the change after which neighbouring words know most about each other. Found on half of the pages, measured on the others.  

| | different words, before → after | link to the next word in bits, before → after |  
|---|---|---|  
| Voynich A | 3149 → 665 | 0.05 → 0.15 |  
| Voynich B | 4732 → 1350 | 0.11 → 0.27 |  
| Latin syllables in free spellings | 10985 → 1207 | 0.00 → 1.01 |  
| Bavarian syllables in free spellings | 12046 → 2167 | 0.00 → 0.80 |  
| Latin syllables, first letter moved by the word before | 2435 → 1289 | 0.66 → 0.77 |  
| Bavarian syllables, first letter moved by the word before | 4415 → 1832 | 0.50 → 0.63 |  
| Latin whole words | 5928 → 4941 | 0.16 → 0.19 |  
| Bavarian whole words | 4386 → 3882 | 0.44 → 0.45 |  

The search works: it takes the invented fillers off the real syllables one by one until only the syllables are left. In the Voynich it stops at a third to a sixth of what syllables have.  
What it does find free in both hands: e, the i-strokes, k = t, a = o (in B also ch = sh). After that a row reads like "qytmy qytmy shmy tshmy" (f78r.4, qokeedy qokedy shedy tchedy): the same few forms, no text.  
Weakened: one word = one syllable with free signs, and one word = one syllable with a shift carried over from the word before.  
Limit: both together (free signs and carried shift) hide the link so well that the search finds nothing in real syllables either. But that makes 14,000 to 16,000 different words where the Voynich has 4,732. A milder mix: see the next section.  

## A shift along the ring, turned back without a key (2026-12-26, night shift, two rounds)  
Idea, after fact number two: there are so many different words because something moves their signs along the f57v ring. Turned back by the right steps, the different words must become fewer.  
Test: `probes/turn_back.py` (+ .out), no sounds and no language needed. Each cause may take any step from 0 to 16; the steps that leave the fewest bits a word win.  
- What sets the shift: the ending of the word before, the opening of the word after (written backwards), the word's own qo-/o-/y-, its own ending (as a mark, not part of the word), its place in the line.  
- What is moved: the first ring sign, the middle ones, the last one, or all. a e i h stay.  

| | different words as written | after the best steps |  
|---|---|---|  
| Voynich A and B, all 40 combinations | 3149 and 4732 | the same, best step 0 everywhere |  
| Latin, first letter moved by the ending before | 2473 | 1599 |  
| the same with filler in front and behind | 6753 | 5255 |  
| Latin, all letters moved by a mark at the end of the word | 3333 | 1880 |  
| Bavarian, all letters moved by the place in the line | 6906 | 3285 |  

In all 40 Latin and Bavarian tests the right order of the letters saves more than 25 dealt orders, and the steps found are the true ones apart from a common offset (checked by eye).  
Why it fails: a turn of the whole ring puts signs where they never stand in a word.  

**Small wheels** keep the fixed places (`probes/small_wheels.py` + .out): tall signs turn only among tall signs, endings among endings, and so on. 15 wheels, all orders, the same five causes. The best saving is 0.002 bits a word, and the words dealt at random reach the same. Latin and Bavarian with vowels really turned by the ending before: 0.45 and 0.55 bits.  

Weakened: a letter shift that changes from word to word, along the ring or in small wheels, set by any of these five causes. A sign seems to stay the same sign whatever stands around it.  
Not tested: a shift combined with several signs for one letter.  

**Two signs together, or a whole word, set the shift** (third round, `probes/turn_back.py joint` → turn_back_joint.out). If the step is the sum of two signs, each sign alone shows nothing, so the first rounds could not see it.  
- Causes: the last two signs before; ending before + opening after; ending before + own qo-/o-/y-; ending before + own ending; the sum of the ring places of the word before; the sum of the line so far.  
- Voynich A and B, all 48 combinations: at most 0.010 bits a word saved, dealt rings reach 0.009. For both sums the best step is 0 throughout.  
- Latin and Bavarian with such shifts put in, 48 texts: all found, 0.24 to 3.24 bits saved, always more than the dealt rings. Shifts by the sum of the word before are undone completely (Latin 5871 → 1264 different words).  

Weakened: also a shift that carries over by adding up signs along the ring.  

## Only qo-/o-/y- or only the ending is the joint between two words (2026-12-26, night shift)  
Idea: the scribe fits the front mark to the ending just written, or, writing backwards, the ending to the front mark at its right. Everything else is free text.  
Test: `probes/link_direction.py` (+ .out), no key needed; numbers in statistics.md → The link over the word space.  
Weakened: the ending knows more about the first sign of the next body (ch, sh, d, a, k …) than about its front mark, and both planted rules leave that at about zero. So the joint is wider than the front mark.  
Open lead: the first sign of a word, whatever it is, may belong to the joint and not to the message. Or whole words are picked to fit, or some spaces are cut inside words.  

## Currier B is Currier A with its signs moved (2026-12-26, night shift)  
Idea: a shift that never changes inside one hand would leave no trace in turn_back.py. Then B would be A after a turn of the ring.  
Test: `probes/a_to_b.py` (+ .out). A words are rewritten to make as many as possible B words; rules found on half of the pages, measured on the others.  
- Ring turned by 1 to 16 places: the running words in common fall from 35 % to 2 % at best (herbal pages 26 % to 2.5 %).  
- Swapping any two signs: never helps.  
- Pieces of words rewritten: ten rules give 35 → 48 % (herbal 26 → 38 %; two halves of A as they are: 53 %). They are no system: cho → a, ey → edy at the end, cth → ch at the start. Three rules put into Latin on purpose are found again (65 → 81 %, where 80 % is the most possible without rules).  
- The user's view fits: the words are largely the same. The main difference is not q- 󿐝 but -edy 󿐆󿐉󿐗: leaving out q- closes 1 point of the gap, reading -edy as -y closes 4 (herbal 6).  
Weakened: one fixed shift or sign swap between the two hands. A and B write with the same signs in the same roles.  

## One Voynich word = one shortened word, one sign a letter (2026-12-26, night shift)  
Idea: follow-up of the part-of-the-word test. The scribe shortens every word by a fluent rule (first letters + ending, first + last syllable, consonants + ending, last three or four letters …), with or without a shift or mark carried over from the word before.  
Test: `probes/shortened_words.py` (+ .out). Latin and Bavarian written by 9 rules x 3 spellings x 3 ways of carrying over, compared with Voynich B in eight measures. Then the best key back for six of them, with the commonest words each short form may stand for.  
Result: with one sign a letter no rule comes near. h2 stays at 2.8 to 3.2 (Voynich 2.18), near twins side by side 0.0 to 0.7 % (2.38 %), the same word twice 0.1 to 0.6 % (0.88 %). Read back by eye nothing: f1r.2 "dost xvlas os t vaps ecam fas", f78r.4 "pervvis pervis qvis lcvis".  
Weakened: one sign = one letter of a shortened word.  
**Lead that stays open: the same shortening with wordy letters.** First and last letter are each written with two signs (a table of five by five), the middle letter with one, the second sign of the start and the first of the end come from one set, and the last sign of a word moves the first sign of the next word one place on.  

| | signs a word | h1 | h2 | different in 3000 | top ten | same twice | near twins | end-start link |  
|---|---|---|---|---|---|---|---|---|  
| Voynich B | 4.42 | 3.82 | 2.18 | 1097 | 17.8 % | 0.88 % | 2.38 % | 0.25 |  
| Latin, first + last vowel + last | 4.75 | 4.03 | 1.96 | 627 | 22.5 % | 0.39 % | 2.53 % | 0.30 |  
| Latin, first two + last | 4.79 | 4.21 | 2.08 | 790 | 21.1 % | 0.20 % | 1.65 % | 0.30 |  
| Bavarian, first + last vowel + last | 4.80 | 3.98 | 1.91 | 525 | 27.4 % | 0.33 % | 2.19 % | 0.21 |  

Still wrong: too few different words, and the same word twice in a row is 2 to 4 times too rare. The tables are invented, not read from the ring, and the shared set and the kind of shift were chosen after a first run. So this shows that the build is possible, not that it is the right one. Read back in the next round: see "Shortened words read back".  

## Shortened words read back: start = first letter, middle = last inner vowel, ending = last letter (2026-12-26, night shift)  
Idea: the open lead above in reverse. Every Voynich word is one Latin or Bavarian word; its start, middle and ending each stand for one letter, several signs may share a letter.  
Test: `probes/read_shortened.py` (+ .out), Voynich B. No table is assumed, the best one is searched. With the front mark (qo-, o-, y-) left out or as part of the start, forwards and from the right.  
Check: real text written this way with as many different signs is read back with 100 % of the words right (Latin, Bavarian). German recipes read with the letter habits of another book (Megenberg) still give 53 %. So such a text would have been found.  

| bits a word that the reading explains | |  
|---|---|  
| Latin / Bavarian written this way | +1.52 / +1.59 |  
| German recipes, read with another book's habits | +0.87 |  
| Voynich, best of 8 cases | -0.37 |  

Result: in the Voynich start, middle and ending do go together (1.1 to 1.2 bits a word), but not as the letters of Latin or Bavarian words do. The best table is worse than none, and two searches mostly give different readings.  
By eye: loose usual words, because only usual words are offered: f1r.1 "regno exsurge sum finem iusti iniquitates habeo spiritus exulta irent". No sentence.  
Weakened: exactly this rule, for Latin and Bavarian. Not tested: first two letters + last, whole syllables for start and ending, the start read together with the ending before it (the front mark as the carried shift), Currier A.  
Correction to the two rounds before: the helper that cuts real texts into lines lost one word at every line end. Fixed and run again; the numbers move by 0.02 at most in the link table and no conclusion changes.  

## Shortened words, first letter shifted by the ending before or by the front mark (2026-12-26, night shift)  
Idea: as in "Shortened words read back", but the first letter moves on in the alphabet by an amount that the ending of the word before sets (the shift carries over), or that the front mark (qo-, o-, y-, none) sets.  
Test: `probes/read_carried.py` (+ .out), Latin and Bavarian, Currier A and B, middle = last inner vowel or second letter. No table is assumed: letters and shifts are both searched.  
Check: real text written this way is read back with 71 to 93 % of the words right in seven of eight cases; one case only 42 % (Bavarian, second letter, ending before). A first run found only 17 % and does not count; the search now solves middles and endings before the shift.  

| bits a word that the reading explains | shift by ending before | shift by front mark | no shift |  
|---|---|---|---|  
| real text | +0.57 to +1.72 | +0.68 to +1.93 | +1.47 to +1.99 |  
| Voynich, best case | -0.74 | -0.99 | -0.43 |  

Result: every reading of the Voynich is worse than none, and a shift makes it worse still. In nearly all cases the search gives 95 to 100 % of the words the same shift (real text 19 to 27 %), so it finds no shift at all.  
By eye only loose usual words: f78r.3 "nullo terram benedictionem animam duodecim audite patris", f1r.1 "via omnesque tuum nobis sum sit iustitia timuerunt cuius si". No sentence.  
Weakened: the carried shift on the first letter of a shortened Latin or Bavarian word. Not tested: whole syllables for start and ending, a shift on the middle or the ending.  

## The gap is the letter: how many places further round the ring than the sign before (user, 2026-12-26)  
Idea: not the sign counts but its distance from the one before. All 17 gaps can occur, so the key has no holes.  
Test: `probes/gap_letters.py` (+ .out). Words apart or joined, with or without a reset at o 󿐔 (or o and a 󿐐), forwards or backwards; also the reverse, where the signs are the gaps and have to be added up.  
By eye, no language given (`gap_letters_plain.out`, all 17 first letters): most rows cannot be spoken. The best row is words apart, backwards, reset at o and a, first letter L: daiin = en, dar = on, chedy = fre, shedy = fra, okaiin = es, qokain = esi; f78r.3 "onai fra frebi frpi fr msi fa". It does not hold: f1r.1 "comv msv o eb mc fsc catr f os fric", f103r.1 "mneb fra fmbsmdp fe fft fei mbi". All the fr- words are just the ending -dy 󿐉󿐗.  
Against Latin (3.3 to 3.5 bits a letter): the plain alphabet needs at least 4.6, the best free key 3.7. For the gaps, dealt rings do as well or better almost everywhere. Only adding up, backwards, beats nearly all dealt rings in B, still at 3.7 to 5.0 bits and unreadable.  
Small gaps (user: "we would get AAB, AAA"; `gap_letters_sizes.out`): partly so. In A 39 % of the gaps are at most 2 places either way (dealt rings 26 %, as many in 1 to 4 %), in B 28 to 31 % (nothing special). The commonest gap is +1 (15 %), mostly from qo and ol/al. So small gaps are favoured in A, but three in five are bigger.  
Why it cannot be this alone: with the words apart the same word always gives the same letters, so it stays as repetitive as the Voynich itself.  
Weakened: one gap = one letter. Not tested: two small steps for one letter, the distance between two equal signs, o as a signal that sets the ring anew with the next sign (Alberti; since tested and weakened, see "o as Alberti's index" below). Background: `notes/gap_ciphers.md`.  

## o as a signal that sets the ring anew; two steps for one letter (2026-12-26, night shift)  
Idea 1 (Alberti's signal): o 󿐔 has no letter, the sign after it is the new start of the ring, the following signs are counted from there until the next o.  
Idea 2: the way to the next sign is none, short or long, forwards or back (five kinds); two ways together are one letter, a table of five by five.  
Test: `probes/ring_signal.py` (+ .out), best letter for each value by Latin letter pairs. Check: real Latin with a made-up key gives 3.3 to 3.5 bits a letter and 100 % of the letters back.  
Result: the signal gives 4.4 to 4.7 bits, no better than most dealt rings. Two steps with the words apart reach 3.5, but dealt rings do so as well (2 of 20 in A, 11 of 20 in B), and only one or two letters are left per word: f78r.3 "sn i iam in i st a". With the words joined the real ring beats most dealt ones (as close in 1 to 3 of 20), but at 4.6 to 4.8 bits it is far from Latin.  
Weakened: both, for Latin. Not tested: other languages, short and long divided elsewhere than at 4 places.  

## Lists that move on steadily, like star tables or moon places (user, 2026-12-26)  
Idea: Babylonian measurements, moon places (13 to 14 degrees a day) or epacts (+11 a year) give numbers that move on by nearly the same step.  
Test: `probes/steady_steps.py` (+ .out). Zodiac labels, other sky labels, ring texts, line beginnings, star paragraphs and the words of a line; seven parts of the word, each as a ring place or a count; order as in the transcription.  
Check: made-up lists with a third of the entries wrong stand out at once (47 to 51 % of the neighbours with the same step, stirred 14 to 16 %).  
Result: nothing in the labels, the line beginnings or the star paragraphs (13 to 31 %, the same as stirred). In the words of a line and the ring texts the excess is 1 to 3 points, the known influence of neighbouring words.  
Weakened: one part of the entry as a steadily moving number. Not tested: a number that rises and falls (zigzag), a number spread over the whole word, another order of the labels.  

## A wheel that always turns the same way (2026-12-26, night shift)  
Idea: the scribe goes on round the f57v ring from sign to sign, through the word and over the gap into the next one. Then every sign would have its fixed place in the word by itself, and an ending would set the next beginning.  
Test: `probes/ring_turns.py` (+ .out). How much of a turn does a step cost, compared with the same ring with its places dealt again? Four ways of taking e and -iin, Currier A and B.  
Result: at first sight yes: 0.43 to 0.44 of a turn a step (0.5 = no direction), only 0.2 to 5 % of dealt rings are as cheap, in A and B alike. But it hangs on one sign. Without o/a 󿐔󿐐 27 to 65 % of dealt rings are as cheap, without o/a and q 󿐝 42 to 79 %.  
So it only repeats what was known: q before o (place 17 before 1; q = the last ring sign was partly chosen because of qo) and l, r after o/a (places 2 and 4 after 1). The other signs do not follow the ring.  
Weakened: the ring as a wheel with one direction. What stays: o 󿐔 stands between q 󿐝 and l 󿐚 both on the ring and in the words.  

### Follow-up: which alphabet has the text's own order? (user, 2026-12-26) — open  
Test: `probes/alphabet_orders.py` (+ .out). The ring signs get their letters (17 Latin or 17 Greek, not shifted or shifted), then stand in the order of 19 alphabets, forwards and backwards: 152 orders.  
| | order | in ring numbers |  
|---|---|---|  
| ring | o l d r k m f t s y c q | 1 2 3 4 7 8 9 11 12 15 16 17 |  
| text's own, A | o m l r k f t d y s q c | 1 8 2 4 7 9 11 3 15 12 17 16 |  
| text's own, B | o m l r k t f s c d y q | 1 8 2 4 7 11 9 12 16 3 15 17 |  
| Latin letters in Greek order | o l k r m d f t s y c q = A B G D I C L N O S T V | 1 2 7 4 8 3 9 11 12 15 16 17 |  
- **Solid in both halves** (pages drawn again 60 times): d 󿐉 belongs late, just before y 󿐗, and m 󿐄 early, beside l and r. The rest changes from draw to draw; y/s/c/q have no firm order in A.  
- **Latin letters in Greek order come first in A and third in B** (0.0 % and 0.7 % of dealt rings as cheap; the plain ring 0.2 % and 2 %). C = d 󿐉 goes to Kappa, behind I = m 󿐄; G = k 󿐢 goes to Gamma, third.  
- **Only the C helps.** d behind m alone is as good or better (0.414 / 0.406 against 0.415 / 0.407), k in third place makes it slightly worse. Of all ways to move any two signs 3 to 4 % are as good, of all ways to move d and k 18 to 21 %.  
- Without o 󿐔 it falls to chance as well (36 % and 19 %). And d late is mostly the ending -dy 󿐉󿐗.  
- Standing: the user's guess "Latin against another alphabet" gives the best of the 152, for one letter: C counted as K. A lead for the value d 󿐉 = C/K, no proof.  
- **Does the text give the ring back?** (`probes/ring_recovered.py` + .out) The computed order goes round in the same sense as the ring for 67 % (A) and 69 % (B) of all threes of signs; random orders do so well in 0.9 and 0.6 % of cases. With d 󿐉 hidden 84 % and 73 %. With o 󿐔 hidden 42 % and 47 %: chance. Only the steps inside words show it, the steps over the gap do not (45 %, 51 %). (Corrected: the first search for the text's order did not always find the best one; it is exact now.)  
- **Counting the gaps** (user; `probes/ring_moves.py` + .out): how many places is each sign away from its place on the ring?  

  | | o | l | d | r | k | m | f | t | s | y | c | q | all | random |  
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|  
  | A | 0 | +1 | **+5** | 0 | 0 | **-4** | -1 | -1 | +1 | -1 | +1 | -1 | 16 | 40 |  
  | B | 0 | +1 | **+7** | 0 | 0 | **-4** | 0 | -2 | -1 | +1 | -2 | 0 | 18 | 40 |  

  In both halves only d 󿐉 and m 󿐄 really move, everything else stays within 2 places. As near in 0.2 % (A) and 0.6 % (B) of random orders; swaps of neighbours 10 and 12 instead of 27 (0.3 %, 0.8 %). Without d only 3 and 6 swaps (0.01 %, 0.1 %), but d was picked after looking.  
  Limits: with o 󿐔 hidden nothing is left (17 and 20 swaps, random 16); without q and s, which we placed ourselves, A stays at 1 %, B falls to 13 %.  
- So the likeness is one fact, a slope: the earlier a sign stands on the ring, the more often it comes after o/a and not before it.  

  | | l | d | r | k | m | f | t | s | y | c | q |  
  |---|---|---|---|---|---|---|---|---|---|---|---|  
  | after o/a, A | 84 % | 36 % | 77 % | 52 % | 89 % | 46 % | 48 % | 20 % | 19 % | 15 % | 5 % |  
  | after o/a, B | 79 % | 32 % | 62 % | 57 % | 92 % | 56 % | 58 % | 16 % | 4 % | 15 % | 1 % |  

- Random orders have such a slope in 0.3 % (A) and 0.5 % (B) of cases; without q 󿐝 1.2 and 1.9 %; without q and s 󿐊, whose places we chose ourselves, 4 and 7 %.  
- **Abjad** (user: "A B G D I C L N O S T V, abjad!"): with C as kaf (behind I) and S as samekh (before O = ayin), q left out as an extra sign, 0.2 % and 0.6 %, better than the Latin ring (1.2, 1.9 %). The gain comes from C as kaf alone; G as gimel in third place and S as samekh add nothing here. q as V = waw in sixth place spoils it (3 and 5 %).  
- Standing: open. A slope in both halves of the book, better in abjad or Greek order than in Latin order, resting on one moved letter, found after many tries.  

## One letter back for the whole ring, o and a included: qo = st (U and C, 2026-12-26)  
From the user's (T) at o ≈ a in 17.md. Isidore's writer puts the next letter, so the reader goes one letter back, for every sign alike: o/a U→T, l A→U, d B→A, r C→B, k F→E, m G→F, f/p I→H, t M→L, s N→M, n P→O, y R→Q, c S→R, q T→S. No special rule. The earlier sweep left the vowels plain, so this was new.  
- **Pretty:** q 󿐝 + o 󿐔 = S + T, and q is followed by o in 5,196 of 5,313 cases (98 %). "Trenne nie st" would explain the closest pair of the whole script. qok- 󿐝󿐔󿐢 = STE-, qol = STU.  
- **Not saved by it:** s a 󿐊 󿐐 becomes M T, not ST. d a 󿐉󿐐 gives ST only if d goes forward (B→C≈S) while a goes back.  
- By eye the rest is no language: daiin AT(ii)O, chedy R·AQ, ar and or TB, al and ol TU, f78r.4 "STE··AQ STE·AQ M·AQ LR·AQ TLTB TUE·AQ ATF". Too many T, and Q at every word end.  
- Weakened as a reading; qo = st kept as a curiosity.  

## Whole lines of real speech between filler, letter for letter (U, 2026-12-26)  
Idea of the user: nothing solves the entropy problem, but the text may contain some fragments of real speech.  
Test: `probes/odd_lines.py` (+ .out). Every line is guessed from all other pages of its hand; real speech should be much harder to guess.  

| bits a sign | usual line | hardest line | planted Bavarian / Latin, mean | planted, easiest line |  
|---|---|---|---|---|  
| Currier A | 2.2 | 4.7 | 7.7 / 8.2 | 6.5 |  
| Currier B | 1.9 | 4.3 | 8.6 / 9.0 | 7.1 |  

- No line of 3,929 comes near the planted ones. Weakened: whole lines written letter for letter in Voynich signs.  
- Still possible: single words or names inside a line, speech in the usual Voynich word forms, and text in Latin letters as on f116v.  
- Hardest lines, to look at by eye: f24v.3 octhyl odchees oesearies okam chcth; f27v.6 dsho kchrrr okeedy dchschy sotchdy; f116r.31 pchallarar al ckhal rain alolfchy rpchey shfy ches ar opchekan dlr.  
- f116r.31 is the hardest line of all B and stands on the last page of text, in front of f116v. But it opens a paragraph, and such lines are often odd (more p, f and rare forms). The lines after it are ordinary.  

## a 󿐐 = t: aiin = ten, s a = st cut in two (U, 2026-12-26)  
Idea of the user: aiin 󿐐󿐀󿐀󿐁 = ten, so 󿐊 󿐐 = s-t. With an unwritten e the whole family would read ar al aiin am = -ter -tel -ten -tem.  
First objection withdrawn (U was right): "a German t often ends a word, a 󿐐 never does" took Voynich spaces for real word ends. If endings belong to the next word, that count says nothing.  
Counted again with all spaces removed (Bavarian = Megenberg, joined too), what follows the sign in per cent:  

| | r | l | i- or n-group | m | everything else | choice in bits |  
|---|---|---|---|---|---|---|  
| Voynich B, a 󿐐 | 24 | 21 | 48 | 5 | about 2 | 1.9 |  
| Bavarian t | 4 | under 3 | under 3 (n), 8 (i) | 3 | about 80 | 3.9 |  
| Bavarian e | 25 | 6 | 24 (n), 8 (i) | 5 | about 30 | 3.5 |  

- Weakened, for this reason only: after a t nearly anything may follow, also over the word end. After a 󿐐 only four things follow.  
- a = e shares the commonest followers (-er -el -en -em), but e too is far freer than a. So e is nearer than t, not right. No single letter is so narrow: the entropy problem again.  
- Still open: a = t only in the group s a = st, or a as part of a group (aiin, ar, al, am as whole units), joined to the word before.  
- **The cut is real:** s and a stand apart 208 times and joined 302 times in Currier B (A: 66 and 111), often as a lone s: s aiin 35, saiin 85. So the scribe does part this pair, whatever it sounds like (see statistics.md, unreliable space before a-).  

## The first sign of a word is only a joint, without a message of its own (2026-12-26, night shift)  
- Idea: the scribe picks the first sign to fit the ending before; a reader may drop it. It would explain the link over the word space.  
- Test without a key (`probes/joint_only.py`, out: `probes/joint_only.out`): if the ending before and the rest of the word are known, a mere joint tells nothing more, not even which page this is. A planted joint in Latin and Bavarian syllables gives 0.001–0.003 bits, as it should.  
- Voynich: first sign of the body 0.029 bits (A) and 0.059 (B); inside one section and hand 0.028 and 0.039. The front mark (qo-, o-, y-) 0.025 and 0.053, inside one section and hand 0.023 and 0.033. The rest of the body tells no more than that: 0.019 and 0.038.  
- Example, f27r: ·y begins with ch 7, sh 4, d 4 there, on f14v with d 6, cth 2, t 2. In the star pages -kaiin with l in front stands seven times each on f107r and f107v.  
- So neither the first sign nor qo-/o-/y- can simply be dropped. The ending tells the page most of all (0.095 in B).  
- Not excluded: a joint sign chosen by a habit that changes from page to page inside one hand. It would look the same (since tested and weakened: "The joint rule changes from page to page" below). Also open: a sign that is joint and message at once, such as a letter shifted by the ending before.  

## Rune cipher: one letter = group sign + place sign (2026-12-26, night shift)  
- Idea: the rune row was cut into three groups; a letter is written as two numbers, group and place. Two sets of signs then take turns. The two halves of a letter may lie on both sides of a word space.  
- Test without a key (`probes/group_and_place.py`, out: `probes/group_and_place.out`): every split of the 18 commonest signs into two sets. A planted rune cipher takes turns in 100 % of the steps, also over the spaces.  
- Voynich: 82 % (A) and 84 % (B) inside words, 49 % and 60 % over the space. Plain Latin letters 78 % and 48 % (vowels and consonants), Bavarian 72 % and 37 %, Voynich signs stirred inside each word 62–63 %.  
- So no strict rune cipher, and no letter cut in two by the space as a rule. The turns are broken by e+y, e+o, ee+y, l+k, ch+d, t+ch, k+ch.  
- Still open: the split found is {o y a e ee} against all the rest. Read as pairs "one of o y a e ee + the sign after it" the text has 2.7 (A) and 2.9 (B) pairs a word, and in B 3.37 bits a pair after the pair before; real letters have 3.45 (Latin) and 3.31 (Bavarian). But it has 32–36 usual pairs (95 % of the text) where real letters have 15–16.  

## A key for the whole page chooses the ending (2026-12-26, night shift)  
- Idea: the page has a setting, and it decides whether a stem gets -aiin or -eey/-eedy.  
- For it: pages do lean one way, and qo-, o- and l- words lean together (f108v 11 %, f107r 69 % -aiin/-ain, same hand and section).  
- Against it: no star or bath page uses only one ending (11 to 69 %), the agreement fades from line to line (8.9 to 5.4 points, a strict key gives 32 throughout), and it goes on over the back of the leaf (3.4).  
- What stays open: a loose preference that drifts while writing. Then -aiin and -eey could be two spellings of one thing, or the text changes its content slowly. Counts: notes/statistics.md, probes/page_setting.py.  

## A moving shift that runs through the whole ring (2026-12-26, night shift, by reasoning, no new run)  
- Idea: the shift carries over from word to word along the f57v ring, so in time every letter falls on every ring sign.  
- Against it: then all 17 signs would be about equally used. But 󿑩 󿑪 󿑫 󿑀 (places 10, 13, 14, 17) stand almost only on f57v, and 󿐛 v (place 5) once outside it (vor, f3r).  
- A fixed shift does no better: with Isidore's step the signs without use are E, M, P, R, and each of the 17 shifts loses at least one common Latin letter (gone through by hand).  
- Way out 1, the unused signs in another shape (󿑫 = 󿐀󿐁, 󿑀 = 󿐝, perhaps 󿐛 = 󿐐): open; 󿑩 and 󿑪 have no partner yet.  
- Way out 2, the scribe steps over the unused signs, so the ring has only 13 places (n 󿐁 kept at place 14, q 󿐝 at 17): tested (`probes/turn_back.py used` → turn_back_used.out). Eleven causes for the shift (ending before, opening after, own front mark or ending, place in the line, two signs together, sums), four choices of what moves, a e i standing still or moving too, Currier A and B: 176 combinations.  
  - No shift at all fits best nearly everywhere. The most any shift saves is 0.012 bits a word (dealt rings 0.007), and even then there are more different words than before (1656 → 1661). Latin and Bavarian with real shifts saved far more in the earlier rounds; they were not run again on the short ring.  
  - Weakened as well.  

## The shift is set by a hidden plain letter of the neighbour (2026-12-26, night shift)  
Idea: the next word moves by the last (or first) letter of the word before as it was meant, not as it is written. Isidore's step carried over is the case "that letter + 1". The earlier test (turn_back.py) read its causes from the written signs and could not see this.  
Test: `probes/hidden_key.py` (+ .out). Each line is turned back word by word; step = factor x ring place of the plain letter + extra, all factors and extras. Four parts of the word that move, key letter last or first, read forwards or backwards, ring of 17 or 13 places, a e i standing still or moving. Signs on one ring place (a and o) now count as the same sign; before, they were kept apart, which favoured "no shift".  

| | different words as written | best shift turned back | bits a word |  
|---|---|---|---|  
| Latin, all letters, Isidore's step | 3715 to 4352 | 1264 (all of the plain words) | 2.1 to 2.4 fewer |  
| Bavarian, the same | 5665 to 6110 | 2552 (all of the plain words) | 2.1 to 2.5 fewer |  
| Voynich A, best of all | 3046 | 4112 | 0.69 more |  
| Voynich B, best of all | 4627 | 6133 | 0.71 more |  

In all 64 Latin and Bavarian texts the true factor and extra come out exactly. In all 128 Voynich combinations every shift makes the words more varied, and in the best ones our ring does worse than the best of 12 dealt rings.  
This first round takes for granted that every line starts without a shift. If the start is unknown and the key letter itself moves, it is blind.  

**The shift runs on through the page, start unknown** (same night, `hidden_key.py pages` and `starts`, + .out). Every test text starts each page with another step.  
- Key letter stands still while others move: found in all Latin and Bavarian texts with Isidore's step.  
- Key letter moves too: "pages" misses it; "starts" searches the first step of every page as well and finds Isidore's step in all 16 test texts (Latin, all letters: 3484 to 4163 different words → 1984).  
- Voynich A and B: no gain anywhere. Best of "pages" 0.78 bits a word more, best of "starts" 1.31 more.  
- Still blind: steps of 3 x the letter with an unknown start are found in only 2 of 16 test texts, because a wrong start then runs away. So this round speaks for steps like Isidore's (letter + a fixed number), not for multiples.  

Weakened: Isidore's step carried from word to word along the ring, with a hidden key letter, within the line or through the page. Not covered: multiples with an unknown start, a free table with an unknown start, several signs for one letter.  

**No regular step, every key letter has a step of its own** (same night, `hidden_key.py table`, + .out). The table is searched letter by letter; every line starts without a shift.  
- 31 of the 32 Latin and Bavarian test texts come back to exactly the plain words (Latin, all letters: 3338 to 3951 → 1264); one stops at 1267.  
- Voynich A and B: in all 128 combinations the best table is "no shift at all", nothing gained.  

## Several signs for one letter, spaces put anywhere (2026-12-26, night shift)  
Idea: the scribe chose freely between signs for one letter and cut the stream where it suited the pen. Then no phrase looks the same twice, but phrases come back once the right signs are put together and the spaces are closed. No key needed.  
Test: `probes/phrases_across_spaces.py` (+ .out). Spaces closed inside the line; all 512 combinations of nine mergers (t k p f; ch sh; e runs; i runs; a o y; r s; l d; n m; q left out). Counted: pairs of places with the same stretch of signs, against the same words dealt inside their line. The stretch is as long as gives at most 30 pairs by chance, so its length differs.  

| | stretch | pairs | dealt in the line |  
|---|---|---|---|  
| Latin, one sign a letter, cut anywhere | 12 signs | 8637 | 12 |  
| Latin, two signs a letter | 8 | 289 | 6 |  
| the same, half of the letters put together again | 10 | 2849 | 11 |  
| Voynich B as written | 19 | 147 | 24 |  
| Voynich B, among the best mergers | 21 | 185 | 29 |  
| Voynich A as written | 15 | 50 | 11 |  
| Voynich A, among the best mergers | 17 | 80 | 17 |  

- In Latin and Bavarian, putting even half of the signs together multiplies the phrases that come back. In the Voynich no merger does: 5 to 6 times chance before and after.  
- What comes back in B is mostly chains of one word: qokedy qokeedy qokedy chedy (f84r.22, f108v.8). A few more signs and nearly nothing is left (19 signs 147 pairs, 23 signs 8).  
- Pairs in A to look at: f3r.3 qocheor chol daiin cthy, f15v.11 cheor chol daiin cthy; f11r.6 otol chaiin ykchor dair, f45v.5 qotol choiin okchar dar; f9v.2 chkaiin cthor chol chor, f15v.12 daiin cthor chol chor.  
- Second chance level, words exchanged inside the page only with words that begin and end alike: the Voynich stays above it (B, among the best mergers: 185 against 17), but so do the test texts, and with two signs a letter only twice (289 against 133). By this measure alone the idea would not be weakened.  

Weakened: free choice inside these nine groups, with spaces that mean nothing. Not covered: three or more signs for a letter, groups across these nine (such as o = e), a letter written with whole pieces like aiin or edy, a text without set phrases.  

## A piece of signs for every letter, fixed or moved by the ring (2026-12-26, night shift)  
Idea: aiin, edy, qok … each write one letter, and the ring with Isidore's step moves the table, by the letter before or running on through the line.  
Thought: such a cipher cannot hide repeated phrases. Where the same phrase meets the same ring place, it gives the same signs. If only the letter before moves the table, that is so after the first letter; if the shift adds up, the ring still has only 17 places, so it happens about once in 17. Writing backwards changes nothing.  
Test: `probes/phrases_across_spaces.py ciphers` → `phrases_ciphers.out`. Pairs of equal stretches, against the same words dealt inside their line; the stretch is as long as gives at most 30 pairs by chance. The Bible (Latin) and Caesar, random invented tables, 23 letters, as much text as Currier A and B.  

| times more than dealt | as long as A | as long as B |  
|---|---|---|  
| **Voynich** | **4.5** | **6.2** |  
| a fixed piece a letter | 307 to 428 | 1149 to 1738 |  
| piece by the letter before | 824 | 2016 |  
| shift adds up in the line (23 places) | 165 to 193 | 394 to 484 |  
| 2 free pieces a letter | 32 to 44 | 65 to 88 |  
| 4 free pieces | 9 to 15 | 12 to 14 |  
| 6 free pieces | 6 to 7 | 8 to 13 |  
| 8 to 12 free pieces | 3 to 6 | 4 to 7 |  
| Chinese novel, a word a syllable | 63 | 138 |  
| random numbers in words, Italian | 0.8 | 0.7 |  
| Timm's copying machine | 0.9 | (sample too short) |  

Weakened: every fixed table, letter or syllable, and every ring shift with few places, for running prose of this kind.  
What stays possible (C): about 6 to 12 free ways to write each letter; a text without phrases, such as numbers or lists; a key with many more places than the ring; no language at all.  
Not covered: the tables are invented and give no Voynich-like words; free choice that follows the neighbour or the page instead of chance; a text with much rarer phrases than the Bible or Caesar.  

## Free choice of front mark, k/t and e/ee; phrases that come back almost the same (2026-12-26, night shift)  
Idea, left open by the section before: every letter has many free spellings (qo, o, y or nothing; k or t; e or ee: 16 forms), and the scribe takes the one that flows best. Then phrases come back with small changes, and the changes show what is free.  
Test: `probes/near_phrases.py` (+ .out). Every stretch of 4 and of 6 words beside every other one of the same hand, word by word, by edit distance; close words count more the rarer such closeness is. No list of free signs is given. Score limit = 40 pairs of lines in the dealt text. Beside it Latin in Voynich-like words with these 16 forms chosen by chance.  

| pairs of lines, 4 words / 6 words | as long as A | as long as B |  
|---|---|---|  
| **Voynich** | **78 / 1** | **114 / 21** |  
| dealt inside the line | 40 / 2 | 40 / 3 |  
| Latin, a word a letter | 253 / 8 | 299 / 80 |  
| Latin, a word a letter pair | 355 / 63 | 809 / 363 |  
| Latin, a word a syllable | 525 / 74 | 1397 / 716 |  

- In the Latin texts the method also finds the free signs by itself: k/t stands at 193 against 28 by chance (letter pairs, B), qo/y at 116 against 28.  
- In the Voynich no change stands out like that: k/t 4 against 5 (A) and 16 against 9 (B), qo/y not among the commonest.  
- Closest pairs, to look at: f10r.4 sor chaiin chcthy ctho, f44v.12 teol chaiin chcthy ctho; f13v.4 okos oaiin okshy qocky, f18v.2 or oaiin okshy qokchy; f66r.74 tolchedy lsheody qoky daiin, f76v.35 tolchedy lchedy qoky saiin; f103r.49 okeey lr ain l, f103v.13 okeey lr ain okan.  

Weakened: a word = a letter, a letter pair or a syllable with these free forms, for a text with phrases like the Bible.  
Not covered: words left out or put in (the stretches are laid word on word), units that do not follow the word spaces, a body that is itself chosen freely, a text without phrases (numbers, lists).  

## A message in the first signs of the lines, read down the page (2026-12-26, night shift)  
Idea: the running text is a carrier; one letter a line stands at a fixed place. It would get round the low entropy and the missing phrases. In favour: neighbouring lines avoid the same first sign, as letters in a text do.  
Test: `probes/down_the_page.py` (+ .out, and `avoid` → `down_the_page_avoid.out`). How much does a sign tell about the one in the next line? Seven places in the line. Then the first sign again with a fairer chance level: equal signs dealt so that they meet as rarely as in the original, first lines of paragraphs left out.  

| different signs only, bits above dealt | next line | two lines on |  
|---|---|---|  
| Voynich A | 0.081 | -0.001 |  
| Voynich B | 0.093 | 0.007 |  
| Latin, a letter a line, 13 signs | 0.216 | 0.084 |  
| German recipes, the same | 0.405 | 0.121 |  
| Bavarian, the same | 0.686 | 0.572 |  

- Only the first sign of the line does it; the other six places are at or near chance.  
- **A rule beyond "not the same sign twice" is left** (A and B alike): qo 󿐝󿐔 stands over ch 56 times (24 by chance) and over sh 50 (25), o 󿐔 over qo 126 (73), d 󿐉 over qo 122 (81). Avoided: qo over t 7 (24), y over qo 35 (62), s over ch 1 (12), s over o 20 (40).  
- It is less than half as strong as in Latin and gone after one line, where Latin still has some.  
- Read through the ring (own line, Isidore's next letter, letter before; down and up): 0 to 3 Latin words of 5 letters a reading, dealt pages 0.3 to 3.1. Longest: AUDITA (f88v), one among six readings. Nothing readable by eye.  

Weakened: one ring letter a line, running on down the page. Open: what the rule is. It may be no more than a wish for a different look at the margin.  

## The words of a line put in the order that flows best (2026-12-26, night shift)  
Idea: the scribe is free in the order of the words and lets each ending choose the next beginning. Then no phrase comes back, but its words still meet in one line.  
Test: `probes/jumbled_lines.py` (+ .out). Every line beside every other line of the same hand on another page, as a bag of words: order, added and dropped words do not matter, words may differ by a few signs. Chance = the words of a page dealt again over its lines; score limit = 40 pairs of lines by chance.  

| pairs of lines | as long as A | as long as B |  
|---|---|---|  
| **Voynich** | **68** | **98** |  
| Latin jumbled, a word a letter pair, one spelling | 158 | 420 |  
| Latin jumbled, a word a syllable, one spelling | 255 | 982 |  
| Latin jumbled, a word a letter pair, 16 free forms | 63 | 89 |  
| Latin jumbled, a word a syllable, 16 free forms | 66 | 154 |  

Weakened: free order with one fixed spelling for each unit.  
**Open: free order together with free forms.** There the test sees hardly more in Latin than in the Voynich, so it cannot decide. Neither freedom is enough alone (see the section on front mark, k/t and e/ee). Against it (C): a reader would have to put every line in order again.  
Lines that share most, to look at: f80r.17 solky sheckhy sheky shkeol qokar sheky chetain, f84v.19 solkes olokar sheky shkol qokar chdy tal; f55r.2 okair or aiin chody ykair y qokar okar ol ykar ar al, f86v5.15 ykar ar alody or eees aiin okar qokaiin ykar ar ol chsky.  

## One part of every word carries the text, the rest is free filler: phrases in the parts (2026-12-26, night shift)  
Idea: whole words never repeat as phrases because part of each is filler. Then the carrying part alone must show the phrases.  
Test: `probes/part_phrases.py` (+ .out). Front mark, opening, rest of the body, ending, in all 15 combinations; also tall signs, benches, first sign, last sign, middle signs, number of signs, e and i counted, ring signs alone; words without the part kept or left out; the symbols run on over the lines of a page. Counted: equal stretches in two places, against words dealt inside their line.  

| times more than dealt | A | B |  
|---|---|---|  
| Voynich, front mark / opening / ending alone | 1.1 / 2.6 / 0.9 | 0.7 / 0.0 / 0.3 |  
| Voynich, highest of all choices | 9.0 (3 pairs) | 8.0 (8 pairs) |  
| Voynich, highest with 30 pairs or more | 6.7 | 4.4 |  
| Latin, a letter a word, 23 kinds | 334 | 2986 |  
| Latin, put together until 6 kinds are left | 102 | 97 |  

- Even when the reader confuses the letters down to 6 kinds, Latin, Bavarian and German recipes stay about 100 times above chance or more. No part of the Voynich word does.  
- A shift by the ring in one part alone (17 places) would take away a factor of about 17 (reckoned, not run): Latin with 23 kinds would still stand at 20 (A) and 175 (B).  

Weakened: one fixed part of the word as carrier of a running text with phrases, whatever the key. Together with the sections before: fixed tables, ring shifts, free front marks, k/t and e/ee, and free word order with one spelling all fail on the same point, the missing phrases.  
Not covered: the carrying part changes from word to word; free choice inside the carrying part; a text without phrases.  

## Only some words count, a sign tells the reader which: phrases in the chosen words (2026-12-26, night shift)  
Idea: most words are empty (nulls). Then the empty words hide the phrases, and the chosen words alone must show them.  
Test: `probes/part_phrases.py chosen` (+ part_phrases_chosen.out). Chosen are: words with or without a certain sign, tall sign, bench, front mark; short or long words; the word after such a one; every 2nd to 5th word; a fixed place in the line. Each choice was read with every single part of the word and with the whole word, 3,690 readings together. Counted: varied stretches that stand on two different pages, against the chosen words dealt inside their page.  

| pairs found / by chance | A | B |  
|---|---|---|  
| Voynich, middle reading | 1.0 times chance | 1.0 times chance |  
| Voynich, readings with the most pairs over chance | 11 / 1.5, 39 / 10.3 | 10 / 0.8, 66 / 16.2 |  
| Latin, 4,000 letters, 12 kinds | 534 / 16.8 | 523 / 10.2 |  
| Latin, 1,500 letters, 12 kinds | 122 / 6.0 | 160 / 12.5 |  
| Latin, 600 letters, 12 kinds | 38 / 5.8 | below the 16 best printed |  

- The best Voynich readings are what the luckiest of 3,690 look like: few pairs, short stretches, and mostly common words next to each other (chor chol chy, ol s aiin, l s aiin).  
- With 1,500 chosen words or more a Latin text would stand clearly above them. With only 600 it would not: there the test is too weak to say anything.  

Weakened: a running text with phrases in words chosen by one simple sign or by counting, where 1,500 words or more are left.  
Not covered: a choice that leaves few words; a choice by two signs together or by a table; a key that also changes from page to page.  


## A key word said again and again over the text (2026-12-26, night shift)  
Idea: every word (or every sign) is shifted by the next place of a repeating key, for example once round the f57v ring (17) or its whole band (68). This would explain the missing phrases: the same phrase rarely meets the same place of the key.  
Test without knowing the key: `probes/key_word.py` (+ .out). Two places exactly one key length apart are shifted alike, so equal words must be more common there than at the distances just beside. Key lengths 2 to 80; whole words, every part of the word, single signs; also a key that starts again with every line.  

| equal pairs 17, 34, 51 … words apart, found / expected | A | B |  
|---|---|---|  
| Latin, key of 17 | 2811 / 1548 | 18815 / 11018 |  
| Latin, key of 17, 16 free spellings for each letter | 157 / 94 | 1160 / 699 |  
| Voynich, whole words | no more than expected (+0.2 times the scatter) | no more than expected (+1.3) |  

- No key length from 2 to 80 stands out for words or parts of words: the highest is 2.8 times the scatter, among about 700 tries for each hand. Latin and German controls stand at 6 to 180 for keys of 5 and 17.  
- Single signs in B repeat every 6 and 12 signs (+11.4). Read as the usual length of a word, not as a key.  
- Key anew in every line: Latin 2044 against 1108; Voynich words 268 against 243 (A), 723 against 699 (B).  

Weakened: a repeating key with one step for each word, whatever part of the word carries the letter.  
Not covered: a long key that never repeats, such as a psalm or a prayer said along with the text; a key that steps with every letter while the letters are written with pieces of different length; a key of 68 with 16 free spellings in A (there the controls are too weak as well).  

## A long text as the key, begun anew with every page, paragraph or line (2026-12-26, night shift)  
Idea: a psalm or prayer is said along with the text and gives the shift for each word. It never repeats, so the test for a repeating key cannot see it.  
Test without knowing the text: `probes/key_word.py prayer` (+ key_word_prayer.out). If the key begins anew, the n-th words of two pages are shifted alike, so equal words must be more common there than 1 to 8 places further. Also with one step for each line, and counted from the end.  

| equal words at the same place, times the places beside | A | B |  
|---|---|---|  
| Latin, German, Bavarian with a passage as key (also with 16 free spellings) | 1.5 to 2.1 | 1.5 to 1.8 |  
| Voynich, whole words, by page / paragraph / line | 0.97 / 0.98 / 1.10 | 0.99 / 1.02 / 1.05 |  
| Voynich, highest part of the word, first word of the page or paragraph left out | 1.02 | 1.03 |  

- With the first word kept, front mark + opening reach 1.20 in the paragraphs of B: that is the known p or t at the paragraph start, and it goes when the first word is left out.  

Weakened: any key text with one step for each word or each line that begins anew with the page, the paragraph or the line.  
Not covered: a key text that simply runs on from page to page; a key that steps with every letter while the letters are written with pieces of different length.  

## Every page its own setting of the ring (2026-12-27, night shift)  
Idea: the scribe turns the ring once for each page, so the same words look different from page to page. Pages would then share many words only after one of them is turned back.  
Test: `probes/page_turn.py` (+ .out). Only the 13 ring places that are used (o l d r k m p t s n y c q; f = p; benches and gallows keep their mark), since a turn over all 17 places would scatter the unused signs over the text. For every pair of pages of one hand: likeness of their words for each of the 13 turns.  

| pairs of pages where no turn is best | A | B |  
|---|---|---|  
| Voynich as written | 5244 of 5253 | 3235 of 3240 |  
| control: the same pages, each turned at random first | 395 of 5253, true difference found in all | 286 of 3240, true difference found in all |  

- The few exceptions are made by single short words: a lone s turned into y (f13v / f93r), dal into kar (f50r / f66v).  
- So the pages are written with one and the same setting; any turn would have shown at once.  

Weakened: one ring setting per page (and with it per quire or per section, which would show the same way).  
- Inside the page as well (`probes/page_turn.py lines` → page_turn_lines.out): each line turned 13 ways and scored by how well its words fit the rest of the hand. No turn fits best in 1551 of 1556 lines (A) and 2477 of 2478 (B); with every line turned at random first the test finds the true turn in every line. The one long line that prefers a turn, f93r.1, only gains the common words y and dam (s → y, oar → dam) and reads pdky'dr dndry'eedy … in turned signs: nothing readable.  
- Word by word (`probes/page_turn.py words` → page_turn_words.out): a word said twice in one line would come back turned. Pairs up to 3 words apart in one line (against two lines of the page, scaled):  

| | same word | turned by the ring |  
|---|---|---|  
| Voynich A / B | 256 / 570 | 90 / 115 |  
| Latin as written, A / B | 260 / 493 | 9 / 16 |  
| Latin, shift = last letter of the word before, A / B | 71 / 159 | 198 / 350 |  
| Latin, shift = place in the line, A / B | 0 / 1 | 269 / 508 |  

  - Under a shift that moves from word to word, repeats come back turned far more often than equal (German and Bavarian alike). In the Voynich the equal repeats win 3 to 1, as in a text without a shift; the turned pairs are nearly all one-sign words (o l, s y) and the ending choice ar / al / am, air / ain.  
Not covered: a turn that changes from word to word by a rule (tested before under carried and progressive shifts).  

## A shift that moves on from sign to sign inside the word, tested without a key (2026-12-27, night shift)  
Idea: the key moves one step (or 2, or 5) with every letter of a word and starts again with the next word. Tested before only by reading Latin through the ring (progressive key inside each word, 2026-12-25); now without any key.  
Test: `probes/page_turn.py inside` (+ page_turn_inside.out). With such a key the ring signs at the 3rd place of a word are spread like those at the 2nd, turned by the step. For neighbouring places (among the ring signs, from the start and from the end): the turn that makes the two spreads most alike.  

| best turn from place 3 to 4 / 4 to 5 (likeness unturned → turned) | |  
|---|---|  
| Latin, step 1 | 22 / 22 (0.41 → 0.79, 0.45 → 0.93) |  
| Latin, step 5 | 18 / 18 (0.41 → 0.79, 0.36 → 0.93) |  
| Latin, German, Bavarian as written | 0 / 0 |  
| Voynich A | 0 / 0 (0.88, 0.95 unturned) |  
| Voynich B | 0 / 0 (0.84, 0.93 unturned) |  

- The controls show the step clearly from the start of the word; the Voynich shows none. Its places inside the word are spread alike as written.  
- The turns at the edges of the Voynich word (last sign against the one before: 10 in A, 8 in B) come from the endings being other signs than the body. Bavarian and German as written show the same at their last letter (8).  

Weakened: a key that moves with every sign inside the word, any step, read forwards or backwards.  
Not covered: a key that moves only at some signs (only at ring signs after e, only at gallows …).  
- Only at some signs (`probes/page_turn.py markers` → page_turn_markers.out): the ring signs after a sign against the same places in words without it. Controls with a step of 3 after E or after S find it every time (3, likeness 0.29-0.57 → 0.79-0.96). In the Voynich no turn after gallows (t k, with bench T K P), benches (ch sh), l r k t: weakened for these. After i, a and (B) e a turn shows; it is the ending n after i against y elsewhere, which stand next to each other on the ring: tested in the next section (user's choice).  

## -aiin as -y turned one step on the ring, -al as -edy (user's choice, 2026-12-27, night shift)  
Idea: the a family (-aiin, -ar, -al, -am) is the e family (-y, -edy, -eo) turned back one ring place: y → n (15 → 14), d → l (3 → 2). Then a body that takes -aiin would take -(e)y as its other form, and a body with -al would take -(e)dy.  
Test: `probes/ending_turn.py` (+ .out). Bodies with words of both families (A 154, B 253); each a word shared out over the e closings of its body, against the shares on those bodies.  

| found / expected | -ed(y) | -eo | -(e)y |  
|---|---|---|---|  
| A, -al | 0.54 | 0.60 | 1.14 |  
| A, -aiin/-ain | 0.55 | 0.72 | 1.11 |  
| B, -al | 0.74 | 1.10 | 1.29 |  
| B, -aiin/-ain | 0.72 | 1.26 | 1.30 |  

- All four a closings behave the same: each goes with -(e)y a little more and with -edy less, -al no more with -edy than -aiin is. So the family as a whole leans to -y, but sign does not answer to sign.  
- Common bodies: d takes an 625, ar 153, ey 129, al 81 (A); qok takes ed 590, an 527, ey 488, al 171 (B).  

Weakened: the a family as the e family turned sign by sign along the ring; the neighbourhood of n and y is luck or has another cause.  
Not covered: the whole a + i-run read as one sign (a turned y) without the closing sign counting.  

## Two spellings for every letter, the unit before choosing which: couples of units (user's choice, 2026-12-27, night shift)  
Idea: cut into units (o, a, y or an e-run before one other sign: ok, ol, ed, eed, aiin, ar, ch), the Voynich has about twice as many common units as Latin has letters. Perhaps each letter has two spellings, chosen by the unit before (the shift that carries over).  
Test: `probes/couples.py` (+ .out). Two spellings of one letter are followed by the same things; if the unit before chooses, they stand after different things. For every pair of common units: likeness of what follows (after) and of what stands before (before); pairs matched greedily, best after first.  

| best half of the matched pairs | after | before |  
|---|---|---|  
| Voynich A (55 units) / B (45 units) | 0.97 / 0.98 | 0.59 / 0.61 |  
| Latin, German, Bavarian as written (15-17 letters) | 0.90-0.94 | 0.59-0.73 |  
| the same, two spellings chosen by the letter before | 0.92-0.95 | 0.16-0.36 |  
| the same, two spellings chosen freely | 1.00 | 0.99 |  

- The Voynich has couples, but of two kinds, and neither is a letter written two ways by the unit before:  
  - free variants, with the same things before and after: k/t 0.98/0.96, ch/sh 0.93/0.93 (A), aiin/ain 0.99/0.92, ar/air 0.95/0.92, yk/yt 0.95/0.99 (B). With them e/ee (ed/eed, ey/eey, eod/eeod) and p/f, whose before stays at 0.56-0.81.  
  - the front mark or not, chosen by what stands before: ok/k 0.96/0.07, y/eeey 0.94/0.11 (B), ot/yt 0.99/0.42, ol/ain 0.98/0.33 (A). This is the known link from the ending to the next front mark (qo after -y).  
- The free variants say what was known already: k/t, ch/sh, e/ee and the length of the i-run are free choices that carry nothing of their own.  

Weakened: two spellings of the body signs chosen by the unit before. The only unit that the one before chooses is the front mark.  
- Three or more spellings (`probes/couples.py groups` → couples_groups.out): units joined while every pair inside is at least 0.9 alike in what follows. Free spellings fold back to about the number of letters (Latin 2 or 3 free spellings → 12-13 groups, German 15-16); spellings chosen by the letter before stay apart (19-35 groups). Voynich A 55 units → 29 groups, B 45 → 19: in between. B's groups are the known free choices: e-runs with ed/eod/ek, k/t with or without o/y (ok k ot yk yt), y with any e-run, aiin/ain/am, p/f/op, o/eo/eeo, ch/sh, ar/air, ol/l, s/r. Nothing new, nothing readable.  
Not covered: a choice made by something farther back than the unit before. — Tested next (probes/choice_memory.py): the unit two back tells nothing about the free variant (k/t, ch/sh, e/ee, i-runs, p/f) beyond the unit before and the page: A +0.0006 bits (70/200 deals as high), B +0.0008 (74/200). Controls with two spellings chosen by the letter two back: +0.03 to +0.05 bits with the page, +0.5 to +0.6 without (0/200). Without the page the Voynich shows a trace (A +0.015, B +0.008), gone once the page is held: the page habit, not a memory.  
Groups as letters, lines joined across the spaces (probes/couples.py phrases): every group written as one letter, equal stretches counted against the words dealt inside the line. Latin, Bavarian and German with 2 or 3 free spellings, grouped the same way, get their phrases back at once (Latin 4,491 pairs against 8 by chance, 256 with the joints kept). Voynich A 16 against 8 (joints 15): nothing. Voynich B 187 against 19 (joints 38), up from 108 against 16 as written; the extra pairs are all runs of the same word, qokedy qokeedy qotedy qokedy on f75r, f77r, f84r, f108r, which the groups make equal (ed = eed, k = t). No phrase across different words comes back.  

## The first sign of a line set by a rule carried down from the word above (user's choice, 2026-12-27, night shift)  
Idea: the first sign of a line depends on the first sign of the line above (notes/statistics.md, line is a unit). Either the look of the margin (only the sign above counts) or a shift carried down from the first word above (then more of that word counts).  
Test: `probes/margin_rule.py` (+ .out). Bits a part of the line above tells about the first sign below beyond the first sign above; chance = the part dealt again among lines with the same first sign above (200 deals). Lines inside a paragraph, A 1322 pairs, B 1999.  

| beyond the first sign above, bits (deals as high of 200) | A | B |  
|---|---|---|  
| ending of the first word above | +0.011 (53) | -0.004 (128) |  
| second sign of the first word | +0.009 (45) | +0.001 (85) |  
| first word, whole | -0.003 (119) | -0.010 (158) |  
| last sign of the line above (read just before) | -0.005 (127) | +0.002 (84) |  
| first sign of the second word above | +0.034 (2) | +0.018 (13) |  

- Only the sign standing directly above counts; the rest of the word above adds nothing. That fits the look of the margin, not a rule carried in the word.  
- The first sign of the second word above adds a little (A 2 of 200 deals as high): open, perhaps only the habits of a page (chance was dealt over the whole hand); not tested further.  

Weakened: a shift carried down the margin from the first word above (or from the end of the line above).  

## The few word runs that come back are set formulas, fragments of real speech (user's choice, 2026-12-27, night shift)  

probes/far_phrases.py lists them: 126 runs of three different words come back where words dealt inside the line give 27; one run of four (ol shedy qokedy qokeedy, f75v.47, f84r.22). Most are common words (ol shedy qokedy on 5 pages, ol s aiin on 5); a few rare ones stand far apart: okeol ockhey chol (f99r.48 A, f104v.3 B), chaiin chcthy ctho (f10r.4, f44v.12), dar shey cthar (f1r.23, f8v.7).  
Near or far (far_phrases.py distance, today's leaf numbers): the excess is the same at every distance. Two words: 2.3–2.6× chance on the same page, within 2 leaves and farther alike. Three words: B 6.7×, 6.1×, 7.0×; all 6.1×, 8.1×, 5.5×. Neither copying from close by nor formulas kept for far places: the words simply prefer certain neighbours everywhere, and two such links in a row give about 2.4² ≈ 6× for three words, which is what is found. Nothing beyond the word-pair links is left for formulas. Against a chain that keeps the word pairs (far_phrases.py chain: each hand written anew, every word drawn after the word before as often as that pair stands in the hand, lines as long as the real ones), counted only for runs of common words (a chain repeats a rare word's single neighbour): words seen 20+ times, runs of three that come back A 15 against 31 (22–40), B 86 against 140 (124–156); 50+ times A 7 against 11, B 77 against 87. Runs of four: A 0 against 0.3, B 1 against 2. The Voynich repeats even fewer runs of three than its own word pairs make; nothing is left for formulas.  

## Spells shaped like hocus pocus fidibus simsalabim, by shape only (user, 2026-12-28)  

probes/hocus_pocus.py, no key: neighbouring words that differ only in the first sign (benches and gallows one sign, at least 3 signs: an echo), an echo followed by a word with the same last two signs (fidibus), and then a long word that says its parts again (simsalabim). Per 1,000 words, against the same words dealt inside the line: echo pairs A 10.6 against 8.4, B 4.0 against 4.4; echo + same ending A 2.1 against 1.3, B 0.8 against 0.7. The echoes are ten times as common as in Latin (0.6) or Bavarian (0.6), but no more than the Voynich's few word shapes give by chance; commonest: chol shol, chol tol, chol dol (A), shedy chedy (B). No full spell shape anywhere. (Hocus pocus itself is first written in the 1620s; only the shape was looked for.)  

## A word back one place later: a rhythm, two woven texts, or a shift that swings back and forth (user's choice, 2026-12-28, night shift)  

Start (far_phrases.py again): the same word one place later (A x A, shedy qol shedy, chol daiin chol) per 1,000 places A 10.8, B 12.1, against the hand's word-pair chain 7.9 and 6.3; Latin, Bavarian and German below their chains (0.7–0.9×). The same word twice is just what the pairs give.  
Page habit (probes/word_rhythm.py): with the pair chain built page by page the chain gives A 13.3, B 13.0, more than the real text. The excess is the pages' favourite words, not a rhythm.  
Two woven texts: bits a word tells about the word two places on, against its neighbour, above the words dealt in the line. Latin, Bavarian, German woven from two halves: two on +0.26 to +0.63, neighbour +0.01 to +0.04. Voynich: both below the dealt words (A −0.15 / −0.14, B −0.15 / −0.24; dealing moves line-first and line-last words into the middle, which gives the chance level more pairs), no sign of a second stream.  
Swinging shift: pairs that are ring turns of each other (13-place ring, turn 1–12): neighbours A 49 against 26, B 61 against 30; two apart A 23 against 21, B 25 against 27. Two places on is at chance. The neighbour excess is almost all one-sign pieces and a/l/r swaps (o l 21, ar al 15, al ar 8, s y 6, l s 8); words with two or more turned signs only shy cho (twice, +3: s→c, y→o), cho shy, shey cheo, ctho ckhy.  

## Known medieval spells hidden in the text, any one-sign-a-letter key (user, 2026-12-28)  

Hocus pocus is first written 1624/25 (as a magic formula 1632), "Hokuspokus fidibus" only in the 20th century, simsalabim by 1928 (Dante); abracadabra is old (Serenus Sammonicus, 2nd–3rd century). 145 attested formulas were collected (probes/data/spells/charms.tsv, git-ignored: Old High German and Old Saxon charms, Lacnunga, Latin charms from English manuscripts, pax nax vax family, Thebal, Ars Notoria, Liber Juratus, Semiphoras, Scot 1584, Ephesia grammata, word squares), 137 of them repeat a letter at least four times.  
probes/spell_isomorphs.py looks for each by shape: Voynich signs repeated at exactly the places where the spell repeats a letter (strict: as many different signs; loose: the Voynich may repeat more), with and without the spaces, never across a line, against the words dealt inside the line. No long spell has a single strict hit in either hand (Sator, Rotas, Thebal, Ananizapta, AGLA lines, Ars Notoria, the Lacnunga strings, the fever sisters). The one loose abracadabra in B (f31v.10 "okeo kor okeol": o k e o k o r o k e o) needs b and c on one sign; it is a word said again, not the spell. Only three-word rhymes hit often, pax max fax A 192 against 78, B 26 against 35, galhes galdis B 603 against 405: the echo words of the text (chol dol shol), not spells.  
Wordy form (spell_isomorphs.py units): every letter of the spell written as one unit (ok, ol, ed, aiin, ch …) instead of one sign. Again no long spell has a hit; the short rhymes sit near chance (pax max fax A 7 against 7, B 109 against 82; galhes galdis B 22 against 9, all in -edy lines like f75r.33 "shedy qo l chedy"); ira bira lira pira and res fres pres tres only meet the run qokedy qokedy qokedy qokedy on f75r.13.  
Ring with a turning shift (spell_isomorphs.py turning): only the ring signs of a line kept, each turned back by step × its place among them (step 1 = Isidore's next letter, carried over the spaces; 1–12 covers backwards writing), the spell's shape looked for in what is left. 55 spells fit (at most 13 different letters). A planted abracadabra written with step 3 is found in both hands. Real hits: only the nine-letter rhymes pax max fax / max piax riax (1–2 hits at single steps, chance 0.2–1.4) and hel heloy ya (one hit, chance up to 0.8), scattered over steps and pages, as many as 12 steps × 55 spells give by chance; no long spell at any step.  
The shift moving on once per word instead of per sign (turning words; the ending hands it on): planted spell found again; real hits again only the short ones, 1–2 at single steps (pax max fax, hel heloy ya, galhes galdis, barata daries, the last twice at step 11 in B against 0.2), spread over steps and pages as chance gives over so many tries; no long spell.  
The common Latin prayers a charm book carries (spell_isomorphs.py prayers: every stretch of 24 letters, starting at a word, of Pater noster, Ave Maria, Gloria Patri, Credo, Sanctus, Agnus Dei, In principio; 175 stretches, 132 with at most 13 letters for the ring): not one hit in either hand, one sign a letter, one unit a letter, ring turning per sign or per word.  
Free variants as one sign (spell_isomorphs.py merged: k = t, ch = sh, p = f, e-runs and i-runs one sign, so a letter may take either spelling): prayers still without a single hit; spells again only the short rhymes, at the rate seen before (pax max fax A 14 against 6, the echo words chol dol shol), nothing long.  
Written backwards (each word reversed, or the whole spell reversed), spells and prayers stay absent too: no long hit with one sign a letter or with the turning ring, 350 prayer stretches give no hit at all. Only short rhymes come back at chance, e.g. hel heloy ya with each word backwards 3 strict hits against 0.8 dealt (Herbal A), max piax riax with each word backwards 3 against 0.0 at ring step 11 (f107r.22), all scattered over many tries (probes/spell_isomorphs_*backwards*.out).  

## Word tables that turn with the word's place in the line (2026-12-28, night shift)  
Idea: each letter becomes a word from a table, and the table moves on by one with every word (Trithemius' column after column, or an Isidore shift that steps once a word), so after N words the first table comes back. Then the first sign, the last sign and the word itself would depend on the place in the line mod N.  
Test: `probes/place_tables.py` (+ .out). Bits that (place mod N, N = 2 to 8) tell about first sign, last sign and word of the inner words (first and last word left out), counted from the line's start and from its end, above the same words dealt inside their line. Check: the same lines with each inner word turned on the ring by place mod 3 give 700 to 1,100 millibits at N = 3 and 6 (z up to 2,700), little elsewhere.  
Result: no N stands out in A or B. The first sign from the start gains a few millibits that grow steadily with N (A 1.7 at N = 2 to 16.8 at N = 8, B 2.4 to 10.1): the known drift of the first sign along the line, not a cycle. Last sign and whole word near zero; counted from the end nothing.  
Weakened: a table or shift that turns once per word and comes back after 2 to 8 words.  

## The joint between two words is a step along the f57v ring (user's choice, 2026-12-28, night shift)  
Idea: the ending of a word and the first sign of the next stand a fixed number of ring places apart, a shift carried over the space.  
Test: `probes/word_edges.py ring` (+ `word_edges_ring.out`). The 28,225 joints where both signs are on the 13-place ring, excess over chance by distance (next − last), and how much of the excess the best distance holds, against 1,000 rings dealt again.  
Result: distance 2 holds most (+1,789: -y 󿐗 | q- 󿐝 3,454 times, -n 󿐁 | ch- 󿐌󿐏 1,288), then 4 and 10 (+573 each), but the best distance holds 0.54 of the excess and 428 of 1,000 dealt rings hold as much (median 0.52). The two big pairs happen to be two places apart; the rest of the joints do not follow the ring.  
Weakened: the joint as a ring step. What stays: the joint is real and strong (notes/statistics.md, word edges), only not along this ring.  

## The front mark answers both the word before and its own ending (2026-12-28, night shift)  
Idea: start→next start in the Voynich (40 / 57 millibits, A / B) runs mostly through the joint, so a word's start would be tied to its own ending as well: the front mark qo-/o-/y- chosen from both sides.  
Test: `probes/word_edges.py chinese both` (+ `word_edges_chinese_both.out`): Chinese syllables with a front piece drawn from what the Voynich puts between that ending before and the word's own ending (finals matched to Voynich endings by rank).  
Result: no better than the front piece chosen by the word before alone: joint 66–76, start→next end 6–18, start→next start 6–27, ending→ending 4–15. Start→start does not rise.  
Weakened: the front mark as the carrier of that tie. The rest of the joint and of start→start sits in the first sign of the body (ch, k, a …), which a front piece on a plain syllable does not imitate.  

## The Chinese reading with the front marks taken off as joint marks (user's choice, 2026-12-28, night shift)  
Idea: qo-/o-/y- are set by the word before (the joint), so they carry no sound; only the bodies are read with the present Chinese key.  
Test: `probes/page_reading.py marks_off` (+ `page_reading_marks_off.out`): every page scored alone against real Chinese texts, against the same readings dealt at random.  
Result: no page beats luck. Medical models: best real page 3.5 spreads (f76v Hakka) against 5.1 for the best dealt key; all texts: 5.8 (f90v1 Lanzhou) against 5.6. With the marks on it was 3.7 / 5.0 and 4.7 / 5.0. By eye only two-character words the bigram path itself puts together (f76v 葫蘆, 柳枝, 地面, 十里), in lines without sense: 些柳枝□□地面□去□皮的□地□也□.  
Weakened: the present key on the bodies alone. Taking the marks off neither helps nor hurts.  

## A choice that sticks from word to word (user's choice, 2026-12-28, night shift)  
Idea: neighbouring words seemed to like the same start again (o- o-, ch- ch-, sh- sh-, word_edges.py starts), as if the scribe kept the last choice of front mark or ch/sh for a while.  
Test 1: `probes/sticky_choice.py` (+ .out): the same again at distance 1–5 against the words dealt inside their own line. Front mark A 1.02 / B 1.00 at distance 1, body onset 1.01 / 1.01, coda 1.09 / 1.08. The same start again was the line's own habit (the counts in word_edges_starts.out are against the whole hand), not a pull from the word before.  
Test 2: `probes/word_edges.py chinese sticky` (+ `word_edges_chinese_sticky.out`): Chinese syllables with the soft front piece (30 % by the ending's table) and in 10 / 20 / 40 % of the words the front piece of the word before again. At 10–20 % all four word edges sit at the Voynich level (joint 91–148, start→next end 1–6, start→next start 18–73, ending→ending 4–15), but the same front piece again then comes 1.20 / 1.36 times as often as with the line dealt (Hakka), against 1.00–1.02 in the Voynich.  
Weakened: a choice that sticks from one word to the next. The start→next start tie of the Voynich is not sameness; it is the turns between kinds (sh- then q-, q- then ch-/sh-, word_edges_starts.out).  

## ch and sh as two signs in the free-variant tests (user's choice, 2026-12-28, night shift)  
Idea: in Currier A sh- calls a q- word after it and ch- does not, so merging ch = sh may have hidden something.  
Test: `probes/choice_memory.py ch_sh_apart` and `probes/spell_isomorphs.py [prayers] merged ch_sh_apart` (+ .out).  
Result: the same as merged. Unit two back with the page held: A +0.0000 bits (103/200), B −0.0017 (147/200); spells only the short rhymes again (pax max fax A 19 strict against 7.4), prayers no hit at all.  
Weakened: nothing hidden by the ch = sh merge in these two tests.  

## Two words for one syllable or letter, pairs counted from the line's edge (2026-12-28, night shift)  
Idea: a wordy cipher writes each plain unit as two words (an initial word and a rime word, or a row and a column), as the turns sh- → q- → ch- might suggest. Then the joint inside a pair and the joint between pairs differ and take turns along the line.  
Test: `probes/word_edges.py pairs` (+ `word_edges_pairs.out`): the four word edges at the odd joints (1|2, 3|4 …) and the even ones (2|3, 4|5 …), from the line's start and from its end, against the words dealt inside their line. Check: Hakka syllables written as two words each, initial + rime: odd joints 244–342 millibits, even joints −16 to −1.  
Result: no difference. A joint 130 / 128 from the start, 133 / 127 from the end; B 239 / 240 and 225 / 256; the other edges alike too (start→next start A 40 / 46, B 56 / 61).  
Weakened: pairs of words that start at the line's edge. Pairs with a free phase in every line are two kinds of word taking turns, which `probes/word_rhythm.py` streams already tested (woven controls: a word tells much more about the word two on than about its neighbour; the Voynich not). A test by the strength of the joint alone cannot see them: inside and between pairs the joints differ in kind, not in strength (tried and dropped, its Hakka check failed). Not covered: pairs across unreliable spaces.  

## The joint rule changes from page to page: a page key or habit (2026-12-28, night shift)  
Idea (left open under "The first sign of a word is only a joint"): each page has its own setting (a ring turned anew, a page key), so the table "ending → first sign of the next word" differs between pages.  
Test: `probes/page_joint.py` (+ .out). Bits the ending tells about the next first sign inside each page, weighted by its joints, against the same joints kept whole and dealt among the pages of the hand (page sizes kept). Checks in Latin pages of 300 words, first letter shifted by the last plain letter before: one key for the book 1,015 against 887 dealt (the topics change from page to page), a new key on every page 1,176 against 743; Latin as written 588 against 569.  
Result: Currier A 663 against 723 dealt (all 50 deals as high), B 461 against 465 (44 of 50). Below chance: the page habits spread by the dealing, nothing of a rule of its own.  
Weakened: a joint rule or key that changes from page to page. The same table of ending → next start holds on every page; only how often each ending and start are used changes (the page lean).  

## o as Alberti's index: the sign after o sets the ring anew (2026-12-28, night shift)  
Idea (open since "one gap = one letter"): as on Alberti's disk, o 󿐔 is a signal and the sign right after it gives the new setting of the ring for the rest of the word (ol 󿐔󿐚, ok 󿐔󿐢, ot 󿐔󿐣 …).  
Test: `probes/page_turn.py alberti` → page_turn_alberti.out. For every indicator, the turn that makes the ring signs after o + indicator most like the same places in words without o.  
- Check: the same words with the rest really turned by the indicator's ring place. The test finds each planted turn (B: l 1, d 2, k 4, t 7; r and p one place off; A the same plus its own offset).  
- Voynich B: no turn after l, d, k, t; r −1 and p +1 with small gains (0.71→0.75, 0.76→0.82).  
- Voynich A: one and the same small turn (+1) after l, r, p and t, k +4. A turn of +1 for every indicator is no key: the words after o end in -y 󿐗 more often than words without o end in -n 󿐁, and n → y is one place on the ring.  

Weakened: o as an index whose next sign resets the ring, with a step by ring place or by any table (every indicator would need its own turn).  

## The fixed word pairs as Chinese two-character terms (2026-12-28, night shift)  
Idea (open point of theories/expected_pairs.md): the Voynich's own fixed neighbour pairs are two-character terms of medicine, so read through a dialect they should land on real compounds.  
Test: `probes/page_reading.py pairs` → page_reading_pairs.out. Neighbouring words of one syllable each, seen 6+ times and 5+ times above chance. For each variety, the character pairs of 黃帝內經 + 傷寒論 + 本草 that its key writes that way, commonest first. Beside them, as luck, pairs of the same kind that stand at chance.  
Eyeballed, core varieties only:  
- Fixed pairs: shedy qokedy 󿐊󿐏󿐆󿐉󿐗 󿐝󿐔󿐢󿐆󿐉󿐗 → Wu 身中 (4); qokedy qokedy → Wu/Tang 蒸蒸 (3); shey qokain 󿐊󿐏󿐆󿐗 󿐝󿐔󿐢󿐐󿐀󿐁 → Tang 守關 (2); qokar shedy 󿐝󿐔󿐢󿐐󿐃 󿐊󿐏󿐆󿐉󿐗 → Min 皆酸 2, 蛇床 1 (the herb 蛇床子); s aiin / or aiin → Cantonese 使人 於人, Hakka 濈然 以然; ol kaiin → Min 一言.  
- Luck pairs read just as well or better: ol or 󿐔󿐚 󿐔󿐃 → Tang 藥食 31, 欲食 18; Min 熱而 46, 入於 104; shedy ol → Wu 三一; Hakka 亦有, 若有.  
- Most fixed pairs are split words (s aiin, or aiin) or a word said twice (qokedy qokedy, chol chol), and most land on no character pair at all.  

Weakened: the fixed pairs as medical compounds under any of the core keys; they find no more sense than pairs at chance. The one herb, 蛇床 (Min, once), is luck until it recurs.  

## The Voynich as a Turkic harmony language such as Old Uyghur (2026-12-29, night shift, user's choice)  
Idea: the text is the Turkic language of the Uyghur clerks, not Chinese. Suffixes stacked on a root would give the fixed endings; vowel harmony would choose the front mark (qo-, o-, y-) by the vowels of the body.  
Test: `probes/table_coordinates.py turkic` → table_coordinates_turkic.out. Modern Turkish stands in for Old Uyghur (no Old Uyghur text downloaded yet).  

| different word ends that cover 95 % of the running words | last unit | last 2 | last 3 |  
|---|---|---|---|  
| Voynich (aiin, ch … one unit) | 9 | 55 | 430 |  
| Latin | 10 | 60 | 300 |  
| Japanese romaji | 6 | 59 | 324 |  
| Basque | 10 | 85 | 568 |  
| Finnish (harmony) | 9 | 98 | 579 |  
| Turkish (harmony) | 18 | 190 | 1056 |  

- The Voynich has as few word ends as Latin or Japanese, and three to four times fewer than Turkish. Stacked suffixes (-lar, -nda, -dan, -nin …) make many more ends.  
- Front mark against the first vowel sign of the body (observed / expected): qo- a 1.03, e 1.23, o 0.52; o- a 1.04, e 0.95, o 0.57; y- a 0.81, e 1.32, o 1.02. qo- and o- go with the same vowels and both shun o (no o o in a row). Only y- leans a little to e. Harmony would split the marks into a back-vowel and a front-vowel set.  
- Known before: a harmony language ties a word's start to its end more than any other text, and the Voynich ties them least (theories/table_coordinates.md).  

Weakened: the Voynich as a plain spelling of a Turkic harmony language. Not covered: Old Uyghur itself rather than Turkish; a Turkic text written by syllables with a Chinese-like code.  


## Final -l/-r as the Uyghur final vowel (2026-12-29, user's choice "Look by eye")  
Idea: Chinese written in Uyghur letters ends in w (o/u) in 23 % of words and never in l; the Voynich ends in -l 󿐚 / -r 󿐃 in about 30 % and almost never in o 󿐔. So -l/-r might be the final vowel.  
Test: probes/uyghur_sutra_page.py eye → uyghur_sutra_page_eye.out. Each Voynich word is spelt in Uyghur letters (qo- = 'w, o = w, a = ', y/e/i = y, ch = c, sh = s, d = t, -dy = nk, -iin = n) and split into attested syllable spellings (859 characters + the typed sutras). Lines are from f1r, f58r, f103r and f89v1, once with -l/-r = w and once as written.  
- More words spell into real syllables with -l/-r = w (127 of 236 against 83). That only says many Chinese syllables end in o/u.  
- Read by eye there is no phrase anywhere, for example:  
  - f58r.5 qor dchair am otar otar char ar al char ar 󿐝󿐔󿐃 󿐉󿐌󿐏󿐐󿐀󿐃 󿐐󿐄 󿐔󿐣󿐐󿐃 󿐔󿐣󿐐󿐃 󿐌󿐏󿐐󿐃 󿐐󿐃 󿐐󿐚 󿐌󿐏󿐐󿐃 󿐐󿐃 → 於 □ □ □ □ 草 遠 遠 草 遠  
  - f89v1.7 qokey daiin cheey ctho … → 遠義 檀 持於 當 □ 遠無 是遠 世 無 種  
- The Voynich's repeated short words (ar, al, or, ol) all become the same syllable 'w / ww, so a line turns into one syllable over and over.  

Weakened: final -l/-r as the Uyghur vowel ending, with this sign key.  
Other sign keys, same pages, by eye (user's choice "Other sign keys by eye"): o 󿐔 = aleph and a 󿐐 = w swapped (qo- = q'), d 󿐉 = n, and both together. Words that split into attested syllables: 83 as written, 90, 88, 92 of 236. No phrase in any of them, for example:  
- f1r.2 with o/a swapped: 三遺 月 □ □ □ 持倫 說 □ □ □ 倫  
- f89v1.7 with o/a swapped and d = n: 化義 奴 持於 大 □ □ 是發 世 □ □ □  
The fitted key also leaves Uyghur letters in the middle of the pack (theories/uyghur.md). Weakened: a simple sign-to-letter key into Uyghur letters.  

## The word link as first sounds changed in speech, as in Fuzhou Min (2026-12-30, user's choice)  
Idea: the ending of a syllable changes the next first sound inside a phrase and leaves it alone after a pause.  
Test: `probes/word_edges.py chinese liaison`, `probes/liaison_classes.py`. The strength fits (230 millibits against 239 in B), but with the line start as the plain form three kinds of ending hold only 56 % (A) and 72 % (B) of the link, about luck, against 90 % in Fuzhou itself.  
With the line-start marks d, s, t, y taken off it is 49 % and 65 %, no better than luck.  
Weakened; details and what stays: theories/fuzhou_first_sounds.md.  

## shey qokain 󿐊󿐏󿐆󿐗 󿐝󿐔󿐢󿐐󿐀󿐁 = 水灌 "pour water" in the baths (2026-12-30, user's choice "in all baths")  
Read by eye on all 42 lines: nothing fixed before or after it, no word for body, head, cold, hot or wash that comes back; chedy-type words attract qokain about as much (33 against 17.5 expected, water words 40 against 20.3).  
Weakened; the lines are in theories/f75r_page.md.  

## Paragraph opener p 󿐡 as a Chinese word (2026-12-30, user's choices "Paragraph openers", "Openers in pol")  
凡 "every" / 本 "this": p never stands before qo- 󿐝󿐔 (0 of 331, 16 % expected). pol 󿐡󿐔󿐚 as 佛, 不, 復, 服, 發: 71 of 89 uses open a paragraph and 8 stand outside first lines; such words are 4 to 7 % of a Chinese medical text and mostly in mid-sentence. No phrase after pol.  
Weakened; theories/paragraph_openers.md, list in paragraph_openers_list.md.  

## qokedy 󿐝󿐔󿐢󿐆󿐉󿐗 in runs as a doubled Chinese word such as 蒸蒸 "steaming" (2026-12-30, user's choice "Repeated qokedy")  
Counted as alike: the k/t + e + (d)y words whatever stands in front (qokedy, okeedy, lkeedy … one kind; qokeey, okey … another).  
- Runs of three or more: 27, 0.8 per 1000 words; with the words of each line stirred 15.5 on average, 23 at most in 200 rounds. Seven runs have four or five: f75r.13, f75r.38, f31r.10, f76r.52, f84v.8, f104v.44, f111v.9.  
- Chinese, three syllables in a row with the same first sound and the same ending: 0 to 1.05 per 1000 by dialect and book, but these are different words side by side (氣有餘也, 桂枝加芍). Four or more in the medical books: none in Hakka, Cantonese and Tang, 2 in Wu, 13 in Min (six of them 桂枝加厚 / 桂枝加桂).  
- Real doubling comes in twos: 翕翕 5, 蒸蒸 3, 漐漐 3 (傷寒論), 冥冥 11, 洒洒 7 (黃帝內經). The same word three times is an outcry in the novel (好好好) or a row of numbers (三三三).  
So runs of four and five fit no Chinese medical prose in any of the five dialects, and one word family alone gives as many runs of three as all syllables of Chinese together. Best place for the idea: pairs, as in 蒸蒸發熱 "steaming, fever breaks out".  
Weakened: qokedy as a word of its own meaning in plain prose. A spell or a table of forms would still allow it.  

## ol 󿐔󿐚 as the number 一 "one", and qokar shy qokar shor 󿐝󿐔󿐢󿐐󿐃 󿐊󿐏󿐗 󿐝󿐔󿐢󿐐󿐃 󿐊󿐏󿐔󿐃 as 乍數乍疏 (2026-12-30, user's choice)  
一: no other numbers stand before the same words, the neighbours are not those of 一升 or 一名, and before kaiin ol takes the place of a front mark (o, y, l). 乍數乍疏: one place, no 脈 "pulse" or 死 near it.  
Weakened; theories/parallel_frames.md. ol = 一 revives if its following words also turn up after a small set of other words (二 三 五).  

## Water frame shedy/shey + qok- + chckhy 󿐌󿐏󿐌󿐢󿐏󿐗 as the recipe formula 水 … 煮 … 去滓 (2026-12-30, user's choice)  
The frame itself is real (20 lines, chance 3.5). As a recipe formula it fails: 去 in 傷寒論 is followed by 滓 or 皮 in two thirds of all cases, chckhy by no family in more than 6 %. The Voynich as a whole has few fixed runs (×2.2 over chance, 傷寒論 ×9).  
Weakened; theories/water_frame.md, theories/fixed_frames.md. Revives if chckhy has another meaning in third place, or with the varied 去 of 本草 (去三蟲, 去惡, 去邪).  

## chckhy as the 去 of 本草, and refrains as page topics (2026-12-30)  
Idea: what follows chckhy is as varied as what 去 removes in 本草 (worms, spots, cold, evil), and a line part repeated on one page names its topic.  
- 12 of 52 去 in 本草 are 去三蟲; nothing after chckhy comes near that share, and 三, 邪, 水, 惡 sound no more present there than elsewhere (×1.0 to ×1.2).  
- Pages repeat three-word runs 4 times (stirred 1.4, at most 5), two-word runs 11 times (stirred 9.1).  
Weakened, both. Details: returning_word.md.  

## ol, or, ar, al, aiin as a list word before each item (2026-12-30)  
Idea: the small word that returns before a new word is a list word, as in 以享以祀.  
- Read by eye, 43 places: no fixed partner, and the words between are often small pieces themselves (ar al ar s, or aiin or o).  
Weakened. Lines and exceptions: returning_word.md.  

## chckhy = 去 or 氣 in the baths, by context (2026-12-30)  
Idea: chckhy is one Chinese word with kʰ: 去, 氣, 起 or 器.  
- chcthy, the same word with t for k, has the same neighbours and follows -n words just as often (41 % each, 14 % for any word). None of the four words has a t twin.  
- chckhy closes a line once in 113 places, against 去 at the end of a phrase.  
Weakened, all four. Details: f80r_page.md.  

## k/t is no sound of the word; "qokain … ol" as a phrase; qokain follows flowing water (2026-12-30)  
- k or t: the line and page pull by about two points in a hundred (59.6 % same sign in a line, 57.4 % dealt again). Most of the choice is free, as with two real sounds.  
- qokain … ol at the line end: every short word stands there where the paragraph goes on (1–2 signs: 4 % at a paragraph end, 5–6 signs 22 %). ol fills the line.  
- qokain is as common on pages with pools (2.8 %) as with led water (3.1 %).  
Weakened, all three. Details: pour_word_pages.md.  

## -ain and -aiin as two rimes or as tone marks (2026-12-30)  
User's idea ian / yan / yuan or tone markers. The whole page leans to one of the two, in different words at once (correlation +0.72 over 62 pages of Currier B). Chinese texts cut into such pages give about 0, highest +0.32, for ian against uan and for tones alike. Weakened, both; but k/t, ch/sh, qo/o, l/r and e/ee lean by page just as much, so this does not single out the strokes. Tone change by the neighbouring word: 0.004 bits against 0.142 for the page, weakened too.  
With it falls the lead "qokaiin only where water is led", though qokain and qokaiin together are still 5.8 % there against 3.6 % on pool pages. Details: ain_aiin.md.  

## Rare words as two syllables written together (2026-12-30)  
Fits by the word counts, but 40 % cut in two against 74 to 95 % in Chinese written so, and the parts have no fixed order. Weakened as the whole explanation. Details: joined_syllables.md.  

## Bath labels: otol- where water comes out, ok- beside women, darol = 落 (2026-12-30)  
Dealt again inside their pages, such patterns come up by chance in 47 to 61 of 100 deals. d- at water stays (0.03), dar- only as part of it. Details: bath_labels.md.  

## d- as a word for water; a key of its own for each sheet (2026-12-30)  
d- is as common on labels of stars, plants, jars and rosettes (9 to 12 %), it only avoids women: label_starts.md. Words that differ in one sign do not take each other's place from sheet to sheet, except perhaps al/ol and ar/or: page_habit.md.  

## ol = 浴 "bathe" (2026-12-30)  
ol is common in the baths because the baths write ol where the stars write al, ar, or: all four together 51 in 1,000 there, 43 in the stars, 57 in the rest of Currier B. qol gathers there because all o- words take q- more often in the baths. Details: small_word_al_ol.md.  

## al, ar, ol, or = 之, 而, 也, 者 in one spelling (2026-12-31)  
As common as in the medical classics, but they stand side by side as often as chance or more (1.05 to 1.68), Chinese ones hardly ever (0.13 to 0.17). 之 and 者 do not fit by sound either. Left: ol, or alone as 而 or 也; al, ar mostly tails of the word before. Details: small_word_al_ol.md.  

## ol, or = 也 (2026-12-31)  
也 closes a paragraph twelve times as often as chance, ol and or once in 476 paragraphs (12 expected). A joining word such as 而 stays possible. Details: small_word_al_ol.md.  

## ol, or = 而 (2026-12-31)  
而 has the same kinds of words on both sides, more than any character as common; ol and or do not. "shey ol shey" is no more frequent than the same word around any other word of the baths. Details: small_word_al_ol.md.  

## -edy as -ung, -ong; sol = 水; olk- words as bath words (2026-12-31)  
- -edy has not the first sounds of -ung or -ong in Hakka and Cantonese (+0.06 to +0.28 in the medical books). -edy as the -ang/-eng of 行 生 更 is weakened too: +0.90 with the novel 西遊記 in the counts (hero 行者), +0.54 (chance 0.15) without it. Details: ang_gap.md.  
- sol is mostly ol with the s- of the line start. olkain and olkeedy are lkain and lkeedy of the star pages with an o. Details: original_order.md.  
- -eedy as -ung (2026-12-31): the likeness comes from 中 alone (+0.50 → -0.01 without it). -edy as Min -ong: only Zhangzhou 1604 and Fuzhou agree, Amoy and Quanzhou do not, and it is twice too common. Details: ang_gap.md.  

## The f66r column as a key or index to the f57v rings (2026-12-31)  
Weakened: no common order (12 % of stirred orders as good), no word with the same sign in both places (1 of 8, chance 0.4), near matches as on any page. What stays: saly 󿐊󿐐󿐚󿐗, the sign @172 󿑀 after c 󿐌, the loose x 󿐜. Details: f57v_f66r_link.md.  

## @169 in the f66r column (2026-12-31)  
Weakened: ZL alone reads it; on the scan it is probably a worn o 󿐔. With it the pair "f @169" weakens. Details: f57v_f66r_link.md.  

## -r as old -t and -l as old -k, two separate stops (2026-12-31, night shift)  
Test and numbers: dunhuang.md → New idea. The size fits (-l + -r 21.6 % of syllables, stops 15 to 21 % in the medical books) and the vowels lean the right way (+0.2), but the next word chooses between l 󿐚 and r 󿐃 (r before a-, l before k-), and neither follows e 󿐆.  
Revives if: the choice by the next word turns out to be limited to the small words al ar ol or. Checked the same day: it is not, all longer words do it too (small_word_al_ol.md), so the idea stays weakened.  
Not weakened: -l and -r as one merged stop.  

## -dy 󿐉󿐗 as "of" 底 / 之 (user's idea, 2026-12-31)  
In Currier B a quarter of all words end in -dy, 之 is at most 3 % of the characters. In Currier A the number is nearer (6.6 %) and it does look like a suffix (cho, chody), but it goes to the line end (22 %, alone 39 %; the same words bare 9 %), where "of" should be rare. Not tested: -dy as a noun ending 兒 or 子, or as a sign that only fills the line. Table: theories/dy_suffix.md.  

## Chinese words of two syllables written as two Voynich words (2026-12-31)  
Weakened: beyond the joining rules 10 bound pairs (0.2 % of the joints), Chinese by ear judged the same way 376 (12.6 %). Loose spelling does not change it. Left: shey qokain. Details: expected_pairs.md.  

## Chinese two-syllable words inside one Voynich word (2026-12-31)  
Weakened for words cut after l, r, y: 1 bound pair beyond the joining rules against 8 to 31 among neighbouring syllables of three Chinese books. Details: expected_pairs.md.  

## One Voynich word = one syllable, spelled freely (2026-12-31)  
Weakened: with up to twelve spellings per syllable, Chinese, Latin and Bavarian syllables keep 10 to 47 bound pairs, and only 25 to 59 % of their different words occur once (Voynich 10 and 68 %). No other cut inside the word gives halves that bind. Details: expected_pairs.md.  

## Word endings as weights in the recipes (2026-12-31, probes/weight_ring.py endings)  
- The endings -l -r -m -aiin read as 2 4 8 32: no falling order, no steady sums, half the words without a weight. What stays: the ring row holds these four endings side by side (f57v_dial.md).  
- The 15 side words of f66r as a key for the signs beside them (2026-12-31, f57v_f66r_link.md): 15 words for only 10 different signs, y would be rary, qor and fary at once.  
- Sounds of the signs from the joints of the Chinese spells (2026-12-31, linked_syllables.md): the search does not even find the hidden sounds of a spell; no key from it.  
- Exchanged words as one word in several spellings, as in the Chinese spells (2026-12-31, linked_syllables.md): in the same frame Voynich words share the start twice as often as chance, but the joining rules alone give that. The joining itself still matches the spells.  
- Foreign words in Chinese syllables with one piece per written word, as in the spells (2027-01-01, linked_syllables.md): the spells have 12 to 36 fixed pairs, Voynich stretches of the same size 0 or 1; their link stops after each short group, the Voynich link runs through the line. Left: very free spelling, or foreign words that hardly return.  
- Spells as the model of the Voynich, now with 8,545 spells of the canon (2027-01-01, linked_syllables.md): their link sits inside double sounds (Tang 256) and is gone at the gap between words (16), where the Voynich has its own (111 and 185); 177 to 327 fixed pairs against 10 to 13.  
- Filler sounds of a song written between the words (2027-01-01, linked_syllables.md): in the old songs 公莫舞 and 晚芝 they are ready phrases (令吾 23 times), no link (-49 to 9 against 123 and 225) and 16 to 18 returning pairs against 0. Only 687 characters.  
- Free spelling as the reason for the missing pairs, also 'four spellings a syllable' (2027-01-01, linked_syllables.md): spellings picked by chance leave the share of equal joints as it is, 1.9 to 2.1 times chance in two Chinese books with 1 to 8 spellings; the Voynich has 1.21. Left: a text with little order between its words by nature.  
- Exchangeable signs as the spelling rule, endings included (2027-01-01, linked_syllables.md): every joining of the 24 commonest signs tried on half the leaves; the planted ones in Chinese are found, in the Voynich none brings order back (1.24 → 1.28 times chance, Chinese 1.8 to 2.0). Left: signs that change only beside certain others.  
- A Chinese text with few returning pairs by nature (2027-01-01, linked_syllables.md): Tang poems come nearest, 56 fixed pairs against 0 to 5; spells, sutras, novels, herb book, star song are further off.  
