# f67r1: 12 sector labels as month names  
The 12 radial labels (ZL lines 8–19) as month names; here compared with Sino-Tibetan (and Yuan-court Mongolian) month naming. Structure only: sound values are unknown, so any sound match has too many free choices.  

## Labels (ZL order, start unknown)  
1 otaldy · 2 otoky · 3 seeaiir · 4 ykees ary · 5 sosaiir · 6 oteey dar · 7 yto,daiir · 8 sheosam · 9 ykeeody · 10 okeol sal · 11 okeey sar · 12 dalary  
- corpus counts: sar 77, sal 48, dar 300, ary 24, daiir 25, okeey 182, okeol 63; sheosam, seeaiir, sosaiir 1 each (hapax)  

## Month naming in the candidate languages (from memory)  
- Chinese: number + 月 (Old Mandarin ŋiuɛ), but month 1 irregular 正月 and often 11/12 irregular 冬月 / 腊月; 11 and 12 otherwise two numerals 十一 / 十二 sharing 十  
- Tibetan: zla ba + ordinal (dang po "first" irregular, gnyis pa, gsum pa …, bcu gcig pa, bcu gnyis pa); also names after lunar mansions (mchu, dbo, nag pa, sa ga, snron, chu stod, gro bzhin, khrums, tha skar, smin drug = Pleiades, mgo, rgyal)  
- Mongolian (Yuan court, not Sino-Tibetan): number + sar(a) "moon, month", or animal-year names  

## Structural alignment (sketch)  
- numeral naming predicts: one irregular first month, and two adjacent long (two-part) months 11–12 that share an element with month 10  
- the labels have adjacent two-part 10 "okeol sal" and 11 "okeey sar", sharing ok-e-; label 9 "ykeeody" shares -kee-; label 12 "dalary" would be the irregular first month → rotation 9 = 10th, 10 = 11th, 11 = 12th, 12 = 1st, 1 = 2nd …  
- coincidence to note: label 11 ends in the word "sar", Mongolian for month  
- against: -kee- is in 5.8% of all words, sar/sal/dar are common words, and two-part labels also stand at 4, 6, 7 — the pattern is weak; three hapax labels (sheosam, seeaiir, sosaiir) are the ones most likely to be real names  
- isomorph test of numeral naming failed (p 0.27): Negatives/theories/f67r1_numeral_months.md; only non-numeral month names remain  

## Structural match with 20 month-name sets (probes/month_structure.py, 2026-12-20)  
Name-to-name similarity matrix of each calendar vs the labels' matrix, best of 24 readings, p against 2,000 random 12-label sets. Names from memory.  
- Hebrew r 0.44 p 0.024 · Syriac 0.40 p 0.036 · Romance (zodiac annotations) 0.37 p 0.12 · Mongolian numeral 0.32 p 0.22 · Tibetan mansions 0.30 p 0.24 · all others p 0.30–0.98 (Chinese numeral 0.70, literary 0.40, branches 0.40; Korean 0.46; Vietnamese 0.77; Tibetan ordinal 0.55; Mongolian animals 0.31; Japanese 0.98; Persian 0.38; Arabic 0.34; Babylonian 0.44; Latin 0.31; Coptic 0.48)  
- 20 tests: two p < 0.05 are what chance gives (Bonferroni threshold 0.0025) → no calendar fits significantly  
- the best (Hebrew, clockwise from label 9): Nisan ykeeody · Iyyar okeol sal · Sivan okeey sar · Tammuz dalary · Av otaldy · Elul otoky · Tishrei seeaiir · Cheshvan ykees ary · Kislev sosaiir · Tevet oteey dar · Shevat yto daiir · Adar sheosam — the look-alike pair Tevet/Shevat lands on the look-alike pair oteey dar / yto daiir; Hebrew and Syriac share Babylonian-derived names, so they are not two independent hits, and Babylonian itself is at chance (0.44)  

