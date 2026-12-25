# Facts for the cipher hunt: what any reading must explain (brief for Claude and the next agent, 2026-12-25)  
Hard facts only. Sources and numbers: [facts.md](facts.md); the ring alphabet: [theories/seventeen_europe.md](theories/seventeen_europe.md) and the user's table in ../17.md; what failed: [theories/weakened_ideas.md](theories/weakened_ideas.md).  

## Working rules (user)  
- Automatic tests use fuzzy phonetic matching (edit distance, sound classes), not exact spelling, unless the corpus is big.  
- Read a few paragraphs by eye after every test; the eye may see what the score misses.  
- List candidates first; chance only as a side note. One failed test = weakened, never rejected.  
- Every reading must be something a scribe could write fluently over 200 pages: a small key learned by heart, no counting or tables per letter.  
- Target languages: Latin (good or bad), Bavarian / Middle High German; Hebrew unlikely.  

## The hard lead: the f57v ring = Isidore's 17 letters  
- One ring: 17 single signs, written 4 times: 󿐔 󿐚 󿐉 󿐃 󿐛 󿐜 󿐢 󿐄 󿐠/󿐡 󿑩 󿐣 󿐃 󿑪 󿑫 󿐗 󿐅/󿐌 󿑀 (EVA o l d r v x k m f/p @169v t r @170 @171 y c @172).  
- Isidore, Etymologiae I: Latin and Greek each have 17 letters: A B C D E F G I L M N O P R S T U / Α Β Γ Δ Ε Ζ Ι Κ Λ Μ Ν Ο Π Ρ C Τ Φ.  
- Sign 10 (󿑩) is L + 9 + Λ, the letters of line 9: the strongest single argument for a **shift by one** (sign n carries letter n−1), i.e. Isidore's own secret writing "for each letter write the next" (Etym. I.xxv.2, "pro z … duplex a a"). He adds: "some also write words backwards".  
- Shifted, with the user's look-alikes: 󿐔/󿐐 U/Φ/T · 󿐚 A · 󿐉 B · 󿐃 C/Γ (and N) · 󿐛 D/Δ · 󿐜 E (✝) · 󿐢 F/Ζ · 󿐄 G/Ι · 󿐠/󿐡 I/Κ · 󿑩 L/Λ · 󿐣 M · 󿐃 N · 󿑪 O · 󿑫 P/Π · 󿐗 R/Ρ · 󿐅/󿐌 S/C · 󿑀 T/Θ/Υ.  
- The ring wavers only at places 9 (󿐠/󿐡) and 16 (󿐅/󿐌) = the letter pairs I/Κ and S/C, where Latin and Greek differ. The composite signs 󿐢 󿐄 󿐠 sit at F/Ζ G/Ι I/Κ, also differing pairs: perhaps Latin + Greek merged.  
- Signs not in the ring, with the user's equations: 󿐊 s ≈ second 󿐃; 󿑫 = 󿐀 + ? + 󿐁 (i…n ligature); 󿐌󿐏 ch is one unit; 󿐝 q ≈ 󿑀 and an "end" marker; 󿐈 b = 󿐗 after 󿐆󿐆(󿐆); 󿐐 a ≈ 󿐔 o.  
- Problem for any letter reading: D E L O have signs (󿐛 󿐜 󿑩 󿑪) that are nearly absent from running text, and U (󿐔+󿐐) and S (󿐌+󿐆+󿐏) would be 24 % and 22 % of all signs.  
- The innermost f57v ring (line 5) opens with 18 single signs, a reordered alphabet: 󿐔 󿐛 󿐚 󿐃 󿐄 󿐐󿐀󿐀󿐁 󿐉 @170 󿐌 󿐠 󿐊 󿐗 󿐚 󿐢 󿐜 󿐚 󿐃 @171; it has 󿐐󿐀󿐀󿐁 and 󿐊 (not in the outer ring) and lacks 󿐣, 󿑩, 󿑀. 󿐢 󿐜 k x is the outer order x k reversed.  

