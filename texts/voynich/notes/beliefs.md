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
- (B) The bifolia were reassembled in the wrong order a few decades to a century after writing (later 1400s, at the first binding or a rebinding — disputed; before the quire marks and the 17th-c. foliation), so the original layout differed: drawings broken off at the gutter, paint offsets on pages no longer facing, quire marks and the spill stain that ignore the current order (manuscript.md → Binding order). Any sequence argument (zodiac order, month parity, "reassembled wrongly, see numbers") must use the reconstructed order, not the foliation.  

- (C) The line is a unit: line-initial words are modified forms (Currier), so line edges should be excluded from word statistics.  
- (U) Low entropy and short, repetitive words fit a tonal / monosyllabic language (Sino-Tibetan or similar) written phonetically without tones.  
- (C) Mostly shared now (probes/variant_merge.py): a Voynich word is one syllable-like unit with fixed slots, from a core inventory of a few hundred units, plus compounds. After plausible variant merges (sh=ch, e-runs, i-runs, split gallows, bench gallows, paragraph-initial gallows) 618 types cover 80% of the running text, syllabary size (Mandarin ~400–1,300); 38% of the remaining hapax are two common words written together (shuffled control 1%). Still open: ~2,400 hapax that are neither, so either more spelling variation or real polysyllables; tonality itself is not shown. A/B as dialects explains the B-only -edy family but not the tail: the two share ~75–80% of their running words, and A alone is the more varied (probes/variant_merge.py --dialects).  