## Arabic lens: Syriac-Arabic months on the whole labels (2026-12-21, probes/calendar_names.py)  
The first run compared only the first word of each label, so dar, ary, sar, sal and daiir were never seen. Rerun on all words of each label, with the current key (d = n or d, ch = h/q or ch), against whole label lines from other pages:  
- Syriac-Arabic months (the Levant calendar of Arabic: nīsān … ādhār) are the best of 15 sets, summed similarity 5.83 vs 4.52, p 0.013. Next: Persian signs 0.023, Hebrew months 0.037, lunar mansions 0.053. Not significant after 15 tests (threshold 0.0033).  
- Both good alignments run counterclockwise in ZL label order and differ by one step:  

| label | month | Syriac-Arabic | Hebrew | EVA | glyphs | our reading | fit | best alignment instead |  
|---|---|---|---|---|---|---|---|---|  
| 5 | Apr | nīsān نيسان | nisan | sosaiir | 󿐊󿐔󿐊󿐐󿐀󿐀󿐃 | s󿐔ᶥ·saiiʳ | 0.33 | oteey dar 0.33 |  
| 4 | May | ayyār أيار | iyyar | ykees **ary** | 󿐗󿐢󿐆󿐆󿐊 󿐐󿐃󿐗 | ‹ŋkes› a·riᵝ | 1.0 | sosaiir 0.5 |  
| 3 | Jun | ḥazīrān حزيران | sivan | **seeaiir** | 󿐊󿐆󿐆󿐐󿐀󿐀󿐃 | seaiiʳ | 0.5 | ykees ary 0.5 |  
| 2 | Jul | tammūz تموز | tammuz | otoky | 󿐔󿐣󿐔󿐢󿐗 | 󿐔ᶥ-t󿐔ᶥ·kiᵝ | 0.33 | seeaiir 0.33 |  
| 1 | Aug | āb آب | av | otaldy | 󿐔󿐣󿐐󿐚󿐉󿐗 | 󿐔ᶥ-ta·liaŋ | 0 | otoky 0 |  
| 12 | Sep | aylūl أيلول | elul | dalary | 󿐉󿐐󿐚󿐐󿐃󿐗 | ‹nᵈalarb› | 0.33 | otaldy 0.33 |  
| 11 | Oct | tishrīn I تشرين الأول | tishrei | okeey **sar** | 󿐔󿐢󿐆󿐆󿐗 󿐊󿐐󿐃 | 󿐔ᶥ-keiᵝ saʳ | 0.5 | dalary 0.5 |  
| 10 | Nov | tishrīn II تشرين الثاني | cheshvan | okeol **sal** | 󿐔󿐢󿐆󿐔󿐚 󿐊󿐐󿐚 | 󿐔ᶥ-koˡ saˡ | 0.25 | okeey sar 0.5 |  
| 9 | Dec | kānūn I كانون الأول | kislev | **ykeeody** | 󿐗󿐢󿐆󿐆󿐔󿐉󿐗 | ŋ·keəŋ | 1.0 | okeol sal 0.5 |  
| 8 | Jan | kānūn II كانون الثاني | tevet | sheosam | 󿐊󿐏󿐆󿐔󿐊󿐐󿐄 | ʂo·sam | 0 | ykeeody 1.0 |  
| 7 | Feb | shubāṭ شباط | shevat | yto daiir | 󿐗󿐣󿐔 󿐉󿐐󿐀󿐀󿐃 | ŋ·t󿐔ᶥ nᵈaiiʳ | 0.33 | sheosam 0.33 |  
| 6 | Mar | ādhār آذار | adar | oteey **dar** | 󿐔󿐣󿐆󿐆󿐗 󿐉󿐐󿐃 | 󿐔ᶥ-teiᵝ nᵈaʳ | 1.0 | yto daiir 1.0 |  

fit = shared consonant classes in order (0 … 1); total 5.58 here, 5.83 for the best alignment (one step on).  

