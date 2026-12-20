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
- Davis & Layfield 2026: bifolia were probably independent units (singulions) before binding; current order is not original  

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
