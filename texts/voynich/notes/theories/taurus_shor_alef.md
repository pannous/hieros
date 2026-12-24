# Taurus pages: shor "bull" and alef "ox" (2026-12-21)  
- The Hebrew name of Taurus is שׁור shor, "bull, ox". Aramaic has tora, Arabic thawr.  
- אלף aleph (alef, ʾelef) means "ox, cattle" (Psalm 8:8 "sheep and oxen" = ʾalafim; Aramaic alpa). It is also the first letter, the ox-head sign.  
- The Taurus pages carry both:  
  - Labels char / shar / sharam 󿐌󿐏󿐐󿐃 / 󿐊󿐏󿐐󿐃 (read tɕar / ʂar): 4 of the 5 zodiac labels of this shape (p 0.0012, chosen after seeing).  
  - alef 󿐐󿐚󿐆󿐠 / otalef 󿐔󿐣󿐐󿐚󿐆󿐠: the only l-e/i-f words in the manuscript, on f72r1, read a·lə·fᵊ under our mapping.  
  - On f72r1 char stands right before alif in one label, "shor alef" = "bull, ox".  
- The vowel does not fit: shor has o, the text has a. Ashkenazi and Arabic-influenced readings vary, and Arabic thawr / Aramaic tawra have a.  
- otalef would be the article o- + t + alef: "the …alef". Or ot- is the zodiac-label template, ot-/ok-; see facts.md.  
- Fits the two-layer idea in theories/prefix_article.md: labels can be Semitic names.  

Tests:  
- Look for each sign's Hebrew, Arabic or Aramaic name in its own page's labels with the same eye.  
  - Aries: taleh / ṭalya / ḥamal.  
  - Gemini: teomim / tauma / jawza.  
  - Cancer: sartan.  
  - Leo: aryeh / arya / asad.  
  - Virgo: betulah.  
  - Libra: moznayim.  
  - Scorpio: akrav / aqrab.  
  - Sagittarius: keshet / qaws.  
  - Pisces: dagim / nuna.  
- The automatic skeleton test (calendar_names.py) gave Hebrew signs p 0.022 on f67r1 and 0.137 on the zodiac pages.  

## All twelve signs by eye (2026-12-21)  
The candidates were spotted by eye on the zodiac pages, then counted on all twelve. The pattern is a regex on the word, with an optional o-/y-.  

| sign | name | Voynich words found | on its own page | rank of its page by rate |  
|---|---|---|---|---|  
| Taurus | shor / thawr | char, shar, sharam | 4 of 10 | 1 |  
| Scorpio | ʿaqrab / akrav | kar, okary | 2 of 13 | 1 |  
| Leo | aryeh / arya | orchey | 1 of 2 | 1 |  
| Leo | asad | oteesed | 1 of 1 | 1 |  
| Gemini | taʾoma / tawʾam | otam | 1 of 4 | 2 |  
| Cancer | sartan | osarsheeeo | 1 of 3 | 2 |  
| Aries | taleh / ṭalya | otalchy, otaleky, otaly | 3 of 14 | 3 |  
| Sagittarius | qaws | okeos (also okeos/okeeos on Scorpio) | 1 of 6 | 3 |  
| Virgo | betulah | opalg | 1 of 10 | 6 |  
| Aries | ḥamal | — | 0 | — |  
| Libra | mizan (d = m) | — | 0 | — |  
| Pisces | nuna (d = n) | — | 0 | — |  

- Nine of the twelve signs land in the top three, but the counts are one or two words and the patterns were chosen after looking. Only Taurus has several tokens.  
- Leo's two candidates (orchey, oteesed) are unique words on the Leo page.  
- A clean test needs the patterns fixed before looking: one per sign, from the names' consonants under our mapping, on the reconstructed page order.  

