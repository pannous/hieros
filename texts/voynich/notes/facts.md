# Voynich manuscript — established facts  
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
- Davis & Layfield 2026 (Digital Medievalist): bifolia were probably independent units (singulions) before binding; LSA finds the inner faces of a bifolio semantically closest to each other  

## Binding order: physical traces  
- drawings break off at the current binding: waterspouts on f78v continue across the gutter into pools on its conjoint f81r (Pelling); pictures on f84v and f78r join across a fold → these were facing pages at a former Q13 centrefold  
- paint offsets: red and blue paint transferred onto pages that do not face them now (f78v↔f81r; blue on f84v↔f78r with an unusual drying pattern); Q13 was painted blue first, green added much later on top  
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
- line-final m/g is a line-wrap effect in language B: 19.9% of B lines that continue the paragraph end in m/g vs 12.7% of paragraph-final lines (our corpus; Bouchard Round 7, ZL transcription, matched panels: 24.6% vs 8.4%)  
- within a line, a word after -n starts with o/qo 36.4% of the time, after -l 27.0% (our corpus; Bouchard Round 7: same sign on all 13 comparable sheets)  
- across a line break the -y → qo- word coupling (Z = +344 within line) vanishes (Z = +0.07) (arXiv 2612.17262)  
- trigram repetition 1.2% vs 23% in a genre-matched medieval herbal (anomaly audit)  
- a bigram chain on the vocabulary regenerates 28.8% of word types vs 3.5–6.6% for matched natural languages (anomaly audit)  

## Languages and hands  
- Currier: two statistical "languages" A and B, correlated with hand and section  
- Davis 2020 (shape of k, DigiPal/Archetype): 5 scribes; hand 1 = language A (herbal A, pharmaceutical); hands 2, 3 = language B; hands alternate by page/bifolio  
- topic models (Sterneck, Polish, Bowern 2021): topics cluster with hands; astrological section clusters with hand 4  
- all colour annotations are on language A / hand 1 pages; strict "titles" only on A / hand 1 pages (f1r f8r f25r f42r f68r2)  

## Non-Voynich writing  
- f1r right margin: Latin letters a–r (key-like column, added later)  
- f17r top: one line of Latin-script text  
- f49v left margin: column of single Voynich glyphs, Arabic numerals 1–5 beside the top five: 󿐔 󿐃 󿐗 󿐌 󿐰 …  
- f66r: German-like "der Mussteil" near a reclining figure; column of single glyphs and short words  
- f70v–f73v: month names in a later hand in the zodiac centres: mars aberil may jong iollet augst septe(m)b(r) octe(m)bre nove(m)bre decebre (10 names, Western Romance spelling, Mar–Dec)  
- f116v: four lines of distorted Latin script ("michiton oladabas …", poxleber, "so nim gei[s]smi[l]ch")  

## Zodiac  
- 12 zodiac medallions, Capricorn and Aquarius missing, Aries and Taurus doubled (light/dark)  
- each medallion ringed by nymph figures with star labels; about 30 figures per sign (some 29)  
- sequence starts with Pisces = "mars"  

## f57v ring  
- cosmological page: 4 concentric text rings, 4 central figures, 4 radial items  
- one ring = 17 isolated glyphs written 4×: 󿐔 󿐚 󿐉 󿐃 󿐛 󿐜 󿐢 󿐄 󿐠/󿐡 󿑩 󿐣 󿐃 󿑪 󿑫 󿐗 󿐅/󿐌 󿑀  
- copies differ in 2 of 17 places (f in copies 1–2, p in 3–4; 󿐅 vs 󿐌)  
- 󿐃 (EVA r) fills two of the 17 places  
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
