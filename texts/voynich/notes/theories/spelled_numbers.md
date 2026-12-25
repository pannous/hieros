# Low-entropy words as spelled-out numbers (user's idea, 2026-12-25)  
Idea (user): "21, 22, 23, 24, spelled out". Number words are built from a few pieces that combine freely (one stem, changing endings). German even puts the unit first: ein-und-zwanzig.  

## Measured (probes/spelled_numbers.py, same method as probes/entropy_languages.py)  
| text | h2 | word length | distinct words | start-end dependence |  
|---|---|---|---|---|  
| Voynich EVA | 2.19 | 5.0 | 21.1 % | 0.11 |  
| Latin prose (Caesar) | 3.31 | 6.3 | 27.1 % | 0.27 |  
| Italian 1–9,999 as one word, small numbers commoner (1/n) | 2.07 | 13.3 | 17.8 % | 0.08 |  
| English, same | 2.06 | 14.7 | 17.9 % | 0.06 |  
| German, same | 2.09 | 17.1 | 18.1 % | 0.28 |  
| Latin numbers 1–100 (separate words) | 1.95 | 6.4 | 0.2 % | 0.58 |  

- Spelled-out numbers match the Voynich on three measures that no prose language matches:  
  - the low h2 (about 2 bits, against 3–4 for prose);  
  - the share of distinct words (about 18 % against 21 %);  
  - the near-independence of a word's start and end (0.06–0.08 against 0.11; Latin prose 0.27).  
- What does not fit is word length: 13–17 letters against 5 signs.  
  - This would fit if one Voynich sign stood for one syllable: centoventotto = cen-to-ven-tot-to, 5 syllables.  
  - It would also fit if each word were an abbreviated number.  
- Numbers only up to 100 have far too few distinct words (under 1 %). Latin writes its compound numbers as separate words (viginti unus), which ties the start of each number word to its end (0.58). So Italian, English or German style one-word numbers fit, and Latin style does not.  
- Open:  
  - The user's earlier objection still holds for digit numerals (codebook test, probes/word_numbers.py). It does not hold for spelled-out numbers.  
  - Any low-entropy, compositional word stock might match the same way, for example a nomenclature or degree-and-minute tables. Before this counts as evidence, other compositional lists should be measured as a control.  

## Vocabulary size (user's question)  
- The Voynich text (ZL) has 39,018 words, 8,247 different, 5,746 of them seen only once (70 % of the types).  
- 38,000 Italian numbers between 1 and 9,999 (small ones commoner) give 5,969 different words, 2,730 seen once (46 %).  
- So the size of the vocabulary fits. The Voynich has more one-off words, as if its numbers ran higher or some words were not numbers.  
- What a text with 5,000–8,000 different spelled numbers could be:  
  - tables written out in words: days, degrees and minutes, years;  
  - number values of names (the onomancy lead);  
  - a code list where each number word stands for a word;  
  - a "wordy cipher" built from word tables. Trithemius' Polygraphia (1508) turns each letter into a whole word taken from tables, so the cipher reads like a prayer. That is a century later, but the same kind of thing.  

