# Chinese / Sino-Tibetan written phonetically  

## ★ Coarse-phonetic structure: two onset series (probes/onset_coda.py, 2026-12-20)  
Sound-free, dialect-free evidence of a syllable-internal rule like Chinese co-occurrence constraints.  
- word = prefix (qo/q/o/y/a) + onset + … + coda; observed/expected onset × coda counts (ZL 3b)  
- series A — onsets d, s, r (also f, p): prefer codas aiin / aiir / m (d+aiir 3.04, s+aiir 2.90, r+m 2.80, d+aiin 2.31), avoid dy / ey / y / o (d+ey 0.27, s+dy 0.37)  
- series B — bench onsets ch, sh, cth, ckh, cph, cfh: prefer y / ey / o, avoid aiin / aiir / m (ckh+aiin 0.13, ch+aiir 0.20, sh+aiir 0.23; cth, ckh, cfh + aiir never)  
- neutral — gallows k, t combine with both (0.8–1.2)  
- Sinitic parallels (initial–rime restrictions exist in every variety, details differ): Middle Chinese rhyme tables' 等 divisions restrict which initials meet which rimes; labial dissimilation, kept in Cantonese/Yue and Hakka (labial initial turned -m/-p into -n/-t: 凡 faan, 法 faat); Old Mandarin (Zhongyuan Yinyun 1324) has its own restrictions. NOT Mandarin j/q/x — that palatalization is 17th–18th c. and Mandarin-only → reading: two initial series, each with its own rime class  
- caveats: gaps mostly 0.2–0.5, not the near-zeros of real Chinese gaps; p/f do not avoid m, so either m ≠ -m or p/f are not labial  
- Jorge Stolfi (1997–2018): word structure resembles Chinese syllables; tonal language without tone marks  
- our notes: binomial word lengths, entropy, reduplication (cf. the shi poem); see beliefs.md  
- https://www.ic.unicamp.br/~stolfi/voynich/02-01-18-chinese-redux/  

## ★ Entropy: alphabetic Chinese matches the Voynich h1/h2 (probes/entropy_languages.py, 2026-12-20)  
Same method for all: characters plus word space, first 150,000 characters; Chinese romanized syllable by syllable.  

| text | h1 | h2 |  
|---|---|---|  
| Voynich EVA | 3.88 | 2.21 |  
| Latin (Caesar) | 4.02 | 3.31 |  
| 西遊記 pinyin, tones / toneless | 4.21 / 3.87 | 2.20 / 2.25 |  
| 紅樓夢 pinyin, tones / toneless | 4.21 / 3.88 | 2.21 / 2.27 |  
| 西遊記 jyutping, tones / toneless | 4.29 / 3.84 | 2.37 / 2.40 |  
| 西遊記 pinyin toneless, zh ch sh ng as one letter | 3.92 | 2.39 |  
| 西遊記 Sino-Vietnamese readings, tones / toneless | 4.66 / 4.06 | 2.80 / 2.50 |  
| 西遊記 Tang Middle Chinese readings (Unihan kTang, 90% covered) | 4.37 | 2.64 |  
| Tibetan, classical (Blue Annals, Milarepa), Wylie | 4.12 | 2.93 |  
| Mongolian, modern Khalkha, Cyrillic | 4.43 | 3.49 |  

- Toneless Mandarin is almost exactly the Voynich text in both numbers; Cantonese (with -p -t -k -m codas) is close.  
- Losing the tones lowers h1 (fewer symbols) and barely moves h2. The low h2 comes from the rigid syllable (onset + medial + nucleus + small coda set) written letter by letter, not from the tones.  
- Ranking: Mandarin 2.2–2.4 < Cantonese 2.4 < Sino-Vietnamese 2.5 < Tang Middle Chinese 2.6 < Tibetan 2.9 < Latin 3.3 < Mongolian 3.5 < Arabic 3.60 < Hebrew 3.66 (abjads, the Wikipedia texts of probes/key_fit.py; 2026-12-22). Only the Sinitic readings come near the Voynich text; the Yuan court's other languages and the Semitic abjads do not, so the narrow Arabic lead in the held-out key fit (chinese_facts.md → Same test with our reading built in) is not an entropy match. Pinyin's digraphs account for 0.14 of its low h2.  
- A 14th-c. variety sits between: Old Mandarin (no stop codas, -m kept) near modern Mandarin, a southern variety with -p -t -k near Cantonese/Vietnamese, 2.4–2.5.  
- Caveats: the texts are Ming vernacular novels read in modern or Tang readings, not a 14th-c. text; Wylie spells Tibetan's silent prefixes; Mongolian is modern.  