## Final y 󿐗 as -v/-b in foreign words (user, 2026-12-21)  
- okary 󿐔󿐢󿐐󿐃󿐗 = (al-)ʿaqra-v / akrav "scorpion", if the final y is -v/-b. This fits b 󿐈 being a variant of y and o 󿐔 / y 󿐗 sharing the v/y reading.  
- k-r-y words (okary, kary, ykary, okeary, okory …): 27 tokens, 37 % of them on the sky pages (baseline 12 %); mostly labels.  
  - Zodiac: 5. Scorpio f73r has 2 of them (ykeeory, okary) on 7 % of the zodiac words; Pisces, Leo and Virgo have one each.  
  - Rosettes: 5.  
- "Star" (Hebrew kokhav, Arabic kawkab = ok(o)k(a)y with o = v): only 6 tokens, 1 on the sky pages. No support.  
- The rule cannot be general: y ends about 40 % of all words, which is far too many for -b/-v. At most it holds in foreign words (‹…›) and labels.  

## Full table: sign names and Voynich candidates (2026-12-21, by eye; readings from read_aloud.py)  
| sign | page | Arabic | Hebrew | Aramaic / Syriac | Voynich EVA | glyphs | our reading | on own page |  
|---|---|---|---|---|---|---|---|---|  
| Aries | f70v1, f71r | الحمل al-Ḥamal | טלה ṭaleh "lamb" | ṭalyā / ʾemrā | otaleky, otalchy | 󿐔󿐣󿐐󿐚󿐆󿐢󿐗, 󿐔󿐣󿐐󿐚󿐌󿐏󿐗 | 󿐔ᶥ-ta·lə·kᵑ, 󿐔ᶥ-ta·l·tɕᵑ | 3 of 14 otal- (weak: otal- is everywhere) |  
| Taurus | f71v, f72r1 | الثور ath-Thawr | שור shor "bull" | tawrā | char, shar, sharam | 󿐌󿐏󿐐󿐃, 󿐊󿐏󿐐󿐃, 󿐊󿐏󿐐󿐃󿐐󿐄 | tɕar, ʂar, ʂa·ram | 4 of 10 (p 0.0012, chosen after looking) |  
| Taurus | f72r1 | ألف alf "thousand" / alif | אלף alef "ox" | alpā "ox" | alif, otalef | 󿐐󿐚󿐀󿐠, 󿐔󿐣󿐐󿐚󿐆󿐠 | a·li·fᵊ, 󿐔ᶥ-ta·lə·fᵊ | 2 of 2 (nowhere else) |  
| Gemini | f72r2 | الجوزاء al-Jawzāʾ / التوأمان at-Tawʾamān | תאומים teʾomim | tāʾmē | otam | 󿐔󿐣󿐐󿐄 | 󿐔ᶥ-tam | 1 of 4 |  
| Cancer | f72r3 | السرطان as-Saraṭān | סרטן sartan | sarṭānā | osarsheeeo | 󿐔󿐊󿐐󿐃󿐊󿐏󿐆󿐆󿐆󿐔 | 󿐔ᶥ-sa·r·ʂiː󿐔ᶥ | 1 of 3 |  
| Leo | f72v3 | الأسد al-Asad | אריה aryeh | aryā | orchey, oteesed | 󿐔󿐃󿐌󿐏󿐆󿐗, 󿐔󿐣󿐆󿐆󿐊󿐆󿐉 | 󿐔ᶥ-r·tɕəᵑ, 󿐔ᶥ-te·sə·N | 1 of 2, 1 of 1 |  
| Virgo | f72v2 | العذراء al-ʿAdhrāʾ / السنبلة as-Sunbula | בתולה betulah | btultā / shebbaltā | opalg | 󿐔󿐡󿐐󿐚󿐋 | 󿐔ᶥ-pa·luaŋ | 1 of 10 (weak) |  
| Libra | f72v1 | الميزان al-Mīzān | מאזניים moznayim | masāthā | — | | | 0 |  
| Scorpio | f73r | العقرب al-ʿAqrab | עקרב ʿakrav | ʿaqrbā | okary, ykeeory | 󿐔󿐢󿐐󿐃󿐗, 󿐗󿐢󿐆󿐆󿐔󿐃󿐗 | 󿐔ᶥ-ka·rᵑ, ŋ·ke󿐔ᶥ·rᵑ | 2 of 5 in zodiac (+5 on the Rosettes) |  
| Sagittarius | f73v | القوس al-Qaws / الرامي ar-Rāmī | קשת keshet | qeshtā | okeos | 󿐔󿐢󿐆󿐔󿐊 | 󿐔ᶥ-ko·s | 1 of 6 (also on Scorpio) |  
| Capricorn | page lost | الجدي al-Jady | גדי gedi | gadyā | — | | | — |  
| Aquarius | page lost | الدلو ad-Dalw | דלי deli | dawlā | — | | | — |  
| Pisces | f70v2 | الحوت al-Ḥūt | דגים dagim | nūnē | — | | | 0 |  

