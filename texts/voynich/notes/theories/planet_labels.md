# Planets and zodiac words (2026-12-22)  
(U) otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗 = 土星 Saturn, dolchedy 󿐉󿐔󿐚󿐌󿐏󿐆󿐉󿐗 = 木星 Jupiter. Tests (C), probes/planets.py, sky_keywords.py (+ .out)  
**Standing: good lead. The two labels are neighbours and both first parts sound right; the other planets are not found, and 星 itself is not proven.**  

## The labels ending in chedy 󿐌󿐏󿐆󿐉󿐗  
- of 1,029 labels only four end in chedy 󿐌󿐏󿐆󿐉󿐗: otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗 and dolchedy 󿐉󿐔󿐚󿐌󿐏󿐆󿐉󿐗, the last two star labels of f68r1, side by side at the lower right near the Moon; darchedy 󿐉󿐐󿐃󿐌󿐏󿐆󿐉󿐗 and otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗, numbers 6 and 7 on the Rosettes page  
- so they come in two neighbouring pairs, with otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗 in both. By chance p < 0.0001; of 26 label endings with 3–6 uses no other does this, and only this one has any neighbouring pair (place on the Rosettes page not checked by eye)  
- 土 and 木 are the two outermost planets, Saturn and Jupiter, in that order  

## The sound of the first part  
Compared with 51 characters: the elements, 日, 月 and what stands before 星 in our five Chinese texts. Rank by tolerant edit distance:  
| | Min | Wu | Hakka | Cantonese | Tang | Dunhuang |  
|---|---|---|---|---|---|---|  
| oto 󿐔󿐣󿐔 = 土 | 1 | 1 | 1 | 1 | 1 | 1 |  
| dol 󿐉󿐔󿐚 = 木 (-l 󿐚 = -k) | 8 | 1 | 1 | 1 | 1 | 6 |  
| dar 󿐉󿐐󿐃 = 日 | 3 | 13 | 6 | 1 | 1 | 6 |  
| dar 󿐉󿐐󿐃 = 月 | 2 | 6 | 6 | 6 | 7 | 1 |  
- 斗 "Dipper" ties with 土 in Wu, Hakka and Dunhuang  
- control: 12 % of labels start with a syllable that fits some element best. Two hits out of three stems happen in about 4 % of cases, and the reading was chosen after seeing the words  

## Against  
- no label for 火星 Mars, 金星 Venus, 水星 Mercury, and dar 󿐉󿐐󿐃 fits none of the three  
- the old books call the planets 歲星 熒惑 鎮星 太白 辰星; 土星 and 木星 are the later everyday names  
- f68r1 has 29 star labels; planets would stand among stars, with nothing drawn differently  
- both words also stand once or twice in running text, dolchedy 󿐉󿐔󿐚󿐌󿐏󿐆󿐉󿐗 on f106r and otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗 on f72r3  

## Zodiac topic words as Chinese (C, new ideas)  
The zodiac words are one family, ot / ok + e(e) + o …. Read with our key (eo = o):  
| Voynich | Per 1000 in the zodiac / elsewhere | Sound | Idea |  
|---|---|---|---|  
| oteody 󿐔󿐣󿐆󿐔󿐉󿐗, oteeody 󿐔󿐣󿐆󿐆󿐔󿐉󿐗 … | 17.5 / 1.9 | toŋ | 東 east, 冬 winter, 動 move |  
| oteey 󿐔󿐣󿐆󿐆󿐗 | 16.0 / 4.4 | te | 天 sky |  
| okeody 󿐔󿐢󿐆󿐔󿐉󿐗, okeeody 󿐔󿐢󿐆󿐆󿐔󿐉󿐗, ykeody 󿐗󿐢󿐆󿐔󿐉󿐗 … | 9.9 / 2.7 | koŋ | **宮** the Chinese word for a zodiac sign (白羊宮 Aries): Dunhuang koŋ, Wu kon, Cantonese guŋ |  
| oteo 󿐔󿐣󿐆󿐔, oteeo 󿐔󿐣󿐆󿐆󿐔 | 6.8 / 0.5 | to | **度** degree, 30 to a sign: Dunhuang do, Tang du |  
- against 宮: on 6 of the 12 zodiac pages only, and oteody 󿐔󿐣󿐆󿐔󿐉󿐗 with t is commoner than okeody 󿐔󿐢󿐆󿐔󿐉󿐗 with k. A word for "sign" should stand on every page  
- 天, 宮, 度 and 星 are what a Chinese zodiac text would talk about, but four short sounds are easily matched  