### Control languages: the low h2 is not special to Chinese (entropy_languages.py --controls, 2026-12-31)  
Measured only as a control, no reading attempts. The Chinese rows are spaced syllable by syllable, so their fair partners are the syllable rows. Full table: probes/entropy_controls.out.  

| text | h2 | link to the next unit, % | different units in 37,000 |  
|---|---|---|---|  
| **Voynich words, running text (35,070)** | **2.14** | **6.6** | **7170** |  
| Mandarin / Cantonese / Tang syllables | 2.25 / 2.40 / 2.64 | 0.5 / 0.4 / 0.8 | 390 / 532 / 1520 |  
| Hawaiian / Māori / Japanese syllables | 1.88 / 1.95 / 2.11 | 6.2 / 4.5 / 7.5 | 128 / 118 / 208 |  
| Hawaiian / Māori / Japanese words | 2.66 / 2.72 / 2.91 | 6.2 / 2.7 / 2.3 | 1769 / 3180 / 7392 |  
| Vietnamese syllables, without / with tone marks | 2.88 / 3.12 | 1.3 / 2.5 | 1853 / 2696 |  
| Latin words (30,880) | 3.31 | 1.1 | 8373 |  

- (C) Any language with strict syllables, written syllable by syllable, gets an h2 as low as the Voynich. It speaks for strict syllables, not for Chinese.  
- (C) No row has all three: every syllable row has far too few different units, every word row a too high h2.  
- (C) The link to the next word is weak in Chinese syllables and strong in the Japanese, Hawaiian and Māori ones.  
- Caveats: modern encyclopedia texts; the Hawaiian is partly machine-translated nonsense; Hawaiian, Māori and Japanese syllables were cut by rule out of words, which can raise their link; Thai and Burmese are measured in their own scripts, so their h2 cannot be compared with Latin letters.  

## Word ≠ syllable; the qo prefix (2026-12-20)  
- **How fast new types appear** (probes/entropy_languages.py vocabulary_growth(); distinct types after 5k / 10k / 20k / 37k tokens):  
  - Voynich words: 1936 / 3325 / 5478 / 8449  
  - Voynich skeletons (e, a, i removed): 1507 / 2509 / 3867 / 5539  
  - toneless pinyin syllables: 338 / 360 / 378 / 390  
  - toned pinyin syllables: 707 / 812 / 921 / 1009  
  - Tang Middle Chinese syllables: 937 / 1148 / 1353 / 1520  
  - toneless syllable pairs: 3780 / 6784 / 11527  

  A Voynich word is not one syllable, not even a toned Middle Chinese one. Its vocabulary grows between single syllables and two-syllable words, as expected for one- and two-syllable words mixed (or one syllable plus affixes), which is how Chinese words actually run  
- **Repeated neighbours** (repeats()): the Voynich text has identical neighbouring words at 7.8 per 1000 pairs (O/E 2.53 against word frequencies). Chinese syllables in 西遊記 run 9.1 per 1000 with tones (O/E 2.29, reduplication like 青青, 漸漸) and 11.7 without (homophones added). The famous Voynich repeats are within the normal Chinese rate  
- **qo-** (15% of text words) binds forward:  
  - It rarely ends a line (8% of line-final words against 17% mid-line).  
  - It follows words ending in -y (O/E 1.83) and avoids -n, -l, -r endings (0.33–0.54).  
  - It alternates with o- and with nothing: qokeey 303, okeey 157, keey 49.  

  By position it is a proclitic or first element: 一 (numeral before a measure word), 以 (instrument, as in 以水煎 "boil with water"), or a recipe verb (去 remove, 入 add). It cannot be the sentence-final 也; the line-final -y/-dy endings (dy O/E 3.6 at line end) fit 也 by position instead. Most common in the bath section (24%), rarest in the herbal (9.5%) and astronomical (6%) sections  

