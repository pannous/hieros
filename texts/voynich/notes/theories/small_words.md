# The small words ar 󿐐󿐃, al 󿐐󿐚, aiin 󿐐󿐀󿐀󿐁 (U)  
2026-12-22. Homonym tables for 也, 下, 焉: [homonyms.md](../homonyms.md).  

## ★ They lean on the word before (counted, strong)  
- They almost never begin a line: ar 󿐐󿐃 1 %, al 󿐐󿐚 0 %, aiin 󿐐󿐀󿐀󿐁 0 % (a random word 14 %). Of 5,385 lines 34 begin with any a- word; about 300 expected  
- They almost never stand after a word in -y y 󿐗, though 40 % of words end so. After -r, -l, -n, -s they stand apart freely  
| Word | Apart after -y | Expected |  
|---|---|---|  
| ar 󿐐󿐃 | 31 | 161 |  
| al 󿐐󿐚 | 11 | 105 |  
| aiin 󿐐󿐀󿐀󿐁 | 26 | 204 |  
| ol 󿐔󿐚 | 116 | 214 |  
| okar 󿐔󿐢󿐐󿐃 (control) | 52 | 52 |  
| daiin 󿐉󿐐󿐀󿐀󿐁 (control) | 323 | 278 |  
- Instead the y is missing and the two are one word: chedy 󿐌󿐏󿐆󿐉󿐗 ar 󿐐󿐃 1 but chedar 󿐌󿐏󿐆󿐉󿐐󿐃 34; chedy 󿐌󿐏󿐆󿐉󿐗 al 󿐐󿐚 0 but chedal 󿐌󿐏󿐆󿐉󿐐󿐚 26; chedy 󿐌󿐏󿐆󿐉󿐗 aiin 󿐐󿐀󿐀󿐁 0 but chedaiin 󿐌󿐏󿐆󿐉󿐐󿐀󿐀󿐁 39. The same for shedy 󿐊󿐏󿐆󿐉󿐗, oteody 󿐔󿐣󿐆󿐔󿐉󿐗, okeody 󿐔󿐢󿐆󿐔󿐉󿐗, ody 󿐔󿐉󿐗  
- Two explanations (settled below, the second one wins): (1) y drops before a vowel and a small word is attached; (2) y, ar, al, aiin are four endings of one stem, and the scribe left a gap after r, l, n, s. Not decided  

## Which Chinese word?  
| Word | per 1000 | Candidate | For | Against |  
|---|---|---|---|---|  
| ar 󿐐󿐃 | 10.3 | 也 (ia, ja, jaa) | never begins a phrase (0 % in the medical classics), 11-18 per 1000 there | 也 ends 99 % of its phrases there, ar 󿐐󿐃 ends only 8 % of lines |  
| ar 󿐐󿐃 | 10.3 | 下 under (ha, haa) | okar 󿐔󿐢󿐐󿐃 ar 󿐐󿐃 月下 11 times with qokar 󿐝󿐔󿐢󿐐󿐃, 4-13 per 1000 | 下 begins 7-32 % of its phrases; otar 󿐔󿐣󿐐󿐃 ar 󿐐󿐃 is as common |  
| al 󿐐󿐚 | 6.7 | same word as ar 󿐐󿐃? | same places, ar 󿐐󿐃 al 󿐐󿐚 and al 󿐐󿐚 ar 󿐐󿐃 side by side | - |  
| aiin 󿐐󿐀󿐀󿐁 | 12.9 | 焉 / 然 (ien, jin, jen) | sound; 焉 begins only 6 % | 0.7-2 per 1000, far too rare |  
- 啊 / 阿 (a) also attaches to the word before and changes with it in modern Chinese: 呀, 哇, 哪  

## Consequence for 大  
dy 󿐉󿐗 ar 󿐐󿐃 apart 0, dar 󿐉󿐐󿐃 323; dy 󿐉󿐗 al 󿐐󿐚 0, dal 󿐉󿐐󿐚 242; dy 󿐉󿐗 aiin 󿐐󿐀󿐀󿐁 0, daiin 󿐉󿐐󿐀󿐀󿐁 849. So dar 󿐉󿐐󿐃, dal 󿐉󿐐󿐚, daiin 󿐉󿐐󿐀󿐀󿐁 may be dy 󿐉󿐗 + small word, not 大 or 那.  