## User observations on the zodiac table (2026-12-21)  
- (U) 󿐔 o at the start of a loan stands for ʿa or al-ʿa: okary 󿐔󿐢󿐐󿐃󿐗 = (al-)ʿaqrab.  
- (U) Final -eeeo 󿐆󿐆󿐆󿐔 is a nasalized vowel: osarsheeeo 󿐔󿐊󿐐󿐃󿐊󿐏󿐆󿐆󿐆󿐔 = sartan ≈ sarʂiõ, the way -ain is a + i + n. In the corpus -eeeo is rare (11 words), -eeo has 159 and -eo has 458.  
- (U) d 󿐉 at the word end stands for -d/-t: oteesed 󿐔󿐣󿐆󿐆󿐊󿐆󿐉 = al-asad; opalg 󿐔󿐡󿐐󿐚󿐋 ≈ paltā (betulah).  
- (U) Final y 󿐗 can be -b or -v: okary = ʿaqrab, and the -yā of ṭalyā in otaleky 󿐔󿐣󿐐󿐚󿐆󿐢󿐗 (ta·lə·k-vy?).  
- (C) Chinese precedent for both final readings:  
  - -b: Middle Chinese, Cantonese, Hakka and Min end syllables in -p, so a southern scribe writes Arabic -b as -p.  
  - -d: the same varieties end syllables in -t. The Late Tang northwestern dialect (Tibetan transcriptions from Dunhuang) also denasalized n- to nd-, writing it d, so one letter for n and d has a precedent.  
- (C) Final y covers 40 % of words, and only 6 % of them are loans. So -b/-p can only be its value in loans or a minor value, not its main sound.  
- (C) Final d: 622 words (1.6 %), mostly -ed/-eed/-od (shed, ched, qokeed, sheod). These look like -edy/-eedy/-ody without the y. If dy is -ŋ, then d could be its entering-tone partner -k/-t, the way Cantonese pairs -ŋ with -k and -n with -t.  

## Second pass with the current key (2026-12-21, by eye + counts)  
All zodiac labels were read with read_aloud.py (normal key). Nothing new reaches the strength of alef/shor.  
- (C) otaraldy 󿐔󿐣󿐐󿐃󿐐󿐚󿐉󿐗 ≈ ʿUṭārid (Mercury). Both corpus tokens are on zodiac pages: Taurus dark f72r1 and Gemini f72r2. Gemini is Mercury's house. o = ʿu, ta·ra, final -dy = d; the l is the open mark ˡ. Two tokens only.  
- (C) Libra f72v1 is the p/f page: 16 % of its labels hold p or f (other signs 0–11 %): chpaly, chpar, opar, topar, opairaly, ofalar, ofaral, opcheolfy. Candidates: Latin libra (l-b-r ≈ p-r-l), Arabic kiffa "scale pan". Latin par "equal" (equinox) is a long shot.  
- (C) Leo f72v3 has solar 󿐊󿐔󿐚󿐐󿐃, and Leo is the Sun's house. But sol- has 125 tokens in the corpus and only 2 on zodiac pages, so this is weak.  
- (C) Pisces f70v2 has opysam (Arabic samak "fish"?, 1 token) and chotol (ch = h: ḥūt?). chot- has 162 tokens and only 2 on Pisces, so this is no signal.  
- (C) Sagittarius f73v: y- starts 18 % of labels (others 0–12 %) and d is 36 %. oram/otaram (ar-rāmī "the archer") appear once each, on Scorpio and Sagittarius.  
- (C) European month names of the later hand (abril, may, yony …) are not found inside the labels. Pisces "mars" ≈ dar (d = m) is the only match, and dar is common everywhere.  