## Four sound-free angles (probes/phonetic_angles.py, 2026-12-20)  
- **Signs that swap** (minimal pairs, O/E against glyph frequencies): c/s 9.6 (ch/sh), a/o 7.4, n/r 6.6 (aiin/aiir), m/n 5.9, k/t 4.4, f/p 4.1, l/r 3.9. The gallows form two pairs, {k t} (weight 4698) and {p f}, with p/t weaker: like two places × two manners (the Chinese initial tables run in such rows: p ph b m, t th d n …). ch/sh is one more pair of the same kind (an affricate against a fricative, ts : s?)  
- **Two ending families**: aiin, aiir and m swap with each other and share an onset profile (cosines 0.88–0.96), while dy, y, ey, o and s form the other family (0.94–0.99); l and r sit between. This fits nasal codas (-n, -ng, -m, freely confused as in dialects that merge them; Mandarin merged -m into -n by the Ming) against open/vowel endings. Shares: nasal-like family about 21% of word ends, against 36% nasal syllables in Mandarin and Cantonese (Cantonese 50 open / 36 nasal / 14 stop)  
- **Particles by position**: am ends a line in 57 of 71 cases (O/E 6.7), dam 53/77, dy 87/203; line starts favour s- and d- words (sol 36/56, sain, saiin, sar, dor, dair, dain). Candidates for sentence-final particles (也 矣 焉) and sentence openers (夫 若 是 所). Caveat: line-final -m may instead be a scribe's line filler  
- **Herbal template**: no fixed-formula words at the head of herbal pages (Negatives/ring_alphabet_spelling.md)  

## Binome test: rhyme yes, alliteration no (probes/onset_coda.py binomes(), 2026-12-20)  
Chinese two-syllable words favour a shared initial (双声, 参差) or a shared rime (叠韵, 窈窕). Adjacent word pairs in a line, against the same line shuffled 200×:  
- same coda, other onset: 3704 vs 3380, O/E 1.10 (about 6 SD): adjacent words rhyme  
- same onset, other coda: 3262 vs 3245, O/E 1.01: no alliteration  
- both shared: O/E 1.14 (near-repetition, already known)  
Only half the binome pattern; the rhyme excess may also be the known habit of runs like -dy -dy  