- (C) What holds in both: ādhār lands on one of the two d-r labels, kānūn on ykeeody (k + n), the two tishrīns on the look-alike pair okeey sar / okeol sal (the only two months that share a name sit on the only two labels of the same form).  
- Against: dar (300 tokens), sar and sal are common words; āb gets nothing; the Hebrew set (same Babylonian names) is weaker.  
- (C) The red ring of f67r2 through the same lens: no Arabic month names. Single look-alikes only: aram (line 1) ≈ muḥarram, ykaly ≈ iklīl (lunar mansion 17), chkchdar ≈ ādhār. Its 28 words in 12 sectors match the 28 lunar mansions in count (2⅓ per sign), but the words are common ones (okar 135, kchy, ykar 34), not 28 names.  

## f67r2: y- = 月 "month"? (2026-12-21)  
f67r2 has 12 sectors, 12 moon or planet faces and a red outer ring of 12 word groups. The user's mnemonic is y 󿐗 ≈ 月 yuè (Middle Chinese ŋjwot, our y = ŋ-).  
- (C) **The red ring uses y- where o- is normal.** 9 of its 28 words start with y (32 %, sky labels 6.2 %, binomial p ≈ 3 × 10⁻⁵). All 9 are yk-: of the ring's yk-/ok- words, 9 of 12 are yk-, against 17.7 % in sky labels (p ≈ 2 × 10⁻⁵).  
  - The 12 groups: ykshy·s·aram, ykecho·ols·eesydy, ?ey·shs·okar, shekchy·sykos, ykeody·okchy, dchetay, ykchy·kchey·ykchys, chkchdar, ykar·ykaly, lkshy·kchy·okar, chky·chykchs·chy, ykees·ykchos. Six of the 12 open with y.  
- (C) The face labels use yt- instead: ytodal, ytchodly, ytokar (3 of 12). The words inside the faces have no y at all (0 of 10).  
- (C) f67r1, the other 12-sector page, has y- in 3 of its 12 sector labels: ykees ary, yto daiir, ykeeody.  
- Readings:  
  - 月 + month name: y = "month", the rest names the month. In Chinese, 月 normally follows the number (正月, 二月), but almanac terms like 月建 "the month's branch" put it first.  
  - A scribal swap of the article: y- for o- in this red-ink ring. y- is also high on f69v (16 %) and f70r1 (12.5 %), other circular pages.  
- (C) **Variant that fits the k/t split:** with the breathy key, k also holds the plain affricate j. Then:  
  - yk- on the red month ring = 月建 yuè jiàn "the month's branch", the almanac term that names each month by its earthly branch. It puts 月 first and is written in front of each of the 12 months.  
  - yt- on the face labels = 月頭 yuè tóu "beginning of the month" (yto- = ŋ·t󿐔ᶥ: t + o ≈ tóu), or 月天 yuè tiān "moon deity".  
  This reads the two rings as two kinds of month data: the outer ring names the months (月建 + branch), the inner one marks their start.  
- (U) The user distrusts one-character-per-word readings like this: the long zodiac matches were much better evidence.  
- Next test: does y- also take the place of o- on the other rings that hold 12 or 30 items?  

## Chance test of the Syriac-Arabic month mapping (months.md), 2026-12-22  
- (U) probes/month_ring_fit.py, month_ring_fit.out. Each ring label was fitted to its month name (Syriac-Arabic or Hebrew form, the better of the two) under our key, using the name_search score, and the fits were averaged over the ring.  
  - The months.md alignment scores 0.203. Random orders of the 12 months average 0.132, and 5.4 % of them score as high or higher.  
  - Among the 24 rotations and reflections of the ring it ranks 2nd. The same direction shifted by one month scores 0.216.  
  - So the ring direction is supported weakly, at about the 5–8 % level, and the starting month is not fixed.  
  - The order was chosen after looking at the labels, so the true chance level is higher than 5 %.  
- Weakest pairs: otaldy 󿐔󿐣󿐐󿐚󿐉󿐗 ~ āb and ykees ary 󿐗󿐢󿐆󿐆󿐊 󿐐󿐃󿐗 ~ ayyār, both too short to fit. Best pairs: ykeeody 󿐗󿐢󿐆󿐆󿐔󿐉󿐗 ~ kānūn/kislev 0.62, okeol sal 󿐔󿐢󿐆󿐔󿐚 󿐊󿐐󿐚 ~ tishrīn/cheshvan 0.60.  

