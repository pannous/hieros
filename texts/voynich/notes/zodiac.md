# Zodiac and sky pages, measured  
Summary: facts.md  

## Zodiac  
- 12 zodiac medallions, Capricorn and Aquarius missing, Aries and Taurus doubled (light/dark)  
- figure labels per zodiac page (ZL 3b, rings = label runs between circular texts): every page has 15 or 30 (one 29); the four half-sign pages (Aries, Taurus) are 10+5 each; full pages 20+10 (f72v1), 19+10+1 (f70v2), 4+16+10 (f73r, f73v), 18+12 (f72v2, f72v3), 5+15+9 (f72r2), 12+11+7 (f72r3); no page has three rings of 10 or two of 15  
- each medallion ringed by nymph figures with star labels; about 30 figures per sign (some 29)  
- in the CURRENT binding the zodiac runs Pisces ("mars", f70v2) … Sagittarius ("decebre", f73v); the month names are a later hand, possibly written after the rebinding  
- "mars" is written on Pisces itself (not on Aries): this pairing holds whatever the page order  
- f74, cut out (stub, cut mark on f75), followed Sagittarius; quire 12 = the single bifolio f73 (+ lost f74)  

## Zodiac ring labels: t 󿐣 or k 󿐢 after o- 󿐔 (2026-12-21)  
The first word of a zodiac ring label is o+t… or o+k… in most labels (e.g. otar 󿐔󿐣󿐐󿐃, okal 󿐔󿐢󿐐󿐚). Counted in ZL order, the share flips between the pages:  
- Pisces to Taurus (f70v2 to f72r1) lean to t: 51 t against 19 k.  
- Gemini to Sagittarius (f72r2 to f73v) lean to k: 73 k against 40 t.  
- Every zodiac page is in hand 4, and the flip falls inside quire K, between f72r1 (Taurus) and f72r2 (Gemini).  
- In ZL order, t and k do not form runs (87 runs against 88.5 for shuffled labels, p 0.43).  
Labels repeat within one page: f70v2 has otar three times and oty twice.  

## Words that gather on the sky pages (zodiac, cosmological, astronomical: 11.6 % of all words; 2026-12-21)  
- The top sky words among the 196 words with at least 30 tokens:  

  | word | sky share | times the 11.6 % baseline |  
  |---|---|---|  
  | oteody 󿐔󿐣󿐆󿐔󿐉󿐗 | 21 of 41 | ×4.4 |  
  | oteey 󿐔󿐣󿐆󿐆󿐗 | 43 of 141 | ×2.6 |  
  | otey 󿐔󿐣󿐆󿐗 | 18 of 60 | ×2.6 |  
  | ar 󿐐󿐃 | | ×2.0 |  
  | am 󿐐󿐄 | | ×2.5 |  
  | air 󿐐󿐀󿐃 | | ×2.3 |  
  | okeody 󿐔󿐢󿐆󿐔󿐉󿐗 | | ×2.9 |  

  Most of them stand in the circle text of the zodiac rings.  
- The vowel after ot- 󿐔󿐣 decides the lean. The sky share is:  
  - oteo- 45 % (110 of 242);  
  - oto- 27 %;  
  - otee- 26 %;  
  - ote- 17 %;  
  - ota- 12 %, which is the baseline. ota- includes otaiin and otal.  
- The words read t·ian (taiin 󿐣󿐐󿐀󿐀󿐁, otaiin, qotaiin, otain, qotain) are rarer on the sky pages than expected: 26 of 436. They are common in the "stars" recipe pages f103–f116 (Currier B text).  

## alef and shar/char on the Taurus pages (2026-12-21)  
- f72r1 is the second Taurus page. Its ring labels at 03:00 and 07:00 read char.alif 󿐌󿐏󿐐󿐃 󿐐󿐚󿐀󿐠 and otalef,ys.ainam 󿐔󿐣󿐐󿐚󿐆󿐠 …  
- v101 has 1Ay.aecu and okaecf there, in which c = EVA e. So v101 reads alef both times; ZL gives alif once and alef once.  
- l+e/i+f occurs nowhere else in the manuscript. A sign after i other than i, n, r, m, l is rare in general (f only 9 times).  
- Zodiac labels that start with (o)char/chor/shar/shor: 4 of the 5 are on the two Taurus pages (f71v char, shar; f72r1 char, sharam). Those pages hold 45 of the 350 zodiac labels (12.9 %), so the binomial gives p 0.0012. The pattern was chosen after seeing the words.  

## 28 lunar mansions in five traditions (2026-12-21, probes/calendar_names.py --mansions)  
Rings of about 28 items: f69v (28 radial labels), the f67r2 red ring (28 words), f68r1 (29 star labels). Each ring against each name list, best rotation and direction, consonant skeletons with the current key; null = 1,000 random sets of the same kind of item from other pages. Lists from memory except Chinese (Unihan); Tibetan stands in for Mongolian, whose mansion names come from the Tibetan and Sanskrit lists.  

| list | f69v | f67r2 red ring | f68r1 |  
|---|---|---|---|  
| Arabic manāzil | 0.132 | 0.705 | 0.353 |  
| Chinese 二十八宿 | 0.043 | 0.012 | 0.835 |  
| Sanskrit nakṣatra | 0.183 | 0.445 | 0.218 |  
| Persian (Bundahišn) | 0.126 | 0.062 | 0.395 |  
| Tibetan rgyu skar | 0.405 | 0.032 | 0.408 |  

- 15 tests, threshold 0.0033: nothing is significant. The first run drew single words for the null against f69v's whole labels and made every list look good (p 0.009–0.019); fixed.  
- The Chinese lead on both ordered rings rests on one-consonant matches of single characters (斗 dǒu = otody 󿐔󿐣󿐔󿐉󿐗, 鬼 guǐ = okeey dy, 虛 xū = oeesy, 角 jiǎo = chy, 翼 yì = chky): the kind of match the user distrusts. The long-name lists (Arabic, Sanskrit, Persian) find nothing.  

## Astrolabe star names on the star pages (2026-12-21, probes/calendar_names.py --stars)  
32 Arabic names of the bright stars on European astrolabe retes (from memory, al- left out) against the 213 labels of f67v1–f68r3: summed best match 22.42, random label sets from other pages 22.81, p 0.74. Nothing.  
- The lesson: long-looking matches appear by chance whenever ~200 labels are searched. otararain 󿐔󿐣󿐐󿐃󿐐󿐃󿐐󿐀󿐃 ≈ dabaran 0.75, dairkal ≈ ras ghul 0.75, ockhosam ≈ simak 0.67: as good as random labels give. Matches found by eye in a large label pool need this kind of control before they count.  

dary is 4 to 10 times more frequent on the astronomical pages than anywhere else. On f68v2 it labels a cluster of stars (choteey dary). The sound fits too. If d is read as t, dary reads "tari", close to Sanskrit and Hindi tārā "star", Middle Persian stārag and Persian sitāra. However, given the entropy, these can only be loans.  