## Chinese 18s and alphabets vs the f57v alphabet (2026-12-20)  
- 18 hou per season: 五日谓之候，三候谓之气，六气谓之时 (Suwen 六节藏象论) → 6 qi × 3 hou; seasons start at the 四立 (立春 …), the equinox/solstice (二分二至) opens the 4th qi  
- 18 Earth days per season: 脾者土也，治中央，常以四时长四脏，各十八日寄治 (Suwen 太阴阳明论): Earth rules the last 18 days of each season, 4 × 18 = 72 days, like each of the other four phases (5 × 72 = 360) — days, not hou, so only a number parallel  
- alphabets did exist: 'Phags-pa script, made for Kublai, official 1269, 41 letters per the Yuan shi (letters listed in Fashu Kao 1334) — Polo's time and court; the Song rhyme tables' 36 字母 "letter mothers" (initials, from Shouwen's 30), grouped by place of articulation; the 10 stems 甲乙丙丁 … serve as A B C D in lists  
- none of these Chinese-made scripts has 17/18 signs or groups of 3: 'Phags-pa/Tibetan order runs in 4s (ka kha ga nga …), the 36 initials in 4s and 5s  
- **Old Uyghur alphabet: 18 letters, also counted 17** — the Sogdian-derived script of the Uyghur clerks of Yuan China, parent of the Mongol script (Sims-Williams 1981 "the eighteen letter Old Uyghur alphabet"; Pandey's Unicode proposal L2/18-126 lists 17 letters; Baidu: 18 minimum, 23 maximum). An alphabet in use at Kublai's court with exactly the 17/18 count; the 3 matres lectionis (aleph, waw, yodh) carry the vowels  
- **16 → 18 arhats (十八罗汉)**: Xuanzang's text has 16; China added 2 in the late Tang–Song, standard in Yuan temples; Japan kept 16. A list that grew by a disputed pair, like Tail + Swallow  
- **十八界 (18 dhātu)**: Buddhist 6 sense organs × 6 objects × 6 consciousnesses = 3 groups of 6, the shape of 6 qi × 3 hou turned around  
- lunar stations: 28 宿 (an early 27 also used, 宿曜經 27 from India); no 17/18-station Chinese system found  
- other 18s: 十八层地狱 (hells), 十八般武艺 (weapons), 十八学士; 17: 十七史 (Song histories); 中华新韵 18 rhyme groups (1941, too late)  
- sources: https://en.wikipedia.org/wiki/Uyghur_alphabets , https://www.unicode.org/L2/L2018/18126-old-uyghur.pdf , http://iupress.istanbul.edu.tr/journal/tuded/article/sogd-ses-sistemi-ve-uygur-alfabesinin-kokeni?id=272692 , https://en.wikipedia.org/wiki/Eighteen_Arhats , https://blog.sina.com.cn/s/blog_3f28a6260100nr3t.html (協紀辨方書: 土于四立之前各旺一十八日)  
- sources: https://huangdineijing.org/docs/su_wen/tai-yin-yang-ming-lun/ , https://www.unicode.org/wg2/docs/n2622.pdf , http://www.chinaknowledge.de/Literature/Script/phagspascript.html  

## What the Chinese-world 17/18 systems suggest for the f57v alphabet (2026-12-20)  
Uses the user's Greek alignment in number_abc_mapping.txt (󿐔 = 0/ω, 󿐚 = α … 󿐗 = ξ, then two unassigned end signs).  
- **Old Uyghur, the strongest lead** (Pandey, Unicode L2/18-126):  
  - letters in Aramaic order, like Greek: ʾ β γ w z x/q y k δ m n s/š p c r t l = 17; an 18th, shin, is samekh + a diacritic, a separate letter only in early manuscripts (Clauson). So the 17/18 count turns on one sign that is either one letter or a base plus a mark — the same choice as splitting 󿑫 = 󿐀 + (󿑮 +) 󿐁  
  - letters Sogdian–Uyghur dropped from the Aramaic order: daleth (δ written with lamedh's shape), he, teth. In the ring, the slots the user aligns with δ, ε, θ hold 󿐛 (EVA v, 1 token outside f57v), 󿐜 (EVA x, 34) and 󿑩 (@169, ring only): the three ring signs nearly absent from the text that have no common equivalent (@170, @171, @172 have the user's equivalents i+?, i+n, q). A list written in the full Greek/Semitic order by someone whose working script lacked d, h, ṭ would look like this. Post hoc: the alignment was not made blind to rarity  
  - l in Old Uyghur is "hooked r", resh plus a hook, in last place; the user's λ slot holds 󿑏, which looks like 󿐃 (EVA r), and the end sign 󿑀 (@172) is noted "≠ 󿐃 'r'", i.e. r-like  
  - homographs: gimel and heth share initial and medial forms; nun looks like aleph except at word end (a tooth, told apart by a dot); samekh and shin share a base. "One double where another is missing", the user's sign of confusion at slots 11–13, is the normal state of this script  
  - every letter has initial, medial and final forms, and aleph/nun teeth run in chains: compare the fixed word positions of Voynich glyphs and the minim runs i, ii, iii before n  
  - the script was written horizontally right to left before it turned vertical; used 8th–17th c., at the Yuan court (Juyong Guan inscription, 1345), alongside Chinese, 'Phags-pa and Arabic  
- **16 → 18 arhats**: the two additions are appended at the end. The user's alignment has the same shape: ω + α…ξ fill 16 slots (with 󿑫 split), then the two signs with no Greek value, 󿐅/󿐌 (EVA c) and 󿑀 (@172), are appended. In Old Uyghur the two late letters, l (r + hook) and š (s + mark), are also made from older ones. The common arhat pair, Dragon-tamer and Tiger-tamer, are the azure dragon (east) and white tiger (west), the quadrant animals of the 28 lodges  
- **18 Earth days**: in the oldest scheme (月令), Earth gets one slot, late summer, before 立秋 (Leo 15°); the 4 × 18 version is later (白虎通). A season of 90 days = 72 for its phase + 18 for Earth = 18 hou: two different 18s and two 72s (72 hou, 72 days per phase) in one calendar, easy for an outsider to conflate. On the zodiac pages, rings of 18 figures occur only on Leo (f72v3) and Virgo (f72v2), both 18 + 12; the Earth block falls only in Leo, so this is a number parallel only  
- **十八界**: the canonical order runs per sense (eye, form, eye-consciousness; ear …), 6 triads like 6 qi × 3 hou; neither the triads, the columns nor the sextets cluster in the text (Negatives/ring_alphabet_spelling.md)  

## Alphabetic writing of Chinese, 13th–15th c. (research 2026-12-20; facts with URLs, unverified marked)  
- **Tanksuqnama** (Rashid al-Din, Tabriz 1313):  
  - What survives: volume 1 of 4, one manuscript, Aya Sofya 3596. It is the Mai jue 脉诀 pulse poem with Chinese commentaries, the Chinese verse written in Persian script with Persian glosses set diagonally below.  
  - Illustrations: 23 (7 anatomical, 8 cosmological in the I Ching tradition, 3 organ–heaven–earth maps, 6 pulse charts). No herbal survives. It was never copied and never left Tabriz/Istanbul. https://comparative-guts.net/arabic-and-persian-materials/ , https://www.academia.edu/76257346/  
  - The Persian transcriptions record Old Mandarin colloquially. Spellings vary by speaker: some match the capital, some mix in southern features, and the stop codas are inconsistent (Shen Zhongwei, A Phonological History of Chinese, 2020, ch. 8). https://www.cambridge.org/core/books/abs/phonological-history-of-chinese/old-mandarin-the-persian-transcriptions/51D4DE93096B6ED84F10C7FA3546F37A  
- **Rashid's History of China** spells titles as words: chingsang 丞相, finjan 平章, Sin Shin 先生.  
- **'Phags-pa (Menggu Ziyun)**: no tones; homophones differing in tone are spelled alike; stop codas gone (獨 = 毒 = tu); one block per syllable. https://babelstone.co.uk/Phags-pa/MengguZiyun.html  
- **Old Uyghur script**: whole Chinese texts (the Thousand Character Classic) written phonetically, one to three syllables to a word, in a northwestern dialect. https://www.orientalstudies.ru/eng/images/pdf/p_wmo_2_2015_01_umemura_zieme.pdf  
- **No Chinese** in the Rasulid Hexaglot, and none in the Codex Cumanicus [unverified]. The Hua-Yi yiyu (1389) writes Mongolian in Chinese characters, the reverse direction.  
- The only Persian-route proposal for the Voynich manuscript is a blog (voynichrevisionist.com, 2025); there is no peer-reviewed work.  
- **For the hypothesis:**  
  - Toneless spelling was the norm in every period system.  
  - Syllables were written apart in 'Phags-pa, but Yuan Uyghur-letter sutras join 1–3 syllables to a word, as Voynich words seem to do (uyghur.md).  
  - Stop codas were gone in Old Mandarin and only partly kept in the Persian spellings.  
  - The one illustrated Chinese medical book in the Ilkhanate has anatomy and pulse charts, no herbal.  

## Transmission route for Chinese calendar knowledge (verified 2026-12-20)  
- Zij-i Ilkhani (Nasir al-Din Tusi, Maragha, completed 1272) has a chapter on the Chinese calendar (Tarikh-i Khita), from the Daoist Fu Mengzhi who came with Hülegü; copied into al-Maghribi's zij, later called "Chinese-Uighur" (Ulugh Beg, c. 1445) — Isahaya, SCIAMVS 14 (2013); van Dalen et al., ZGAIW 11 (1997)  
- Greek: Chioniades (c. 1300, Trebizond/Tabriz) translated Persian tables; Chrysococces' Persian Syntaxis (1347, Constantinople) adapts the Zij-i Ilkhani itself (Mercier 1984); Meliteniotes' Tribiblos (c. 1350) repeats it — whether the Chinese chapter came along is unverified  
- European frame for "letters = signs": Sefer Yetzirah (pre-10th c., widely read in medieval Europe) assigns the 22 Hebrew letters to 3 elements, 7 planets, 12 signs/months (from memory)  
- https://www.ensani.ir/file/download/article/1601981657-10316-98-14.pdf , http://constantinople.ehw.gr/Forms/fLemmaBody.aspx?lemmaid=7601  

## Which Chinese? Lost varieties and alphabetic precedents (2026-12-20, from memory)  
- documented varieties are a small sample: Middle Chinese (Qieyun 601) is a literary compromise of categories, not a spoken dialect; Old Mandarin (Zhongyuan Yinyun 1324) gives categories, not sounds; Yang Xiong's Fangyan (c. 1st c. BCE) shows regional diversity in words only  
- lost or inferred: ancestors of Min (not derivable from the Qieyun), Wu, Yue, Hakka, Gan, Xiang; Old Northwest Chinese (Gansu/Dunhuang), known only through Tibetan-script spellings; Yuan-era "Han'er" Mongol-mixed Chinese, in traces in documents and plays; undocumented trade/frontier speech of the Silk Road and Mongol camps  
- precedents for Chinese written in a foreign alphabet without tones, in or near the period: Tibetan-script Chinese (Dunhuang, 8th–10th c.), 'Phags-pa Chinese (Menggu Ziyun, c. 1308), later Hangul transcriptions (15th c.) and Arabic-script Chinese (later called Xiao'erjing)  
- consequence: a phonetic Chinese would reflect the variety the scribe heard, through the scribe's own ear → test only variety-invariant structure (monosyllables, small coda set, initial–rime restrictions), never reconstructed sound values  

