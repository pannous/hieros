# Function words: what is equally frequent in every section  
User 2026-12-24: function words that appear in all sections equally often; what can be inferred without knowing the language, or with guesses in Chinese?  
Script: `probes/even_words.py`, output `probes/even_words.out`. Earlier work on neighbours and spelling families: `probes/function_words.py`, facts.md.  

Spread = how much the rate differs from section to section after counting noise is removed (0 = the same everywhere, 1 = typically double or half).  

## The even words  
| word | reading | per 1000 | spread | behaviour |  
|---|---|---|---|---|  
| saiin | Sian | 3.2 | 0.26 | opens a line 4.1 times as often as chance |  
| chey | Həⁿ | 8.4 | 0.36 | almost never opens a line; seldom closes one |  
| r | r | 4.6 | 0.38 | 40 % of the time an a- word follows |  
| dar | Naʳ | 9.6 | 0.53 | free position |  
| o, y | ᴵ, ŋ | 5.8, 7.7 | 0.5-0.6 | a third of the time a bare gallows word follows; also used as labels |  
| dal | Naˡ | 7.0 | 0.68 | closes lines 1.8 times as often as chance, seldom opens them |  
| shey | Šəⁿ | 6.9 | 0.73 | qo- follows in 43 % |  
| aiin | yan | 13.8 | 0.85 | never opens a line (0 of 460) |  
| daiin | Nian | 21.9 | 0.88 | the most frequent; even within A (48, 37) and nearly within B (21, 13, 11, 12), but A has three times as much as B |  
| ol, or | ᴵˡ, ᴵʳ | 15.1, 11.8 | 0.9 | |  

Not even: chedy, shedy, qokeedy, qokedy, chol, chor (mostly the A/B difference).  

## Inferred without any language  
1. **aiin, ain, ar, al, air are second halves, not words.** Of 1813 a- words in running text 12 open a line. They follow r (48 %), s (16 %) and d far beyond those signs' share of word ends (r 16 %, s 3 %). s aiin stands 58 times (3 expected). So "s aiin", "or aiin", "d aiin" are probably saiin, oraiin, daiin with a gap.  
2. **o, y, l and ol often behave like detached first halves:** a bare gallows word (k-, t-) follows in 36, 30, 28 and 14 %, against 6 % after any word. So "o kaiin" = okaiin, "l kaiin" = lkaiin.  
3. **Real independent even words are then:** daiin, dain, dar, dal, dair, saiin, chey, shey, cheey, sheey, cheol, sheol, shol, okaiin, okal, otal, otaiin. Two families: d/s + a-ending, and ch/sh + e.  
4. **daiin behaves like a function word:** in every section, seldom doubled (11, expected 30), hardly ever a label (5, expected 27).  
5. **saiin is the best opener** (4.1 times), then dair 2.4, y 2.0, dain 1.9. **Closers:** oky 1.9, dal 1.8, dy 2.8 (dy is not even).  
6. chey, shey, sheey are followed by qo-, as chedy and shedy are: the ending -y calls for qo-, not the single word.  

## Against Chinese  
- Classical particles are far more rigid: 也 closes a clause 4.7 times as often as chance and never opens one, 者 2.9, 若 即 故 是 open 3.7-4.2 times and never close. Our lines need not be clauses, so weaker effects are expected.  
- Chinese function characters never double (0 in every case but 一); daiin does so 11 times, chol 24.  
- Chinese function characters avoid standing side by side (half of chance); even Voynich words do not (1.2 times chance, partly from the split words of point 1).  
- Evenness itself is no evidence: the parts of one Chinese book are as even or more so (median spread 0.23-0.87, Voynich words 1.16, within B 0.74).  

