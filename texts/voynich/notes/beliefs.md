# Voynich manuscript — what we believe  
Plausible (partial) insights whose alternatives are much less likely.  
Interpretations based on facts.md  
Others' good proposals: theories.md; ones we reject: Negatives/bad_theories.md.  

Not proven: each line says why we hold it.  
Tags: (U) user/you (C) Claude, (B) Both (I) Internet quasi consensus see facts.md ;)  

## The text  
- (B) It encodes something meaningful, not random babble: Zipf, topic clusters matching illustrations and hands, strict and productive word grammar. Alternatives (self-citation generator, glossolalia) reproduce some statistics but fail others (word boundary, cross-line information).  
- (B) It is not a simple substitution of a European language: h2 ≈ 2 is far below Latin/German/Romance, and glyphs have fixed word positions no alphabet letter has.  
- (B) A "glyph" is not a letter: frequent sequences (aiin, ch, sh, ckh, ain, dy, qo) behave as units; the true sign inventory is smaller than EVA's.  
- (B) Line-final m and g are space-saving abbreviations at the right margin (absent at short paragraph ends; same effect as a raised final -s in Spanish manuscripts).  
- (B) The bifolia were reassembled in the wrong order a few decades to a century after writing (later 1400s, before the 17th-c. foliation), so the original layout differed: drawings broken off at the gutter, paint offsets on pages no longer facing, quire marks and the spill stain that ignore the current order (facts.md → Binding order). Any sequence argument (zodiac order, month parity, "reassembled wrongly, see numbers") must use the reconstructed order, not the foliation.  

- (C) The line is a unit: line-initial words are modified forms (Currier), so line edges should be excluded from word statistics.  
- (U) Low entropy and short, repetitive words fit a tonal / monosyllabic language (Sino-Tibetan or similar) written phonetically without tones.  
- (C) Mostly shared now (probes/variant_merge.py): a Voynich word is one syllable-like unit with fixed slots, from a core inventory of a few hundred units, plus compounds. After plausible variant merges (sh=ch, e-runs, i-runs, split gallows, bench gallows, paragraph-initial gallows) 618 types cover 80% of the running text, syllabary size (Mandarin ~400–1,300); 38% of the remaining hapax are two common words written together (shuffled control 1%). Still open: ~2,400 hapax that are neither, so either more spelling variation or real polysyllables; tonality itself is not shown. A/B as dialects explains the B-only -edy family but not the tail: the two share ~75–80% of their running words, and A alone is the more varied (probes/variant_merge.py --dialects).  