## ★ Codas match the whole Chinese sphere (probes/sound_classes.py, 2026-12-21)  
Same 50,000 characters of 西遊記 read in Mandarin, Cantonese, Sino-Korean, Sino-Vietnamese and Tang Late Middle Chinese (Unihan), against EVA words (ZL 3b) with candidate codas -dy 󿐉󿐗 = ng, -in 󿐀󿐁 = n, -m 󿐄 = m, -l 󿐚 / -r 󿐃 = the old stop/-r coda (full mapping with Unicode: beliefs.md → Current sound mapping). The dialect itself may be lost; what all varieties share counts.  
- -n: EVA 15.4 % of words; varieties 15.3–18.5 %  
- -ng: EVA 17.5 %; varieties 17.1–17.8 %  
- -m: EVA 2.6 %; varieties 3.2–3.7 % (Mandarin 0: merged into -n)  
- -l/-r 30.6 % against stop codas -p -t -k together ≈ 13 % and open ≈ 50 % (EVA open 33.9 %): -l/-r would be the merged entering-tone coda (as in the northwestern -r < -t and Sino-Korean -l) plus about 17 % open syllables; then open ≈ 51 %, as in every variety  
- ★ With y- = ŋ- (not a prefix) and k = k/g/h, onsets come to distance 0.20 from the cluster mean (Cantonese 0.21, Tang 0.22, against 0.27 before): K 18.0 vs 17.6 %, NG 5.0 vs 2.0 % (Tang 4.0); still missing m- and f-; d (10.3 vs 4.2 %) and l (10.0 vs 5.2 %) remain twice too frequent. Earlier reading, for comparison:  
- Onsets fit less well (distance to the cluster mean 0.27 vs 0.24–0.45 between the varieties themselves; Sino-Vietnamese is the outlier): t = T (13.2 vs 12.3–19 %), ch = affricates (16.5 + benched gallows 2.7 vs 10.6–24.5 %), sh + s = sibilants (12.2 vs 13–16 %), p (+f) = P (3.8 vs 5.2–8.6 %) fit; k (19.5 %) is about twice K and fits K + H (cluster 17.6 %); l (10 %) is about twice L and fits a merged n/l; EVA has no candidate yet for m-, ng-, f-, h- and too few zero onsets (7.1 vs 11.6 %). A free many-to-one search (distance 0.27 → 0.18) keeps k, ch, t, l, sh, p, f as proposed and only shuffles d, r, s and the zero onset: overfitting, not evidence  