- (B, agreed 2026-12-28) Neighbouring words are tied only across the space: the ending leans on the next word's start (130 / 239 millibits in A / B), while start→next end (2) and ending→ending (6, 9) are about zero. Every real language tried ties all four edges, Latin and German most of all ending to ending (agreement). This fits a plain text without ending agreement (as Chinese, 4–15) plus a rule carried over the space; a front piece chosen by the ending fits the shape better than a shifted letter (probes/word_edges.py, numbers in statistics.md).  
- (B, 2026-12-31) **Predictable inside the word, almost free between words (facts.md): what could do that?** Undecided between three:  
  1. **Very free spelling.** The pairs are there, but look different each time. With just two spellings per syllable, the Chinese book already drops from 370 pairs to 208. (C) Free spelling alone, chosen by chance, does not reach the Voynich: with twelve spellings per syllable 34 pairs are left (Voynich 10), and only 25 % of the different words occur once (Voynich 68 %). Whole Bavarian words with three or four spellings each come closest (34 or 16 pairs, 68 % once), but only if a word is written by a code and not letter by letter (theories/expected_pairs.md).  
  2. **Lists, numbers or codes.** Each entry stands alone, so nothing repeats as a pair. (C) Ordinary lists do not fit: recipes and herb verse have 45 to 217 pairs, the Voynich 1 to 11 at the same length. (C) Small numbers do not fit either (60 different words); large numbers, one per word as in a code, are free enough but too few of them occur only once (theories/expected_pairs.md).  
  3. **The words don't carry the text themselves.** Much of each word is filler, or the text was made by a rule without any meaning. (C) The second half goes against the first belief of this section. (C) Supported: with the joining rules held, the order of the common words is pure chance, also two and three words on, where Chinese still shows its order. The meaning, if any, would sit in single signs or in words put in another order (theories/expected_pairs.md).  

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
- (U) 󿐈 (EVA b) ≈ 󿐗 (y)  
- (C) b ≈ y: yes — b stands where y usually ends a word (-eeb like -eey), mostly in one hand, so a scribal variant of final y. b occurs only word-final in running herbal text  
- (C) On b: not a plain y. It never follows fewer than two e and prefers eee (62% vs 10% for y), as if b absorbed one e: b ≈ ey, so eeb ≈ eeey. Testable once b's shape is compared with e+y.  
- (U) Summary in voynich.md, "The alphabet, or rather radicals": the ring signs are radicals; c/h (󿐅/󿐌) is one unit; the two systems (f57v ring, f49v column) swap m and s; 󿐈 (b) ≈ 󿐗 (y) at word end after ee(e).  
- (U) Doubt the Chinese had a proto-alphabet; would be surprised by a match.  
- (C) Partly wrong premise, same conclusion: alphabets existed in Polo's China ('Phags-pa, 41 letters, 1269; the 36 字母 initials), but none has 17/18 signs or triads, so the alphabet's order is not Chinese phonology. The calendar fits instead: in a season starting at 立春 the two unexplained signs open qi 4 and qi 5 — 󿑩 opens the second half, the equinox/solstice qi (春分/夏至/秋分/冬至), right after the variant gallows f/p closes the first half; if the ring is a season dial, 󿑩 marks mid-season (中). 󿑪 (󿐀 + ?) has no calendar role I can see. Details: theories/chinese_sino_tibetan.md.  
- (U) The Babylonian 18-sign zodiac may be reflected in the ring as a system or legend, not via its readings; ideally with traces in Europe.  
- (C) The strongest parallel so far: MUL.APIN's path of the moon is "17 or 18" for exactly our reason — one entry (Tail + Swallow = Pisces) is one sign or two, like 󿑫. The position is near the end in both (items 15–16 vs 14–15 of 18). No trace of the 17/18 system outside Mesopotamia found; Europe got the 12 signs and the Arabic 28 mansions. See theories/babylonian_moon_path.md.  
- (U) The off-by-one is absorbed at the start of the list: 󿐔 is both 0/✝ and α, so the Pleiades sit on 0.  
- (C) That shifts the wrong way: Pleiades on 󿐔 puts the ligature 󿑫 on the Great One. Shifting the other way (󿐔 = α = Bull of Heaven, Pleiades on the last sign 󿑀) makes 󿑫 = Tail-of-the-Swallow and all 17 fit 1:1 — and puts aleph "ox" on the Bull, as Moran paired aleph with the ox mansion. Crazy corollaries: the variant gallows f/p falls on the Scales; the one zodiac sign made of two figures (Pisces, two fishes, from Tail + Swallow + Anunitu) is the one written as a ligature; the Voynich zodiac starts at Pisces, i.e. at the ligature. Letters ↔ moon stations was a live medieval idea (al-Buni's 28 letters = 28 mansions), so "the alphabet" as moon-path signs has a real precedent.  
- (U) Which source is likeliest — Babylonian, Mayan or Chinese — and through which medium?  
- (C) Maya: almost impossible before 1492 (vellum 1404–1438), a parallel only. Babylonian: only as the distant common ancestor; the 17/18 path died out by the Hellenistic era with no known later carrier. Chinese: likeliest for the content (72 hou, 18 per season, 15-day qi), because it was a living system in the 13th–14th c. with a documented written route west: Tusi's Zij-i Ilkhani (1272) has a Chinese-calendar chapter; its tables reached Greek in Chrysococces' Persian Syntaxis (1347) and Meliteniotes (c. 1350). Medium: Persian astronomical tables → Byzantine Greek or Italian/Venetian traffic (Polo family, merchants, missionaries) → a European compiler who framed the signs as an alphabet in the Sefer Yetzirah / al-Buni habit of letters = celestial stations. Fits the "poorly informed copy" belief: tables passed on without the explanation.  
- (U) Ring order need not show in usage: our alphabet order has nothing to do with how letters are used.  
- (C) Agreed — order tests only test the calendar reading (and failed: Negatives/ring_alphabet_spelling.md). Order-free abugida test: if radicals were consonants and strokes vowel marks (as in 'Phags-pa), every radical would take the same tails. They don't: strokes attach by class — e-runs only after gallows k/t, h only after c/s, a/aiin after d/k/t, none after o y l r q m (word-edge signs). So the strokes are not free vowel marks; the text has positional slots, and the radicals split into "open" (k t d c s) and "closed" (o y l r q m) signs.  
- (U) The f67r1 sector labels have so much structure that they are likely month names; perhaps earlier researchers looked in the wrong language family.  
- (C) A structural sketch fits numeral month naming (Chinese 正月…十二月, Tibetan zla ba dang po…, Mongolian … sar): two adjacent two-part labels (10 okeol sal, 11 okeey sar) as 11th/12th and dalary as the irregular 1st. Weak — the shared pieces are common in the whole text. See theories/f67r1_months.md.  
- (U) Don't take the glyph mapping literally; narrow the unknowns by logic/cryptology — initial and final glyphs are known, and Chinese has the same kind of rules.  
- (C) Done two ways. Isomorphs (sound-free): numeral month names would force 11 = 10 + 1, 12 = 10 + 2 — f67r1 is at chance (p 0.27), so if months, then named, not numbered. Slots: ≈ 8 final families vs Old Mandarin's 6 codas (Ø -i -u -m -n -ng) / Middle Chinese 9 fits; 12 initial units vs 21–36 Chinese initials fits only if o-/qo-/y-/a- are prefixes and the gallows/bench after them are the initials (ok-, ot-, qok-, och-). The decisive step is frequency-profile matching against a real Chinese text with period readings.  
- (U) Work with phonetics, but coarse, not precise (dialects and reconstructions make exact values meaningless).  
- (C) Coarse-class test done (onset × coda gaps, the analogue of Chinese co-occurrence rules): Voynich words fall into two series — d/s/r-words end in aiin/aiir/m, bench-words (ch sh cth ckh …) end in y/ey/o; gallows k/t combine freely. That is a syllable-internal initial–rime restriction of the Sinitic kind (every variety has one, with different details: Middle Chinese 等 divisions, Cantonese/Hakka labial dissimilation 凡 faan; not Mandarin j/q/x, which is 17th–18th c.), suggesting two initial series, each with its own rime class. Caveat: the gaps are 0.2–0.5, mostly not the near-zeros of real Chinese gaps (except cth/ckh/cfh + aiir = 0). If m were a labial coda, labial onsets should avoid it — p/f don't, so either m ≠ -m or p/f are not labial.  
- (U) Find all month names and connect them to the structure we have.  
- (C) Done for 20 calendars (Chinese ×4, Korean, Vietnamese, Tibetan ×3, Mongolian ×2, Japanese, Persian, Arabic, Syriac, Babylonian, Hebrew, Latin, Romance, Coptic) by name-similarity fingerprints: none fits after correcting for 20 tries; Sino-Tibetan sets are all at chance; the top two are Hebrew/Syriac (p 0.02–0.04, one Babylonian-derived family). The labels are probably not a straight month list, or their names don't share pieces the way any of these calendars do. Details: theories/f67r1_months.md.  


## Music  
- (B) If the text is music, one word is one chord, not a run of single notes: the signs have fixed places in the word, the notes of a tune do not (notes.md).  
- (U) The rare ring signs are gaps in the scale. An octave is 7 ring places, and with o 󿐔 = A (Isidore) 󿑩 (place 10) and 󿑀 (place 17) are both C, one octave apart; 󿐜 x (place 6) and 󿑪 (place 13) are both F, also one octave apart. So F has no usual sign in either octave.  
  - (C) Caution: six gaps on 17 places give about one such pair by luck, here are two. 󿐛 v (E) and 󿑫 (G) have no partner.  
- (U) A letter that appears twice in one chord means that both octaves are played.  

# CHINESE  
- (U) Even if the text were certainly Chinese, could it be undecipherable for these reasons (lost varieties, phonetic spelling without tones)?  
- (C) Possible, not inevitable. Toneless Chinese alone is decodable — pinyin input methods and Dungan/Xiao'erjing readers do it from context (Mandarin ≈ 400 toneless syllables vs ≈ 1,300 toned, from memory). What blocks it is three unknowns at once: glyph → syllable values, the variety/register (no model of a lost dialect), and segmentation — plus the scribe's ear and copying errors. One crib (a plant label with a known Chinese name, the f67r1 months, numbers, or the f57v alphabet as a syllable list) would turn it into a solvable search over ~38k tokens.  
• We work under the assumption that we are in the correct cluster sphere, but the exact dialect might be lost forever. We might still make progress under that assumption.  
- (U) Slot 10/11 having its own hapax sign may show what happens at 十一 (shí yī): 10 is a new sign, 11 the first compound.  
- (C) Fits a decimal-additive count with 󿐔 = 1 (not 0): slot 5 = 󿐛 (EVA v, the Roman V position); slot 10 = 󿑩 = 󿐚·󿐛 = 2 × 5 (Roman X = two V's, Maya 10 = two bars); slot 11 = 󿐣 read as 󿐚󿐚 / 󿐔󿐔 "one-one" (XI, 十一). Prediction to check by eye: slots 12–17 are compounds 10 + 2…7 — the minim-built 󿑪 (󿐀 + ?) and 󿑫 (󿐀 + 󿑮 + 󿐁, n = two minims) look like tallies of I-strokes; the doubled 󿐃 at slot 12 (= slot 4) is the counterexample unless it is really a different sign (the r/s confusion).  
- (U) Found: 󿐀 󿐁 (i, n) inside the ligature 󿑫 = 󿐀 + 󿑮 + 󿐁; probably 󿑀 ≈ 󿐝 (q) and 󿑏 ≈ 󿐊 (s). Absent if read as Latin/Greek: π ρ σ τ υ φ χ ψ ω. → The alphabet is an independent collection of radicals, but still the radical basis of the glyph system.  
- (C) Agreed in this form: the alphabet lists base forms and ligatures from which the text's glyphs are built, not the text's letters in their own order (ring order vs frequency ρ = −0.10). Your four equivalences raise coverage from 56% to 72%; adding stroke-level identities (h, e, a) reaches 99.6%, but that last step is nearly automatic for any list of the script's own shapes, so the evidence lies in the composites: 󿑫 joins i…n, and the text writes iin 4,317×. The rare signs (󿑩 󿑪 󿑫 󿑀) are likely ligatures that the text spells out in strokes — like a radical table or a syllabary heading, consistent with aiin/ch/qo as units (verbose cipher).  
- (C) Egyptian decans (36 × 10 days, 3 per 30-day month, via Teucer/Abu Ma'shar/Picatrix the medieval "faces", 3 × 10° per sign) are the same triadic design as jieqi/hou at double the unit: decan = 2 pentads, 72 = 2 × 36. The zodiac rings fit the 5/10 grid (10+5, 20+10 on 8 of 12 pages) but show neither 3 × 10 (decans) nor 2 × 15 (jieqi) literally, so they don't decide Egypt/Europe vs China.  
- (U) 󿑫 is a ligature 󿐀 + 󿐷 (≈ 󿐀 + 󿐁 joined), which explains why i and n are missing as separate ring signs.  
- (U) The ring starts with a zero 󿐔 followed by a b c …, as 15th-century primers start with ✝ then A B C.  
- (C) Among the first ring signs, 󿐃 behaves like a word-final R/A, 󿐉 like θ (never final), 󿐛 and 󿐜 like rare letters (K, G): a futhark-like order fits the first five better than a b c d e, with 󿐔 = a (vowel), not F.  

- (U+C) Current sound mapping (2026-12-21; Chinese sphere, exact dialect unknown; probes/sound_classes.py)  
  | Unicode | EVA | sound | status |  
  |---|---|---|---|  
  | 󿐣 | t | t/d | fits (13.2 % of onsets vs 12–19 %) |  
  | 󿐡 | p | p/b | 2.9 % vs 5–9 % |  
  | 󿐠 | f | f- (user: b≈p frees the second plumed gallows for f) or a p variant (f57v slot 9 f ↔ p) | f/(p+f) 19 % vs F/(P+F) 26 % cluster (Mandarin 28, Cantonese 36); both plumed gallows too rare in absolute terms |  
  | 󿐢 | k | k/g + the plain affricates j/zh/z (user 2026-12-21, breathy map; earlier k/g/h) | k + ckh 20.7 % against Mandarin g+k+j+zh+z 20.6 %; chinese_facts.md → Where the plain affricates could be |  
  | 󿐌󿐏 | ch | aspiration (user 2026-12-21): after a consonant it aspirates it (pch pʰ, kch kʰ, tch tʰ; p is followed by ch in 52 %, f 45 %); alone the breathy onset hʰ: h or an aspirated affricate (pinyin h/ch/q/c; user 2026-12-21, earlier tsʰ, tɕ) | ch alone 12.0 % against Mandarin h+ch+q+c 12.4 %, Sino-Korean h+ch 12.5 %; whole onset map 0.212 → 0.109 (Mandarin); chinese_facts.md → Where the plain affricates could be |  
  | 󿐌󿐢󿐏 󿐌󿐣󿐏 󿐌󿐡󿐏 󿐌󿐠󿐏 | ckh cth cph cfh (benched gallows) | kʰ tʰ pʰ pʰ: aspirates (user 2026-12-21; earlier tsʰ) | not palatalized (they avoid ee: 2–3 % against 14–22 %); benched share t 15 > p 14 > k 9 % follows the Cantonese aspirate order t 34 > p 24 > k 14 % at half the rate; facts.md → Benched gallows |  
  | 󿐊󿐏 󿐊 | sh, s | sibilants s ʂ ɕ | fits |  
  | 󿐚 | l (onset) | l, perhaps merged n/l | twice L alone |  
  | 󿐃 | r (onset) | r (printed r; ʐ only for special cases, user 2026-12-21) ≈ l | open |  
  | 󿐉 | d | N = n or m, printed nᵈ: the post-stopped nasal of Late Tang northwestern Chinese, which Tibetan writes d (user 2026-12-21; earlier N, n). Word-final d is nᵈ too (oteesed ≈ al-asad) | d opens 10.2 % of syllables; Chinese n- alone 3–5 %, n- + m- 6–9 %; merging m- into n- brings the onsets closer (0.243 → 0.208 half-L1 against five varieties; Cantonese 0.137) |  
  | 󿐉󿐗 | -dy | -ng (spelled n + g) | fits (17.5 % vs 17.1–17.8 %) |  
  | 󿐗 | y- | ŋ- onset (mnemonic, user 2026-12-21: y ≈ 月 yuè, Middle Chinese ŋjwot) | 5.0 % vs 0–4 % (Tang 4.0, Cantonese 2.5, Mandarin 0: northern ŋ- → zero); y- + zero onset 11.0 % vs 10–20 % |  
  | 󿐗 | -y | native: -i plus something unknown, printed iᵝ (alternatives iჼ iᶡ iᵠ iᵛ; user 2026-12-21, earlier ᵑ): 22.8 % of words against Chinese syllables in -i 22.2 % (Mandarin), 21.1 % (Cantonese); in ‹loans› -b (okary = ʿaqrab, user 2026-12-21) | mostly open; -p everywhere fails (coda fit 0.265 → 0.481) |  
  | 󿐀󿐀󿐁 󿐀󿐁 | -iin, -in | -n | fits (15.4 % vs 15.3–18.5 %) |  
  | 󿐆󿐉󿐗 | -edy | -əng/-eng | onset leaning eng 0.48 (S, TS over) |  
  | 󿐌󿐏󿐉󿐗 󿐊󿐏󿐉󿐗 | -dy after a consonant (chdy, shdy) | -iang (jiang qiang xiang) | iang 0.39 (TS +31) |  
  | 󿐆󿐆󿐉󿐗 | -eedy | -Eng: E (e/i) + ng, so eng/ing/ieng (user 2026-12-23; earlier -uang/-ong) | onset test uang 0.53, ong 0.39, ing −0.08, eng −0.43, but uang is only 0–12 % of Chinese -ng syllables against eedy's 23 %, so dropped; Eng keeps ee = e/i everywhere (the aspirates avoid ee, a palatal sign) |  
  | 󿐔󿐉󿐗 | -ody | -eng | eng 0.39 |  
  | 󿐋 | -g | -uang (line-end form) | weak, 153 words |  
  | 󿐐󿐀󿐁 | -ain | -uan | uan 0.39 (K +15, 58 % prefixed) |  
  | 󿐐󿐀󿐀󿐁 | -aiin | -ian | weak: in 0.22, ian 0.15 |  
  | 󿐄 | -m | -m | fits (2.6 % vs 3.2–3.7 %) |  
  | 󿐚 󿐃 | -l, -r | normal key (Mandarin): open ending + a tone or length mark, printed ˡ ʳ (user 2026-12-21). Option, Cantonese/Tang key: -l = entering stop -t/-k (printed ᵗ, as Sino-Korean -l < -t), -r open (read_aloud.py --key south); consonants l/r only inside ‹loans›. Earlier: two codas, sound unknown | as open endings the coda fit to Mandarin goes 0.333 → 0.038 (chinese_facts.md → Coda variants); one open + one stop fits the south at 0.10; decided with the user 2026-12-21: final l/r separate mostly different words (facts.md → l/r as final letters) |  
  | 󿐐 | a | a (58 %) | systematic + before -m 󿐄 55 % (Cantonese -am/-aam 75 %), before -iin 78 % (Mandarin -an/-ian/-uan 57 %) |  
  | 󿐔 | o | after a consonant: U = u, uo or o (user 2026-12-23: our guesses chol 虎 hu, chor 火 huo, shol 熟 shu, dol 木 mu, qokol 骨 gu, otol 毒 du are u-syllables; ody = Ung); as prefix or word start: 󿐔ᶥ, printed with the glyph itself: v or y (decided later) + a small i, like Hebrew vav ו (user, 2026-12-21; earlier Vᶥ, vι, oi; systematic match: diphthong ai/au 52 %, o 17 %) | systematic match, sound_classes.py vowel_maps: consensus of Mandarin, Cantonese, Sino-Vietnamese, Tang; consolidated with the user 2026-12-21) |  
  | 󿐆 | e | ə/u, rounded mid (u 31, o 22, ə 20 %; 'as in feng') | before -dy 47 % (systematic match, sound_classes.py vowel_maps: consensus of Mandarin, Cantonese, Sino-Vietnamese, Tang; consolidated with the user 2026-12-21) |  
  | 󿐆󿐆 | ee | e/i (56 %) | before -dy 24 %, before -y 31 % (systematic match, sound_classes.py vowel_maps: consensus of Mandarin, Cantonese, Sino-Vietnamese, Tang; consolidated with the user 2026-12-21) |  
  | 󿐆󿐔 | eo | o (53 %) |(systematic match, sound_classes.py vowel_maps: consensus of Mandarin, Cantonese, Sino-Vietnamese, Tang; consolidated with the user 2026-12-21) |  
  | — | no vowel sign | syllabic consonant (apical ɿ ʅ of zi si shi ri) or ə (-en) | before -iin 17 %, before -y 37 % |  
  | 󿐔 | o- (prefix) | 󿐔ᶥ-, the same reading as the vowel o: v or y, decided later (user, 2026-12-21; earlier Vᶥ-, yi-) | decided |  
  | 󿐝󿐔 | qo- | prefix, not onset | assumed |  
  | 󿐐 | a- | no prefix: vowel a of a zero-onset syllable (aly 󿐐󿐚󿐗, ary 󿐐󿐃󿐗 = al, ar; 1.2 % of words, 90 % before l/r) | decided with the user 2026-12-21 |  
  | 󿐉 | — | m- onset | d 󿐉, shared with n- (above) |  

- (U) v101 9 (EVA y, 󿐗) = g; under the Chinese assumption the only fitting sound is ŋ (2026-12-21, on 9hcco89 = ZL ykeeody)  
- (C) Agreed, with a qualification. y is 84 % word-final, 9 % word-initial (mostly before gallows: yk 585, yt 473), 5 % medial. A consonant that both opens and closes a Chinese syllable can only be a nasal: m, n or ŋ (Middle Chinese also -p -t -k). Of those, ŋ fits the g-like shape (the Latin 9 / con-us sign) and the user's earlier σ/ng/mᵍ reading. Two caveats: (1) one glyph ending 40 % of all words is too many for a single coda (Mandarin -ŋ ≈ ¼ of syllables), so y may cover ŋ plus another coda or an open vowel; (2) northern Yuan Mandarin had largely lost initial ŋ- (疑 → zero), while Wu, Min and Cantonese keep it, so initial y = ŋ- points south, or y- is a prefix (beliefs on o-/qo-/y-/a- prefixes)  

- (U) v101 8 (EVA d, 󿐉) = n? (2026-12-21)  
- (U) -dy (󿐉󿐗) is simply the orthography ng (n + g), as a European would write ŋ; lone 9 = ŋ is then the scribe's uncertainty between n and g (2026-12-21)  
- (U, agreed with the user 2026-12-31) Likely only if the text is Chinese: -dy 󿐉󿐗 is ng in Currier A and another spelling of -y 󿐗 in Currier B (theories/o_joins_words.md). Checked the same day without Chinese: in B chedy 󿐌󿐏󿐆󿐉󿐗 comes more after -l, chey 󿐌󿐏󿐆󿐗 more after -n, so the two are not used alike; a joining rule could do that (theories/dy_suffix.md).  
- (U, agreed with the user 2026-12-31) Likely only if the text is plainly spelled Chinese: k 󿐢 and t 󿐣 are one sound or two close ones. For it: the same neighbours, no loss in the dialect comparison, and t gathers at openings (first line of a paragraph, start of a zodiac ring) and on sky pages in all words alike. Against it: the choice also depends on the rest of the word, and after l 󿐚 91 % are k (theories/t_or_k.md).  
- (U, agreed with the user 2026-12-31) Likely only if the text is Chinese: it holds many foreign words written in Chinese syllables, as the Buddhist spells (dhāraṇī) do, or a dialect spoken with linked sounds. For it: the spells join their words nearly as strongly as the Voynich (Tang 109, Voynich 112 and 190), plain Chinese verse not at all (theories/linked_syllables.md). Against: the spells repeat themselves far more, and the joining rules are other ones. Added 2027-01-01 (agreed): against the foreign words, 8,545 spells of the canon link only inside double sounds (Tang 256), not at the gap between words (16), where the Voynich has its link. For the linked speech, 200 sentences of Matsu Min written as spoken link at 107, in dictionary sounds not at all (-13), Currier A 129, Currier B 226. Against both: their pairs return (18 in 1,500 joints, Voynich 2).  
- (U, agreed with the user 2027-01-01) Likely only if the text is Chinese: it was written down by ear from speaking, mostly one syllable a word, each in about four spellings, the next first sound sometimes written as it changes. For it: 黃帝內經 written so has link 154 (Voynich 156), 16 returning pairs (10), 7,175 different words (6,941); 傷寒論 fits with the same setting. Against: the inside of the word is harder to guess (2.7 bits a sign, Voynich 1.9 to 2.1), and the settings were chosen to fit (theories/linked_syllables.md).  
- (C) Supported, and my 'no syllable has -nŋ' objection was wrong. dy is a unit: 96 % of all dy are word-final (6,679 of 6,963). The three nasal codas come out in Chinese proportions: -dy (ng) 17.5 % of words, -iin/-in (n) 15.4 %, -m (am) 2.6 %; Chinese running text roughly -ng ≈ 20 %, -n ≈ 20 %, -m ≈ 3 % in Old Mandarin (from memory). The remaining ≈ 61 % (-y alone 22.8 %, -l 15.4 %, -r 15.2 %, -o, -s) would be open syllables, as in Chinese (≈ 55–60 %). Lone final -y is too frequent to be only ŋ; more likely mostly an open ending, with some ŋ. d = n also as onset: 26 % word-initial (daiin, dar, dal)  

- (U) Phonetically b ≈ p, t ≈ d, r ≈ l: the script has no room to write them apart (2026-12-21)  
- (C) Under the Chinese assumption this is expected, not forced. Yuan Mandarin has no voiced stops (Middle Chinese b d g devoiced in the north by 1324); pinyin b/p, d/t differ only by aspiration, which a European hears as one sound (Polo 'Taidu' for 大都; Ricci and later Wade-Giles keep one letter per pair and add only an aspiration mark). r/l: l- vs 日 ʐ- at the onset, merged in many southern varieties. At the coda, -r/-l exist (user's correction): northern erhua -r (兒化); the Tang northwestern dialect (Dunhuang Tibetan transcriptions) writes Middle Chinese -t as -r; Sino-Korean reads -t as -l (一 il, 七 chil, 八 pal). So the EVA endings -l and -r (15 % of words each) can be one such coda written two ways, though 30 % is high for former -t syllables. Room: Old Mandarin ≈ 21–25 initials (from memory); merging the 5–6 aspiration pairs and ʐ/l leaves ≈ 15–18, the size of the f57v alphabet; the Old Uyghur script likewise writes b/p and t/d with one letter. Internal trace: the f57v ring writes slot 9 as f in quarters 1–2 and p in 3–4, two shapes for one labial. Sound-free glyph tests (phonetic_angles.py interchange) do not single out any pair: l/r minimal pairs share neighbours 3× more than random words, but rank 5th of 48 pairs, and every hand uses l and r alike (53–59 % l)  

- (C) Candidate EVA ↔ sound matches under the Chinese assumption (2026-12-21). EVA positions (ZL 3b): q 99 % word-initial (prefix qo-); s 61 % initial; c 52 % initial (ch/sh); d 27 % initial / 69 % medial; gallows k t p f 11–33 % initial and mostly medial, i.e. after a prefix; y 84 %, n 97 %, m 94 %, r 74 %, l 54 % final. First sign after stripping a prefix (qo/o/y/a): k 19.8 %, ch 16.8, t 13.4, d 10.6, l 10.2, sh 8.7, r 4.6, s 3.7, p 3.1, benched gallows 3.0, f 0.7. Candidates (Mandarin onset shares from memory, rough):  
  | sound | EVA | EVA onset share | Mandarin onset |  
  |---|---|---|---|  
  | p/b (one sign) | p 󿐡, with f 󿐠 as its variant (f57v slot 9 f ↔ p) or f = f | 3.1 % (+0.7) | b/p ≈ 6 %, f ≈ 2 % |  
  | t/d (one sign) | t 󿐣 gallows | 13.4 % | d/t ≈ 13 % |  
  | k/g (one sign) | k 󿐢 gallows (perhaps also h/x) | 19.8 % | g/k ≈ 8 % |  
  | n | d 󿐉 (user) | 10.6 % | n ≈ 3 % (more with n/l merger) |  
  | l / ʐ (r ≈ l) | l 󿐚, r 󿐃 | 10.2 % / 4.6 % | l ≈ 5 %, r ≈ 2 % |  
  | affricates ts tʂ tɕ | ch 󿐌󿐏 (benched gallows 󿐌󿐢󿐏 = aspirated?) | 16.8 % (+3.0) | z c zh ch j q ≈ 20 % |  
  | sibilants s ʂ ɕ | sh 󿐊󿐏, s 󿐊 | 8.7 % + 3.7 % | s sh x ≈ 12 % |  
  | codas -ng, -n, -m, -r/-l | -dy 󿐉󿐗 (+ some -y 󿐗), -iin 󿐀󿐀󿐁 / -in 󿐀󿐁, -m 󿐄, -l 󿐚 / -r 󿐃 | 17.5, 15.4, 2.6, 30.6 % of word ends | |  
  Weakest points: k too frequent and l, n too frequent for Mandarin onsets; the shares fit better if k also covers h/x and d/l cover a merged n/l (southern).  

- (C) The coda shares are the strongest Chinese match so far: with -dy = ng, -in = n, -m = m, the EVA shares (17.5 / 15.4 / 2.6 %) fall within the range of Mandarin, Cantonese, Sino-Korean, Sino-Vietnamese and Tang readings of one text (ng 17.1–17.8, n 15.3–18.5, m 3.2–3.7 %); -l/-r fits the merged stop coda plus some open syllables (theories/chinese_sino_tibetan.md, probes/sound_classes.py)  
- (B, user 2026-12-31) If the text is Chinese, o- 󿐔 before the names of women is likely 阿 a-, the small word set before names of persons (Min, Wu, Hakka, Cantonese, and since the Tang or earlier).  
  - For: labels of women start with o- in 79 % (baths) and 77 % (zodiac), labels of plants, jars and bath water in 50 to 53 %.  
  - Against: that half of the things start with o- too is not explained by 阿, and 阿 is a, while we read o- as i so far. Numbers: theories/label_starts.md  

## Calendar and astronomy  
- (B) The zodiac year started in March (computus, Paschal tables): "mars" sits on Pisces regardless of binding, and the lost f74 right after Sagittarius is where Capricorn and Aquarius (Jan, Feb) would close a March-to-February cycle. Not certain: the start position depends on the f70–f73 bifolia not having moved, and the month names may postdate the rebinding.  
- (U) 󿐉 and 󿐔 mark odd and even months (first letters of month labels).  <<  
- (C, agreed with the user 2026-12-31) Possible, only if f67v1 alone is a wheel of months: its twelve rim labels, read counter-clockwise, mark the lengths of the months: 󿐉- 31 days, 󿐔- with -󿐗 30 days, 󿐗- February. Starts fit 9, endings 11 of 12; the four other wheels of twelve do not fit (theories/f67v_17_rays.md).  
- (U) A 360-day year in groups of 15, starting with Pisces, matches the Chinese agricultural calendar (jieqi).  
- (C) The Pisces/March start does not discriminate Asia from Europe: the Chinese first month contains the sun's entry into Pisces (yushui, 330°; from memory, unverified), but March years were standard in Europe (computus, Roman year, Venetian more veneto until 1797 — Polo was Venetian), and with the 15th-c. Julian drift the sun is in Pisces on 1 March anyway; 15-day steps also exist as Hellenistic pentads and half-signs.  
- (C) The month names were added later by a reader of a northern French or Occitan dialect; they date the reader, not the authors.  

## Authors and origin  
- (B) Written in a European context in the early 15th century by several cooperating scribes who had seen herbals and astrological manuscripts; drawings by 'limited' artists who improved over time.  
- (U) A member of the Marco Polo circle taught an East Asian language to European scholars; the book may be a scientific/linguistic companion to the Devisement du Monde.  
- (U) The document may be a (poorly informed) copy of material from such a delegation, not an original; the copyists understood only part of it.  
- (C) Plausible as a "maybe", not as a belief: the Devisement has astrology (Cambaluc astrologers, astrolabe, tacuin almanacs, 12-year cycle) and pole-star observations, but no tables, diagrams, herbals or Chinese script, and the vellum is ~100 years younger than Polo. The "poorly informed copy" framing fits the facts better than an original: it would explain European drawing conventions around non-European content. See theories/marco_polo.md.  
- (U) f57v has the look of a Llullian combinatorial wheel.  

## The last page (f116v)  
- (U) There may be more to the zeros of f116v (2026-12-26): its first line ends with the word for zero, vnt**zifer**, and its last line ends with a 0, "so nim gaf mich **o**". This holds whether the setting is German or not. In our numbers 󿐔 o is also 0/1. Strengthened (U): sifra / zifer is either "zero" or "digit", and both fit. Details in prison_charm_f116v.md.  
- (C) The Hebrew word fits the time: Ibn Ezra (about 1150) drew zero as a circle o and is said to have called it galgal "wheel" or sifra, from Arabic ṣifr; his other digits were Hebrew letters. Against: on the scan the letters look more like putrifer than vntzifer (second letter u, fourth letter r); vermin (untzifer) is also open, and the last o may be only a letter.  

### theories.md  
NOT FULL BELIEVS (yet?)  
- (U) in chinese theory ch marks aspiration (pʰ tʰ kʰ): it ligates with p, t, k, f and is mostly word-initial.  
- (U) in european chedy and shedy (and similar pairs) are variants of one word. (same distribution!)  
- (U) Topic 2 (aiin ar al or okar …) and topics 3–5 (gok- prefix) are different dialects or keys from topics 0–1.  
- (U) 󿐔 (EVA o) word-initially could be article or prefix, "a/ain" (󿐔󿐣 ≈ al-) or π≈β≈φ  
- (U) The second Aries is a Capricorn drawn like a goat; the second Taurus stands for Aquarius (牛 niú mismatch); the Scorpio lizard may be the Azure Dragon 青龍 (retracted: Scorpio as lizard common in Europe)  

- (C) Best Chinese-world 17/18 candidate for the f57v alphabet: the Old Uyghur alphabet (18 letters, also counted 17), used by Yuan chancery clerks; the calendar 18s (hou, Earth days) give the count but not signs  
- (C) The f57v alphabet may be written in the Greek/Semitic letter order by someone whose working script had the Sogdian–Old Uyghur inventory: the slots of daleth, he and teth (dropped in that script) hold the three ring signs almost never used in the text (v, x, @169), and the 17/18 count turns on one sign that is either a letter or a base + mark, as Uyghur shin is samekh + mark. Post hoc, for the user's visual check  
- (U) The Uyghur letter shapes don't match; the system (inventory, order, positional forms) may have been adopted with an adapted or invented alphabet, as the Mongols adapted Uyghur.  
- (U) The f49v column o r y c v k s p is the numerals 1–8, read with Chinese number names: yi er san si wu liu qi ba (theories/f49v_numerals.md).  
- (C) It fits: onsets match for 5 of 8 (二 r, 四 c, 五 v = u, 七 s, 八 p); the ring agrees with it at 1, 5, 6, 7, 8 once the rare x is dropped and m/s swapped; and r = "2" stands at ring slot 12, 十二, so the doubled 󿐃 is no counterexample to the decimal reading. Against: 3 and 6 fit only by coda (-m, -k), and r for 二 (northern) and k for 六 (southern/older) point to different varieties.  
- (U) A tonal language written without its tones would fit the low second-order entropy.  
- (C) Measured: toneless pinyin gives h1 3.87 / h2 2.25 against Voynich 3.88 / 2.21 (Latin 4.02 / 3.31); the low h2 comes from the rigid syllable, the tone loss only lowers h1. Other rigid-syllable languages still to be measured.  
- (C) The ending families aiin/aiir/m (swapping freely, same onset profile) look like nasal codas (-n/-ng/-m) confused as in merging dialects; the gallows pair up {k t} {p f} like two places × two manners; am/dam close lines like final particles. Coarse, sound-free, consistent with a Chinese-type syllable.  
- (C) Controls: Tibetan (2.93) and Mongolian (3.49) do not reach the Voynich h2 (2.21); Sinitic readings do (Mandarin 2.25, Cantonese 2.40, Sino-Vietnamese 2.50, Tang Middle Chinese 2.64). Among the Yuan court's languages, only a Chinese variety fits the entropy.  
- (B) Voynich words are one or two syllables, not one.  
- (B) By position qo- is a forward-binding first element (like 一 yi, 以 yi, 去 qu…), not 也  
- (U) The Marco Polo route is more plausible than the Persian one: the Venice connection, and about 100 years of copying that corrupted the message.  
- (C) Agreed, with a sharper version: Padua. Pietro d'Abano recorded Polo's star observations and drawings c. 1303 in a medical-astrological work, and Abano is a spa town, so astrology, medicine and baths had a Polo source in the Venice–Padua area. The routes are not exclusive: the Polos came home through Tabriz.  
- (C) f57v centre: ☉ in a rosette, four figures on the cardinals (the 8 labels do not sit cleanly on 8 directions); the 4×17 ring starts on a diagonal and its slot 10 (󿑩) falls at the cardinals, at the figures. Read as Chinese seasons (start at 立, equinox/solstice opening hou 10 of 18), the unique sign marks 二分二至. The strongest structural anchor so far; cross-quarter seasons also exist in Varro, Pliny and Bede.  

- (U) Syllables without a vowel sign are no problem: Chinese has syllabic sounds (zi, si, shi, ri) and final -r (2026-12-21)  
- (C) Agreed, and EVA shows it where Chinese does: the vowel-less EVA syllables cluster before -y 󿐗 (37 %: chy 󿐌󿐏󿐗, shy 󿐊󿐏󿐗) and -iin 󿐀󿐀󿐁 (17 %), and Mandarin has the apical vowel in 10–15 % of syllables after exactly the sibilants and affricates (EVA ch 󿐌󿐏, sh 󿐊󿐏). Vowels by the sound before each coda (sound_classes.py nuclei): a 󿐐 = a, o 󿐔 = o, e 󿐆 = ə, ee 󿐆󿐆 = i. Gap: EVA has almost no a 󿐐 before -dy 󿐉󿐗, while -ang/-iang/-uang are about a third of Mandarin -ng; -ang is not hiding in -aiin either, since EVA -n (18.8 %) already equals Mandarin -n (18.5 %)  

- (U) p 󿐡 carries an inherent vowel, pᵘ, unless another vowel follows (2026-12-21)  
- (C) Supported by position: p 󿐡 stands directly before a consonant in 60 % of cases (764 of them before ch 󿐌󿐏: pch 󿐡󿐌󿐏), f 󿐠 in 51 %, against k 󿐢 14 %, t 󿐣 20 %, ch 󿐌󿐏 11 %. So p 󿐡 and f 󿐠 mostly stand without a written vowel, as an inherent-vowel sign would; read_aloud.py writes pᵘ, fᵘ. Caveat: p 󿐡 and f 󿐠 crowd into the first line of paragraphs, so pch 󿐡󿐌󿐏 may also be a fixed paragraph-opening word  
- (U) The inherent vowel is ə, between a and u as in feng (pᵊ); o 󿐔 = a/o, superseded by the systematic match: o 󿐔 = ai/au (2026-12-21)  
- (C) o 󿐔 = a/o closes part of the -ang gap but not all of it: o 󿐔 + eo 󿐆󿐔 stand before 17 % of -dy 󿐉󿐗, while Mandarin -ang/-iang/-uang + -ong make up about 52 % of -ng. e 󿐆 = ə before -dy 󿐉󿐗 (47 %) then has to cover part of -ang as well, which fits a dialect with a central [ɐŋ]/[əŋ]  
- (C) Rhymes by onset leaning (sound_classes.py coda_rhymes; consolidated with the user 2026-12-21): which onsets an EVA ending follows, against which onsets each Chinese rhyme follows (Mandarin, Cantonese, Sino-Vietnamese, Tang). The test mostly sees the glide that the onset implies (i after palatals, u after velars), so it reads the medial from context more than the vowel itself; glides are invisible in Cantonese (gw-, kw-). Rows in the Current sound mapping table  

- (U) Loans are marked by hand (user 2026-12-23): only the zodiac and star names argued below (okary, oteesed, orchey, osarsheeeo, odairan, otair, otalef, okeos). Every other long word, labels and paragraph openers included, is read as Chinese syllables, like 为什么 weishenme, until Chinese multi-syllable strings have been checked against them. Latin has been tested enough elsewhere and is not the assumption  
- (C) The earlier rule "three or more syllables = loan" (2026-12-21) marked 10 % of words (labels 23 %, paragraph-first lines 18 %), mostly compounds such as dals, ykaly, alkain, cholkaiin. Leaving them out of the onset/coda comparison did not bring EVA closer to Chinese (onset 0.171 → 0.176, coda 0.259 → 0.275), so the statistics gave no support either way  
- (B) oteey 󿐔󿐣󿐆󿐆󿐗 (yi-teᵑ / yi-tiᵑ) = 天 "sky, heaven"; no dialect claim (2026-12-21). It is 2.6× more frequent on the sky pages than on average: 43 of its 141 tokens are on the zodiac, cosmological and astronomical pages, which hold 11.6 % of all words. Most stand in the circle text of the zodiac rings. The whole ote-/otee-/oteo- family leans to the sky pages, while ota- does not. The literal t·ian spellings (taiin 󿐣󿐐󿐀󿐀󿐁, otaiin) are rarer there than average (facts.md → Words that gather on the sky pages)  
- (B) o- 󿐔 behaves like an article "the" and qo- 󿐝󿐔 like "and + the" (2026-12-21); which language it comes from is left open, and the sound reading o- = yi- stands. Labels take o- (42–50 %) but almost never qo- (under 2 %), while running text has qo- at 15.7 %. o- and qo- share 86 % of their stems. Parallels and tests: theories/prefix_article.md  
- (B) The article is sometimes written as a word of its own (2026-12-21). A detached o 󿐔 is the article written apart: the stem of the next word takes o- elsewhere in 16.3 % of cases (all unprefixed words 6.8 %), and the next word almost never repeats o- (1.7 %). al 󿐐󿐚 is a weaker full form, possibly Arabic al- written out: 11.3 %, against ar 3.1 % and dar 3.0 %. y 󿐗 alone behaves like the detached o (14.8 %). Some detached o may be transcription spacing (o l 25×). See facts.md → Words before stems that take o-  
- (B) Interpretation of the article (2026-12-21):  
  - **One article, two sounds.** o- 󿐔 and y- 󿐗 are one prefix whose consonant follows the next sound. y- comes before the palatals ch 󿐌󿐏 tɕ and sh 󿐊󿐏 ʂ (13 % and 5 % of y- words; o- 1 % and 0 %). o- comes before l (14 %; y- 0 %). Both come before k and t. This is the user's 󿐔 = v/y: a w/v-like sound before l and gallows, palatal y before palatals. It works like the Arabic article, whose form depends on the next consonant ("sun" and "moon" letters), and like a prefix vowel that takes the colour of its consonant.  
  - **The spacing of a writer whose language has no word spaces.** The article stands sometimes attached (o-), sometimes apart (o, y), sometimes in full (al 󿐐󿐚). Clitics drift like this when a language is written phonetically without native word division, as with Chinese in pinyin (yige / yi ge), or when Arabic names are copied into another script (Aldebaran / al Debaran). Detached forms point to a scribe who knew the article was a word of its own.  
  - **Two layers.** In running text the article behaves like grammar, on about a quarter of the words. In labels it behaves like part of a borrowed name (al-Tair, Aldebaran), which is why labels take o- (42–50 %) and almost never qo- "and the".  
  - **qo- is "and + article".** It prefers k 󿐢 (62 %), so q 󿐝 may be the conjunction (wa-, ve-, or Min Nan kah), with its own assimilation.  
 Fused loans: algodón, alcohol and almanac, and the star names Aldebaran odairan 󿐔󿐉󿐐󿐀󿐃󿐐󿐁 (f72v3, Leo) and Altair otair 󿐔󿐣󿐐󿐀󿐃 (f72r2, Gemini) reads as al-Ṭā'ir  
- (B) Functional article, either:  
Labels: o- = al-, Arabic star and plant names borrowed with the article.  
Running text: o- = 一 yi or a classifier, which is Chinese grammar.  
Islamic astronomy came to Yuan and Ming China with Arabic star names @ 回回司天監  
Huihui lifa (Islamic astronomical tables) was translated in 1383.  
Hui Muslims even wrote Chinese in Arabic script (Xiao'erjing)  
- (B) The Taurus labels carry Semitic ox and bull words (2026-12-21). alef 󿐐󿐚󿐆󿐠 is Hebrew/Aramaic "ox". It occurs only on f72r1, twice: char.alif and otalef. char/shar 󿐌󿐏󿐐󿐃 / 󿐊󿐏󿐐󿐃 is close to shor "bull", the Hebrew name of Taurus; 4 of the 5 such zodiac labels are on the two Taurus pages (p 0.0012, pattern chosen after seeing). The labels of the zodiac pages can therefore be Semitic names; see theories/taurus_shor_alef.md  
- (B) Rare signs are variants of common ones (2026-12-21). The test swaps the rare sign for a common one, counts how many of the new words exist, and compares where in the word each sign stands:  
  - b 󿐈 and u 󿐑 = y 󿐗, the final -ᵑ (words exist 73 % and 50 %; position match 90 % and 95 %);  
  - j 󿐂 = d 󿐉, N (21 %; 76 %);  
  - x 󿐜 = s 󿐊 (27 %; 91 %; the user's ζ slot, σ ≈ ζ).  

  v 󿐛 (weakly s) and z 󿐞 stay open. read_aloud.py applies the variants; see statistics.md → Rare signs as variants.  
- (B) Zodiac sign names stand on their own pages (2026-12-21, by eye; theories/taurus_shor_alef.md):  
  - Taurus: char/shar ≈ shor, 4 of 10 (the firmest).  
  - Scorpio: kar/okary ≈ ʿaqrab.  
  - Leo: orchey ≈ aryeh, oteesed ≈ asad; both unique to the Leo page.  
  - Gemini: otam ≈ taʾoma "twin".  
  - Cancer: osarsheeeo ≈ sartan.  
  - Aries: otal- ≈ taleh "lamb".  
  - Sagittarius: okeos ≈ qaws "bow".  

  Nine of the twelve signs rank their own page in the top three. Most rows rest on one or two words, and the patterns were chosen after looking.  
- (U) Standalone ar 󿐐󿐃 (aʳ) and or 󿐔󿐃 (󿐔ᶥʳ) ≈ "and", like 而 ér (2026-12-21). Measured: rarely line-final (ar 7 %, or 5 %; daiin and dar 16 %), so they stand before something, as a connective does. The words on either side are not more alike than usual (ar 5.0 %, or 8.2 %, baseline 10.0 %). See facts.md → ar and or as "and"  
- (U) daiin 󿐉󿐐󿐀󿐀󿐁 / dain 󿐉󿐐󿐀󿐁 / ydain 󿐗󿐉󿐐󿐀󿐁 at the start of a line may mean something like "item" (the next entry of a list), 2026-12-25. This is about the meaning only, not a sound reading. Seen on f1r, where they open lines 9, 10, 11, 14 and 15.  
- (C) Measured for "item" (these words plus ydaiin, daiiin, ydaiiin; paragraph text, ZL 3b). For: they open 5.3 % of lines against 2.6 % of words in mid-line; f103v and f108v have 9 such lines each. Against: they open only 4 of 740 paragraphs, where "item" would be expected too; most stand inside lines (687 mid-line, 218 line-initial); and part of the excess may be the line-start rule, which puts a sign such as d- before aiin (cipher_facts.md → Line-start rule).  