## Guesses in Chinese (C, from sound and behaviour only)  
| word | guess | for | against |  
|---|---|---|---|  
| saiin | 先 first, then | sound; 先 opens steps in recipes; line opener | also 三, 山 |  
| daiin | 人 or 年 (dictionary); 然 'so, thus' | 人 is as even as any character (spread 0.60) | 人 at 7 per 1000 is three times too rare; 然 not tested |  
| chey, shey | 心 for shey, sheey | sound in Hakka, Min, Tang; 心 is even (0.78) | a content word |  
| dal | a closing particle | closes lines | no fitting particle found |  

## Negation (user: 不 has much wiggle room and there are other words for "not")  
An earlier version of this note called the missing 不 a problem for Chinese. Wrong: it only looked at 不 with p-. Chinese has 不 無 未 莫 勿 毋 弗 唔 沒 非, and with d = n/m/b most of them fall on the d- words, several of them already in dictionary.tsv.  
| word | reading | per 1000 | spread | opens / closes lines × | fits (sound fit) |  
|---|---|---|---|---|---|  
| dar | Naʳ | 9.6 | 0.53 | 1.2 / 1.3 | 沒 Dunhuang ma (1.0), 無 Hakka mau (0.8) |  
| dal | Naˡ | 7.0 | 0.68 | 0.2 / 1.8 | 勿 Cantonese mat (1.0), 莫 Tang mak (0.7) |  
| dy | ng | 7.7 | 1.19 | 0.1 / 2.8 | 唔 Hakka, Wu, Cantonese m (0.5); in the dictionary |  
| dol | NUˡ | 3.0 | 1.32 | 1.1 / 0.5 | 莫 Hakka, Wu, Cantonese mok (1.0), 沒 Hakka, Cantonese mut (1.0), 勿 Tang (1.0) |  
| dor | NUʳ | 1.9 | 1.33 | 2.1 / 0.7 | 無 Tang mu (1.0), Cantonese mou (0.8); in the dictionary |  
| pol | pUˡ | rare | | | 不 put; in the dictionary |  
| cheey, chy | HEⁿ, Hiⁿ | 4.4, 3.9 | 0.9, 1.1 | 0.1 / 0.3-0.5 | 非 Min, Hakka hui, fui (1.0) |  

- dar, dal, dol and dor together: 21.5 per 1000, as much as 不 has (17) with room for other readings (那 麻 末 木).  
- By behaviour dor and dol are best: a negation opens a clause or stands inside, and does not close it. dal and dy close lines often, which speaks against them, as far as lines are clauses.  

Limits: frequent words only (2.5 per 1000 and more); expected values come from the same page's words in random order; the behaviour of single words was read off after the fact.  

## Structure without any language (user 2026-12-24: "find out word categories if they are followed or prepended by certain categories")  
Scripts: `probes/minimal_pairs.py` (`--slots` for the ending → opening tables), `probes/word_categories.py`. A detached one-sign word (o, y, l …) is put back in front of the next word.  

### A word is opening + stem + ending  
| part | signs | depends on | does not depend on |  
|---|---|---|---|  
| opening | qo-, o-, y-, l-, ol-, none (before k, t) | the ending of the word **before** | the word after |  
| stem | k or t, one or two e | nothing found | k/t and e/ee have the same neighbours: one category |  
| ending | -y, -n, -l, -r, -o, -m | nothing before it | decides the opening of the word **after**; -am closes the line |  

ch and sh are nearly one category too: sh- is followed by qo- somewhat more often (658, expected 542) and opens lines more often.  

### Which opening follows which ending (k/t words, %, Currier B)  
| after | qo- | o- | none | l- | ol- | y- |  
|---|---|---|---|---|---|---|  
| -y | **52** | 26 | 10 | 6 | 2 | 4 |  
| -n | 18 | **60** | 2 | 2 | 8 | 10 |  
| -r | 16 | **54** | 7 | 3 | 10 | 10 |  
| -l | 22 | 29 | **33** | 7 | 5 | 4 |  
| -o | 19 | 12 | 21 | **45** | 1 | 1 |  