## Does the Chinese reading go with the ring on 17.md? (C, 2026-12-26, asked by the user; no new test)  
- **Ring as sounds (Isidore's alphabet): no.** The two keys disagree sign by sign: 󿐉 d is B there and n/m here, 󿐣 t is M and t, 󿐗 y is R and ŋ. Near misses only: 󿐢 k = Ζ and ts/tɕ, 󿐌 c = S and part of ch. The text would need its own sound key, and the ring would only be a borrowed list.  
- **Ring as numbers: possible in principle.** A word = number of the initial + number of the rhyme, as in a rhyme table. Weakened already (table_coordinates.md): in Chinese the two halves are strongly tied, in the Voynich nearly free.  
- **Weights: the arithmetic goes together, but does not decide.** 1 斤 = 16 兩 as 1 pound = 16 ounces = 32 Lot; Chinese weight sets of 1 2 4 8 兩 and 1 2 3 6 12 銖 (Chu bronze rings, from memory, not checked). But the inner row of f57v holds 14 of the numbers 1-17, so almost any weight set can be found in it; only the order 1 2 4 8 counts, and that has a 5 in it.  
- **Person who could join both:** a Latin-trained friar in Yuan China, with Isidore's list from the book and the language by ear. A story, no evidence.  

## Do the weight names sound like the ring signs? (U, 2026-12-26)  
User's question: ban, liang, er down the weight table of 17.md; could m 󿐄 be read 4?  
| Sign | Counted in Lot | Counted in 兩 |  
|---|---|---|  
| 󿐔 o 1 | 半兩 – no | 一 it, ʔir (numbers.md: yi) |  
| 󿐚 l 2 | 兩 lioŋ, lian, ljaŋ – yes | 兩 – yes |  
| 󿐃 r 4 | 二兩, r = 二 as on f49v; r-sound only in Wu | 四 si, numbers.md: "si", sign close to 󿑏 |  
| 󿐄 m 8 | 四兩 needs m = 四 si | 八 pat or 半斤 pan, numbers.md: mba / ba |  
| 󿐌 c 16 | 半斤 – no | 斤, Wu cin |  
- m = 4 is in no earlier note. 4 is 󿐌 c on f49v and 󿐃 r on the ring. Of 39,018 words only 12 begin with m, 11 of them the lone sign, so it hardly begins a syllable si. As a bare number sign it stays possible.  
- Counted in 兩 every line has a match, and 半斤 = 八兩 makes both names of 8 begin with p.  
- Not circular for f49v (corrected 2026-12-26 by the user): the sounds are the EVA letters, named by others without Chinese in mind; the comparison with yi er san si wu liu qi ba came afterwards (voynich.md, 2023-11). r = er, v = wu, p = ba and c = si are untouched EVA; only o = yi was adjusted, with ʿain, German ein and yi(n) behind it.  
- On the ring the later adjustments are 4 = si (EVA r) and 8 = mba (EVA m). So the untouched matches in the weight table are l = liang (both ways of counting), r = er (Lot) and c = cin (兩).  
- Condition: EVA letters were chosen mostly by shape. The match counts as sound only if the signs sound like the letters they resemble.  

## Can one page or one lock decide it? (U, 2026-12-26)  
(U) Many dialects and many tweaks allow many readings; nothing nails one down. Best would be one page where much makes sense in Chinese. None is known, maybe because it is not there, maybe because the approach is wrong. The same holds for the European readings.  

**Link between neighbours, no key and no dialect** (probes/chinese_lock.py): how much more often a pair of neighbours comes back than on a stirred page.  
| text | page stirred | first and last signs kept in place |  
|---|---|---|  
| Voynich words | 2.46 | 1.35 |  
| Chinese medical syllables, six varieties | 2.7-4.9 | 1.30-1.57 |  
| Latin / German words | 0.75 / 1.39 | 1.25 / 1.31 |  
| Latin / German syllables | 4.1 / 5.6 | 1.07 / 1.07 |  

- A Voynich word links to its neighbour like a Chinese syllable or a European word, not like a European syllable. It does not separate the first two.  
- If the text is Chinese, few syllables can be misspelled: with 30 % wrong at random the link (page stirred) of the medical text falls to 1.4-2.0, below the Voynich. So "badly heard Chinese" is not a free excuse.  
- First sound × ending with plain EVA sounds: no likeness to any Chinese variety (-0.14 to 0.05; dealt keys as good or better in 32-82 %).  

**Every page alone, our key, 12 varieties** (probes/page_reading.py, 202 pages): the best page is no better than the best page of a nonsense key (medical texts 3.7 against 4.1-5.0; Buddhist and verse 4.7 against 4.1-5.0).  
- By eye the best is f103v in Hakka, with 鍼刺 "needle prick", 病 "illness", 箭翎 "arrow feather" in one line; the words round it make no sense and every second syllable has no character.  
- (C) So with this key there is no such page. A different key is not ruled out.  
