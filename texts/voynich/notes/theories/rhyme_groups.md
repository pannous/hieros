# The 16 Chinese rhyme groups 十六攝 and our 17 signs (U question, C answer, 2026-12-22)  
Song and Yuan rhyme tables sort all syllables by their ending into 16 groups, each named by a sample word. From general knowledge, sounds are rough Middle Chinese.  

| ending | groups |  
|---|---|  
| -ŋ (and -k) | 通 oŋ · 江 ɔŋ · 宕 aŋ · 梗 ɛŋ · 曾 əŋ |  
| -n (and -t) | 臻 ən · 山 an |  
| -m (and -p) | 深 im · 咸 am |  
| open | 止 i · 遇 u · 蟹 ai · 效 au · 果 o · 假 a · 流 əu |  

Usual order: 通 江 止 遇 蟹 臻 山 效 果 假 宕 梗 曾 流 深 咸.  
Relatives: 'Phags-pa rhyme book 蒙古字韻 (about 1308) 15 groups; 中原音韻 (1324) 19.  

## Are they the 17 signs of the f57v ring? Probably not  
- The groups are endings. The ring has single letters, among them 󿐢 󿐣 󿐡 󿐠 (k t p f), which hardly ever end a word; in our key they are initial consonants  
- In the usual order only place 1 fits (󿐔 = 通 oŋ). Not tested against other orders  
- 16 is not 17, and nothing in the ring marks an extra sign  
- One real parallel: the ring repeats four times, and rhyme tables are ruled in four tones and four grades. But a circle in four quarters is common anyway  

## Better comparison: our word endings  
Endings of all words, by a simple cut before the last vowels (inline count, all text):  
󿐗 9.8 %, 󿐐󿐀󿐀󿐁 9.7, 󿐆󿐉󿐗 7.5, 󿐔󿐚 6.9, 󿐐󿐃 6.6, 󿐆󿐗 5.4, 󿐐󿐚 5.0, 󿐔󿐃 4.5, 󿐆󿐆󿐗 4.3, 󿐐󿐀󿐁 4.2, 󿐉󿐗 3.7, 󿐆󿐆󿐉󿐗 2.9, 󿐔 2.3, 󿐐󿐄 1.9, 󿐆󿐔󿐚 1.8, 󿐊 1.5  
(y, aiin, edy, ol, ar, ey, al, or, eey, ain, dy, eedy, o, am, eol, s)  
- **The 16 commonest endings cover 78 % of all words.** The size is right for Chinese, but the cut at 16 is ours: the list runs on without a gap  
- By our key: edy əŋ = 曾/梗, eedy uaŋ = 宕, ody oŋ = 通, ain/aiin uan/ian = 山, am = 咸, ey/eey = 止/蟹 open. No place yet for ol, or, al, ar (25 % with eol): open groups 果 假 流 效, or the old -k and -t (dunhuang.md)  

## Tested: do our endings behave like the groups? (C, 2026-12-22) → weakened  
Probe: rhyme_groups.py (+ .out). 1.5 million characters of five Chinese texts, each with its Middle Chinese first sound and group; 23,206 one-syllable Voynich words, 23 endings.  
Idea of the test: in Chinese a group prefers some first sounds and avoids others. If an ending is a group, the same first sounds should come before it.  

- **Sizes fit.** 16 groups: 14.3, 10.4, 9.2, 8.7, 8.4 … %; our 16 commonest endings: 12.0, 9.0, 7.5, 7.4, 6.3 … %. Weak evidence: only the slope of the list, not which is which  
- **First sounds do not fit.** The best groups match 0.56; with the first sounds dealt at random 0.66, and 98 % of the deals are as good. Same in A and B, and with ch 󿐌󿐏 read as h/aspirate  
- **Our own assignments** (edy 󿐆󿐉󿐗 = 曾/梗, eedy 󿐆󿐆󿐉󿐗 = 宕, ain/aiin 󿐐󿐀󿐁 󿐐󿐀󿐀󿐁 = 山, am 󿐐󿐄 = 咸, ey 󿐆󿐗 = 止, ody 󿐔󿐉󿐗 = 通/曾/梗) +0.23 against +0.06 at random; 8 % of random deals are as good. Only edy and ody land on their own group, aiin, eedy, eey and am do not  
- **Limit of the test:** a clean Chinese text always passes, but with only 20 % noise in the first sounds it passes in just 22 % of copies. A sloppy or unknown dialect, or a partly wrong key for the first sounds, could hide a true match. So weakened, not dead  

### What the endings do instead  
- **The last letter does not care about the first sound; the vowel does.** Likeness of the first sounds, 1 = same: al–ar 󿐐󿐚–󿐐󿐃 0.88, ar–am 0.80, ar–aiin 0.88, ol–or 󿐔󿐚–󿐔󿐃 0.91, edy–ey 0.98, eedy–eey 0.94; but ol–al −0.63, or–ar −0.20  
- Chinese groups with the same vowel are not alike in this way (宕–山 -0.55, 山–咸 -0.25, 宕–咸 +0.71, 山–蟹 -0.18, 山–效 -0.24, 宕–果 -0.58, 臻–曾 -0.05, 臻–深 -0.14, 山–山ʔ +0.35, 臻–臻ʔ +0.36, 宕–宕ʔ -0.14)  
- **a or o depends on the first sound:** share of a before -l: after ch 󿐌󿐏 8 %, s/sh 16, t 󿐣 43, k 󿐢 50, d 󿐉 70. Before -r: 22, 38, 63 (t), 70 (k), 82 (d), the same order  
- Idea (U): al and ol, ar and or could be one ending each, with the vowel coloured by the first sound. Then there are not 16 endings but about seven last letters (-y -dy -l -r -n -m and none) times a few vowels  
- -al, -ar, -ol, -or do not settle between open groups and old stops: all lean a little to stops (+0.18 to +0.39), but so does -am (+0.33), and eol, eor lean away (−0.5)  