## Numbers and the f57v ring  
- (B) The f57v ring is a deliberate list, not running text: 17 isolated glyphs, 4 near-identical copies, 2 variant positions.  
- (B) The ring is a counting sequence (dial / numerals), like letter numerals in Greek or Hebrew: numbers and letters share signs.  
- (B) The ring is NOT the alphabet the running text is spelled in: 󿑩 󿑪 󿑫 󿑀 appear only standing alone (4–6×), 󿐛 and 󿐜 almost never; no Latin/Greek abecedary puts its common letters on missing signs.  
- (U) The f49v column (with Arabic numerals 1–5) and the f57v ring are related (numeral) series: 󿐔 = 0/1 in both.  
- (U) Several numeral shapes match Brahmi-derived digits (1 ≈ 󿐔 ≈ ၁, 2 ≈ २, 3 ≈ ৩, 4 ≈ ၄, 5 ≈ 𑁖); Myanmar fits best (4 of 7).  
- (U) 4 × 18 = 72 positions, 72 × 5° = 360°; the ring encodes 5-day or 5° steps (pentads).  
- (C) The pentad reading needs 18, not 17: 4 × 17 = 68 does not divide 360 (5.29 days), 4 × 18 = 72 gives whole 5-day units → supports the un-merger of 󿑫 into two signs.  
- (C) 4 × 18 equals the Chinese 72 hou grouped by season (4 seasons × 6 jieqi × 3 hou); the "groups of 15" (jieqi) are 3 ring positions each, so 15-day groups and the 4 × 18 ring are one system, not rivals.  
- (U) Terminology: "the alphabet" = the 17/18 f57v ring signs that divide one season. 5 days = 1 hou, 3 hou = 1 qi, 6 qi = 1 season: one copy of the alphabet = one season of 18 hou in 6 groups of 3; the 4 copies = 4 seasons = 72 hou.  
- (U) The alphabet overlaps the text's glyph inventory by 90%+, with about three hapax-like signs.  
- (C) Measured: 10 of 16 distinct signs are ordinary text glyphs, 6 rare (2 rare, 4 near-hapax); by tokens the alphabet covers 56% of the text. What it lacks are the strokes e, a, i, n (+ h, the ch/sh pedestal) → the alphabet looks like the base signs, with strokes as modifiers or vowels.  
- (U) 󿑩 (ZL "@169;v") is one unexplained unit, absent from the normal text; the 18th sign comes from splitting 󿑫 = 󿐀 + (󿑮 +) 󿐁, which a web page shows to have been joined later (source to be recorded). Then the 18 hou fall into 6 qi: (󿐔 󿐚 󿐉)(󿐃 󿐛 󿐜)(󿐢 󿐄 󿐡)(󿑩 󿐣 󿐃)(󿑪 󿐀 󿐁)(󿐗 󿐌 󿑀).  
- (C) Accepted as the working split. Consequences: the variant gallows f/p still closes the first half of the season (hou 0–8); the doubled 󿐃 sits at hou 3 and 11 (opens qi 2, closes qi 4), so the half-season symmetry of the rejected @169/v split is gone; i and n, two common text glyphs, become neighbours in qi 5 (cf. "in" 6,046× in the text).  
- (U) Slot 11 (󿑏, transcribed r, perhaps 󿐊 s) is the "sign of confusion": one sign (r) is doubled where another (s) is missing; s occurs only in the other system (f49v), in the slot of 󿐄/󿐟 between 󿐢 and 󿐠/󿐡.  
- (C) Supported three ways: (1) slot 11 is not the same sign as slot 3 in every copy — Claston reads copy 1 as a rare r-like variant (v101 'x'); (2) s and r are the pair transcribers confuse most after o/a, so "r" at slot 11 is a reading, not a certainty; (3) f49v's column runs k s p where f57v runs k m p. Two readings remain: slot 11 is an s-like sign (alphabet has s, no double), or the two lists swap m and s between systems. The v101 'x' profile (word-final, after a/o) is r-like, not s-like, which slightly favours "variant r", not s.  
- (U) 󿐈 (EVA b) ≈ 󿐗 (y); is it related to 󿑩 (@169;v)?  
- (C) b ≈ y: yes — b stands where y usually ends a word (-eeb like -eey), mostly in one hand, so a scribal variant of final y. b ↔ 󿑩: no evidence — b occurs only word-final in running herbal text, 󿑩 only in key lists (f57v ring, f66r column); they share no context. The equal count (5 for @169, about 15 for b and v) is coincidence. Lead: the f66r column has "c @172" (the ring's last pair) and, in ZL's reading only, "f @169".  
- (U) Summary in voynich.md, "The alphabet, or rather radicals": the ring signs are radicals; c/h (󿐅/󿐌) is one unit; the two systems (f57v ring, f49v column) swap m and s; 󿐈 (b) ≈ 󿐗 (y) at word end after ee(e).  
- (C) On b: not a plain y. It never follows fewer than two e and prefers eee (62% vs 10% for y), as if b absorbed one e: b ≈ ey, so eeb ≈ eeey. Testable once b's shape is compared with e+y.  
- (U) Doubt the Chinese had a proto-alphabet; would be surprised by a match.  
- (C) Partly wrong premise, same conclusion: alphabets existed in Polo's China ('Phags-pa, 41 letters, 1269; the 36 字母 initials), but none has 17/18 signs or triads, so the alphabet's order is not Chinese phonology. The calendar fits instead: in a season starting at 立春 the two unexplained signs open qi 4 and qi 5 — 󿑩 opens the second half, the equinox/solstice qi (春分/夏至/秋分/冬至), right after the variant gallows f/p closes the first half; if the ring is a season dial, 󿑩 marks mid-season (中). 󿑪 (󿐀 + ?) has no calendar role I can see. Details: theories/chinese_sino_tibetan.md.  
- (U) The Babylonian 18-sign zodiac may be reflected in the ring as a system or legend, not via its readings; ideally with traces in Europe.  
- (C) The strongest parallel so far: MUL.APIN's path of the moon is "17 or 18" for exactly our reason — one entry (Tail + Swallow = Pisces) is one sign or two, like 󿑫. The position is near the end in both (items 15–16 vs 14–15 of 18). No trace of the 17/18 system outside Mesopotamia found; Europe got the 12 signs and the Arabic 28 mansions. See theories/babylonian_moon_path.md.  
- (U) The off-by-one is absorbed at the start of the list: 󿐔 is both 0/✝ and α, so the Pleiades sit on 0.  
- (C) That shifts the wrong way: Pleiades on 󿐔 puts the ligature 󿑫 on the Great One. Shifting the other way (󿐔 = α = Bull of Heaven, Pleiades on the last sign 󿑀) makes 󿑫 = Tail-of-the-Swallow and all 17 fit 1:1 — and puts aleph "ox" on the Bull, as Moran paired aleph with the ox mansion. Crazy corollaries: the variant gallows f/p falls on the Scales; the one zodiac sign made of two figures (Pisces, two fishes, from Tail + Swallow + Anunitu) is the one written as a ligature; the Voynich zodiac starts at Pisces, i.e. at the ligature. Letters ↔ moon stations was a live medieval idea (al-Buni's 28 letters = 28 mansions), so "the alphabet" as moon-path signs has a real precedent.  
- (U) Which source is likeliest — Babylonian, Mayan or Chinese — and through which medium?  
- (C) Maya: impossible before 1492 (vellum 1404–1438), a parallel only. Babylonian: only as the distant common ancestor; the 17/18 path died out by the Hellenistic era with no known later carrier. Chinese: likeliest for the content (72 hou, 18 per season, 15-day qi), because it was a living system in the 13th–14th c. with a documented written route west: Tusi's Zij-i Ilkhani (1272) has a Chinese-calendar chapter; its tables reached Greek in Chrysococces' Persian Syntaxis (1347) and Meliteniotes (c. 1350). Medium: Persian astronomical tables → Byzantine Greek or Italian/Venetian traffic (Polo family, merchants, missionaries) → a European compiler who framed the signs as an alphabet in the Sefer Yetzirah / al-Buni habit of letters = celestial stations. Fits the "poorly informed copy" belief: tables passed on without the explanation.  
- (U) Ring order need not show in usage: our alphabet order has nothing to do with how letters are used.  
- (C) Agreed — order tests only test the calendar reading (and failed: Negatives/ring_alphabet_spelling.md). Order-free abugida test: if radicals were consonants and strokes vowel marks (as in 'Phags-pa), every radical would take the same tails. They don't: strokes attach by class — e-runs only after gallows k/t, h only after c/s, a/aiin after d/k/t, none after o y l r q m (word-edge signs). So the strokes are not free vowel marks; the text has positional slots, and the radicals split into "open" (k t d c s) and "closed" (o y l r q m) signs.  
- (U) The f67r1 sector labels have so much structure that they are likely month names; perhaps earlier researchers looked in the wrong language family.  
- (C) A structural sketch fits numeral month naming (Chinese 正月…十二月, Tibetan zla ba dang po…, Mongolian … sar): two adjacent two-part labels (10 okeol sal, 11 okeey sar) as 11th/12th and dalary as the irregular 1st. Weak — the shared pieces are common in the whole text. See theories/f67r1_months.md.  
- (U) Don't take the glyph mapping literally; narrow the unknowns by logic/cryptology — initial and final glyphs are known, and Chinese has the same kind of rules.  
- (C) Done two ways. Isomorphs (sound-free): numeral month names would force 11 = 10 + 1, 12 = 10 + 2 — f67r1 is at chance (p 0.27), so if months, then named, not numbered. Slots: ≈ 8 final families vs Old Mandarin's 6 codas (Ø -i -u -m -n -ng) / Middle Chinese 9 fits; 12 initial units vs 21–36 Chinese initials fits only if o-/qo-/y-/a- are prefixes and the gallows/bench after them are the initials (ok-, ot-, qok-, och-). The decisive step is frequency-profile matching against a real Chinese text with period readings.  
- (U) Found: 󿐀 󿐁 (i, n) inside the ligature 󿑫 = 󿐀 + 󿑮 + 󿐁; probably 󿑀 ≈ 󿐝 (q) and 󿑏 ≈ 󿐊 (s). Absent if read as Latin/Greek: π ρ σ τ υ φ χ ψ ω. → The alphabet is an independent collection of radicals, but still the radical basis of the glyph system.  
- (C) Agreed in this form: the alphabet lists base forms and ligatures from which the text's glyphs are built, not the text's letters in their own order (ring order vs frequency ρ = −0.10). Your four equivalences raise coverage from 56% to 72%; adding stroke-level identities (h, e, a) reaches 99.6%, but that last step is nearly automatic for any list of the script's own shapes, so the evidence lies in the composites: 󿑫 joins i…n, and the text writes iin 4,317×. The rare signs (󿑩 󿑪 󿑫 󿑀) are likely ligatures that the text spells out in strokes — like a radical table or a syllabary heading, consistent with aiin/ch/qo as units (verbose cipher).  
- (C) Egyptian decans (36 × 10 days, 3 per 30-day month, via Teucer/Abu Ma'shar/Picatrix the medieval "faces", 3 × 10° per sign) are the same triadic design as jieqi/hou at double the unit: decan = 2 pentads, 72 = 2 × 36. The zodiac rings fit the 5/10 grid (10+5, 20+10 on 8 of 12 pages) but show neither 3 × 10 (decans) nor 2 × 15 (jieqi) literally, so they don't decide Egypt/Europe vs China.  
- (U) 󿑫 is a ligature 󿐀 + 󿐷 (≈ 󿐀 + 󿐁 joined), which explains why i and n are missing as separate ring signs.  
- (U) The ring starts with a zero 󿐔 followed by a b c …, as 15th-century primers start with ✝ then A B C.  
- (C) Among the first ring signs, 󿐃 behaves like a word-final R/A, 󿐉 like θ (never final), 󿐛 and 󿐜 like rare letters (K, G): a futhark-like order fits the first five better than a b c d e, with 󿐔 = a (vowel), not F.  

## Calendar and astronomy  
- (B) The zodiac year started in March (computus, Paschal tables): "mars" sits on Pisces regardless of binding, and the lost f74 right after Sagittarius is where Capricorn and Aquarius (Jan, Feb) would close a March-to-February cycle. Not certain: the start position depends on the f70–f73 bifolia not having moved, and the month names may postdate the rebinding.  
- (U) 󿐉 and 󿐔 mark odd and even months (first letters of month labels).  <<  
- (U) A 360-day year in groups of 15, starting with Pisces, matches the Chinese agricultural calendar (jieqi).  
- (C) The Pisces/March start does not discriminate Asia from Europe: the Chinese first month contains the sun's entry into Pisces (yushui, 330°; from memory, unverified), but March years were standard in Europe (computus, Roman year, Venetian more veneto until 1797 — Polo was Venetian), and with the 15th-c. Julian drift the sun is in Pisces on 1 March anyway; 15-day steps also exist as Hellenistic pentads and half-signs.  
- (C) The month names were added later by a reader of a northern French or Occitan dialect; they date the reader, not the authors.  

## Authors and origin  
- (B) Written in a European context in the early 15th century by several cooperating scribes who had seen herbals and astrological manuscripts; drawings by 'limited' artists who improved over time.  
- (U) A member of the Marco Polo circle taught an East Asian language to European scholars; the book may be a scientific/linguistic companion to the Devisement du Monde.  
- (U) The document may be a (poorly informed) copy of material from such a delegation, not an original; the copyists understood only part of it.  
- (C) Plausible as a "maybe", not as a belief: the Devisement has astrology (Cambaluc astrologers, astrolabe, tacuin almanacs, 12-year cycle) and pole-star observations, but no tables, diagrams, herbals or Chinese script, and the vellum is ~100 years younger than Polo. The "poorly informed copy" framing fits the facts better than an original: it would explain European drawing conventions around non-European content. See theories/marco_polo.md.  
- (U) f57v has the look of a Llullian combinatorial wheel.  

### theories.md  
NOT FULL BELIEVS (yet?)  
- (U) ch marks aspiration (pʰ tʰ kʰ): it ligates with p, t, k, f and is mostly word-initial.  
- (U) chedy and shedy (and similar pairs) are variants of one word.  
- (U) Topic 2 (aiin ar al or okar …) and topics 3–5 (gok- prefix) are different dialects or keys from topics 0–1.  
- (U) 󿐔 (EVA o) word-initially is an article or prefix, "a/ain" (󿐔󿐣 ≈ al-) or π≈β≈φ  
- (U) The second Aries is a Capricorn drawn like a goat; the second Taurus stands for Aquarius (牛 niú mismatch); the Scorpio lizard may be the Azure Dragon 青龍.  