## ★ Follow-up: endings, not words (2026-12-22)  
Probes: stem_endings.py, line_end_m.py (+ .out).  
- **The attached-word idea is too small.** If ar 󿐐󿐃 were a free word swallowing the y of -dy, about 60 cases would be missing apart; there are 379 joined words in -dar. al 󿐐󿐚 39 against 265, aiin 󿐐󿐀󿐀󿐁 78 against 530, ain 󿐐󿐀󿐁 18 against 176. So y, ar, al, ain, aiin are endings of one stem: chedy 󿐌󿐏󿐆󿐉󿐗 chedar 󿐌󿐏󿐆󿐉󿐐󿐃 chedal 󿐌󿐏󿐆󿐉󿐐󿐚 chedaiin 󿐌󿐏󿐆󿐉󿐐󿐀󿐀󿐁 are different syllables or words  
- **Free ar 󿐐󿐃 al 󿐐󿐚 aiin 󿐐󿐀󿐀󿐁 are often tails cut off by a gap**  
| Pair | Apart | Joined | Expected apart |  
|---|---|---|---|  
| s 󿐊 aiin 󿐐󿐀󿐀󿐁 | 58 | 122 saiin 󿐊󿐐󿐀󿐀󿐁 | 4 |  
| or 󿐔󿐃 aiin 󿐐󿐀󿐀󿐁 | 54 | 31 oraiin 󿐔󿐃󿐐󿐀󿐀󿐁 | 5 |  
| r 󿐃 aiin 󿐐󿐀󿐀󿐁 | 22 | 63 raiin 󿐃󿐐󿐀󿐀󿐁 | 2 |  
| s 󿐊 ar 󿐐󿐃 | 16 | 69 sar 󿐊󿐐󿐃 | 3 |  
| ar 󿐐󿐃 al 󿐐󿐚 | 16 | 16 aral 󿐐󿐃󿐐󿐚 | 2 |  
- so s and r are the first sounds: s + aiin, r + aiin; or 󿐔󿐃 aiin 󿐐󿐀󿐀󿐁 = o + raiin 󿐃󿐐󿐀󿐀󿐁  
- by our key saiin 󿐊󿐐󿐀󿐀󿐁 = sian: 先 first, 仙 immortal (Min sian, Hakka sien); raiin 󿐃󿐐󿐀󿐀󿐁 = lian: 年 year, 連, 蓮 lotus (Min lian), 然 (Tang ɲen, Dunhuang ʑan). Ideas only  
- 也, 下 and 焉 as readings of free ar 󿐐󿐃 and aiin 󿐐󿐀󿐀󿐁 are weakened, and so is ar 󿐐󿐃 = 而 in beliefs.md (not changed there)  

### What goes with an ending, inside one stem  
Section (0.10 bits per word), the first letter of the next word (0.07) and the place in the line (0.06) count; the endings of the neighbours hardly do (0.02).  
- **qo 󿐝󿐔 follows -edy:** the next word begins with q after -eedy 41 %, -edy 39 %, -ody 27 %, -ey 27 %; after ain, aiin, ar, al, or, ol only 5-9 %  
- **m:** -am is last in the line in 72 %, and qokar 󿐝󿐔󿐢󿐐󿐃 okar 󿐔󿐢󿐐󿐃 otar 󿐔󿐣󿐐󿐃 almost never (2-4 %, all words 12 %). Together qokar 󿐝󿐔󿐢󿐐󿐃 + qokam 󿐝󿐔󿐢󿐐󿐄 13 %, okar 󿐔󿐢󿐐󿐃 + okam 󿐔󿐢󿐐󿐄 16 %, otar 󿐔󿐣󿐐󿐃 + otam 󿐔󿐣󿐐󿐄 19 %. Every other ending gives similar sums, so this does not show m = r; it agrees with facts.md: -am is a line-end shorthand for a + any ending  
- short words in -y stand at the line end more often: dy 󿐉󿐗 35 %, oky 󿐔󿐢󿐗 oty 󿐔󿐣󿐗 24 %, qoky 󿐝󿐔󿐢󿐗 19 %; chedy 󿐌󿐏󿐆󿐉󿐗 7 %  

## al 󿐐󿐚 ar 󿐐󿐃 ain 󿐐󿐀󿐁 as numbers? (user's question, 2026-12-22) (U)  
Probe: number_words.py (+ .out); sounds of the numbers in about 1,550 dialect tables.  
- **Chinese 二 "two": ar 󿐐󿐃 and al 󿐐󿐚.** ɚ 187 tables, ər 88, ɐr 8, əl 5, ar 4. 三 "three" is san, sam, sã, not an: the 25 tables with "an" were misread (see f49v_numerals.md). 一 "one" is ʔir at Dunhuang. No Chinese number sounds like ain  
- **Tamil (Dravidian), from general knowledge:** nāl- 4, ain-tu 5, āṟ-u 6. By our key dal 󿐉󿐐󿐚 = nal, so dal 󿐉󿐐󿐚 ain 󿐐󿐀󿐁 ar 󿐐󿐃 would be 4 5 6. The best set of three in one language; Polo describes the Tamil coast (Maabar)  
- German ain = "one" in Bavarian and Swabian spelling of the 15th century, from general knowledge; al and ar are no numbers there  
- **Against, in the text:** they never begin a line and lean on the word before; not before 月 okar 󿐔󿐢󿐐󿐃 (9, expected 13), as a Chinese number should be; next to 度 oteo 󿐔󿐣󿐆󿐔 only 3; rows such as ar 󿐐󿐃 al 󿐐󿐚 ar 󿐐󿐃 aiin 󿐐󿐀󿐀󿐁 (f113v) or al 󿐐󿐚 ar 󿐐󿐃 aiin 󿐐󿐀󿐀󿐁 ar 󿐐󿐃 ain 󿐐󿐀󿐁 (f76r) do not count up; as one-word labels only air 󿐐󿐀󿐃, ar 󿐐󿐃, ain 󿐐󿐀󿐁 once each  
- ar 󿐐󿐃 after okar 󿐔󿐢󿐐󿐃 18 times is no evidence: ar often follows any word in -r  
- strokes between a and n: 118, 1,668, 3,905, 119 for 0, 1, 2, 3. Numbers in use would be commonest at 1 and then fall  