## Traditions of reciting numbers (checked against web sources, 2026-12-25)  
- **Cisiojanus** (Latin and German):  
  - A calendar verse with one syllable per day, two hexameters per month. Probably composed around Cologne/Aachen in the 12th c.; the oldest copies date from about 1200. From the late 14th c. it was used to date documents in Silesia, Saxony, Bohemia and Poland, and it was printed into the 16th c. ([de.wikipedia](https://de.wikipedia.org/wiki/Cisiojanus), [Grotefend](https://bilder.manuscripta-mediaevalia.de/gaeste/grotefend/g_c.htm)).  
  - German versions near the Voynich's date: the Monk of Salzburg (late 14th c., "Besniten wirdigleichen"); Oswald von Wolkenstein (d. 1445); Konrad Dankrotzheim's Heiliges Namenbuch (1435, without one syllable per day).  
  - An illustrated Latin Cisiojanus is in a Speculum humanae salvationis of about 1430 (Copenhagen GKS 79).  
  - Each syllable stands for a feast, not a number. Its h2 is Latin-like (see weakened_ideas.md).  
- **Counting of the Omer:** every evening for 49 days, "Today is N days, which are W weeks and D days of (Sephardic: to) the Omer".  
- **Vedic number litanies** (Taittiriya Samhita, book 7 = horse sacrifice) ([text](https://sanskritdocuments.org/doc_veda/taittirIyasamhitA.itx)):  
  - 7.2.11 "ekasmai svāhā, dvābhyāṃ svāhā …" counts up to "śatāya svāhā" (100);  
  - 7.2.12-13 count the odd and the even numbers;  
  - 7.2.20 names the powers of ten from śata to parārdha (10^12). TS 4.4.11 has the same series in the fire-altar rite.  
- **Numbers written as words:**  
  - Sanskrit bhūtasaṃkhyā (from about the 3rd-4th c.; "moon" = 1, "eyes" = 2).  
  - Katapayadi (first secure date Haridatta 683, Kerala) ([Wikipedia](https://en.wikipedia.org/wiki/Katapayadi_system)).  
  - Hebrew chronograms (al-Ḥarizi 1205).  
  - Latin chronograms: the earliest reliable one is a Paris bell of 1371; claims of about 1210 are doubtful ([Chrisomalis](https://www.researchgate.net/publication/354068501_Numerals_as_Letters_Ludic_Language_in_Chronographic_Writing)).  
- **Bede, De temporum ratione ch. 1** (c. 725): spoken and finger counting up to 9,999, copied everywhere ([Thayer](https://penelope.uchicago.edu/Thayer/E/Journals/CJ/23/8/De_Loquela_Digitorum*.html)).  
- **Vernacular algorisms** that write numbers out in words: the Old Norse Algorismus, the Middle English Crafte of Nombrynge ([archive.org](https://archive.org/details/earliestarithmet00alexrich)).  
- **Counted prayers:** the 150 Aves of the rosary, the 33×3 tasbih. These count repetitions; the numbers are not spoken.  
- **Masoretic counts:**  
  - The "soferim = counters" pun and the middle letter of the Torah: Kiddushin 30a.  
  - The notes at the end of each book give verse totals and the middle verse. Word and letter totals come from Tractate Soferim and later lists, and they do not agree with the text.  
- **Alexander de Villa Dei, Carmen de algorismo:** about 1200-1203 (Beaujouan), not 1240.  

## Splitting the number words where numbers are added (user: then word length is no problem)  
- Cutting each number at its additions gives the right word length, 6-8 letters. Examples: cento | vent | otto, mille | novecento | novanta | nove.  
- But the vocabulary collapses: only about 50 pieces remain, 0.1-0.2 % distinct words against the Voynich's 21 %. The start-end dependence also rises (0.33-0.57).  
- Uncut numbers match the vocabulary, cut numbers match the word length; no version matches both. That leaves one sign = one syllable (uncut words, written short) as the version that could fit.  
- The Cisiojanus does not help: its h2 is Latin-like (3.19), see weakened_ideas.md.  

## Written with syllable signs, spaces at random (2026-12-25, probes/spelled_numbers.py)  
Signs: one per syllable, or one for the onset and one for the rest of the syllable ("onset + rest"). Spaces: at the number boundaries, or (the user's suggestion: syllables attach to words somewhat at random) after any sign, with the chance that gives the Voynich word length.  

| text | signs | h1 | h2 | word length | distinct | start-end |  
|---|---|---|---|---|---|---|  
| Voynich EVA | 15 above 1 % | 3.88 | 2.19 | 5.0 | 21 % | 0.11 |  
| Italian numbers, onset + rest, random spaces | 40 | 4.37 | 2.52 | 5.0 | 27 % | 0.12 |  
| English numbers, same | 43 | 4.46 | 2.55 | 5.0 | 27 % | 0.14 |  
| German numbers, same | 42 | 4.65 | 2.62 | 5.0 | 27 % | 0.17 |  
| Italian numbers, one sign per syllable, spaces at numbers | 60 | 5.06 | 1.77 | 5.6 | 18 % | 0.07 |  
| Latin prose letters, random spaces | 23 | 3.98 | 3.57 | 5.0 | 51 % | 0.21 |  
| Latin prose, one sign per syllable | 1,125 | 6.60 | 4.06 | 2.7 | 27 % | 0.75 |  

- Number text in onset + rest signs, with random spaces, comes close to the Voynich on word length, distinct words and start-end dependence, and fairly close on h2.  
- Latin prose treated the same way does not: it has twice as many distinct words, a high h2, and hundreds of syllable signs. So the closeness comes from the number content, not from the writing system or the spacing.  
- What is still off: about 40 signs against the Voynich's 15-18 common ones, so h1 is too high by about 0.5 bits.  
  - Fewer signs would follow if the scribe wrote sounds rather than syllable halves, or merged similar syllables (as in sloppy dialect spelling).  
  - The rest of the plan: try a number vocabulary with fewer pieces, and other compositional lists as controls.  

## Hebrew and Arabic spelled-out numbers (user, "just for funsies", 2026-12-25)  
Written in their own scripts without vowel marks, 1-9,999, small numbers commoner. Hebrew 21 = עשרים ואחד (tens and-unit); Arabic 21 = واحد وعشرون (unit and-tens, like German).  

| text | signs | h1 | h2 | word length | distinct | start-end |  
|---|---|---|---|---|---|---|  
| Voynich EVA | 15-18 common | 3.88 | 2.19 | 5.0 | 21 % | 0.11 |  
| Hebrew numbers, random spaces | 17 | 3.77 | 2.58 | 4.9 | 26 % | 0.11 |  
| Arabic numbers, random spaces | 21 | 3.98 | 2.51 | 5.0 | 27 % | 0.12 |  
| Hebrew numbers, one word per number | 17 | 3.85 | 1.93 | 12.4 | 24 % | 0.12 |  
| Arabic numbers, one word per number | 21 | 4.09 | 1.78 | 12.7 | 24 % | 0.41 |  
| Hebrew numbers, as written | 17 | 3.76 | 1.80 | 4.6 | 0.2 % | 0.56 |  
| Italian numbers, onset + rest signs, random spaces | 40 | 4.37 | 2.52 | 5.0 | 27 % | 0.12 |  

- The consonant script solves the problem of too many signs. Hebrew numbers with spaces at random match the Voynich on the number of signs, h1, word length and start-end dependence, and come near on distinct words.  
- Only h2 is too high (2.5-2.6 against 2.19). Random spaces are themselves unpredictable, whereas Voynich spaces follow the signs (after -y, -n, -l, -r …). A spacing rule tied to the letters would lower h2; this is the next thing to try.  
- Caveat: these are synthetic texts with choices made by us (1/n number weights, the spacing chance). The Latin prose controls with the same treatment stay far off (h2 3.57, 51 % distinct words).  

## Whole-corpus compression (user's question: are the 10 bits per word real?)  
First 150,000 characters of each text, compressed with xz -9e and bzip2 -9, the better result counted:  

| text | word-frequency entropy | compressed, bits per word | bits per character |  
|---|---|---|---|  
| Voynich EVA | 10.2 | 13.6 | 2.31 |  
| Latin prose (Caesar) | 11.0 | 16.2 | 2.25 |  
| Italian numbers (one word per number) | 9.0 | 11.9 | 0.83 |  
| Hebrew numbers (as written) | 5.4 | 4.7 | 0.82 |  

- The "10 bits per word" is only the word-frequency entropy, with every word counted on its own. Real compressors also pay for storing the vocabulary, so on a text this short they give more bits per word than that; they are not a better estimate of the content.  
- Per character, the Voynich compresses almost exactly like Latin prose (2.31 against 2.25 bits), and our number texts almost three times better (0.82-0.83).  
- Correction (user's objection): the per-character figure misleads, because number words are long. Per word, the number texts carry 11-12 bits, near the Voynich's 13.6 and below Latin's 16.2.  
  - The drawn numbers themselves hold 9.2 bits each.  
  - Written one sign per syllable, the same Italian numbers give 1.70 bits per sign (Voynich 2.31) and 11.2 bits per word.  
  - So numbers do not fall short in information. Numbers that encode content (codes for words or names, drawn from a larger and richer range) would come even closer to prose.  
- Remaining difference: the Voynich still has somewhat more information per sign than our syllable-sign numbers.  

## Random spaces fail the junction test (probes/junction_spacing.py)  
- With spaces at random, the last sign before a space tells far too much about the first sign after it: 1.5-1.7 bits for the number texts, against 0.18 for the Voynich.  
- Voynich spaces are mostly real word boundaries; roughly one in three false would explain the 0.18 (calibrated on Latin).  
- So the random-spaces rows above are too generous. The number model needs spaces at its own boundaries, plus about a third false cuts.  

## Hebrew route: false cuts and letter numerals (2026-12-25)  
- One word per Hebrew number (vowelless) plus false cuts at 0.10 per letter: 17 signs, h1 3.79, h2 2.34, word length 5.8, 17 % distinct, start-end 0.12-0.15. That is close on five measures.  
  - But the junction information is +1.23 bits against the Voynich's 0.18. Even 0.05 cuts per letter give +0.94.  
  - Hebrew number words are predictable letter by letter, so every cut inside one makes the next word guessable. A Voynich word must be a whole unit, predictable inside and nearly independent of its neighbours.  
- Hebrew numbers with their own breaks: junction already +0.55 (pieces like "שלוש מאות", the joined ו), with 0.1 % distinct words.  
- Hebrew letter numerals (תשצט = 799, טו/טז for 15/16), 1-9,999: h2 2.5-2.7, start-end 0.01-0.03, words of 2.7-5.1 letters. Too random inside the word, too independent, no match.  
- What would fit: each Voynich word = one whole number (or other unit) written compactly in about 5 signs. Hebrew spelled out is 12 letters per number, and Italian in syllable signs gets to 5.6 but needs 60 signs.  

## The numerals derived from the word structure (2026-12-25)  

Question: if each Voynich word is one number and each slot of the word grammar one decimal place, what do the slots look like? (probes/numeral_slots.py, .out)  

- 76 % of the running-text words fit an 8-slot grammar: prefix, bench, gallows, bench, e-run, o/a, final, y.  
- A decimal place needs about 9 fillers plus "empty" for zero. Only two slots come close:  
  - prefix: 7 fillers (o 31 %, qo 28 %, d 17 %, y 9 %, l 7 %, s 6 %, r 2 %), empty in 38 % of words;  
  - final: 8 fillers above 1 % (d 27, l 24, r 19, iin 15, in 6, s, m, ir), empty in 28 %.  
  - Gallows 6 (k 52 %, t 30 %, then p, cth, ckh, f).  
  - Benches, e-run, o/a and y have only 1-3 fillers each, so they are not digits. They could be binary flags or markers.  
- No Benford curve: the prefix is fairly flat, and the gallows are dominated by k and t.  
- Digits should be independent. The slots are not:  
  - start block (prefix, bench, gallows): MI 0.21-0.39 bits;  
  - end block (e-run, o/a, final, y): o/a-final 0.68, final-y 0.56;  
  - between the blocks only 0.07-0.09.  
- Reading: a word = two nearly independent "digits", a start block and an end block, each with internal spelling rules.  
  - That is a grid of about 7-8 × 8-10 common values, plus variety in the middle.  
  - It fits the older "table coordinates" fact better than a place-value number.  
- Spelled-out numbers would show their dependence inside each number word as well, so this does not rule them out. A plain digit-per-slot numeral system is weakened.  

## Benford on syllables, both directions (2026-12-25)  

User's idea: one syllable = one digit word ("vier und zwanzig"). Then the leading syllable of a number should follow Benford, and the later syllables should be flatter.  
- Method (probes/numeral_slots.py, benford_syllables): numbers 1-9,999 are drawn log-uniformly, so their leading digits follow Benford exactly, spelled as one word and cut into syllables. A second set adds false spaces (one space in three). The Voynich is cut into onset+vowel+coda chunks. The sign-to-digit map stays unknown: only the ranked shares are compared.  
- German numbers, left to right: leading e(in) 26 %, zwei 16 %, drei 13 %, vier 11 %, fünf 9 %. That is Benford, 0.12 off.  
  - Right to left, the place word leads: -zig 51 %, zehn 10 %, -ßig 9 %.  
  - False spaces hardly change this.  
- Italian numbers: the leading syllables are flat (du 14 %, cinq, mil, u, cen 8 % each). Digit 1 has many spellings (uno, dieci, cento, mille), so Benford disappears at the syllable level. So the test only works for a language whose digit words keep one form.  
- Voynich: left to right, leading o 26 %, qo 24 %, y 7 %, che 5 %, ol 4 %, cho 4 %. The top two match German's 26/16, but the drop afterwards is faster.  
  - Right to left, leading -dy 27 %, then a flat tail of 2-3 % syllables (keey, kaiin, ky, kain, daiin, kal, kar). This is like German's "-zig" (51 %), but weaker.  
- Reading: the Voynich word has a German-number-like frame, with a Benford-ish start (o/qo) and one dominant end syllable (-dy) like a place word. A candidate, not a proof: ordinary words with a common ending would show the same.  

## Hebrew route, cuts at morpheme boundaries only (night, 2026-12-25)  

Idea: fix the Hebrew route by cutting only where Hebrew itself has seams, never at random (probes/junction_spacing.py, HEBREW_MORPHEME_CUTS). Junction above shuffled; the Voynich has +0.18:  
- own spaces: +0.55;  
- ו "and" as its own word: +0.58;  
- ו moved to the end of the word before: **+0.38**, the best so far;  
- plural -ים/-ות moved to the next word: +1.28.  
- But every variant keeps the closed number vocabulary: 0.1-0.3 % distinct words against the Voynich's 21 %, and h2 1.8-2.0.  
- The dilemma remains: variety needs cuts inside units, which raises the junction; a low junction needs true boundaries, which keeps the vocabulary closed. Hebrew numbers would only fit if each word joined several number words into one unit (e.g. a whole date or measure), which the next round should try.  

## Where the false-looking spaces sit (night, 2026-12-25, partner's question)  

Are the false-looking spaces spread over all word pairs or concentrated? (probes/junction_spacing.py, report_pairs)  
- Concentrated. Of the excess of 0.169 bits, four pairs (last sign | first sign of the next word) carry 96 %. Many avoided pairs pull the total back down, so the running share passes 100 %.  
  - 󿐗|󿐝 y|q 44 %, i.e. "-y qo-" (1.57× the stirred lines). It is frequent and only mildly raised: a rule between words, like a liaison.  
  - 󿐃|󿐐 r|a 2.6×, 󿐁|󿐅 n|c 1.5×, 󿐁|󿐔 n|o 1.4×.  
  - Highest ratios, the likely cut words: 󿐊|󿐐 s|a 3.7× ("oteo saiin"), 󿐔|󿐚 o|l 3.6×, 󿐔|󿐃 o|r 4.9×, 󿐃|󿐐 r|a 2.6×, 󿐔|󿐢 o|k 2.3×.  
  - Most avoided: 󿐗|󿐐 y|a 0.20×, 󿐃|󿐝 r|q 0.42×, 󿐁|󿐝 n|q 0.55×, 󿐗|󿐗 y|y 0.60×, 󿐗|󿐊 y|s 0.72×.  
- Rejoining the five high-ratio pairs (above 2×, more than 100 cases) removes 1,590 spaces (4.5 %). The junction falls from +0.180 to +0.132 (Latin prose +0.037). Distinct words rise from 20 % to 23 %, h2 stays at 2.12.  
- So about a quarter of the junction excess is cut words; the rest is the y|q, n|c, n|o kind, which looks more like rules for which ending may meet which start.  

## ★ Hebrew number words without vowel letters (night, 2026-12-25)  

One Hebrew number (1-9,999, drawn log-uniformly) per word, the pieces run together. True spaces only, no false cuts. (probes/spelled_numbers.py, "no vowel letters" row; junction measured separately.)  

| text | signs | h2 | length | distinct | start-end | junction |  
|---|---|---|---|---|---|---|  
| Voynich (glyph count) | 37 | 2.13 | 5.0 | 20.4 % | 0.11 | +0.18 (+0.13 after rejoining cut words) |  
| Hebrew, one word per number | 17 | 1.93 | 12.3 | 21.7 % | 0.12 | 0.00 |  
| **Hebrew, same, without י ו ה א** | 13 | **2.12** | 7.7 | **21.7 %** | 0.04 | 0.00 |  
| Hebrew, one sign per letter pair | 81 | 1.79 | 6.4 | 21.7 % | 0.12 | 0.00 |  

- Without the matres lectionis (the consonant skeleton, as in old spelling), Hebrew numbers hit the Voynich h2 and distinct share almost exactly. There is no junction problem, because the spaces are true number boundaries.  
- Still off: words are 1.5× too long (7.7 against 5.0), the start-end dependence is too weak (0.04 against 0.11), and the junction is too low (0 against 0.13-0.18).  
- Next: a slightly more compact writing (a ligature for common pairs like מא, שלש, ים), and a few cut words to bring the junction up to the Voynich's.  

### Compact writing: ligatures (night, 2026-12-25)  

The commonest adjacent letter pair is merged into one new sign, repeatedly, until words average 5 signs (probes/spelled_numbers.py, ligatures(); rows "Hebrew skeleton, ligatures to …").  

| text | signs | h1 | h2 | length | distinct | start-end | junction |  
|---|---|---|---|---|---|---|---|  
| Voynich | ~20-25 common (111 EVA incl. rare) | 3.88 | 2.19 | 5.0 | 21 % | 0.11 | +0.18 / +0.13 |  
| Hebrew skeleton, ligatures to 5 | 20 | 3.97-4.00 | 2.20-2.23 | 4.8-5.0 | 24 % | 0.08-0.09 | 0.00 |  
| same, 3 % of sign gaps cut | 20 | 3.95 | 2.34 | 4.5 | 24 % | 0.11 | +0.26 |  
| German numbers, ligatures to 5 | 29 | 4.35 | 2.04 | 4.9 | 25 % | 0.14 | – |  
| Italian numbers, ligatures to 5 | 34 | 4.58 | 2.09 | 5.0 | 25 % | 0.17 | – |  

- The ligatures formed are real number pieces: עשר ten, חמש five, רבע four, שלש three, בע (seven, four), מת/מנ (hundreds, eight), לש, מש. Commonest words: חד (one) 1,504, שנם (two) 744, שלש 488, רבע 388, חמש 300.  
- A junction like the Voynich's would need about 1.5-2 % of the sign gaps cut (3 % already overshoots, +0.26).  
- **Control, sobering:** German and Italian numbers with the same ligatures also come close (h2 2.04/2.09, 25 % distinct). So the fit mostly says "numbers 1-9,999 written compactly". Hebrew's own advantage is the small inventory: 20 signs, h1 near 3.9-4.0.  
- The distinct share depends on the chosen number spread (1/n over 1-9,999), so it can be tuned and is not independent evidence.  
- Next: the Voynich's ranked word frequencies against Hebrew ligature words (chd 1,504, shnm 744 … against daiin, ol, chedy …), and whether the commonest Voynich words are short like חד and שנם.  

### The gallows test on the ligature numbers (night, 2026-12-25)  

Partner's test (probes/shared_roots.py, best_class): the Voynich has four signs, the gallows k t p f, that stand in 49.3 % of the words, but two of them in only 1.1 %. Does a number text grow such a one-per-word class?  
- Merging the commonest pair first (count order): German and Italian grow one (-zig, -anta, place words), Hebrew none, for numbers up to 99, 999 or 9,999.  
- Merging the most bound pair first (ligatures(..., bound=True)):  
  - Hebrew up to 9,999 grows one: חד one, נם (שנים two), רבע four, בע (שבע seven), in 49 % of the words, two in 0.3 %. These are digit roots, once per number.  
  - But the other measures get worse: 32 signs, h1 3.60, h2 2.47 (Voynich 2.19). Start-end 0.11 and distinct 21 % match.  
  - Long ligatures like רבעתלפם "four thousand" appear.  
  - German with the bound order: class eins vi fue eintause (36 %), but 121 signs, h2 2.67. Italian: uno ro a acinque (39 %), 80 signs, h2 2.59.  
- No version fits everything yet: the count order gives the right entropy without the class (Hebrew), or the class with too many signs (German, Italian); the bound order gives Hebrew the class at the cost of h2.  

## Codebook: Latin words replaced by number words (night, 2026-12-25)  

Partner's suggestion: one word = one whole value. Every distinct Latin word (Caesar, 30,880 words, 8,373 distinct) gets a number, either by frequency rank (commonest = 1) or at random from 1-9,999. The text is then written as spelled numbers and compacted with ligatures to 5 signs per word (probes/codebook_numbers.py + .out). Voynich: 2.19 h2, 5.0 length, 21 % distinct, start-end 0.11, gallows class 49 % / 1.1 % double, junction +0.13-0.18.  

| codebook, language, merge order | signs | h2 | distinct | start-end | one-per-word class | junction |  
|---|---|---|---|---|---|---|  
| **rank, German, count** | 31 | **2.22** | 27 % | 0.06 | zig zwanzig zeh ig, 79 % / 0.0 % | +0.01 |  
| rank, Italian, count | 41 | 2.24 | 27 % | 0.13 | anta ent dici ant, 78 % / 0.0 % | +0.01 |  
| rank, Hebrew skeleton, count | 24 | 2.44 | 27 % | 0.07 | מת מתש מש מ (hundreds), 64 % / 0.0 % | +0.00 |  
| rank, any language, bound | 64-130 | 2.73-2.80 | 27 % | 0.09-0.12 | 31-37 % | +0.01-0.03 |  
| random 1-9999, count | 35-58 | 2.33-2.57 | 27 % | 0.24-0.25 | 63-74 % | +0.00-0.01 |  
| random 1-9999, bound | 101-184 | 2.79-3.08 | 27 % | 0.27-0.30 | 28-34 % | +0.02-0.03 |  

- A codebook by frequency rank, written in German or Italian number words with ligatures, holds h2, length and the one-per-word class at the same time. The class is the place word (-zig, -anta, hundreds) and covers more words than the gallows (64-79 % against 49 %).  
- Hebrew by rank comes close with the fewest signs (24) but a higher h2 (2.44).  
- Random code numbers are worse everywhere: start-end too strong (0.25), h2 higher.  
- Still wrong everywhere: the junction stays near 0 against the Voynich's 0.13-0.18. A codebook does not explain why one word's ending predicts the next word's start. Distinct is 27 % here because Caesar has more types than the Voynich text.  

## The ending chooses the next start: qo- after -dy, o- after -n/-r (night shift, 2026-12-25)  

Next word's start after each ending, observed / expected (probes/junction_spacing.py, report_endings):  
- After -dy 󿐉󿐗, qo- 󿐝󿐔 2.25× and p- 2.0×. After -aiin, -ain, -r, -s, -n, -m, qo- only 0.2-0.5×, while o- 󿐔 rises to 1.2-1.4×. qo- and o- behave like one prefix in two forms, chosen by the ending before it (sandhi, like Latin ab/a).  
- After -aiin, -ain, -n, -m, the next word almost never starts with a gallows or l/r (k 0.08-0.41, r 0.00-0.22, l 0.00-0.31). After -y the gallows are favoured (k 1.6, t 1.9).  
- After -o, the next word starts with r 6.4×, l 4.1×, k 3.0×. After -r and -s, it starts with a 3.1× and 4.9×. These look like one word cut in two ("o r", "s aiin").  
- Writing qo- as o- lowers the junction from +0.179 to +0.140: a fifth of the "ending influences the next beginning" effect is this one alternation. sh/ch is not involved (+0.187).  
- For the night-shift cipher idea: the carry over the space looks like a choice between two word classes (after -y/-dy: qo-/gallows words; after -n/-r/-l: o-/ch-/sh-/y- words), not a numeric shift.  

### What is left after removing cut words and front marks (night, 2026-12-25)  

Partner's request (junction_spacing.py, report_pairs): rejoin the cut pairs (o|k o|l o|r r|a s|a), then take off the front marks (qo o y l d s r, partner's without_front()).  
- Junction: +0.181 as written → +0.132 with cut words rejoined → **+0.082** with front marks off as well (Latin prose +0.037).  
- What is left is one rule, "ending chooses the stem's first sign":  
  - -y → gallows: y|k 1.31× (57 % of what is left), y|t 1.15×, y|q 1.49× (q left where qo was not a prefix);  
  - -n / -r / -l → bench ch/sh: n|c 1.27×, r|c 1.34×, l|c 1.18×;  
  - smaller: r|o 1.64×, n|a 2.0×, s|o 2.4×, r|s, l|d, l|s.  
- So after -y the next stem tends to start with a gallows, after -n/-r/-l with a bench. Either two word classes alternate, or a sign is avoided after a certain ending (partner's next question).  

### The ending looks ahead: -y before a gallows, -n/-r/-l before a bench (night, 2026-12-25)  

Partner's question: for a fixed body, does the ending (y against n/r/l) follow the next word's opening more than the word before and the line place? (probes/ending_choice.py, joining_form; shuffled within page + body; mid-line words for the neighbours.)  
- All bodies with 30+ words (18,580): next opening **+0.0124** bits (no shuffle reaches it), ending of the word before +0.0008, line place +0.0012.  
- Before a gallows, 57 % of these words end in -y; before a bench 31 %, before anything else 36 %.  
- che 󿐌󿐏󿐆: next opening +0.041, word before -0.003, place +0.001. che-y before a gallows 84 %, before a bench 53 %.  
- she, oke, okee go the same way. qoke is the exception: the word before counts more (+0.018 against +0.008).  
- Size (partner, probes/body_stock.py): once the body is known, the ending still holds 1.81 bits, and the next opening explains only 0.025 of them (1.4 %). For y against n/r/l: 0.0124 of 0.50 bits, about 2.5 %. So the look-ahead is real but small.  
- Reading: the writer knew the next word and chose the ending partly to fit its opening. Only a small part of the ending is a joining form; the rest (about 1.8 bits) is a second free choice per word. Under the number assumption that means two values per word (body and ending, the two blocks), not a value in the body alone.  

### Endings along the lists, by eye (night, 2026-12-25)  

Partner's request: the endings alone in list order (probes/eyeball_lists.py --endings, output eyeball_lists_endings.out).  
- f67v1 rays: almost all -y, with a few -dy, -aiin, -ar/-or/-al. Rim labels: mixed (al al y ar al ol dy y ar ol am dy).  
- Zodiac labels: no running sequence inside a page, but a clear break between two groups of pages:  

| page (month) | labels | -ar -al -am -aiin | -y -dy | none |  
|---|---|---|---|---|  
| f70v2 (3) | 35 | 51 % | 34 % | 14 % |  
| f70v1 (4) | 25 | 40 % | 40 % | 20 % |  
| f71r (4) | 17 | 35 % | 47 % | 12 % |  
| f71v (5) | 22 | 55 % | 27 % | 14 % |  
| f72r1 (5) | 23 | 43 % | 39 % | 13 % |  
| f72r2 (6) | 31 | 45 % | 45 % | 10 % |  
| f72r3 (7) | 41 | 54 % | 27 % | 17 % |  
| f72v3 (8) | 34 | 21 % | 62 % | 15 % |  
| f72v2 (9) | 31 | 26 % | 48 % | 19 % |  
| f72v1 (10) | 30 | 7 % | 63 % | 27 % |  
| f73r (11) | 30 | 20 % | 67 % | 13 % |  
| f73v (12) | 31 | 16 % | 52 % | 23 % |  

- The break falls between f72r3 and f72v3, the two sides of one leaf. It could be a change of scribe or of sheet rather than of meaning; the bodies stay alike (ot-, ok-, otal, okal on both sides). To check against the scribe attributions.  

### The a/e break in the zodiac labels: drawings and other label sets (night, 2026-12-25)  

Partner (probes/zodiac_drift.py): whole zodiac labels move from a 󿐐 to e 󿐆 between Cancer and Leo, while the ring text on the same pages does not.  
- **Drawings, by eye** (contact sheet of voynichviewer/data/panels): the coloured, clothed figures standing in tubs fill Pisces to Taurus-light (f70v2-f71v). From Taurus-dark (f72r1) onward the figures are naked, mostly without tubs, and barely coloured. So the drawing change is at f71v → f72r1, two pages before the label change at f72r3 → f72v3. The label change is about the words, not the pictures. (Small images; tubs on the late pages to check at full size.)  
- **Other label sets** (share of labels containing a / e, pages with 8+ labels): almost all lean to a.  
  - Pharma and plant-part labels: f88r 69/6 %, f88v 64/21, f89v1 67/11, f89v2 62/31, f99r 53/19, f101v 61/6.  
  - f67v1 75/31, f67v2 67/0; bath labels f78r 62/12, f82r 62/8.  
  - The f68 star labels lean somewhat to e (21-32 % a, 12-44 % e).  
  - Only the late zodiac pages are clear e-lists: f72v1 20/60, f72v2 45/71, f73r 33/67, f73v 26/68 (f72v3 50/44 is in between).  
- So the e-labels are a property of the autumn zodiac pages (and partly the star labels), not a general second series of lists.  

### Can a running count make the a → e step? (night, 2026-12-25)  

The pages carry about 30 labels, so the count tried is the degrees of the circle: 30 per sign, Aries 1-30 … Pisces 331-360, spelled as number words (probes/degree_pages.py + .out). Control: 30 values from 1-360 drawn at random per page.  
- A count does make big steps between neighbouring pages, larger than random pages:  
  - German: 50 % (u, Aries → Taurus, "und" from 21); random pages 95th percentile 27 %.  
  - Italian: 77 % (a, Capricorn → Aquarius); random 33 %.  
  - Hebrew skeleton: 63 % (ת, Virgo → Libra, from 200 on); random 40 %.  
- But the steps are not the Voynich's kind:  
  - In Italian the tens make a swing back and forth (a 20 93 100 43 67 100 67 43 100 97 20 93 %).  
  - In Hebrew, crossing a hundred switches a letter on for good: מ (מאה, hundred) 77 % in Cancer (91-120) → 100 % from Leo on; ת from 200 (Libra).  
  - Spelled numbers only add pieces when crossing a hundred; no letter disappears. The Voynich's a falls from 78 % to 35 % while e rises.  
- A count of degrees within the sign (1-30 on every page) gives identical pages.  
- So a running count does not explain the switch. The late pages look like a different word stock (okeody, oteody, ykeedy against otal, okal, otar), as if the labels changed from one noun or series to another between Cancer and Leo.  
- Partner's read of Leo (f72v3) in ring order: a- and e-labels alternate around the ring with no hand-over point, so there is no count crossing a figure there either.  
- Ring text against labels (early = Pisces-Cancer, late = Leo-Sagittarius):  
  - the ring text is alike in both groups: a 44 / 42 %, e 50 / 56 %;  
  - the labels switch: a 78 → 35 %, e 17 → 62 %;  
  - the late e-labels are ordinary ring-text words. They occur in the early ring text (okeody, oteody, okeey, okeos, ykeody, sheeos …) as often as in the late ring text. The label types found: early labels in the early/late ring 23/18 %, late labels 23/16 %.  
- So both word stocks run through the whole ring text, and only the labels pick from a different part of it after Cancer: the label lists choose words, the running text does not follow the page.  
