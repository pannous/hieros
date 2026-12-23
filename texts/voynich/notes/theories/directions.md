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
- Control (300 random pairs of frequent words, see the next section): observed/expected has a median of 0.81, partly because pairs across a line break don't count while the expected count includes them. Only 7 % land within ±10 %; 30 % fall below half and 17 % reach double.  
- So 朱雀 ky chol at 15 against 16 (0.94) is a 1-in-14 coincidence. Measured against the typical 0.81, it is slightly above normal (×1.16), which means nothing.  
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

## Writing by ear flattens the pairs (U idea, C test, 2026-12-23)  
The user's idea: a listener who simplified or misheard would merge many characters into one written word, and the factor 2 comes from that. Test: the same Chinese texts with every character replaced by its sound as a European ear hears it (Dunhuang or Cantonese, tones dropped, aspiration and g/k merged). About 4,500 characters become 530–780 sound-words.  
| text | characters | by ear, Dunhuang | by ear, Cantonese | Voynich |  
|---|---|---|---|---|  
| 西遊記 | 0.32 | 0.60 | 0.68 | 0.81 |  
| 紅樓夢 | 0.32 | 0.56 | 0.59 | |  
| 黃帝內經 | 0.48 | 0.68 | 0.64 | |  
- (C) Writing by sound closes most of the gap: the median rises from 0.32–0.48 to 0.56–0.68, and pairs below half drop from 52–63 % to 39–47 %. The rest of the way to 0.81 (30 %) fits a coarser ear or spelling than our model.  
- So the Voynich's flat word order fits Chinese heard and written down by sound. It isn't evidence against Chinese.  
- **Before or after our mapping? (user)** The 0.81 was raw EVA with only o-/qo-/y- stripped, and that stripping merges words too (8,247 → 6,659 distinct). **Raw EVA, untouched: median 0.60, below half 34 %.** That lies inside the Chinese-by-ear range (0.56–0.68, 39–47 %). So the factor 2 came mostly from our own prefix stripping. The unmapped Voynich text has the pair statistics of Chinese written by sound.  

## Nine palaces 九宮 / nine stars on the Rosettes (user's list, 2026-12-23; probes/nine_palaces.py, by eye)  
User's list: 1 white north, 2 black SW, 3 blue E, 4 green SE, 5 yellow centre, 6 white NW, 7 red W, 8 white NE, 9 red S. Lo Shu 4 9 2 / 3 5 7 / 8 1 6; the Japanese nine-star names end in 星 (一白水星 … 九紫火星). Rosettes circles (ZL): 1 4 7 / 2 5 8 / 3 6 9, 4–29 labels each.  
- Colour words hardly occur: ypal 󿐗󿐡󿐐󿐚 / opar 󿐔󿐡󿐐󿐃 (白?) in circles 4 and 5, chkeedy 󿐌󿐏󿐢󿐆󿐆󿐉󿐗 (青?) in 2, dy 󿐉󿐗 (黃?) in 3; no red (chody), no black  
- Element words: otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗 ᴵtU·Heng 土星 and darchedy 󿐉󿐐󿐃󿐌󿐏󿐆󿐉󿐗 (both -chedy = 星) in circle 1, a corner; earth palaces 2 and 8 are corners in every orientation, so this fits. But the otod- family (ᴵtU 土?: otodar, otody, otodey, otodedy) clusters in circle 3, the other left corner, while 2 and 8 are diagonal to each other  
- 水 shedy, 木 dol, 火 chor, 金: absent (shed 󿐊󿐏󿐆󿐉 in 6, dchor 󿐉󿐌󿐏󿐔󿐃 in 1 at most)  
- Result: no colour or element order shows; the only hint is the two -chedy 星 labels in one corner circle. Weakened, not rejected: the labels may be star or place names, not the palace attributes  