- One stem shows it: kaiin takes qo- 160 and o- 52 after -y, but qo- 23 and o- 53 after -n; it stands bare 27 times after -l and 4 after -r. The other frequent stems of B do the same.  
- Other openings: after -r and -s an a- word (3.1 and 5.0 times), after -n ch-/sh- (1.6), after -l k- (3.0), after -o l- (4.4).  
- -edy and -eedy call for qo- most (60 %), -ey, -eey, -chy less (42-49 %).  
- Currier A has the same rule, weaker: after -y qo- 31, o- 29, none 31; after -n o- 48; after -o none 55.  
- **The rule stops at the line break.** B: +0.205 bits inside the line, +0.017 across the break; A +0.120 and none.  

### Word categories beyond that  
- Sorting words by their neighbours gives groups that mostly repeat the spelling: -y words (chedy shedy chey) → qo- words (qokain qokal qol) and back, r/l/n words → aiin ar al, -am/-m words → line end.  
- When the ending → opening rule is taken out, categories still save about 0.07 bits per word on unseen pages in B and A, against 0.23 in Latin (Caesar). So something is left, but the groups found on odd and even pages are not the same (agreement 0.03, Latin 0.15). No list of categories can be given yet. In Chinese (single characters) the groups are no steadier (0.02), so this does not exclude real categories.  
- What is left is mostly like beside like (a group followed by itself 1.4-1.9 times). In Latin the strong links are between different groups: preposition → noun 5.2 times.  
- A word tells almost nothing about the word after the next: B +0.009 bits, A +0.001, Latin +0.046, Chinese +0.118.  

### Fixed orders (candidates, forward : reverse)  
chol daiin 31:7, ol chedy 22:5, ol shedy 22:6, qokain ol 13:0, shedy qokeey 13:2, qokain chckhy 11:2, qokar shedy 11:4, chol chy 7:0, chol dol 6:0, daiin dal 7:0, daiin dam 6:0. Free in both directions: qokeedy qokedy, chedy qokain, chedy qol, chol chor, chol cthol.  
or aiin 42:2 and ar aiin 22:2 are probably one word with a gap.  

### What this suggests (U)  
- qo-, o- and none may be forms of one word chosen by the neighbour, like English a/an, rather than three words. The vocabulary would then be much smaller.  
- A rule of sound, or a habit of writing, that starts afresh with every line. A sound rule in running speech should not care about the line, unless each line is a verse or phrase of its own.  

### With the prefixed forms counted as one word  
- **saiin becomes the most even word of all** (spread 0.26 → 0.00: between 2.2 and 4.7 per 1000 in every section), then chey 0.27, r, dar, sheey, ky, tor, dal.  
- Classes of words with the same neighbours are no longer spelling families more than in Latin: 1.59 times chance (written forms 2.39, Latin 1.62). Part of the drop is only that qo- no longer counts as a shared beginning.  
- Topic words in sections.md: the gap to other sections grows in five of seven topics (herbal A 3.3 → 3.8, pharma 4.7 → 5.3, herbal B 5.9 → 6.4, text, astronomical), stays in recipes and shrinks a little in the baths (7.9 → 7.6; mean of the ten widest gaps). kedy and shedy for the baths, keol and keey for pharma, tchy, kchy and cthy for herbal A, teody and teos for the zodiac.  
- Word groups do not get steadier: the groups of two halves of the pages agree 0.29 in B (written forms 0.41) and 0.10 in A (0.10). There is still no reliable list.  
- What does come out in B is an order of three groups: kaiin kar kal ol → chedy shedy chey (2.0 times) → keedy kedy keey tedy (1.6 times), the reverse kaiin → keedy only 0.6 times.  
- What a word tells about the word after the next stays small and varies from run to run (B 0.01 to 0.03 bits, written or merged; Latin 0.05, Chinese 0.11).  
- Chinese topic test (heldout_topics.py): herbal A still holds (hand list 1.11 times, above all controls); the bath words lose their lead (1.15 → 0.93), which came from the qo- and o- forms. Without the novel in the counts the bath words are at 1.04 (heldout_topics.md, 2026-12-31).  
- The tables above this section were made with the written forms.  