## Close reading of the ring labels (2026-12-22, by eye, no tests)  
- (C) **The two-word labels are fixed phrases that recur in running text**, sometimes with qo- "and the":  
  - keey sar: on the same page in ring text line 2 (qoekeey sar), on f69v, and on f103r as "sal lkeey sar", which keeps the ring order 10 → 11.  
  - keol sal: f100v qokeol sal.  
  - oteey dar: in the Scorpio ring text of f73r.22 (oteey dar al …), and on f94v (qodar oteey dar), f116r and f79r.  
  - dalar(y): 5× on the text pages f58r/f58v, where f58v.29 has "dalar ykeeody" (labels 12 and 9 side by side), and on f79v (okeedy dalary) and f80v.  
  - Reading: calendar names cited in recipe and bath texts, as in medieval monthly regimens ("in March bathe …").  
- (C) **Two adjacent look-alike pairs**: 6/7 oteey dar / yto daiir (t-word + d-a-r) and 10/11 okeol sal / okeey sar. sal and sar differ only in the final mark (ˡ vs ʳ), like a "first/second" month pair (tishrīn I/II, kānūn I/II). But the Syriac pairs are contiguous (Oct–Jan), while here sheosam and ykeeody stand between the two pairs.  
- (U) **Echo at distance 5**: label k resembles label k+5:  
  - otaldy / oteey dar (ot + d-a);  
  - otoky / yto daiir (o/y + t-o);  
  - seeaiir / sheosam (s/sh + e);  
  - ykees ary / ykeeody (ykee-);  
  - weaker: sosaiir / okeol sal.  
  A 5-cycle would be the Chinese five phases, or the stem pairs 5 apart (甲己 乙庚 丙辛 丁壬 戊癸). Gallows pattern around the ring: t t s k s | t t s k k | k d.  
- (C) **f68v2 outer ring repeats two items with the final -y moved**: otey dalar ~ dalary, and choteey dary ~ oteey dar. So -y (iᵝ) is detachable, and the two rings may carry the same series. Their positions disagree, though: adjacent on f68v2 (its items 1 and 12), opposite on f67r1 (6 and 12). Either the ZL line order is not the ring order on f68v2, or the series differ. To check on the image.  
- (U) **Zodiac anchors**: if oteey dar is a month name, its place in the Scorpio ring (nove(m)bre) and dalalody opening the Aries ring of f70v1 (aberil) would pin oteey dar ≈ November and dala- ≈ April. On f67r1 the two stand 6 apart; November and April are 5 or 7 apart.  

### Follow-up of the four leads (2026-12-22, by eye)  
- (C) **Phrases in running text, positions.** Of about 17 occurrences outside the labels, 8 sit at a line edge.  
  - At the line end: f58v.36 qokeey dalar, f58v.37 cheeky dalar, f79v.23 okeedy dalary, f94v.10 qodar oteey dar, f100v.18 qokeol sal.  
  - At the line start: f79r.4 teey dar, the f73r.22 ring opening oteey dar al, and f58v.38 ykeeody.  
  - "dalar → ykeeody" occurs twice on f58v: within the line on f58v.29, and across the line break f58v.37 → f58v.38. This fixed sequence is made of two ring labels (12 and 9).  
  - Date-like behaviour (entry edges) fits a calendar term. Line edges are special in Voynich anyway, so this is suggestive only.  
- (C) **f68v2 image check.** f68v2 is not a 12-sector ring. It has 8 spokes with star clusters around a blue 8-petal centre; its 12 Ro label lines sit along the spokes and among the clusters, some with a star drawn inside the label. So no month order can be aligned with f67r1. But the shared words dalar and oteey dar(y) label star groups there. Either they are star/asterism names, or generic sky words, which would weaken the month reading. A bridge: calendars that name months after lunar mansions (Tibetan, Indian) use the same word for an asterism and a month.  
- (U) **Zodiac anchors are weak.** Ring openings on the zodiac pages are full of -dar words:  
  - okcheo dar (Pisces);  
  - oteodar (Taurus f72r1);  
  - otedar (Leo);  
  - chdar and oteey dar (Scorpio).  
  oteey dar itself appears only on Scorpio, a single hit, so it is no anchor. dalalody opening the Aries ring of f70v1 is likewise a single hit.  
