# Cardinal directions, 北風 and the Four Symbols 四象 (U question, C counts, 2026-12-23)  
Prefixes o-/qo-/y- stripped before counting. Tables by dialect in notes/homonyms.md. Adjacent = next word on the same line; expected = count A × count B / all words.  

## Spellings under our key  
| | dialects | spelling | count (stripped) |  
|---|---|---|---|  
| 東 east | Min taŋ, Hakka tuŋ, Cantonese duŋ, Dunhuang toŋ | teody, teeody (oteody) | 77 + 33 |  
| 南 south | Min lam, Hakka nam, Cantonese naam, Dunhuang nam | dam (d = N + am) | 102 |  
| 西 west | Min sai, Hakka si, Cantonese sai, Dunhuang se | sy | 38 |  
| 北 north | Min pak, Hakka pet, Cantonese bak, Dunhuang pug | par, pol, por, pal (-l = stop) | 29, 28, 19, 17 |  
| 風 wind | Hakka fuŋ, Cantonese fuŋ, Dunhuang pʰuŋ | pchedy, fchedy | 129, 25 |  
North shares its spellings with 不, 佛 and 白, so it can't be told apart by sound alone.  

## Pairs in running text  
| pair | adjacent | expected | where |  
|---|---|---|---|  
| 北風 par/pol + pchedy/fchedy | **2** | 0.4 | f86v6 qopar qopchedy (rosettes foldout), f106v opol fchedy |  
| 南風 dam + fchedy | 1 | 0.4 | f39r dam qofchedy |  
| 東風 | 0 | 0.4 | |  
| 西風 | 0 | 0.2 | |  
| 青龍 chedy + ldy/lody | 1 | (16 with lchedy, a repetition effect in the baths) | f31r |  
| 白虎 pal/par + cho/chy/chol | 2 | 2.4 | |  
| 朱雀 ky + chal/chol | 15 | 16.0 | all ky chol |  
| 玄武 chain/chaiin + dy/do/dol | 1 | 1.1 | f49v chain dy |  
- Only 北風 is above chance (2 against 0.4, too few to count). One of the two stands on the rosettes foldout (f86v6, line 30), which has a cosmological theme; line 13 of the same page has qopar aroiiin opchedy. These lines are full of p-words anyway, which lowers the weight.  
- The Four Symbols (青龍 白虎 朱雀 玄武) don't show as fixed pairs. All counts match chance.  
- f105v and f112r contain all four direction spellings, but these are dense recipe pages with frequent short words.  

## Status  
(U) 北風 = qopar qopchedy on f86v6 is a lead, not a result. The Four Symbols are weakened (theories/weakened_ideas.md), not rejected: the spellings of 虎, 朱, 武 are guesses.  

## Why "exactly at chance" is partly luck (C, 2026-12-23)  
- Control: 45 random pairs of frequent words (expected ≥ 5). Observed/expected has a median of 0.69, because word pairs across a line break don't count but the expected count includes them. Only 7 % land within ±10 % of expected; 29 % fall below half of it and 11 % reach double. Word order in the Voynich is far from random.  
- So 朱雀 ky chol at 15 against 16 (0.94) is a 1-in-14 coincidence. Measured against the typical 0.69, it is even slightly above normal (×1.36), which is too little to mean much.  
- The small pairs (1 against 1.1, 2 against 2.4) are integers next to a small expectation. That says nothing either way.  

## Do languages pair words by their frequencies? (C, 2026-12-23; probes/pair_attraction.py → .out)  
Random pairs of frequent units, observed/expected for "A directly before B":  
| text | median | within ±10 % | below half | above double |  
|---|---|---|---|---|  
| Voynich (words, prefixes stripped) | 0.81 | 7 % | 30 % | 17 % |  
| 黃帝內經 | 0.48 | 3 % | 52 % | 12 % |  
| 西遊記 | 0.32 | 2 % | 63 % | 10 % |  
| 紅樓夢 | 0.32 | 4 % | 60 % | 11 % |  
(傷寒論 and 本草 have too few frequent pairs.)  
- **No.** In real Chinese most pairs fall far below their frequency product, because grammar and meaning rule most combinations out. A few fixed compounds sit hundreds of times above it: 白虎 15 against 0.03 in 傷寒論 (the 白虎湯 decoction), 青龍 6 against 0.00 (小青龍湯), 北風 7 against 0.14 in 黃帝內經, 東風 13 against 0.53 in 紅樓夢.  
- **The Voynich is flatter:** median 0.81 and fewer pairs below half (30 % against 52–63 %). Its words combine more freely than Chinese characters do. This fits known findings on weak word order in the Voynich.  
- **For our compounds:** a real 北風 or 青龍 would stand 25–500× above expected. 北風 qopar qopchedy at 2 against 0.4 (5×) is far too weak to be a fixed compound.  
