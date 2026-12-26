# Voynich manuscript — established facts  

**⚠️ Fact number one: one Voynich word carries too little for one whole word of a European language.** About 10 bits a word, h2 about 2.2 (Latin 3.3), two or three real choices per word and the same few endings over and over. No key, shift, ring or gap count changes that. An idea that reads one word as one Latin, German or Hebrew word is not worth a run.  

**⚠️ Fact number two: one Voynich word is not simply one syllable or one letter either; there are far too many different words (user, 2026-12-26).** 39,018 words, **8,247 different ones**, 5,746 of them only once (all text, ZL transcription; don't count again). Chinese has about 400 syllables without tones and about 1,300 with them (Mandarin), some 3,800 in the Tang rhyme books. The commonest 400 Voynich words cover only 64 % of the text, 1,300 cover 78 %, 3,800 cover 89 %. So a syllable reading has to say why one syllable is written in many ways (free signs, filler, a shift carried over from the word before), and a reading by joined words has to say which parts are joined.  

**The same count, words cut by our Chinese syllable split** (`probes/syllable_count.py`, front marks o-/qo- left out; don't count again): 39,018 words = **53,653 syllables, 2,006 different ones**, 967 of them only once. The commonest 400 cover 93.3 %, 1,300 cover 98.7 %. 68 % of the words have one syllable, 26 % two, 5 % three or more. As many syllables of Chinese medical texts: Tang 1,063 different (400 cover 93.7 %), Cantonese 867 (95.6 %). The same words cut at random: 4,890 (81.7 %). Limits: 12 % of the pieces are a bare l, y, s or ch without a vowel; if these stay with their neighbour there are 3,793 different (84.2 %). Pieces without a vowel are normal in Chinese (user: zi, shi): in Mandarin readings of medical texts si/shi 2.7 %, zi/zhi 5.4 %, ci/chi 1.2 %, er 1.9 % of all syllables; a bare s makes up 2.8 % of ours. Where they stand: s last 70 %, alone 26 %; l first 61 %, middle 31 %; y first 82 % (that is the front mark y-, no syllable); ch first 97 %, often before a second bench (chckhy, chcthy). A piece tells 0.41 bits about the next (random cuts 0.28, Chinese 0.9 to 1.0).  

**Chinese and dialects: already measured, look here before measuring again.** Syllable counts, endings and starts: chinese_facts.md. Sound shares, with the unwritten vowels: sound_shares.md (bare l, s, ch, d 13 % of syllables, about the size of the missing i 14 %; so zi, shi, er would fill the gap). All dialect tables: dialect_sweep.md, theories/sloppy_dialects.md. A lost dialect: key_search.md, isomorph_cribs.md. New on 2026-12-26 (`probes/vowelless_dialects.py`, 1,386 tables): our bare s 2.9 %, ch/sh 2.3 %, l 4.1 %; in the middle dialect s + ɿ 1.9 %, ts + ɿ 6.3 %, er/l 0 %; s is reached by 474 tables, ts by 901, l only by 4 (highest: 8.6 % in a misread table). Open contradiction: chinese_facts.md finds no link between neighbouring Chinese syllables (Voynich 0.48 bits), free_spellings.py finds 0.9 to 1.0 (Voynich 0.41); the methods differ.  

How much a word tells about the next one (above chance inside the page, `probes/free_spellings.py`): Voynich A 0.05 bits, B 0.11; after the best merging of signs 0.15 and 0.27. Latin syllables 1.0, Bavarian syllables 0.8, Latin whole words 0.16, Bavarian whole words 0.44.  

Verifiable from the object, the archives or the transcription. Interpretation goes to beliefs.md / theories.md.  

## Object  
- Beinecke Library, Yale, MS 408. 23.5 × 16.2 × 5 cm  
- calfskin vellum (protein test 2014), from ≥14–15 whole skins; not a palimpsest (multispectral)  
- radiocarbon (Univ. Arizona 2009): parchment 1404–1438  
- iron-gall ink, quill; text and drawing ink microscopically alike; no lead  
- paints (possibly added later): azurite blue, copper-resinate green, red ochre, egg-white + chalk white  
- ~240 pages survive of ≥272; 18 of 20 quires; ≥14 folios (28 pages) missing; several foldouts (Rosettes = 6 panels)  
- quire numbers 1–20 in 15th-c. hand; folio numbers 1–116 in a later hand; binding not original (Collegio Romano period)  
- later retouching of faded text (Stolfi): f1r f3v f26v f57v f67r2 f71r f72v1 f72v3 f73r  
- Davis & Layfield 2026 (Digital Medievalist): bifolia were probably independent units (singulions) before binding; LSA finds the inner faces of a bifolio semantically closest to each other (not reproduced by our tf-idf probe); conservator: one sewing only → theories/original_order.md  

## Bifolios: pages per sheet (current binding, outer → inner; ✗ = lost)  
Checked 2026-12-21: ZL 3b ($Q/$B/$P) and the 2017 EVA file ($Q/$P) agree on quire and position for all 227 pages (EVA 2017 omits the f12 slot in Q2); losses as voynich.nu/descr.html; hands per bifolio as Davis 2025/26. Caveat: 57·66 may not be one original sheet (Davis: held by conservation tissue; Zandbergen disagrees). Panel order inside foldouts is ZL's.  
Folio = one leaf (recto r + verso v). Bifolio = one folded sheet = two conjoint leaves = 4 pages (foldouts more).  
Laid flat, a sheet shows on its inside the first leaf's verso + the second leaf's recto, and on its outside the second leaf's verso + the first leaf's recto.  

| quire | bifolio (sheet) | pages | lang / hand |  
|---|---|---|---|  
| Q1 | 1 · 8 | f1r f1v · f8r f8v | A 1 |  
| | 2 · 7 | f2r f2v · f7r f7v | A 1 |  
| | 3 · 6 | f3r f3v · f6r f6v | A 1 |  
| | 4 · 5 | f4r f4v · f5r f5v | A 1 |  
| Q2 | 9 · 16 | f9r f9v · f16r f16v | A 1 |  
| | 10 · 15 | f10r f10v · f15r f15v | A 1 |  
| | 11 · 14 | f11r f11v · f14r f14v | A 1 |  
| | 12✗ · 13 | (f12 cut, stub) · f13r f13v | A 1 |  
| Q3 | 17 · 24 | f17r f17v · f24r f24v | A 1 |  
| | 18 · 23 | f18r f18v · f23r f23v | A 1 |  
| | 19 · 22 | f19r f19v · f22r f22v | A 1 |  
| | 20 · 21 | f20r f20v · f21r f21v | A 1 |  
| Q4 | 25 · 32 | f25r f25v · f32r f32v | A 1 |  
| | 26 · 31 | f26r f26v · f31r f31v | **B 2** |  
| | 27 · 30 | f27r f27v · f30r f30v | A 1 |  
| | 28 · 29 | f28r f28v · f29r f29v | A 1 |  
| Q5 | 33 · 40 | f33r f33v · f40r f40v | **B 2** |  
| | 34 · 39 | f34r f34v · f39r f39v | **B 2** |  
| | 35 · 38 | f35r f35v · f38r f38v | A 1 |  
| | 36 · 37 | f36r f36v · f37r f37v | A 1 |  
| Q6 | 41 · 48 | f41r f41v · f48r f48v | **B 5** |  
| | 42 · 47 | f42r f42v · f47r f47v | A 1 |  
| | 43 · 46 | f43r f43v · f46r f46v | **B 2** |  
| | 44 · 45 | f44r f44v · f45r f45v | A 1 |  
| Q7 | 49 · 56 | f49r f49v · f56r f56v | A 1 |  
| | 50 · 55 | f50r f50v · f55r f55v | **B 2** |  
| | 51 · 54 | f51r f51v · f54r f54v | A 1 |  
| | 52 · 53 | f52r f52v · f53r f53v | A 1 |  
| Q8 | 57 · 66 | f57r f57v (ring) · f66r f66v | B, hands 1 + 5 (mixed) |  
| | 58 · 65 | f58r f58v · f65r f65v | A 3 |  
| | 59 · 64 ✗, 60 · 63 ✗, 61 · 62 ✗ | lost centre | |  
| Q9 | 67 · 68 foldouts | f67r1 f67r2 f67v2 f67v1 · f68r1 f68r2 f68r3 f68v3 f68v2 f68v1 | 4 (sewn through the wrong fold) |  
| Q10 | 69 · 70 | f69r f69v · f70r1 f70r2 f70v2 f70v1 | 4 |  
| Q11 | 71 · 72 | f71r f71v · f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 | 4 |  
| Q12 | 73 · 74✗ | f73r f73v · (f74 cut, stub) | 4 |  
| Q13 | 75 · 84 | f75r f75v · f84r f84v | B 2 |  
| | 76 · 83 | f76r f76v · f83r f83v | B 2 |  
| | 77 · 82 | f77r f77v · f82r f82v | B 2 |  
| | 78 · 81 | f78r f78v · f81r f81v | B 2 (drawing f78v → f81r across the gutter) |  
| | 79 · 80 | f79r f79v · f80r f80v | B 2 |  
| Q14 | 85 · 86 Rosettes foldout | f85r1 f85r2 fRos f86v4 f86v6 f86v5 f86v3 | B, hands 2 + 4 (mixed) |  
| Q15 | 87 · 90 | f87r f87v · f90r1 f90r2 f90v2 f90v1 | A 1 |  
| | 88 · 89 | f88r f88v · f89r1 f89r2 f89v2 f89v1 | A 1 |  
| Q16 | 91 · 92 ✗ | lost | |  
| Q17 | 93 · 96 | f93r f93v · f96r f96v | A 1 |  
| | 94 · 95 | f94r f94v · f95r1 f95r2 f95v2 f95v1 | B 3 |  
| Q18 | 97 · 98 ✗ | lost | |  
| Q19 | 99 · 102 | f99r f99v · f102r1 f102r2 f102v2 f102v1 | A 1 |  
| | 100 · 101 | f100r f100v · f101r f101v | A 1 |  
| Q20 | 103 · 116 | f103r f103v · f116r f116v | B 3 |  
| | 104 · 115 | f104r f104v · f115r f115v | B 3 |  
| | 105 · 114 | f105r f105v · f114r f114v | B 3 |  
| | 106 · 113 | f106r f106v · f113r f113v | B 3 |  
| | 107 · 112 | f107r f107v · f112r f112v | B 3 |  
| | 108 · 111 | f108r f108v · f111r f111v | B 3 |  
| | 109 · 110 ✗ | lost centre | |  

## Binding order: physical traces  
- drawings break off at the current binding: waterspouts on f78v continue across the gutter into pools on its conjoint f81r (Pelling); pictures on f84v and f78r join across a fold → these were facing pages at a former Q13 centrefold  
- paint offsets fit the CURRENT binding (33v|40r blue, 58v|65r green, 76v|83r arm; Davis & Layfield 2026, Zandbergen) → painting after the disorder; f78v→f81r is a drawing across the gutter, not an offset; Pelling's blue f84v↔f78r offset unconfirmed; Q13 was painted blue first, green added much later on top  
- the f84v quire mark sits on a bifolio now flipped and misplaced → quire numbers were written after the scramble  
- the upper-margin spill stain over quires 1–7 does not follow the current leaf order (f32v stain narrower than f33r) → spill came before the reorder; stain offsets show rebinding while still wet  
- Quire 9 (f67/f68 foldout): sewn through the wrong fold, quire mark on f67r1 instead of the last verso, unused sewing holes between 67v2 and 67v1  
- quire marks of Q6 ("9" in "29") and Q3 ("5" in "5t9") have downstrokes continuing onto pages now in another quire  
- Quire 4: f25/f32 and f26/f31 written by different scribes → hands alternate by bifolio; each bifolio is purely Currier A or purely B  
- herbal B sunflower-like plants scattered: f33v, f40v, f50r; "chicken scratch" marginalia on f66v (Q8) and f86v3 (Q14) suggest former neighbours  
- the 17th-c. foliation is written over the stains and follows the current order → reordering happened before ~1600 (Davis: later 1400s rebinding after the spill); f12 cut out after foliation  
- Pelling's reconstructed Q13: f76 f77 f79 f84 f78 | f81 f75 f80 f82 f83  

## Provenance  
- 1639 Georg Baresch letter to Athanasius Kircher: earliest certain mention  
- Jacobus Horcicky de Tepenec (ennobled 1608) name on f1r, visible under UV  
- 1665/66 Jan Marek Marci cover letter: "Dr Raphael" said Rudolf II paid 600 ducats  
- Collegio Romano (Beckx ex libris) → 1912 Wilfrid Voynich → 1930 Ethel Voynich → 1961 Anne Nill → H.P. Kraus → 1969 Yale  
- scans online since 2004; full digitisation 2020; multispectral scans of 10 pages 2024  

## Place of origin: the Alpine band, northern Italy – southern Germany (verified 2026-12-20)  
Each piece below is independent; together they narrow the place to the Alpine band.  
- vellum 1404–1438 (radiocarbon, Arizona 2009); the consensus range is "southern Germany, Switzerland, northern Italy", all within the Holy Roman Empire then (Wikipedia, citing Zandbergen)  
- swallowtail (Ghibelline) merlons on the Rosettes castle: mostly a northern-Italian form, closely linked with the Scaliger of Verona from the 14th c.; also found in central Europe (voynich.nu/origin.html)  
- Brewer (Macquarie): the zodiac symbols, a crown design and the merlons point to "the southern Germanic or northern Italian cultural areas"  
- German marginalia by early hands: f66r "der Mussteil", f116v "pox leber"  
- Romance month names in the zodiac centres (aberil, jong, iollet …): a later hand, Western Romance  
- experts disagree within the band: Panofsky 1954 "produced in Germany"; Toresella puts the herbal style and the script in northern Italy  
- Zandbergen's summary: "one way to describe the origin … is 'Alpine'", with Italian and German influences (a German in Italy, or people from both regions)  
- later provenance stays central European: Prague (Rudolf II, Horcicky, Baresch, Marci)  
- sources: https://www.voynich.nu/origin.html , https://en.wikipedia.org/wiki/Voynich_manuscript , https://www.iflscience.com/the-voynich-manuscript-appears-to-follow-zipfs-law-could-it-be-a-real-language-79136  

## Sections (conventional)  
- herbal 126 pp, astronomical/astrological 17 (incl. zodiac f70v–f73v), balneological ("biological") 20, cosmological 14 (incl. Rosettes, f57v), pharmaceutical 16, recipes ("stars") 25, text-only 8  

## Script and text  
- left to right; ~170,000 glyphs; 37,919 word tokens, 8,114 types (EVA counts vary with transcription)  
- core inventory ~20–25 glyphs + a few dozen rare ones, many hapax  
- four gallows f p k t (+ pedestalled cfh cph ckh cth), ascending above the line  
- word length almost always 2–10 glyphs; binomial-like length distribution  
- Zipf's law holds; ~10 bits per word; second-order conditional entropy h2 ≈ 2 (natural languages 3–4)  
- words repeat up to 5× in a row; ~1,000 labels, rarely repeated, rarely found near their own label in the running text  
- no obvious punctuation  
- strong positional rules (this corpus, probes/ring_sign_profile.py):  
  EVA q 99% word-initial; y 87% final; m 95% final; r 75% final; l 54% final; k t 84–88% medial; c never final  
- line is a unit (Currier 1976): line-initial/-final glyph counts differ from mid-line; S/Z-initial words ~0.1× expected at line start; one glyph (m) 85% line-final; no repeated phrase runs across a line break; first word of a line ~1 glyph longer (Vogt 2012)  
- line-final m/g is a line-wrap effect in language B: 22.2% of B lines that continue the paragraph end in m/g vs 8.4% of paragraph-final lines (ZL 3b, 479 paragraph ends; Bouchard Round 7, matched panels: 24.6% vs 8.4%)  
- within a line, a word after -n starts with o/qo 36.4% of the time, after -l 27.0% (our corpus; Bouchard Round 7: same sign on all 13 comparable sheets)  
- unreliable space before a-: a lone s 󿐊 / r 󿐃 is mostly the detached first sign of the next word. Recipes: lone s → i-run word 19/34 = 56 %, lone r 19/40 = 48 % (average 20 %; 0 of 1000 paragraph shuffles reach it; herbal s 28 % vs 16 %, p < 0.001). saiin / raiin stand as one word 37× / 41× vs split "s aiin" 12× / "r aiin" 13×; after lone s/r the next word starts with a 62–65 % (all words 9 %); after -r words (or, ar) 47–55 % (probes/recipe_weights.py --units, 2026-12-25)  
- soft and hard word ends: of adjacent pairs whose joined form also occurs as one word, after -r/-s/-l/-o 40–56 % before a-/k-/d-/l- (o|r 57 %, s|a 47 %, o|l 46 %, r|a 43 %, l|k 42 %), after -y/-n only 7–12 % (y|k 12 %, n|y 7 %). Commonest: s aiin 58× apart vs saiin 122×, or aiin 54× vs oraiin 31×, ol shedy 24× vs olshedy 22×. Cutting the text only after -y/-n/-m gives units of mean 7.9 signs, 10,122 types vs 10,505 (words shuffled first) and 11,591 (random cuts) (probes/space_reliability.py, 2026-12-25)  
- across a line break the -y → qo- word coupling (Z = +344 within line) vanishes (Z = +0.07) (arXiv 2612.17262)  
- trigram repetition 1.2% vs 23% in a genre-matched medieval herbal (anomaly audit)  
- a bigram chain on the vocabulary regenerates 28.8% of word types vs 3.5–6.6% for matched natural languages (anomaly audit)  

## Word and glyph statistics verified on our transcription (probes/voynich_corpus.py; counts from backup/voynich.2017.eva.txt unless marked ZL 3b; forum claims, 2026-12-20)  
- totals: daiin 848, ol 559, chedy 508, aiin 500, or 396, qokeedy 307, qokedy 276, qokaiin 266, dain 216, otedy 163, okedy 119, ain 118  
- daiin thins out from A to B: herbal A 1 word in 21, pharma A 1 in 27, herbal B 1 in 47, bio B 1 in 85, stars B 1 in 91 (Zandbergen)  
- B marker words: chedy 498× in B, 1× in A; okedy 114× in B, 0× in A; bigram ed 40.4 vs 0.57 per 1000 glyphs (~70×); lk 8.2 vs 0.7 (~12×)  
- qo- starts 14% of words overall but only 1.2% on the zodiac pages (Pelling)  
- gallows frequency k > t > p > f (11093, 6998, 1675, 501 incl. bench forms); bench forms ckh 902, cth 921, cph 213, cfh 73  
- e after gallows: te 1873, ke 4015, but pe 13 and fe 4 (Stolfi)  
- m follows a or o in 92% of cases (985/1071); g is word-final in 91% (145/159) (Stolfi)  
- q is word-initial in 99.4% (33 exceptions in 5432) (Stolfi)  
- x 41×, eeee 8×, deedy 5× (rare forms; counts vary by transcription)  
- line-initial words in quire 20: sain 79%, saiin 74%, sar 67%, dair 41%, dain 41%, daiin 40%, dar 30% of their occurrences (~11% expected) (agnosticvoynich)  
- paragraphs (ZL 3b): 740; 615 (83%) open with a gallows; 372 (50%) opening words occur nowhere else  
- quire 20: 285 paragraphs, 251 open with a gallows (p 155, t 61, k 20, f 15); 55% of those words are unique in the manuscript (agnosticvoynich: 58/26/9/7%, 57%)  
- word inventory under variant merges (ZL 3b running text, probes/variant_merge.py): raw 7,537 types, 147 / 1,441 / 4,106 types cover 50 / 80 / 90%; after sh=ch, e-runs, i-runs, f=k p=t, cKh=K, dropping paragraph-initial gallows: 5,491 types, 80 / 618 / 2,060; adding qo-=o- and a=o: 4,592 types, 50 / 378 / 1,304  
- 38% of the hapax (1,419 of 3,781 after plausible merges) split into two of the 500 commonest words; shuffled-glyph control 1%  
- Currier A and B share most of their vocabulary (ZL 3b, after plausible merges): 73.7% of B tokens are words that also occur in A; mixing equal A and B samples adds only +6.7% distinct words (B|B control 0%); per 5,000 tokens A has 1,586 types, B 1,314 (A is the more varied one); B's frequent B-only words are all -edy (qokedy, otedy, okedy, lchedy, qotedy, kedy)  
- lines made of a single glyph: f66r 31, f49v 26, f76r 9, f75v 6, f69r 5, f1r 3 (plus the f57v ring)  
- zodiac labels repeat within one ring: okaly and okal 2× on f72r2, otaly 2× on f73r, oteody and ykey 2× on f73v  
- star labels: f68r1 29 (all stars labelled), f68r2 24, f68r3 12 label lines  
- label words recur as labels in other sections at ~3× frequency-matched chance, whatever the source diagram (f67r1 ×3.5, f68r stars ×2.8, zodiac ×3.3, bio ×2.8, into pharma labels; probes/label_reuse.py, ZL 3b); herbal pages have almost no labels (37 tokens, 26 of them the f49v column)  
- otoky: f67r1 sector label, f88r label, f99v label (ZL 3b)  
- ykeeody (v101 9hcco89; ZL f102v1 reads yk[ee:ch]ody) 12×: f67r1 sector label 9, f73v zodiac label, f68v2 circle, f102v1 paragraph start, herbal f41v f48r, f58v ×2, f66r ×2, f69v, f86v3  

## Typical words of each section → [section_words.md](section_words.md)  
- published tf-idf and keyword lists (Adelaide 2014, Montemurro & Zanette, Amancio, Bloem, Sterneck, Zandbergen, Stolfi), downloaded and compared with our own, which holds language A/B fixed  
- bath qol 󿐝󿐔󿐚 sol 󿐊󿐔󿐚 olkain 󿐔󿐚󿐢󿐐󿐀󿐁 qokain 󿐝󿐔󿐢󿐐󿐀󿐁; stars cheo 󿐌󿐏󿐆󿐔 lkeey 󿐚󿐢󿐆󿐆󿐗 lkaiin 󿐚󿐢󿐐󿐀󿐀󿐁; pharma okeol 󿐔󿐢󿐆󿐔󿐚 qokeody 󿐝󿐔󿐢󿐆󿐔󿐉󿐗; herbal A cthor 󿐌󿐣󿐏󿐔󿐃 cthy 󿐌󿐣󿐏󿐗 qotchy 󿐝󿐔󿐣󿐌󿐏󿐗; herbal B kchdy 󿐢󿐌󿐏󿐉󿐗 chdy 󿐌󿐏󿐉󿐗  
- qol 󿐝󿐔󿐚: 16.3 per 1000 words in the bath pages, 0.4 on herbal pages by the same hand, 2.2 in the stars; the next word starts with ch 󿐌󿐏 / sh 󿐊󿐏 in 48 % of cases (22 % expected)  

## Languages and hands  
- **Working rule (user, 2026-12-26): every comparison with German starts with the old Bavarian dialect** (Bavarian of the 14th-15th century, e.g. Megenberg); other German dialects and standard Middle High German come after it, modern German last.  
  - Fits f116v: p written for b in "pox" (Bock) and "palsen" (Balsam) is a Bavarian habit, though Alemannic scribes also have it.  
- Currier: two statistical "languages" A and B, correlated with hand and section  
- Davis 2020 (shape of k, DigiPal/Archetype): 5 scribes; hand 1 = language A (herbal A, pharmaceutical); hands 2, 3 = language B; hands alternate by bifolio; only 57|66 (hands 1+5) and 85|86 (2+4) are mixed  
- topic models (Sterneck, Polish, Bowern 2021): topics cluster with hands; astrological section clusters with hand 4  
- all colour annotations are on language A / hand 1 pages; strict "titles" only on A / hand 1 pages (f1r f8r f25r f42r f68r2)  

## Gallows variants in v101 (probes/gallows_variants.py)  
- v101 does not split EVA k: 96.6 % is v101 h (k 1.8 %, W 1.0 %); EVA t is 98.2 % v101 k. Nobody has transcribed a k shape distinction; finding one needs measurements on the scans  
- v101 splits the plumed gallows: EVA p = g 57 % / j 41 %, EVA f = f 51 % / u 36 % / w 10 %. The split is positional, not by hand (all hands use both): g is in a line-first word 43 % of the time (j 9 %), f 22 % (u 6 %). An initial/ornamental form against a running form, not evidence of two sounds  

## p words on paragraph-first lines (2026-12-21)  
- 73 % of words with p 󿐡 stand on paragraph-first lines. Of the p-words that open a paragraph, 56 % are p 󿐡 + a common word (pchor 󿐡󿐌󿐏󿐔󿐃 = p + chor 198×, pshol 󿐡󿐊󿐏󿐔󿐚 = p + shol 175×, paiin 󿐡󿐐󿐀󿐀󿐁 = p + aiin 496×); elsewhere 79 %  

## l 󿐚 / r 󿐃 as final letters (syllable_ideas.py D, 2026-12-21)  
- Final l/r minimal pairs (22 with both words ≥ 30×) sit at median 0.37 on a per-pair scale (1 = each word with itself, 0 = with words of the same frequency): mostly different words (ol/or 0.21, sal/sar 0.09, okal/okar 0.25), some interchangeable (chol/chor 1.00, cheol/cheor 1.18, dal/dar 0.90). e/ee pairs by contrast sit at 0.83  
- Which vowel comes before final l/r: after a, r is 57 %; after o, 40 %; after eo, 33 %; after ai, 96 %; after i, 93 %. The common vowels take both marks, so the l/r choice is not set by the vowel. -air/-iir (624 words) are the r-twins of -ain/-iin.  

## Non-Voynich writing  
- f1r right margin: Latin letters a–r (key-like column, added later)  
- f17r top: one line of Latin-script text  
- f49v left margin: column of single Voynich glyphs, Arabic numerals 1–5 beside the top five: 󿐔 󿐃 󿐗 󿐌 󿐰 …  
- f66r: German-like "der Mussteil" near a reclining figure; column of single glyphs and short words  
- f70v–f73v: month names in a later hand in the zodiac centres: mars aberil may jong iollet augst septe(m)b(r) octe(m)bre nove(m)bre decebre (10 names, Western Romance spelling, Mar–Dec)  
- f116v: four lines of distorted Latin script ("michiton oladabas …", poxleber, "so nim gei[s]smi[l]ch")  

## The books of holy names: Liber Razielis and Liber Juratus (2026-12-26)  
Latin magic books that teach the secret names of God; the charm name on f116v belongs to their tradition.  
- **What they are:** the Liber Razielis ends with the *Semiphoras*, the names spoken by Adam (7 sets) and Moses (7 sets). The Liber Juratus has 100 numbered names of God and the ring of 72 single letters (Sigillum Dei, theories/f57v_72_names.md).  
- **The name of f116v:** "anchiton oladabas" ≈ Anthionadabas (Heidelberg Cpg 229) ≈ **Athionadabir**, no. 53 of the 100 names, right after Adonay. In the prayer it is the name "who hast set the Sun and the Moon and all the stars in the height of Heaven". The names there stand between crosses, + name +, as on f116v.  
- **Its use:** Sloane 3846 f. 158r, after the end of Raziel: "the name with which Joshua made the sun stand … *Bachianodobalizlior* … who bears it with him, a prison may not hold him, neither in battles may he be overcome". The rhymed charm says the same: *a quo portatur, invictus esse probatur*.  
- **Low variety of some lists:** the names on Aaron run "eya, hyeba, vea, vaha, oyaha, eye, oye, ha, hya, haya, zahya, hahyha, eyey, yaia". Only this list (28 words) is poorer than Latin (h2 2.12 against 2.38; Voynich 1.52 at that length). All other lists are as rich as Latin (probes/holy_names.py).  
- **Limits:** that Anthionadabas and Athionadabir are one name rests on the likeness and on the shared use; no scholarly source found. Texts read in editions, not on manuscript images. Clm 51 (Raziel) is of 1487, younger than the vellum; Juratus manuscripts go back to the 14th century.  
- Sources: https://www.esotericarchives.com/raziel/raziel.htm, https://www.esotericarchives.com/juratus/juratus.htm, https://github.com/voynichtalk/prison-charm-attestations (readings made by an AI, unchecked). Copies in probes/data/holy_names/.  

## Physical and historical, confirmed by a second source  
- 14 missing folios: f12, f59–64, f74, f91–92, f97–98, f109–110 (voynich.nu; Beinecke catalogue); f12 and f74 cut out, stubs remain  
- the missing pages were already gone in the photostats Voynich gave Newbold (Pelling; Zandbergen: 12 of 14 lost before the present binding)  
- 2024 multispectral scans: f1r right margin holds three columns, Latin a–z, Voynich glyphs, a Latin alphabet shifted by one; Davis attributes them to Marci (The Art Newspaper, medievalists.net 2024)  
- Marci letter (MS 408A, 19 Aug 1665) written by a scribe and only signed by Marci, whose sight had failed  
- Baresch to Kircher, 21 Apr 1639 (APUG 557 f.353): a first letter went via Moretus ~1637 (lost); Baresch had part of the book copied; he guessed the content was medical  
- Marci 1665 repeats Raphael Mnishovsky's (d. 1644) story of Rudolf paying 600 ducats; mentions the Roger Bacon attribution without endorsing it  
- f1r bottom, under UV: "Jacobj à Tepenece" + "No 19"; the noble title dates it after 1608  
- f116v begins "pox leber" (German, goat's liver; recipe or curse in Hans Sachs); last line written "gasmich" without a space  
- f9v plant = Viola tricolor (two independent identification lists; Tucker & Talbert dissent: V. bicolor)  

## Zodiac  
- 12 zodiac medallions, Capricorn and Aquarius missing, Aries and Taurus doubled (light/dark)  
- figure labels per zodiac page (ZL 3b, rings = label runs between circular texts): every page has 15 or 30 (one 29); the four half-sign pages (Aries, Taurus) are 10+5 each; full pages 20+10 (f72v1), 19+10+1 (f70v2), 4+16+10 (f73r, f73v), 18+12 (f72v2, f72v3), 5+15+9 (f72r2), 12+11+7 (f72r3); no page has three rings of 10 or two of 15  
- each medallion ringed by nymph figures with star labels; about 30 figures per sign (some 29)  
- in the CURRENT binding the zodiac runs Pisces ("mars", f70v2) … Sagittarius ("decebre", f73v); the month names are a later hand, possibly written after the rebinding  
- "mars" is written on Pisces itself (not on Aries): this pairing holds whatever the page order  
- f74, cut out (stub, cut mark on f75), followed Sagittarius; quire 12 = the single bifolio f73 (+ lost f74)  

## f57v ring  
- cosmological page: 4 concentric text rings, 4 central figures, 4 radial items  
- one ring = 17 isolated glyphs written 4×: 󿐔 󿐚 󿐉 󿐃 󿐛 󿐜 󿐢 󿐄 󿐠/󿐡 󿑩 󿐣 󿐃 󿑪 󿑫 󿐗 󿐅/󿐌 󿑀  
- copies differ in 2 of 17 places (f in copies 1–2, p in 3–4; 󿐅 vs 󿐌)  
- slot 11 (the second 󿐃): v101 (Glen Claston) reads copy 1 as 'x', copies 2–4 and slot 3 as 'y' (= EVA r); v101 'x' is rare in the text (98 tokens, 66% word-final, mostly after a/o: ax, ox); v101 also distinguishes slot 8 as f, w, g, g and slot 15 as ( vs 9  
- r and s are the second most confused pair in ZL 3b: 118 [s:r]/[r:s] alternatives (after o/a with 161); f57v line 5 itself has [s:r] 3×  
- f49v left column (ZL 3b): f · o r y e @140 k s p · o @192 y e @140 @164 p o @192 y e … — s sits between k and p, where the f57v ring has m (k m f/p)  
- EVA b (󿐈): 15 tokens, 13 of them word-final -eeb/-eeeb, 12 in herbal Currier A hand 1 (f4v–f42v), 3 in B; the text's usual ending in that place is -eey (1,912) / -eeey (183)  
- word-final b follows exactly ee (5) or eee (8), never fewer e; word-final y follows no e 11,376×, e 2,096×, ee 1,729×, eee+ 183× — after ee(e), b takes eee 62% of the time, y only 10%  
- 󿑩 occurs only in the f57v ring (slot 9, all 4 copies: ZL "@169;v", EVA 2017 "@169;", v101 one glyph "@204;") and perhaps once in the f66r column, line 24 ("o f ? x air"): ZL reads @169, EVA 2017 reads o, v101 reads @165 (not its ring glyph) — disputed; on the Yale full-resolution scan a corner, base line and dot are visible and no v (2026-12-22); the same column has "c @172" (lines 37–38), the ring's last pair  
- ZL 3b writes the ring as o.l.d.r.v.x.k.m.f.@169;v.t.r.@170;.@171;.y.c.@172 — @nnn; = extended-EVA code of a rare glyph (not a folio); slot 9 (󿑩) is one dot-separated unit of TWO glyphs, the L-part @169 + v (󿐛), so the ring has 17 units but 18 glyphs  
- the alphabet in the running text (probes/ring_sign_profile.py, ZL 3b): all 16 distinct signs occur; 10 are ordinary glyphs, 6 are rare (v 15, x 41, @169–@172 5–6 tokens each); they cover 56.2% of glyph tokens; outside: e 10.5%, h 9.3% (mostly in ch/sh), a 7.6%, i 6.2%, s 3.8%, n 3.2%, q 2.8%  
- coverage with equivalences (cumulative): + i, n (inside 󿑫) 65.6%; + q (≈ 󿑀) 68.4%; + s (≈ 󿑏/󿐃) 72.2%; + h (ch/sh pedestal) 81.4%; + e (c-stroke) 91.9%; + a (≈ o) 99.6%  
- the text writes "iin" 4,317× and "in" 6,046× (substring counts, ZL 3b) — the strokes that the ring sign 󿑫 joins into one ligature  
- stroke tails per radical (probes/alphabet_groups.py, strokes = e a i n h): o, y, l, r, q, m take almost none (90–100% bare); c and s take h/he (the ch/sh bench, 72–83%); k and t take e-runs (e, ee 26–34%) and a/aiin; d takes a/aiin/ain (29%) but no e; p and f mostly bare  
- slot inventory (ZL 3b): 12 final units cover 95% of words (y l r aiin ey eey ain s o m d air; ≈ 8 families: y/ey/eey, aiin/ain, r/air, l, s, o, m, d); 12 initial units cover 95% (o ch qo d sh a y l s k t c)  
- onset × coda observed/expected (probes/onset_coda.py; word = prefix qo/q/o/y/a + onset … coda): two series — d, s, r (and f, p) prefer codas aiin/aiir/m (d+aiir 3.04, s+aiir 2.90, r+m 2.80, d+aiin 2.31) and avoid dy/ey/y/o (d+ey 0.27, s+dy 0.37); the bench family ch, sh, cth, ckh, cph, cfh prefers y/ey/o and avoids aiin/aiir/m (ckh+aiin 0.13, ch+aiir 0.20, sh+aiir 0.23, cth/ckh/cfh+aiir 0×); gallows k, t are neutral (0.8–1.2)  
- 󿐃 (EVA r) or SIMILAR sign fills two of the 17 places  
- the ornate gallows-like sign in each copy is the only glyph leaving its ring band; the four are rotated by a quarter turn each (Pelling)  
- ring order uncorrelated with text glyph order (ρ = −0.06) and with glyph frequency (ρ = −0.10) (anomaly audit)  
- in the running text: 󿑩 󿑪 󿑫 󿑀 occur 4–6× each, always standing alone; 󿐛 12×, 󿐜 32× (this corpus)  
- f49v sequence 󿐔 󿐃 󿐗 󿐌 󿐰 󿐢 󿐊 󿐡 shares 󿐔, 󿐃, 󿐢 and a 󿐛-like 󿐰 with the ring  

## Sources  
- https://en.wikipedia.org/wiki/Voynich_manuscript  
- https://www.voynich.nu/writing.html , https://www.voynich.nu/extra/curr_main.html  
- https://github.com/Tlepkali/voynich-anomaly-audit  
- https://www.ic.unicamp.br/~stolfi/EXPORT/projects/voynich/Notes/034/Note-034.html  
- https://ciphermysteries.com/2010/07/01/astrolabes-nocturnals-and-voynich-manuscript-page-f57v  
- https://www.voynich.ninja/archive/index.php/thread-1008.html  
- Davis 2020, Manuscript Studies 5(1) doi:10.1353/mns.2020.0011  
- arXiv 2612.17262 (line-wrap effects, preprint)  
- https://github.com/alxbouchard/voynich-research (Round 7 SUMMARY_EN.md; checked with probes/voynich_corpus.py)  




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

## Prefixes in labels and in running text (2026-12-21)  
The prefixes are o- 󿐔 and qo- 󿐝󿐔, counted on words longer than two signs.  

| where | o- | qo- | none |  
|---|---|---|---|  
| running text | 17.5 % | 15.7 % | 67 % |  
| circle text on the sky pages | 30 % | 4.6 % | 65 % |  
| labels on the sky pages | 50 % | 1.9 % | 48 % |  
| labels on other pages | 42 % | 1.7 % | 56 % |  
| first word of a paragraph | 4 % | 3.5 % | 92 % |  

Labels take o- more than running text does, and almost never take qo-.  

## The prefix follows the ending before it (2026-12-24, probes/minimal_pairs.py, minimal_pairs_slots.out)  
qo- 󿐝󿐔, o- 󿐔, y- 󿐗 and no prefix, before one and the same stem, on the same pages. Strength of the link in standard deviations above chance:  

| pair of forms | with the word before | with the word after |  
|---|---|---|  
| qo- / o- | 119 | 2.5 |  
| o- / none | 56 | 3.5 |  
| qo- / none | 56 | 2.8 |  
| y- / none | 29 | 2.7 |  

- Before k/t stems in Currier B: after -y 󿐗 qo- 52 %, after -n 󿐁 o- 60 %, after -r 󿐃 o- 54 %, after -l 󿐚 no prefix 33 % and o- 29 %, after -o 󿐔 l- 45 %. Currier A has the same rule, weaker.  
- It is a strong preference, not a law: the likeliest form takes 45 to 60 %.  
- It works inside the line only: +0.205 bits there, +0.017 across the line break (A: +0.120, none). The published -y → qo- result agrees (arXiv 2612.17262).  
- For comparison of words, the forms therefore count as one word: qokaiin, okaiin, ykaiin, kaiin = stem kaiin. Half of the running text is then 77 words instead of 141.  
- Proven is the dependence on the word before. That the prefix is an article "the" is a reading of it (beliefs.md); a joining sound or a joining sign without meaning would give the same table.  
- Best tested before k and t. Before d, l, r, ch, sh the same dependence is seen with fewer words; before p, f and the benched gallows there are too few pairs to tell.  
- In the scripts: `voynich_corpus.stem_tokens()` and `stem()`; the written forms stay in `tokens()`.  

## alef and shar/char on the Taurus pages (2026-12-21)  
- f72r1 is the second Taurus page. Its ring labels at 03:00 and 07:00 read char.alif 󿐌󿐏󿐐󿐃 󿐐󿐚󿐀󿐠 and otalef,ys.ainam 󿐔󿐣󿐐󿐚󿐆󿐠 …  
- v101 has 1Ay.aecu and okaecf there, in which c = EVA e. So v101 reads alef both times; ZL gives alif once and alef once.  
- l+e/i+f occurs nowhere else in the manuscript. A sign after i other than i, n, r, m, l is rare in general (f only 9 times).  
- Zodiac labels that start with (o)char/chor/shar/shor: 4 of the 5 are on the two Taurus pages (f71v char, shar; f72r1 char, sharam). Those pages hold 45 of the 350 zodiac labels (12.9 %), so the binomial gives p 0.0012. The pattern was chosen after seeing the words.  

## Words before stems that take o- (2026-12-21)  
For each word below, the table looks at the unprefixed word that follows it on the same line and measures how often that word's stem carries o- 󿐔 elsewhere. The average over all unprefixed words is 6.8 %.  

| word before | how often the next stem carries o- elsewhere | next word itself carries o- |  
|---|---|---|  
| a detached o 󿐔 | 16.3 % | 1.7 % |  
| y 󿐗 | 14.8 % | |  
| al 󿐐󿐚 | 11.3 % | 16.7 % (baseline 19.6 %) |  
| dal | 4.7 % | |  
| ar 󿐐󿐃 | 3.1 % | |  
| dar | 3.0 % | |  
| s | 2.4 % | |  
| aiin | 2.0 % | |  

A detached o behaves like the prefix written apart: its stems are o-stems and the next word almost never repeats o-. Some cases may be spacing in the transcription (o l 25×). al leans the same way, but more weakly.  

## First sign after each prefix (2026-12-21)  
Share of each row:  

| prefix | k | t | ch | sh | l | d | words |  
|---|---|---|---|---|---|---|---|  
| o- 󿐔 | 33 % | 32 % | 1 % | 0 % | 14 % | 3 % | 7496 |  
| y- 󿐗 | 37 % | 30 % | 13 % | 5 % | 0 % | 4 % | 1564 |  
| qo- 󿐝󿐔 | 62 % | 22 % | 0 % | 0 % | 2 % | 2 % | 4991 |  
| none | 5 % | 4 % | 25 % | 13 % | 6 % | 15 % | 24204 |  

o- and y- split the stems: y- goes before ch/sh, o- before l. Both go before k/t. qo- prefers k.  

## Rare signs as variants (2026-12-21)  
Test: put a common sign in place of the rare one and count how many of the resulting words exist (at least 2 tokens); then compare where in the word the two signs stand (word start, middle, end).  

| rare sign | n | start/mid/end | best common sign | words exist | position match | examples |  
|---|---|---|---|---|---|---|  
| b 󿐈 | 15 | 0/13/87 % | y 󿐗 | 73 % | 90 % | oleeeb → oleeey, oteeeb → oteeey |  
| u 󿐑 | 9 | 11/0/89 % | y 󿐗 | 50 % | 95 % | du → dy, teedu → teedy |  
| g 󿐋 | 154 | 10/8/81 % | y 󿐗 (r 󿐃 next) | 34 % | 97 % | dairg → dairy, chag → char |  
| j 󿐂 | 14 | 14/57/29 % | d 󿐉 (also l, r) | 21 % | 76 % | chetejy → chetedy, cheojam → cheodam |  
| x 󿐜 | 41 | 51/29/20 % | s 󿐊 (also l, d) | 27 % | 91 % | xor → sor, xol → sol, xar → sar |  
| v 󿐛 | 15 | 73/0/27 % | s 󿐊 | 29 % | 75 % | vor → sor; 8 of the 15 stand alone |  
| z 󿐞 | 9 | 22/67/11 % | o or d | ≤ 33 % | | undecided |  

- m 󿐄 (94 % at the end) swaps with r and l in existing words (am/ar/al 70 % and 68 %). n 󿐁 swaps with r (daiin/daiir 59 %). Both are endings.  
- i 󿐀 is never at the start or end: it is a stroke inside in/iin/ir.  
- The user's radical table had already paired b with y, put g and j in the d row (γ), and put x in the ζ slot (σ ≈ ζ).  

## What a line-final -am 󿐐󿐄 stands for (2026-12-21)  
- 74 % of the -am words stand at the line end.  
- Their stems, found in the middle of a line, end like every other word there:  

  | ending | stems of line-final -am words | all mid-line words |  
  |---|---|---|  
  | -aiin | 36 % | 33 % |  
  | -ar | 23 % | 25 % |  
  | -al | 18 % | 18 % |  
  | -ain | 12 % | 14 % |  

- The endings written with extra i-strokes are slightly favoured: -aiiin ×1.66, -aiir ×1.48, -air ×1.27.  
- So -am is a general line-end shorthand for 'a + coda', not a specific -m; it saves most where the i-strokes would have been longest.  
- If -am = -aiin (ian), then ajam 󿐐󿐂󿐐󿐄 / cheojam may read m·ian rather than mam, and the m…m objection to j = m falls away. j is still too rare (13 tokens) to be the common m-.  

## Benched gallows against plain gallows (2026-12-21)  
- What follows each gallows:  

  | gallows | a | ee | y |  
  |---|---|---|---|  
  | plain k / t | 27–31 % | 14–22 % | 8 % |  
  | benched ckh / cth | 4–7 % | 2–3 % | 39–49 % |  

  Benched forms are mostly followed directly by the ending y (cthy, ckhy). They seldom take a or ee, as if the bench already holds the vowel. They do not prefer an i-like vowel, so they are not palatalized k/t (Mandarin j/q).  

## ch 󿐌󿐏 as aspiration (2026-12-21)  
- p 󿐡 is followed directly by ch in 52 % of cases, f 󿐠 in 45 %, t in 16 %, k in 10 %. pch/kch/tch would then be the written-out aspirates, and the benched cph/ckh/cth the same as ligatures.  

## 28 lunar mansions in five traditions (2026-12-21, probes/calendar_names.py --mansions)  
Rings of about 28 items: f69v (28 radial labels), the f67r2 red ring (28 words), f68r1 (29 star labels). Each ring against each name list, best rotation and direction, consonant skeletons with the current key; null = 1,000 random sets of the same kind of item from other pages. Lists from memory except Chinese (Unihan); Tibetan stands in for Mongolian, whose mansion names come from the Tibetan and Sanskrit lists.  

| list | f69v | f67r2 red ring | f68r1 |  
|---|---|---|---|  
| Arabic manāzil | 0.132 | 0.705 | 0.353 |  
| Chinese 二十八宿 | **0.043** | **0.012** | 0.835 |  
| Sanskrit nakṣatra | 0.183 | 0.445 | 0.218 |  
| Persian (Bundahišn) | 0.126 | 0.062 | 0.395 |  
| Tibetan rgyu skar | 0.405 | **0.032** | 0.408 |  

- 15 tests, threshold 0.0033: nothing is significant. The first run drew single words for the null against f69v's whole labels and made every list look good (p 0.009–0.019); fixed.  
- The Chinese lead on both ordered rings rests on one-consonant matches of single characters (斗 dǒu = otody 󿐔󿐣󿐔󿐉󿐗, 鬼 guǐ = okeey dy, 虛 xū = oeesy, 角 jiǎo = chy, 翼 yì = chky): the kind of match the user distrusts. The long-name lists (Arabic, Sanskrit, Persian) find nothing.  

## Astrolabe star names on the star pages (2026-12-21, probes/calendar_names.py --stars)  
32 Arabic names of the bright stars on European astrolabe retes (from memory, al- left out) against the 213 labels of f67v1–f68r3: summed best match 22.42, random label sets from other pages 22.81, p 0.74. Nothing.  
- The lesson: long-looking matches appear by chance whenever ~200 labels are searched. otararain 󿐔󿐣󿐐󿐃󿐐󿐃󿐐󿐀󿐃 ≈ dabaran 0.75, dairkal ≈ ras ghul 0.75, ockhosam ≈ simak 0.67: as good as random labels give. Matches found by eye in a large label pool need this kind of control before they count.  

## Where each sign stands in the word (2026-12-22, probes/onset_permutations.py)  
- Position, the coarse sense, after the prefix:  

| sign | start | middle | end |  
|---|---|---|---|  
| k 󿐢 / t 󿐣 / p 󿐡 / f 󿐠 | 67 / 75 / 75 / 59 % | 23–36 % | 1–4 % |  
| ckh cth cph cfh | 33–66 % | 34–66 % | 0 % |  
| ch 󿐌󿐏 / sh 󿐊󿐏 | 55 / 71 % | 45 / 29 % | 0 % |  
| d 󿐉 | 30 % | 66 % | 4 % |  
| s 󿐊 / l 󿐚 / r 󿐃 | 48 / 31 / 15 % | 15–22 % | 37 / 47 / 69 % |  
| y 󿐗 / m 󿐄 / iin 󿐀󿐀󿐁 | 11 / 3 / 1 % | 3–5 % | 84 / 92 / 96 % |  

  The stops (gallows, ch, sh) almost never end a word; the endings are y, m, iin/in, r, l and partly s.  

## Function words from structure alone (2026-12-22, probes/function_words.py; user: treat it as an unknown language)  
Language-blind: frequent words clustered by their left and right neighbours only (12 classes), evenness over pages (Gries' DP, 0 = spread like the text), share at line start/end. Calibrated on Caesar and 西遊記 (characters as words, clauses as lines).  
- Calibration: the clusters find grammar unaided. Latin: prepositions (in ad ex ab de a per pro inter sub), conjunctions (et cum atque ut neque aut), case classes. Chinese: pronouns/adverbs (不 我 他 你 也 又 就), numerals (一 那 個 這 三 兩), verbs and coverbs (是 有 見 在 與 將 把 和 為), clause-final 了 來 去 (39–42 % clause-final).  
- Voynich clusters are spelling families: qok- words (qokeey qokeedy qokain qokedy qokaiin qokal); ch/sh-edy/-ey with ol, dar (chedy shedy chey shey dal okaiin); short a-/o- words (aiin ar or al ain air); s o sar sain sol saiin; l-/k- words (l kaiin keedy lchey lkaiin). Two members of one class share their first two signs 2.39× as often as two random clustered words (Latin 1.62×, from inflected forms of one lemma). The context a Voynich word stands in follows its spelling more than in a language.  
- No grammar class of short, unlike-looking, evenly spread words: the most even Voynich words (daiin, aiin, ol, chey, y; DP 0.36–0.39) are far less even than Latin in/ad/et/cum (0.12–0.20).  
- Position candidates: dy 󿐉󿐗 ends 43 % of its lines (like Chinese clause-final 了/來/去); daiin 󿐉󿐐󿐀󿐀󿐁 starts 20 %, y 󿐗 25 %, o 󿐔 18 %; dal 21 % line-final.  
- The 'joins likes' score (a word between two neighbours of one class, as "X and Y") fails on Latin itself (et 0.76), so it says nothing about an "and"; the high Voynich values for qok- words (1.6–2.8) only repeat that like follows like.  

## ar and or as "and" (2026-12-21)  
Running text, words between two neighbours on the same line. "Alike" means the two neighbours share their first two signs after a prefix.  

| word | tokens | neighbours alike | line-final |  
|---|---|---|---|  
| ar 󿐐󿐃 | 299 | 5.0 % | 7 % |  
| or 󿐔󿐃 | 305 | 8.2 % | 5 % |  
| al 󿐐󿐚 | 183 | 10.4 % | 13 % |  
| ol 󿐔󿐚 | 449 | 12.7 % | 8 % |  
| dar | 185 | 7.6 % | 16 % |  
| daiin | 482 | 13.1 % | 16 % |  
| baseline | | 10.0 % | |  

ar and or seldom end a line, as a connective would. They do not join look-alike words.  

## Word boundaries and language fits, in short (details in chinese_facts.md)  
- The last sign of a word predicts the first sign of the next by +0.178 bits above shuffled order; Tibetan syllables +0.123, Latin words +0.037, Chinese read in Hakka +0.011. Within the line only.  
- A one-unit-one-letter key fitted on odd pages and judged on even pages (probes/key_fit.py) identifies every disguised calibration text, but for the Voynich no language wins: Latin, Arabic, Hebrew and five Chinese readings lie within 0.25 bits, and the best leaves 1.26 bits unexplained. Simple substitution into any tested language does not fit; the row's profile looks like the alphabetic texts, not like Chinese.  
- Under the Chinese key no two-word Chinese term occurs (主治, 北斗, 太陽 … 0-5 times).  

## Findings 2026-12-23 to 12-25, in short  
- **f57v ring written freehand, copy A first:** the angle from o to 󿑩 is steady (42.5-46.5°) while the spans of the copies narrow (A 98°, B 87, C 85, D 81); the circle was closed at about 300-308° with a pale ruled line at 304° (notes/theories/f57v_dial.md).  
- **Ring 17, not 18:** 󿑫 (@171) has stem and 8-loop joined in all four copies; an 18 can only come from a model it was copied from (18.md).  
- **f67v1:** 17 text rays; ray 7 carries two flames joined at the tip, at the foot of a 󿐡 p, so 18 flames on 17 rays (user). Rays split 10 o-openers + 7 others, the 7 nearly a block (0.6 % by chance), but nothing else on the page marks the two groups (notes/theories/f67v_17_rays.md). Every group of 17 in the manuscript: 17.md.  
- **Which signs can be joined** (frame test: does the word still choose between the two signs once both neighbours and the kind of page are fixed; probes/gallows_frames.py, partner): f/p no (0.00, one letter in two forms, chosen by the sign before); r/s 0.10 and a/o inside words 0.10 almost only by their neighbours; ee/eee 0.11, final l/r 0.12, e/ee 0.13; ch/sh 0.18, in/iin 0.20 and k/t 0.21 (control) are separate. Caveat: two real letters that rarely meet the same neighbours look the same. in/iin go with the word start (in 51 % after qoka-, 21 % after da-).  
- **The prefix is not a free filler** (probes/prefix_drop.py): beside the previous ending (0.065 bits) it also depends on its own word. On k/t words with the ending and page fixed: +0.027 bits for k against t, +0.036 for the rest of the word, +0.010 for in/iin. Fits an article that changes form with the next sound.  
- **h 󿐏 is always joined** (99.7 %), like Isidore's H "pro sola aspiratione … aspiratio putatur esse, non littera" (Etym. I.4.11). Isidore's 17 "legitimae" = A B C D E F G I L M N O P R S T U (18.md). Reading the benches as H in a substitution scored worse (theories/weakened_ideas.md).  
- **f/p swap:** p→f 14 % vs k→f 7 %, f→p 36 % vs k→p 12 % existing words (probes/gallows_swap.py); on paragraph-first lines the p→f lead vanishes. Long j for i is the medieval model of one letter in two shapes, but i/j depends on position and the sign after, f/p on the sign before.  
- Period ciphers (Alberti, Simonetta, Lavinde) used nulls, syllable and word signs and key-change capitals, none chosen by the previous word's ending (cipher_facts.md).  

## f48v: text around the flowers  
- f48v line 3 (Yale scan, IIIF 1006169, checked by eye 2026-12-20): left of the flower alchey.kor.y.keody.olkeeey.chody.chedy.daly, right okeeor.aiin.otar,air,am, as in ZL; the first word has five glyphs a l ch e y (no d). The text wraps around both flower heads, so the flowers were drawn before the text. Stolfi: same plant as pharma f89v1, whose nine labels (okoraldy, otchar, olaiin …) do not occur on f48v  


dary is 4 to 10 times more frequent on the astronomical pages than anywhere else. On f68v2 it labels a cluster of stars (choteey dary). The sound fits too. If d is read as t, dary reads "tari", close to Sanskrit and Hindi tārā "star", Middle Persian stārag and Persian sitāra. However, given the entropy, these can only be loans.  

CURRENT STATUS: magic.md  
- f57v ring 2, measured (probes/ring_gaps.py, 2026-12-23): @172 (slot 17) is darker than its neighbours in only two of the four copies (quarters 2 and 3), and fainter in the other two. The dark blob of @171 (slot 14) is strong in quarters 1 and 2 only. @172 is not squeezed in: its gaps match the other gaps of the ring, so the first hand left room for it. No double lines show, so it isn't a visible retouch either; the cause is open.  
- The month list in voynich.md (Ziuariz January … Denizimo December) is Hildegard of Bingen's Lingua Ignota, glossary entries 466–477 (May = Tiriszinthio in Higley; November also read Nolischa). Hildegard's litterae ignotae have 23 letters (web agent, 2026-12-25; https://en.wikipedia.org/wiki/Lingua_ignota, philipneal.net/voynichsources/lingua_ignota_hildegard).  