- (U) **Pairs: no calendar fits** (from memory). The ring needs two "first/second" pairs at 6/7 and 10/11, with two months between them.  
  - Syriac tishrīn I/II and kānūn I/II, and Islamic rabīʿ I/II and jumādā I/II, are contiguous.  
  - The Anglo-Saxon Ærra/Æfterra Geola (Dec/Jan) and Liða (Jun/Jul) pairs are 6 apart.  
  - Hebrew has one pair, Adar I/II, only in leap years.  
  - Medieval 12-wind roses (also 12 sectors around a central face, as in Isidore and Bede) have compounds two apart (Euronotus, Libonotus), not adjacent pairs.  
- (U) **The 5-step echo is barely above the other lags.** Mean string similarity of label k to label k+lag (difflib, EVA):  
  - lag 1: 0.39;  
  - lag 2: 0.39;  
  - lag 3: 0.36;  
  - lag 4: 0.37;  
  - lag 5: 0.42;  
  - lag 6: 0.33.  
  Lag 5 is highest but not clearly. Its best pair is oteey dar / okeey sar (0.78), not one of the pairs picked by eye. Not enough to claim a five-phase cycle.  
- (U) **dar = "star"?** (user's question, 2026-12-22). Rates per 1000 words by section (H herbal, A astronomical, S stars/recipes, Z zodiac, C cosmological, B bath, P pharmaceutical, T text):  

  | word | H | A | S | Z | C | B | P | T | reading |  
  |---|---|---|---|---|---|---|---|---|---|  
  | dar 󿐉󿐐󿐃 (300×) | 9 | 11 | 4 | 5 | 12 | 9 | 9 | 14 | generic word, lowest in the stars section |  
  | dary 󿐉󿐐󿐃󿐗 (21×) | 0.5 | 3.4 | 0.3 | – | 0.4 | 0.6 | 0.4 | 0.8 | 4–10× higher on astronomical pages, but explained by line ends (below) |  
  | dalar 󿐉󿐐󿐚󿐐󿐃 (6×) | – | 1.1 | 0.3 | – | – | 0.2 | – | – | candidate sky word |  

  Star words with t-r: Sanskrit/Hindi tārā, Middle Persian stārag, Persian sitāra. With d = t, dary reads tari ≈ tārā.  

## Alternative mapping d = q, r = n (user's idea, 2026-12-22; probes/alt_mapping.py, alt_mapping.out)  
- Ring under it: otalqi · otoki · siaiin · ikis ani · sosaiin · otii qan · ito qaiin · shosam · ikioqi · okol sal · okii san · qalani.  
- (C) **Merges**: dar and daiin both become qan, although the scribe keeps them apart (300× and 798×, with different section profiles).  
- (C) **Breaks the Semitic zodiac look-alikes in zodiacs.md**, which all hang on r:  
  - char/shar ~ shor becomes chan/shan;  
  - osarsheeeo ~ sarṭan becomes osanshīo;  
  - orchey ~ aryeh becomes onchəi;  
  - okary ~ ʿaqrab becomes okani;  
  - oteesed ~ asad loses its d (otisəq).  
- (U) What it shows instead is a Turkic/Mongol-looking surface:  
  - -qan/-an endings: otii qan, ito qaiin, okii san, and on f67r2 itokan, okoqan, tol qan;  
  - initial iki- ("two"): ikis ani, ikioqi, ikīpolipchi;  
  - ito ~ it "dog";  
  - sosaiin ~ sïčqan "mouse";  
  - otii qan ~ tavïšqan "hare".  
  But the animal-cycle order doesn't hold: mouse is 1st and hare is 4th, while sosaiin and otii qan stand side by side (5 and 6). The Polo word-set run (12-animal cycle, polo_word_sets.out) found no Turkic animal above chance either.  

## dary is a line-end form of dar, not a sky word (C, 2026-12-22)  
- 16 of its 21 occurrences end a line or stand alone (paragraph text: 10 of 14, where 12 % is normal). dar itself: 42 of 264.  
- General pattern, share of words mid-line → line end: -ry 0.2 → 3.0 %, -ly 0.7 → 3.7 %, -m 0.9 → 15.5 %; plain -r falls from 15.9 to 8.6 %, -l from 16.2 to 11.1 %. So -r and -l tend to turn into -ry, -ly or -m at the end of a line.  
- Single-word labels behave like line ends (-ry 5.6 %, -ly 6.5 %, -m 5.9 %), radial lines too. Astronomical pages have many short lines, which explains the high rate of dary there.  
- **For all label matching:** a label's final -ry / -ly may just be -r / -l, and -m may stand for either; compare otary as otar, dary as dar.  
- The link to tārā "star" loses its main support (the section rates).  

## Chinese 12-name sets with the current key and the wider dialects (C, 2026-12-23; probes/branch_labels.py → .out)  
Each character spelled from CORE + Dunhuang with our key; edit similarity of bare forms; best of 24 alignments. Two controls: random label lines from other pages (p), and random common characters on the same labels (rank).  
- Against random label lines every Chinese set looks good (p 0.001–0.10). Against random Chinese characters they all vanish (rank 0.16–0.81 on f67r1). The labels are just "Chinese-looking" in general (k/ch/s-heavy), and no list fits better than any other.  
- Only exception: seasonal months 孟春 … 季冬 on the f67r2 red ring, rank 0.010. Not significant with 16 tests.  

## By eye (U, 2026-12-23; world knowledge, no test)  
- **The f67r1 labels look two-syllable** (o-ta-l-dy, se-aiir, so-saiir, sheo-sam, ykee-ody), not like single branch names 子丑寅卯 or single numbers.  
- **oteey dar:** oteey = 天, so 天 + nar/mar. Two-character 天- terms of a 12-circle: 天馬 (horse sign?), 天南, 天河.  
- **sheosam** ends in sam = 三 sam (MC, Min, Cantonese saam): 初三 "third day", 十三, or a 三-term.  
- **otaldy ≈ 大梁 tai-liaŋ**, one of the 12 Jupiter stations (12次; Dunhuang-like ta + l + dy = liaŋ). Its neighbours don't follow the station order, though: otoky ≠ 實沈, dalary ≈ 降婁 kaŋ-lau only in -lar-.  
- **The f67r2 red ring is full of kchy** (kch = aspirated kʰ/tsʰ): kchy, okchy, ykchy, kchey, ykchys, chykchs, ykchos. kʰi is 氣 qi in Min, Tang and Middle Chinese (khjɨjH). Each month carries a 節氣 and a 中氣 in the calendar, so a ring of 12 month entries repeating 氣 fits. With y- = 月 (see above), ykchy would read 月氣 "month qi". Guess only: kchy is also 起, 器, 七 or 妻.  

## kchy: how often, where, and 星期? (U question, C counts, 2026-12-23)  
- The kchy family (kchy, okchy, qokchy, ykchy, kchey, okchey, qokchey, ykchey) has 245 tokens. It is herbal-heavy: 59 % on herbal pages, which hold 30 % of all words. It isn't a calendar word in general.  
- **On the f67r2 red ring, 9 of 28 words contain kch (32 %), against 2.7 % of all words: 12×.** The concentration is real, but it is one ring.  
- 星期: 星 seŋ would be s + edy (sedy/shedy). No s-word stands before kchy; the words before it are chy 8, qotchy 6, daiin 5, dy 4. Also, 星期 meaning "week" is a 19th-century word (before that 七曜 "seven luminaries"). Older 星期 meant the night the Cowherd and Weaver stars meet (七夕). So 星期 is unlikely for a 15th-century text.  
- 氣 still fits: the Bencao opens every herb with 氣味 "qi and taste". With d = m, 味 = dy: kchy + dy 4×, dy + kchy 4×, against 2.1 expected each. Weak.  

## f67r2 whole page by eye (U, 2026-12-23; no test)  
Layout: red ring of 12 groups (lines 1–12), 12 sector paragraphs (13–51, each with <%>), 12 face labels (52–63), 8 more labels (64–71), bottom paragraph (72–74).  
- **Three vocabularies.** The ring is k-heavy (yk-, kch: 9 of 28 words). The sector paragraphs are full of short a-syllables. The face labels end in -dal/-dar/-dy.  
- **The paragraphs repeat a formula of a-syllables:** s ain aldy (13), ydchos ain ar amy (19), sain am ar (21), okeo r aiin am (27), okain am (28), dosar odas air alaiin (32), daiin aiin os (43). A 12-sector sky chart would give each sector a measure, such as degrees 度 or the width of a lunar mansion. These look like numbers or units, not names. Compare the earlier question whether al/ar/ain are numbers.  
- **The face labels:** qotoear, dchdar, y saldal, ytodal, tol daiin, otar dy, cho dal, ytchodly, octhys, ytokar, otolor, okodar. Six end in dal/dar. Three start with yt(o)- (= 月 + to?). yto also stands alone in the paragraphs (26 yteoor yto ykor; ytor 36, ytoaiin 37, yteos 40, ytody 29).  
- **星期:** only shekchy (ring 4). The bottom paragraph doubles ykchey ykchey (73), which would be 月氣 月氣 under y- = 月.  

## f67r2 sector paragraphs as measures (U, by eye, 2026-12-23)  
Sector = paragraph in ZL order (lines in brackets; the last short line is a separate label in some sectors).  
| sector | lines | text |  
|---|---|---|  
| 1 | 13–15 | opodchol **s ain aldy** · soeey doiin oldy · [dolchsody] |  
| 2 | 16–18 | oda(eiin) okoes oekain y · otchey soraiir dy · qopchy daiin dal |  
| 3 | 19–22 | ydchos **ain ar amy** · chocfhy saral · **sain am ar** · [okal] |  
| 4 | 23–25 | oparchy salsain · sodar **ofar ar** · ydam |  
| 5 | 26–28 | yteoor **yto** ykor · okeo r **aiin am** · [okain am] |  
| 6 | 29–31 | ytody saiin · ochol olol · [opcholdy] |  
| 7 | 32–34 | dosar odas **air alaiin** · dokan oear odal · [ofar oeoldan] |  
| 8 | 35–37 | chol diin okol · ytor daiin or · [ytoaiin] |  
| 9 | 38–40 | otoldos octhole · sor chedaiin dy · yteos oiin og |  
| 10 | 41–43 | ytoeopchey chekody · sosho chos ockhy · daiin **aiin os** qsg |  
| 11 | 44–47 | ofydy sheody aiin · ycheody es odaiiin · yekees oraly · [yfain] |  
| 12 | 48–51 | todaiin dain dy · os choer aiin · choee(a) sal · da(d)aiin |  
- **s + a-syllable in 7 of 12 sectors:** s ain, sain, salsain, saiin, saral, sal, s air (label 64), plus sodar, sor, sosho. Chinese measures of a sky sector use 十 "ten" (MC dzyip; Min tsap, Cantonese sap, Dunhuang ɕib), 三 sam and 四 si. Under the key, 十 = sal/sar (stopped -p as -l) and 三 = sam or s + am.  
- **Other number words the key allows:**  
  | word | EVA | where |  
  |---|---|---|  
  | 度 "degree" (MC duH, Min too, Cantonese dou) | to, yto | sectors 5, 8 |  
  | 分 "part, minute" (MC pjun, Cantonese fan) | fain, ofar | yfain 11, ofar 4 and 7 |  
  | 萬 "ten thousand" (MC mjonH, Min ban, Cantonese maan; d = m) | dain | sector 12 |  
  | 一 "one" (Dunhuang ʔir) | or, ol | |  
  | 二 (Hakka ŋi) / 五 (Cantonese ŋ̍) | y alone | sector 2 |  
  | 千 tsʰian | chaiin | |  
- (U) If so, a sector text reads like "name + count + 度/分". Each paragraph would close with its measure: ain ar am, aiin am, air alaiin, aiin os.  