## Structure the cipher must produce  
- Words are rigid slots: front (󿐝󿐔 qo- 15 %, 󿐔 o- 21 %, 󿐗 y- 5 %) + opening (gallows 󿐢 󿐣 󿐡 󿐠, bench 󿐌󿐏 󿐊󿐏, benched 󿐌󿐣󿐏 …, or 󿐉 󿐊 󿐚 󿐃) + strokes (󿐆, 󿐆󿐆, 󿐆󿐆󿐆, 󿐐, 󿐔) + ending. 12 endings cover 95 % of words: 󿐗 y, 󿐚 l, 󿐃 r, 󿐐󿐀󿐀󿐁 aiin, 󿐆󿐗 ey, 󿐆󿐆󿐗 eey, 󿐐󿐀󿐁 ain, 󿐊 s, 󿐔 o, 󿐄 m, 󿐉 d, 󿐐󿐀󿐃 air.  
- Two series: 󿐉 󿐊 󿐃 openings prefer -aiin/-air/-m; the bench family prefers -y/-ey/-o.  
- Positions: q 99 % word-initial, y 87 % final, m 95 % final (mostly line-final), k t 84–88 % medial, c never final.  
- The prefix depends on the ending of the word before (after -y → qo-, after -n/-r → o-, after -l → none), inside the line only, a strong preference (45–60 %). The word boundary carries more information than in any natural control (Voynich +0.178 bits, Latin +0.037).  
- The boundary link is not unique to the Voynich (probes/vc_units.py, 2026-12-25): Bavarian prose (Megenberg) has +0.087 bits raw, and +0.203 when its vowel+consonant pairs (EN ER AN …) are written as single signs, as Milanese ciphers of 1446-66 did across word spaces; the Voynich has +0.167 raw, +0.181 with ol or al ar am ain aiin as single signs. h2: Voynich 2.53 → 3.03 with those units; Latin 3.47 → 3.95; Bavarian 3.39 → 3.86. Control: merging 15 random common letter pairs gives Bavarian +0.11 to +0.16, Latin +0.05 to +0.06, so part of the rise comes from merging itself; the vowel+consonant set is still above every random set.  
- The link equals syllable contact (probes/syllable_contact.py, link as share of the possible): Voynich 5.8-7.0 % whatever the sign division, Latin syllables 8.6 %, Bavarian syllables 5.3 %, Tibetan syllables 4.0 %; whole words only 0.8 % (Latin) and 1.4 % (Bavarian); Chinese syllables 0.3-0.7 % (pinyin, jyutping, kTang); Timm's generator 0.8 %. So Voynich words join like syllables inside European words, not like words and not like Chinese syllables. Stripping o-/qo-/y- leaves 4.0 % (probes/word_kinds.py): a third of the link is the prefix, the rest sits in the bodies. Kinds of words in 30,000: raw 6,397; after stripping o-/qo-/y- and merging e-runs, i-runs, sh/ch, k/t, p/f, a/o: 3,213, between Bavarian syllables (2,681) and Tibetan (3,678); tie of signs to word places stays 0.85.  
- Whole words choose their neighbours only a little (probes/edge_order.py, share of neighbouring word pairs that return, first ~10,000 words per section): real 14.3 %, lines reordered so that only last sign -> first sign follows the real table 12.4 %, words stirred inside the line 12.2 %. The edge-only order recovers 60 % of the link but a tenth of the returning-pair gain. Syllables of longer words gain 16-28 points (partner, probes/underlay_syllables.py), the Voynich 2-4 in every section. The link is far stronger in Currier B: herbal A 4.2 %, herbal B 8.6 %, stars 10.1 %, baths 12.3 % (Latin syllables 8.6 %).  
- The link stops at a drawing gap as at a line end (probes/gap_link.py, Token.after_gap in voynich_corpus.py): 752 word pairs across a drawing inside a line, link 0.035 bits against 0.192 for as many plain pairs (range 0.127-0.282); qo- after -y 4 % against 28 % (herbal A 1 % against 13 %); o- after -n/-r unchanged (26 % / 28 %). Drawing gaps are only ~6 % of the herbal A pairs, so they do not explain the weaker link in A. Known before us: Currier 1976 (B, above all baths), Smith & Ponzi 2019 (y.q, n.o across spaces, nearly absent inside words), arXiv 2608.17096 (A 0.137, B 0.248 bits) (partner).  
- Neighbouring words repeat (partner, probes/recipe_repetition.py): same word twice running 0.86-0.90 % against 0.38-0.40 % in stirred order, near twins also twice chance; Latin, Megenberg and 15th-c. German recipe books stay 3-10 times BELOW chance. Any cipher must turn neighbouring different words into equal or similar ones; a fixed word-for-word or letter-for-letter key cannot.  
- The repeats come from the line, not from neighbours (partner, probes/repeat_pool.py): stirring the words inside each line leaves the repeat rate unchanged (0.84 % → 0.91 %), while in Latin and Bavarian it rises 8-12 times (grammar keeps equal words apart). Each line or page draws on its own small pool of similar words; for repeats, word order inside a line looks free. Compare absolute rates, not only ratios: a key changing every 4-200 words keeps Latin at 0.14-0.19 %.  
- Paragraphs behave like recipes (probes/first_lines.py, words not line-initial, Voynich also without p/f, share with a near match in one comparison line). Neighbouring lines across the break: Voynich 23 % (full last lines) against 27-33 % inside a paragraph; German cookery books (CoReMA, true manuscript lines, one recipe = one paragraph) 13 % against 18-20 %. The drop at the break is the same size in both, so it only says a paragraph is a new entry, as in a recipe book. Likeness of lines fades with distance down the page (partner, probes/line_distance.py, against each page's own average): Voynich 1.17 at 1 line to 0.79 at 21-40 lines, cookery books 1.15 to 0.94, Timm's generator 1.14 to 0.90. So neither the fade (copying?) nor a level pool (key?) tells anything; only a single fixed pool per paragraph drawn in any order is out. What stays unusual is the amount: alike pairs in neighbouring lines 3.3 % Voynich, 4.2 % Timm, 2.0 % cookery, 0.4 % Macer; equal and twin words side by side (above). Rule: run every new structure on the cookery books (cookery_pages() in probes/line_distance.py or probes/first_lines.py) before reading anything into it. A steady ~40 % of new words per line is no sign of a message: Timm's copying generator gives the same flat shape (partner).  
- Words of a line are not sorted (probes/line_order.py): by length, gallows, e-strokes, final y, qo-, alphabet, neighbours go up and down as often as in stirred order (only a slight drift to shorter words, the known long first word).  
- With the prefix forms merged, half the running text is 77 words.  
- Very low second-order entropy (h2 ≈ 2); words repeat up to 5 times in a row (daiin daiin, qokeedy qokeedy), so any running shift can only be small or fixed.  
- Lines are units: the first word is longer, 󿐄 m and 󿐉 d gather at line ends, the prefix rule stops at the line break.  
- Paragraphs: 83 % open with a gallows, half of those opening words are unique (decoration or names).  
- Currier A and B: two spelling systems, same vocabulary (74 % of B tokens occur in A); B has the -edy family (󿐌󿐏󿐆󿐉󿐗 chedy, 󿐝󿐔󿐢󿐆󿐆󿐉󿐗 qokeedy).  
- Origin: Alpine band, northern Italy / southern Germany, vellum 1404–1438; German marginalia; Latin charm on f116v.  

## Weakened so far (details in theories/weakened_ideas.md)  
- Ring letters one-for-one, shifted or not, forwards or backwards, with or without Latin handwriting rules (󿐆 = E, strokes = I/N/M, final 󿐗 = -us): small Latin words (NUM, CUM, SUM, SUMUS, MEUS, TUUM, AUT), no sentences.  
- Dropping every 2nd or 3rd letter, or fixed letters per word: nothing readable.  
- One word = one Latin syllable (opening + vowel strokes + ending), keys by hand and searched: Latin-sounding fragments only; the search did not recover a known key in its own check.  
- Carry-over: ring turned by the previous word's ending, letter by letter: no gain over stirred order.  
- One word = one Latin letter (7 rules for the carrying piece, free key): far below Latin, while the same search cracks Latin written that way.  

## Not yet tried  
- Bavarian / Middle High German as target; fuzzy phonetic scoring instead of exact Latin letter statistics.  
- The Latin/Greek row switch as part of the key (one sign = two letters, chosen by position or by the prefix).  
- 23-letter alphabet: the signs outside the ring (󿐐 󿐆 󿐀 󿐁 󿐊 󿐝) as the later letters H K Q X Y Z.  
- Words worth two letters (opening + ending); endings as fixed Latin endings combined with a searched opening.  
- Pachomius' secret alphabet; the f49v column and f66r column against the ring.  