## ★ 天 sky and 東 east, homonyms in detail  
probes/sky_homonyms.py (+ .out); full tables in ../homonyms.md  
| | Min | Wu | Hakka | Cantonese | Tang | Dunhuang |  
|---|---|---|---|---|---|---|  
| 天 sky | thian | **thi** | tʰien | tin | tʰen | tʰen |  
| 東 east | taŋ | ton | tuŋ | duŋ | tɨwŋ | toŋ |  
| 冬 winter | taŋ | ton | tuŋ | duŋ | tuŋ | toŋ |  
| 動 move | taŋ | don | tʰuŋ | duŋ | dɨwŋ | duŋ |  
| 宮 palace, sign | kiŋ | kon | kiuŋ | guŋ | kˠɨwŋ | koŋ |  

**天**  
- oteey 󿐔󿐣󿐆󿐆󿐗 has no nasal and so fits only Wu thi. **otaiin 󿐔󿐣󿐐󿐀󿐀󿐁 = t + ian fits the others**: Min thian, Hakka tʰien, Cantonese tin, Tang and Dunhuang tʰen  
- both are frequent in the zodiac: otaiin 󿐔󿐣󿐐󿐀󿐀󿐁 9.9 per 1000 words (2–4 in most other sections, 7.1 in the stars recipes), oteey 󿐔󿐣󿐆󿐆󿐗 16.0. But otaiin 󿐔󿐣󿐐󿐀󿐀󿐁 never stands on the sun, moon and star pages, oteey 󿐔󿐣󿐆󿐆󿐗 7 times  
- few homonyms compete: 田 field, 殿 hall, 電 lightning, 展 open; Wu 體 body, 替 change, 添 add. Near star words in our Chinese texts 天 itself is by far the commonest  

**東**  
- oteody 󿐔󿐣󿐆󿐔󿐉󿐗 = toŋ fits Wu, Dunhuang, Hakka, Cantonese and Tang; Min has a  
- 冬 winter sounds the same in all six, 動 move in Min and Cantonese. A zodiac text could use each of them: 東 direction, 冬 season, 動 motion of the planets  
- 東 is not commoner near star words than elsewhere in our texts (×0.9), 宮 is (×3.1), 天 too (×2.9)  
- against a single season or direction: oteody 󿐔󿐣󿐆󿐔󿐉󿐗 and its variants stand on 10 of 12 zodiac pages; and earlier tests found no pairing of direction words (東南, 東西 …)  

## Fixed company: missing for all these words  
Most frequent single neighbour, before / after, with equally many uses of the Chinese character:  
| Word | Uses | Voynich, exact | Chinese, exact | Voynich, by sound | Chinese, by sound |  
|---|---|---|---|---|---|  
| oteey 󿐔󿐣󿐆󿐆󿐗 天 | 64 | 2 / 2 | 9 / 10 | 8 / 11 | 13 / 13 |  
| otaiin 󿐔󿐣󿐐󿐀󿐀󿐁 天 | 25 | 1 / 1 | 4 / 5 | 7 / 2 | 6 / 6 |  
| oteody 󿐔󿐣󿐆󿐔󿐉󿐗 東 | 27 | 2 / 1 | 5 / 16 | 7 / 6 | 7 / 16 |  
| okeody 󿐔󿐢󿐆󿐔󿐉󿐗 宮 | 32 | 1 / 2 | 8 / 5 | 5 / 4 | 10 / 8 |  
- exact spelling shows no phrase at all (天下, 天宮, 東土 would). By coarse sound the gap shrinks a lot, so loose spelling explains part of it. Coarse sounds repeat easily, though  
- unfair to Voynich in one way: compounds may be written as one word, and then the partner is not a neighbour  