## Taurus spelled out with t-a-r (user, 2026-12-24: "it's spelled out like one would expect, more or less")  
Names: Latin and Italian Taurus / tauro, Greek tauros, Aramaic tawra, Arabic (ath-)thawr. All candidates, whatever their odds:  
- **otary 󿐔󿐣󿐐󿐃󿐗, star label on f68r3 (line 14):** o- + tar + the 9-shaped sign, which in Latin writing stands for -us: (o)tar-us. Of 6 otary in the manuscript this is the only label. The word tary without o- does not occur.  
- **doaro 󿐉󿐔󿐐󿐃󿐔, star label on the same page f68r3 (line 11), the only one in the manuscript:** d-oa-r-o, close to tauro. Stephen Bax (2014) read the label by the group of seven stars, taken as the Pleiades in Taurus, as "Taurus" (from memory).  
- **otar shar 󿐔󿐣󿐐󿐃 󿐊󿐏󿐐󿐃, label on the Taurus page f71v (line 16):** (o)tar + shar = thawr / tawra + shor, "bull" in Arabic or Aramaic and in Hebrew.  
- char alif (f72r1, line 7): shor + alef, see above.  
- Labels of the form tar / tor / dar … (with o-) on the zodiac pages: Pisces 3 of 35, Aries 2 of 42, Taurus 3 of 45, Gemini 3 of 31, none in 197 from Cancer to Sagittarius. So they gather around Taurus but are not special to it.  
- Against: otar is a common word everywhere (153 times).  
- No Taurus page has a title: its words are the labels of the figures and the three rings, so a sign name need not be there at all.  

### Published Taurus readings (web, 2026-12-24)  
- **All of them concern one word: the label to the right of the seven stars on f68r3.** Transcribed doaro 󿐉󿐔󿐐󿐃󿐔 by ZL and Takahashi, doary 󿐉󿐔󿐐󿐃󿐗 by RF (voynichswarm.com/anchors). The last sign is therefore disputed; a faint tail of y may have been missed in retracing (voynich.ninja thread 4415, seen only as a search excerpt).  
- **Spelled out, the older idea:** d-oa-r + the 9-sign, the medieval abbreviation for -us: "doarus" = Taurus. Proposed on the Voynich list by darkstar1 in January 2001, before Bax (Bax himself says so; voynich.ninja thread 2102; Pelling, ciphermysteries.com 2014/02/21).  
- **Bax 2014:** the same word as "taurn", compared with Arabic thaur; y = n, not -us. He calls it speculative.  
- **Objections:** Pelling finds both the -9 and the r "a bit of a stretch"; the seven stars may be the seven planets (voynich.nu); Pleiades and Taurus are different names.  
- **"The Voynich Manuscript: Decoded" (ResearchGate 368991190, 2022):** claims Taurus, Gemini and Leo on a zodiac graphic as Arabic names. Spelling and folio not found (page blocked).  
- **No published reading of a word on the two Taurus pages f71v / f72r1 as Taurus was found.**  
- (U) If y = -us, it cannot hold everywhere: y ends about 40 % of all words.  
- (C) otary 󿐔󿐣󿐐󿐃󿐗 stands as another star label on the same page, with t where this one has d.  
