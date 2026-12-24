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
