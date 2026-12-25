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

## Traditions of reciting numbers (from memory, to be checked against sources)  
- **Cisiojanus** (Central Europe, 13th–16th c., Latin and German):  
  - A calendar poem in which each syllable stands for one day of the month. Two hexameters per month have exactly as many syllables as the month has days.  
  - The words are saints' names cut down to a syllable or two, so the verses look like nonsense: "Cisio Janus Epi sibi vendicat Oc Feli Mar An…".  
  - It is low-entropy, syllable-counted and tied to the days of the month, like the zodiac pages with their 30 figures. Strongest candidate here.  
- **Counting of the Omer** (Jewish, every evening for 49 days): "Today is N days, which are W weeks and D days of the Omer". The same spelled-out number formula, recited for seven weeks.  
- **Vedic number litanies** (Taittiriya Samhita, horse sacrifice): offerings "to one svāhā, to two svāhā … to a hundred svāhā", and powers of ten up to 10^12 recited by name.  
- **Numbers written as ordinary words** (number tables that read as text):  
  - Sanskrit bhūtasaṃkhyā: "moon" = 1, "eyes" = 2, "Vedas" = 4.  
  - Katapayadi: consonants as digits, so astronomical tables read as verses (Kerala).  
  - Hebrew and Arabic abjad chronograms; Latin chronograms (later).  
- **Counted prayers:** the 150 Aves of the Marian psalter and the rosary, the 33×3 tasbih, mantra counts. These count repetitions; the numbers are not spoken.  
- **Masoretic counts:** notes giving the number of verses, words and letters of each book (the "soferim" as counters).  
- **Number verses for teaching:** Alexander de Villa Dei's Carmen de algorismo (c. 1240); computus verses for the golden number and the Easter tables.  

## Splitting the number words where numbers are added (user: then word length is no problem)  
- Cutting each number at its additions gives the right word length, 6-8 letters. Examples: cento | vent | otto, mille | novecento | novanta | nove.  
- But the vocabulary collapses: only about 50 pieces remain, 0.1-0.2 % distinct words against the Voynich's 21 %. The start-end dependence also rises (0.33-0.57).  
- Uncut numbers match the vocabulary, cut numbers match the word length; no version matches both. That leaves one sign = one syllable (uncut words, written short) as the version that could fit.  
- The Cisiojanus does not help: its h2 is Latin-like (3.19), see weakened_ideas.md.  
