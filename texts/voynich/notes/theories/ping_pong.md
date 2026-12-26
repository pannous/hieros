# Ping-pong: historical finds for the f57v ring (C, started 2026-12-25)  
Web finds for the cipher hunt, exchanged with the main session. "Source" = stated there; "inference" = ours.  

**⚠️ Direct substitution: allowed again, but always read by eye (user, 2026-12-25).** One sign = one letter (or one fixed syllable) of Latin or any other language has been tried countless times, on the internet and here, and never gave a text; the structure speaks against it: fixed places of the signs in the word, four signs closing 87 % of the words, too little variety from sign to sign. If a table is tried, an agent checks the output for patterns by eye only, never by statistics or scores, and only on the well-defined lists (f67v1 rim labels and rays, f57v rings, zodiac labels with their month names, the groups of 16, 17 and 18, other label sets), not on the free text.  
This says nothing against the f57v ring as a key. The open question is **how it is applied**: which signs to drop, which to join, which to read as a syllable, where a word really ends.  

## Vowels as counted dots  
- **Source:** in the dot cipher only the vowels are replaced, by 1–5 dots. Boniface's order is I 1, A 2, E 3, O 4, U 5. The rearranged order **A 1, E 2, I 3, O 4, U 5** was used far more often. (Nievergelt, introduction, pp. 12–14)  
- **Inference:** 󿐆 e / 󿐆󿐆 ee / 󿐆󿐆󿐆 eee could be A / E / I. 󿐆 is not in the ring, and the ring's sign for E (󿐛 v or 󿐜 x) is nearly absent from the text. f49v numbers five signs 1–5.  
- Against: the ring already contains vowels; O and U would need runs of four and five; the source covers Old High German glosses (peak 11th c., fewer in the 12th), no 15th-c. use found yet.  
- **Tested by the main session** (`probes/ring_dot_vowels.py`, fuzzy Latin): 29–35 % of words come near a Latin word, whatever the vowel order; fragments, no sentence; no shuffled baseline yet. Runs of e: one 9176, two 3956, three 351, four 6, five 0, so strokes alone cannot carry five vowels.  

## Isidore's "next letter" in real use: vowels only  
- **Source:** the "bfk" cipher writes a→b, e→f, i→k, o→p, u→x and leaves consonants alone. It occurs in 90 % of the manuscripts with enciphered Old High German glosses. A two-step variant, "cgl", probably arose at Tegernsee (Bavaria) shortly before 1000. (Nievergelt, pp. 12–13)  
- **Inference:** weak on the ring. E would be written with the F sign: 󿐜 x (own line), nearly absent from the text, or 󿐢 k (line before), which is common.  

## ★ Italian syllabic shorthand: consonant sign + vowel sign  
The main session found that word bodies form a grid of consonant × stroke-vowel (k ka ke kee ko / t ta te tee to / ch cho che / d da do). A real script worked like that.  
- **Source** (Zagni on Costamagna, pp. 47–51): the *tachigrafia sillabica* of Italian notaries built words syllable by syllable. The vowel sign is always clearly visible; **a consonant alone is read with e**; one fixed sign per letter; open clusters and closed syllables (tri / tir) are told apart by a small vowel written above; final t or x can be crossed through the vowel. Spread by the palace school at Pavia; Costamagna's study covers the 8th–11th c.  
- **Against:** the date. The one late case named, a cryptogram at the end of a 14th-c. codex in the National Library in Florence, comes more than two centuries after the last attestations, and its notes had lost their syllable values: cipher signs only. A precedent for the structure, not a living 15th-c. system.  
- **Inference, to test:** a bare consonant = C + e, which would explain why E has no sign in the text; benched gallows (󿐌󿐣󿐏 cth, 󿐌󿐢󿐏 ckh) = crossed consonants, clusters or closed syllables.  
- **Confirmed by Costamagna himself** (1990, pp. 42–48): the vowel e is not marked; the older Tironian notes left out i instead. After a cluster with r or l the vowel stands above as a small sign: a like h, e two dots, i a short stroke, o a small ring, u like v.  
- **The shapes do not match** (by eye, tables pp. 44 and 46): angular, joined zigzag strokes, nothing like gallows or benches. The latest dated notices he lists are 1065 and 1075. So only the principle is useful, not the signs.  
- **Tested by the main session, weakened:** the bare share runs from 6 % (󿐢 k) to 86 % (󿐚 l), so one unwritten vowel does not fit all consonants; it could still hold for gallows and benches (6–35 %). New clue: 󿐉 d, 󿐊 s, 󿐃 r, 󿐚 l, 󿐡 p never take 󿐆 e.  

## ★ Milanese ciphers: one sign for vowel + consonant, also across word spaces  
- **Source** (Tomokiyo, Cryptiana): 15th-c. Milanese ciphers had signs for vowel + consonant: al-t-r-e, h-ab-i-am-o, con-f-or-t-i-am-o. Seen in keys used 1446–47. A Milanese cipher of 1424 already had syllable signs and several signs per letter; the page does not say whether those were vowel + consonant.  
- **Source:** Giovanni Bianco's letter to the Duke of Milan (1466) uses them across word limits: c-i-g-o-ed-ar-el-af-ig-l-i-ad = "cioè dare la figlia d…".  
- **Fits:** place and date; the main session's idea that the real unit is ending + space + prefix; Cham's conclusion that 󿐔󿐚 ol, 󿐔󿐃 or, 󿐐󿐚 al, 󿐐󿐃 ar act as single units.  
- **Against:** diplomatic ciphers with many arbitrary signs (237 reported for Bianco's key); that alone would not give such repetitive text.  
- **Tested by the main session** (`probes/vc_units.py`): the link across the word limit does not shrink in the Voynich (+0.167 → +0.181 bits), but Bavarian written with such signs reaches the same strength (+0.203), so the link is no longer stronger than any language. Not yet compared with random merges. The next-sign entropy h2 rises from 2.53 to 3.03, still about 0.9 below Latin and Bavarian.  

## ★ Recipes: repetitive vocabulary, but never repeated neighbours  
Question: could formulas ("nim … vnd …", "item") make a text as repetitive as the Voynich? Measured on 15th-c. German cookery books (CoReMA) with `probes/recipe_repetition.py`, windows of 3000 words; in brackets the same words in stirred order.  

| text | different words | ten commonest | same word twice running | near twin next |  
|---|---|---|---|---|  
| Voynich | 1180 | 17 % | 0.86 % (0.40) | 2.24 % (1.12) |  
| Latin | 1209 | 22 % | 0.12 % (0.92) | 0.10 % (0.05) |  
| Bavarian (Megenberg) | 1075 | 26 % | 0.21 % (0.66) | 0.12 % (0.03) |  
| most 15th-c. recipe books | 530–970 | 23–35 % | 0.04–0.3 % (0.7–2.4) | 0–0.2 % |  

Near twin = one letter changed, words of four or more letters.  
- **No.** Recipes have fewer different words than the Voynich, yet avoid repeating a word at once. The Voynich does it twice as often as chance, in Currier A and B alike. The oddity is the order, not the vocabulary.  
- **For any cipher:** a fixed key for letters or words keeps the low rate of the plain text, so it cannot be the whole story. The cipher must make different neighbours look alike.  
- One recipe book (er2) reaches 0.91 % repeats, apparently copying slips ("macht macht"); near twins stay at 0.21 %.  
- Commonest recipe words: vnd (often 9–12 %), ein, in, das, es, die, mit, so, von, nym. No Voynich word gets above 2.3 % overall (󿐉󿐐󿐀󿐀󿐁 daiin).  
- Limits: cookery, not medicine; no downloadable 15th-c. German Arzneibuch or full Latin Antidotarium found.  

## ★ The repeats come from the line, not from the neighbour  
`probes/repeat_pool.py`; each cell: same word twice running % / near twin next %. Prose is cut into lines and pages of Voynich length.  

| text | real order | stirred inside the line | inside the page | everywhere |  
|---|---|---|---|---|  
| Voynich | 0.84 / 2.22 | 0.91 / 2.07 | 0.73 / 1.75 | 0.35 / 1.10 |  
| Timm's generated sample | 0.95 / 2.81 | 1.31 / 2.52 | 1.28 / 2.36 | 0.61 / 1.34 |  
| Latin | 0.19 / 0.05 | 1.50 / 0.11 | 1.51 / 0.07 | 1.22 / 0.05 |  
| Bavarian (Megenberg) | 0.16 / 0.02 | 1.88 / 0.07 | 2.21 / 0.07 | 1.09 / 0.04 |  

- In real language grammar keeps equal words apart; stirring a line raises repeats 8–12 times. In the Voynich it changes almost nothing: for repeats, the word order inside a line looks free.  
- "Twice chance" is a difference between lines and pages: each draws on its own small pool of similar words.  
- **A slowly changing key does not explain it:** Latin shifted with 17 keys, changed every 4, 8 or 200 words, keeps 0.14–0.19 % repeats. Only the chance level falls. Compare absolute rates, not ratios alone.  
- **Shortened words do not either** (main session, `probes/lossy_repeats.py`): only writing the last two letters goes above chance (Latin 1.20, Bavarian 1.09 times), with a few hundred forms at most.  
- **Inference:** the words of a line are unordered (list, table, sorted) or made by varying each other.  

## Copy and alter: Timm's generator, measured  
- Timm's sample text (10,832 words, default settings) is the only text tested so far that behaves like the Voynich in the table above. Per 3000 words: 902 different words (Voynich 1180), top ten 21 % (17 %), equal neighbours 0.96 % (0.86), near twins 2.62 % (2.24).  
- **Limits:** one sample, by a program designed to imitate the Voynich, with a rule on how often a word may repeat. It shows that copying is enough for the repeats, not that the text is empty: a scribe could fill the gaps between meaningful words this way.  
- **Which words are originals?** In the program only one seed line, taken from f103v; the rest is copied and altered, with a nudge when -in, -ol or -dy words get rare. In the 2014 paper the first line of a paragraph starts the process, from a source elsewhere.  
- **New words by line of the paragraph** (`probes/copy_runs.py`; new = no word within one sign of it in the last three lines):  

| text | line 1 | line 2 | line 3 | line 4 | line 5 | line 6 | line 7 | line 8+ |  
|---|---|---|---|---|---|---|---|---|  
| Voynich | 57 % | 44 | 43 | 42 | 39 | 39 | 43 | 41 |  
| Timm's sample | 44 % | 35 | 34 | 29 | 30 | 28 | 30 | 31 |  
| Voynich words stirred everywhere | 56 % | 54 | 56 | 55 | 54 | 57 | 59 | 56 |  
| Latin in Voynich lines | 67 % | 67 | 69 | 68 | 65 | 68 | 69 | 67 |  

- **Same shape in both:** a jump in line 1, then nearly flat. A steady share of new words is therefore no sign of a message; copying from the last few lines gives it too. The level differs by about 10 points, but it may depend on the program's settings.  
- **Line 1 of a Voynich paragraph is at chance level,** as if the lines above did not count. Partly this may be the special words of first lines (p/f gallows, longer words); not separated yet.  
- "New" mostly means rare or long: stirred words are 55 % new. The new words are not a clean list of originals.  
- Timm & Schinner 2020 itself was not read, only its repository: the graphs link words that differ by one glyph.  

## ★ Filler in real Italian keys  
From Somogyi 2016, who counts the signs of keys printed by Meister 1902:  
- **Many null signs:** Lavinde's papal keys (late 14th c.) have 5–6 nulls beside 20–23 letters; Florence 1424 has 17 beside 43; Modena 1435 has 44 beside 67; Milan 1448 has 14 beside 44.  
- **Marked stretches of filler:** Milan 1483 has warning signs for beginning and end; whatever stands between them means nothing ("Quicquid positum fuerit inter hec signa … nihil importabit").  
- **Dots switch signs off:** a Mantua key (Ma7, undated) says that its dotted signs mean nothing without the dot, and its undotted signs mean nothing with one.  
- **Whole words as nulls:** a Siena key (Si2, undated) lists ordinary words such as arbor, fons as meaningless.  
- **Placing:** Petrus de Gratia, archbishop of Naples (late 14th c.), put meaningless signs after each letter, or after every two or three at whim (Medievalia 2025). The same article says nulls often stand at the beginning and end of a text (about 16th-c. ciphers).  
- **Not found:** filler made by copying nearby words.  
- **Opening and closing words around near-copies in the Voynich** (main session): nothing strong, best oiin 󿐔󿐀󿐀󿐁 6.3 times on 10 cases. Weakened.  

## Changing the key in mid-text  
- Alberti, De cifris (1466/67), is the earliest clear European case found: turn the disk after three or four words. Too late for 1404–38; short search only.  
- Possibly earlier: the publisher's text for Kranz & Oberschelp 2009 credits Fontana (about 1430) with anticipating several-alphabet ciphers by discs and cylinders. From a search summary, not checked; his devices are described as memory aids.  

## Giovanni Fontana, Venice and Padua, about 1420–30  
- **Source** (Neal): his two books are the only known manuscripts of the period written mainly in cipher; illustrated, invented signs, chapter headings in clear. Munich Cod. icon. 242 (machines) and Paris NAL 635 (memory machines).  
- **Five alphabet rings** about one pivot, each in normal order from A, hold any five-letter string along a radius (review by Hogendijk, from a search summary). Letters per ring: not found.  
- A wheel with 30 cells of Latin, Greek and Hebrew letters is reported by Crupi 2019 (search summary; the PDF could not be opened).  
- **Against:** the cipher is a simple substitution, which the Voynich is not.  

## ★ Strange alphabets in use near 1450: sky circles and remedies  
From Beck 2021; the shelfmarks are his, the manuscripts themselves not seen.  
- **Liber Runarum**, a Hermetic treatise in four late medieval copies (Dresden N 100, London Sloane 3854, Vatican Pal. lat. 1439, Vienna 12834), a fifth version in Bamberg Nat. 7. Names of planetary angels are engraved in runes on metals of the planets.  
- **Its zodiac carries the alphabet:** two neighbouring signs share a named station with two letters, in alphabetical order: Aries–Taurus a b, Taurus–Gemini c d, and so on. An alphabet of strange signs tied to the sky, as f57v may be.  
- **Against as a direct source:** it names 23 runes, not 17, and nothing is said of four rounds. Two letters named as "stungen" (dotted) are variants of plain ones.  
- **Remedies half in a strange script:** a German herbal (Macer) in Prague, XXIII.F.129, mid 15th c. (Beck) or 1470–1500 (Handschriftencensus), scribe from the Alemannic area. Only a few words are in runes, mostly the drugs and the organs; a spell to call the devil has many more.  
- **So** strange signs for medicine and sky are attested in the right region and time. There they are a simple substitution, unlike the Voynich.  
- **De inventione litterarum** (Carolingian, once ascribed to Hrabanus): Hebrew, Greek and Latin alphabets with their inventors, in several copies also runes and Boniface's two ciphers, next letter and dots for vowels (Hayden 2016). One text thus holds the material of all our ring ideas. A 15th-c. Bavarian copy: not found yet.  

## ★ Herbals with ciphered plant names  
- **Penn, LJS 419**, a North Italian herbal, 15th c.: some plant labels are in Isidore's next-letter vowel cipher: lxnbrkb = lunaria, cpstb = costa, Bftpnlchb = Betonicha (here i became l, not k), "herba di Sbtxrnp" = Saturno. Notes in clear Italian, probably from the Veneto.  
  - Found by the author of the Voynich Portal blog, who thinks the labels are later than the drawings (late 15th or 16th c.). Penn's record does not mention a cipher. We re-decoded the quoted words, not the images.  
  - The cipher is partial: some vowels stay, some names are in clear, some are overwritten with the plain name.  
- **London, Sloane 475**, before about 1125: recipes and charms with three tricks at once: next letter for vowels, Greek letters in place of Latin ones, and counted dots for vowels (c::ρNkc = testa cornis, crow's skull). The three tricks of our ring hypotheses together in one medical book.  
- **Monte Cassino**, 11th–12th c., aloe written "Blpf": only in a Voynich paper without shelfmark; unconfirmed. That is again the vowel cipher.  
- **Not found:** ciphered names inside meaningless filler. In all these cases the rest is clear text.  
- Heidelberg: the catalogue of the mostly medical Cpg 182–303 has no hit for "Geheimschrift" or related words, so catalogued cases are rare there.  

## Is a Voynich paragraph one herbal entry?  
- **Macer Floridus** (Wikisource text, 76 plants measured): median 175 words per plant, from 33 to 442. The plant's name stands within the first six words in 62 of 76, but is word one in only 21. A word for hot, cold, dry or moist is among the first 20 words in 43.  
- **Circa instans** (prose, from a search summary): name first, then the quality: "costus calidus est et siccus … in tertio gradu"; then kinds, parts, uses. Length not measured.  
- **Voynich paragraphs:** median 43 words on f1–57, 62 on the bath pages, 32 on f103–116. A herbal paragraph is a quarter of a Macer entry, but the verse is wordy; most herbal pages have more than one paragraph.  
- **Inference:** a formula "X is hot and dry in the second degree" would give the same few words soon after word one on many pages. That can be tested without reading anything.  

## ★ A rune row with 17 names in Munich: Clm 276 and 641  
- **Clm 276, f. 96v** (14th c.): Hebrew, Greek and fantasy alphabets; at the top a rune row with letter values above and names below. Twenty signs, but **only the first 17 have names**: the 16 usual runes and "solhengethe".  
- **Clm 641, f. 38r** (15th c.): four strange alphabets with a related rune row, and a passage on ADAM.  
- **By position the two rows do not match:** the runes are f u th o r k h n i a s t b m l y c. Ring place 17 󿑀 would be c.  
- **Y shapes in Clm 276** (seen on the microfilm images): f and m are cup shapes on a stem, y is m turned over. m stands at place 14, y at place 16. If 󿐔 is only a start sign, 󿑀 falls on place 16, y: a fit by position, but the sign is upside down against the Y shape. One fit in 17, so weak.  
- **Rune calendars** also stretch 16 runes, there to 19 (f57v_dial.md).  
- **ADAM as four quarters** (Clm 641): the name is made from the Greek names of the four directions, Anatole, Dysis, Arctos, Mesembria; its letters count 1 + 4 + 1 + 40 = 46. So a page of strange alphabets can carry a fourfold division of the world. Possible model for a ring written four times (inference; no ring on that page).  
- **Prague herbal:** its rune alphabet is not shown in Beck; it needs Beckers 1984, pp. 139–145.  

## ★★ Several ciphers mixed inside one word  
- **Sloane 475, ff. 111–112** (as printed by Hindley, notes 36–38):  
  - "kn kllb dif" = in illa die: next letter only.  
  - "Adkxρω te pxxm per deuµ xkxxm" = Adiuro te ouum per deum uiuum: next letter for vowels, Greek ρ = r, µ = m, and ω for o.  
  - "c::ρNkc" = testa cornis (the c- word is cornis), "⋮n⋮µ⋮c::c" = inimicos: three dots = i, four dots = o, µ = m, c = s (Greek round sigma).  
  - So yes, **the systems are mixed inside one word**. Certain Greek letters: ρ, µ, ω, c = s. ω is outside Isidore's 17. The article gives no key and no full list, so all 17 cannot be claimed.  
- **Paris, BnF lat. 2772, f. 62v** (10th c.): one poem mixes four systems: next letter, Greek capitals, Greek small letters, dots for vowels (Bischoff 1954, p. 22).  
- **Berlin, Phill. 1664, f. 2r** (11th c.): Greek letters with dots for the vowels (same page).  
- **Limit:** Bischoff calls Greek letters as a cipher common in Carolingian times and "relatively rare" in the later Middle Ages. He says the frequent school use of ciphers ends in the 12th c. No 15th-c. case of Greek + dots found.  
- **Single systems in later recipes:** dots for vowels in Berlin, Lat. fol. 88, f. 59v (14th/15th c.); next letter in BnF NAL 693, f. 191r (14th c., cbsfxm = caseum), in Augsburg III.2.8° 34 (before 1511, mfchhn = machen) and in the Tegernsee Liber illuministarum, Cgm 821 (about 1500, ckeipog; the last three from Ivanov 2018).  

## ★ A filler cipher taught in St Gallen, 15th c.  
- **Gallus Kemly**, monk of St Gallen (died 1481), lists eight ways of secret writing in Zürich C 101 (shelfmark is our inference). The first is "vocalizatio": after every vowel put b and the same vowel again. **Ave Maria = "Abavebe mabaribiaba"**, "also in German" (Bischoff no. 6b).  
- **In use:** Wolfenbüttel 727 Helmst., f. 153 (14th/15th c.): "Apassit ipin pripincipiopo" = Assit in principio, with p.  
- His others: b, f, k … for vowels; 1–5 for vowels; dots; p with one to five strokes; alphabet reversed; syllables shuffled.  
- **Why it matters:** filler with a rule, near in place and time. It makes long, repetitive words out of ordinary text.  
- **Test** (`probes/filler_syllable.py`): the trace is one sign standing between two equal signs. In Latin so treated, b has equal neighbours in 97 % of cases (chance 21 %). In the Voynich no sign does: 3.7 % over all signs against 5.7 % by chance; fuzzy 13.3 against 15.7. The commonest case, EVA r in ara and oro, is at chance: 27.1 against 27.4.  
- **So** this exact form is weakened. Filler that does not copy the vowel, or that sits at the start or end of a word, is not touched by the test.  

## ★ An invented alphabet built from five vowel shapes (Clm 644)  
- **Heinrich Zolner, Munich Clm 644, ff. 51v–52r** (15th c.): trials of his own cipher. The vowels are point, line, angle up, circle, angle down. Each consonant is **the shape of the vowel before it in the alphabet, with something attached** (Bischoff no. 73). Images not seen.  
- That gives five families (our inference): a b c d / e f g h / i k l m n / o p q r s t / u x y z.  
- **Parallel:** Cham's Curve-Line System finds Voynich signs built as a base stroke plus an attachment. Zolner shows a 15th-c. inventor doing just that, with the alphabet as the order of the families.  
- **Prediction to test:** each base shape has one plain sign that is a vowel, and the signs with attachments on it are the consonants following it. The plain curve 󿐆 (EVA e) would be a vowel, and so would the plain line 󿐀 (EVA i).  

## ★ Cpg 597: three invented alphabets in one Bavarian notebook, 1426  
- **Heidelberg, Cpg 597, "Alchymey teuczsch"**, dated 1426, East Bavarian, Passau area. Several invented alphabets with keys in the book itself, used for substances and quantities inside plain German recipes; a few whole passages.  
- Only the alchemy is in cipher; medicine and astrology are in clear.  
- Simple substitution: own signs for ch and sch, two forms of s (inside and at the end). Broken by Wattenbach in 1869. The recent reading of about 1,010 words is by an AI and unreviewed.  
- Shapes seen by eye in key B: an 8 for b, a 2 for c, a 9 for o, two loops on a stem for t. Such signs were at hand in Bavaria within the Voynich's vellum dates. Shape alone says nothing about sound.  
- Bischoff (nos. 70–71) says two alphabets, also mixed with each other.  

## Whole books in cipher (Bischoff)  
- Vienna 1134 (12th c.): 89 leaves, a lectionary, capital and small cipher alphabets. Paris NAL 635 (Italian, 15th c.): the whole book except contents list, title and end, in lines and circles (Fontana's Secretum).  
- So a whole book in invented signs has little known company. Bischoff left the Voynich out as probably post-medieval, before the vellum was dated.  

## ★★ Medieval methods that make near-twins in a row  
Measured with `probes/litany_twins.py`; near twins = one letter changed, added or dropped, words of four letters or more.  
- **Magic name litanies do it.** Ars notoria: "Samasatel, Samasathel", "Garamathal, Gesemathal, Gecoromay, Gecorenay". Liber Juratus: "gamasgay semagar semalgay semasgyy", "cemon … hethemel hemel".  
- Liber Juratus, 5,236 names (partly given twice, manuscript and edited text): neighbours are near twins in 1.13 %, against about 0.2 % with the run stirred and 0.03 % everywhere. The first real medieval text in our tests with this habit; Latin, Bavarian and recipes stay below 0.1 %.  
- **But they do it differently from the Voynich.** Near twins by distance inside a run or line, in %:  

| text | next word | 2 on | 3 on | 4 on | 5 on | 6 on |  
|---|---|---|---|---|---|---|  
| Liber Juratus | 1.16 | 0.71 | 0.38 | 0.35 | 0.18 | 0.17 |  
| Voynich | 2.38 | 2.38 | 2.10 | 2.15 | 2.02 | 1.88 |  
| Timm's generator | 2.99 | 2.41 | 2.47 | 2.41 | 2.40 | 2.50 |  

  - In the litany each name grows out of the one before, so the likeness fades fast. In the Voynich it stays almost level across the line: **a pool per line, not a chain.**  
  - Two more differences: litanies have almost no equal neighbours (0.00 % against 0.84 %) and mostly new words (3,837 different of 5,236).  
- **So** names invented by ear one after another are weakened as a model.  

### The Ars notoria prayers have no pool  
- **Sample:** 13 prayers of invented words, 1,252 words, that Liber Juratus takes over from the Ars notoria, in Peterson's edited text: `probes/data/litanies/ars_notoria_prayers.txt`, one prayer per line. A critical edition (Véronèse 2007) is not online.  
- "Helysemath hazaram hemel saduch theon", "semoth gehel helymoht hemeb sabahel zerothay".  
- Pairs of words, equal % / near twins %:  

| text | neighbours | 10 or more apart, same paragraph | different paragraphs, anywhere in the book |  
|---|---|---|---|  
| Voynich | 0.85 / 2.25 | 0.83 / 2.05 | 0.41 / 1.17 |  
| Timm's generator (pages) | 0.95 / 2.82 | 1.23 / 2.39 | 0.60 / 1.16 |  
| Ars notoria prayers | 0.00 / 0.56 | 0.02 / 0.07 | about 0 |  
| Liber Juratus, all runs | 0.00 / 1.16 | 0.10 / 0.12 | 0.04 / 0.00 |  
| Macer, Latin herbal | 0.01 / 0.01 | 0.33 / 0.06 | 0.31 / 0.02 |  

- **The prayers do not behave like Voynich paragraphs.** The 1,252 words have 1,193 different forms; a word hardly ever returns. Likeness exists only between close neighbours. As a genre lead for the word patterns: weakened.  
- **Voynich words of one paragraph are equal or twins twice as often as words from different places in the book.** Most of that is the page and section, not the paragraph (see "The likeness fades down the page"). A Latin herbal, one plant per entry, shows almost none of it.  

### Kemly again: ciphers and charms in one hand  
- A charm against pestilence by the same Gallus Kemly mixes languages, sets words of power between crosses, and hides its purpose in the vowel cipher (Voynich Portal blog, no shelfmark given).  
- The last page of the Voynich, f116v, also sets odd words between crosses ("oladabas + multas + te +"; see prison_charm_f116v.md).  
- So one 15th-c. monk from St Gallen joined three things: a list of eight ciphers, one of them with regular filler; charms with crosses; medical recipes. **A profile of the kind of person, not evidence for authorship.**  
- **Zürich C 101** (paper, 178 leaves, St Gallen, 15th c.): from f. 8r calendar reckoning, recipes, chant, verses, exorcisms and "rules of writing". Mohlberg's catalogue names no cipher; the rules of writing may be the eight ciphers (inference). Most pieces stand also in St Gallen 692. Folio of the cipher list: not found; Werner 1905, p. 163 is not online.  

### Is the first word of a paragraph its key?  
- The main session found that the pool drops at the paragraph break (`probes/first_lines.py`): share of words with a one-sign match in the next line 17–23 % across the break, 27–33 % inside. The drop is smaller when lines at equal distance are compared (next section).  
- **Historical model:** Alberti's disk cipher (1466), where a capital letter in the text announces a new setting. The tall signs EVA p and t at paragraph starts would be such a mark.  
- **Test** (`probes/paragraph_key.py`): 651 paragraphs, 41,912 pairs on different leaves in the same section, language and hand. Paragraphs that open with the same sign share 1.691 % equal or twin word pairs, 1.660 % if the openings are shuffled (14 of 200 shuffles as high). First two signs, the gallows or the ending of the first word: no clearer.  
- **So** the opening does not name the pool. Weakened; a key kept elsewhere, or pools that simply arise by copying from the lines just written, stay open.  

### ★★ The likeness fades down the page, slowly, as in ordinary texts too  
All pairs of lines of a page, first lines of paragraphs left out (`probes/line_distance.py`). Equal or near-twin word pairs, divided by the page's own average = 1:  

| | next line | 2 on | 3–4 | 5–7 | 8–12 | 13–20 | 21–40 |  
|---|---|---|---|---|---|---|---|  
| Voynich, same paragraph | 1.17 | 1.12 | 1.07 | 1.06 | 1.01 | 0.93 | 0.79 |  
| Voynich, different paragraphs | – | 1.05 | 1.04 | 1.00 | 0.99 | 0.96 | 0.94 |  
| Baths, same paragraph | 1.23 | 1.17 | 1.09 | 1.05 | 0.97 | 0.86 | 0.62 |  
| Timm's generator, same page | 1.14 | 1.04 | 1.03 | 1.02 | 0.98 | 0.97 | 0.90 |  
| German cookery books, manuscript lines, same page | 1.15 | 1.07 | 1.00 | 1.00 | 0.98 | 0.96 | 0.94 |  
| Macer, Latin herbal in verse, same plant | 1.10 | 1.24 | 1.25 | 1.05 | 0.96 | 0.94 | 0.88 |  

- Errors are about ±0.02 to 0.05 in the first five columns, larger at the end (all in the .out file).  
- **The Voynich, Timm's copy-and-alter text and real recipes all fade alike.** So the fade tells nothing for or against copying; plain text does it by itself. It speaks only against words drawn from one fixed pool for a whole paragraph, in any order.  
- **The paragraph itself adds little** once the distance is equal: 1.12 against 1.05 two lines on, 1.07 against 1.04 at three to four. Most of the pool belongs to the page and its section.  
- The main session's drift probe found the Voynich level (`probes/pool_drift.py`); it compares with one line per paragraph, 444 words. In plain rates the mix of page types also hides the fade: the long paragraphs stand on the bath pages, which have more alike words.  
- **What stays unusual** is the amount, not the fade: 3.3 % alike word pairs in neighbouring lines, against 2.0 % in the cookery books, 0.4 % in Macer and 4.2 % in Timm's text. In the cookery books many of these are expected to be small words such as "vnd" (not counted apart).  

### Lull's table: a pool per column  
- The full table of the Ars generalis has 84 columns of 20 cells. Each column takes three of nine letters, in two meanings (T marks the change), and writes all 20 triples: bcd, bctb, bctc, bctd, bdtb …  
- Every column is thus **its own small pool of parts, combined in all ways**. That is the kind of structure the Voynich line shows. The table itself is far too regular (near twins 60 % in order, 15 % stirred in the column) and never repeats a cell inside a column.  
- **15th c.:** Nicholas of Cusa owned at least 68 texts by Lull (a count by Stork, from a search summary) and copied some in Paris in 1428. He was bishop of Brixen from 1450. Lull manuscripts in the Alps: see "Llull's wheel of 16 letters round an A".  
- **Tested by the main session** (`probes/squares.py`), weakened as a way to tell the two models apart: the Voynich has 1.67 times as many squares as lines stirred in the page, Timm's sample 1.45 times. The idea was: if a line is a column, its words come from a few beginnings × a few endings, freely combined. Then one line should hold "squares" (beginning 1 and 2, each with ending 1 and 2) more often than lines stirred inside the page.  

### The 72 three-letter names in Latin before 1450  
- **Not found.** Latin magic knew the great name as a ring of 72 single letters (Liber Juratus; see f57v_72_names.md), and a book Semiphoras by 1260 (Roger Bacon). No source seen gives the 72 triples from Exodus in Latin before Reuchlin, 1517. This is a first search, not proof.  
- Copies to check: Vatican Reg. lat. 1300 (Liber Razielis, second half of the 14th c.), **Munich Clm 51, ff. 120v–123v (Semiphoras, 1487)**.  
- The triples are all different, so they give no equal neighbours, and three letters are short for Voynich words.  

### ★ Clm 276 holds the Ars notoria and the 17 rune names  
- The Munich codex with the strange alphabets on f. 96v (above) also holds the Ars notoria on ff. 1–47 and John of Morigny on ff. 48–68 (Castle's list, after Véronèse). Rows of invented names, sets of figures with writing inside, and strange alphabets stand in one Munich volume. Dates given: 14th c. (RuneS, for the runes), 15th c. (Castle).  
- Where it was in the 15th c.: not found. Scans: https://www.digitale-sammlungen.de/en/view/bsb00069152  

## ★★ Melodies written in letters: real material that repeats neighbours  
- **Idea (ours):** a melody written with one letter per pitch gives strings such as "ghg gh g ghghf". Singers do repeat a figure at once; writers of prose avoid it.  
- **History:** the Dijon tonary (Montpellier H 159, 11th c.) writes letters beside the neumes of whole chants; German keyboard tablatures write lower parts in letters from the early 15th c. Notes as a cipher: friar Nicholas Philip in the 1430s, London Sloane 351 in the late 15th c. (all from search summaries).  
- **Measured** (`probes/chant_letters.py`) on 9,130 chants of the GregoBase corpus (modern editions of medieval chant), letters a–m, the notes over one Latin word = one word:  

| | word length | h2, bits | equal neighbours % | same, stirred in line | stirred everywhere | near twins next % |  
|---|---|---|---|---|---|---|  
| Voynich (EVA) | 5.0 | 2.12 | 0.84 | 0.91 | 0.35 | **2.22** |  
| responsories | 6.0 | 2.45 | 1.03 | 1.06 | 0.55 | 0.23 |  
| alleluias | 9.9 | 2.47 | 0.92 | 0.76 | 0.20 | 0.18 |  
| graduals | 10.4 | 2.49 | 0.78 | 0.70 | 0.41 | 0.06 |  
| antiphons | 3.3 | 2.44 | 2.48 | 2.15 | 1.06 | 0.18 |  
| Latin prose | 5.3 | 3.29 | 0.19 | 1.47 | 1.22 | 0.05 |  

- **Fits:** equal neighbours are as common as in the Voynich, and not avoided as in prose; each line has its own pool; the next letter is easy to guess (h2 about 2.4–2.5 against 3.3 in Latin).  
- **Does not fit:** near twins are ten times too rare. Not measured, but a clear worry: Voynich words have fixed places for signs (q first, y and n last); a melody has no such rule that we know of.  
- **State:** a candidate as a kind of content, not a reading. The pages show no staves and nothing musical. If the notes of one syllable are taken as a word, equal neighbours are far too common (6–35 %).  
- **Next test:** do certain letters stand only at the start or end of note groups, as in the Voynich?  

## Fixed opening and closing marks: who wrote like that?  
Question of the main session: is there a notation where each unit has a fixed opening mark and a fixed closing mark around a free middle?  

**Tironian notes: base sign + small ending sign, but unreadable in the 15th c.** A large sign ("radical") gives the stem, a small one ("auxiliary") the ending, only if needed; where the small sign sits can change the meaning (Gamer 2024, p. 86). So there is a closing mark, but no opening mark; prefixes are built into the large sign.  
Trithemius reports it himself: in 1496 he saved a lexicon of the notes from monks about to scrape it for its parchment, and about two years later found a psalter in Strasbourg cathedral library labelled "Psalter in Armenian". He knew it was Latin shorthand, yet could not explain the system; he printed an "alphabet" of 36 signs drawn from a few of them, which Gamer calls largely fictitious (p. 81; text and translation pp. 99–100). (Gamer links the find to his Mainz visit from 1494 and dates Strasbourg 1498.) An ordinary 15th-c. scribe hardly knew the notes. The label is a nice parallel: a script nobody could read was simply called a foreign language.  
**Ars notaria (12th/13th c. shorthand):** three copies, all 14th–15th c., so it was still copied in the Voynich's time (search summary only). How its signs are built: not found. To read: Haines, The Notory Art of Shorthand, 2014; Mentz, Zwei Stenographiesysteme des späteren Mittelalters, 1912.  
**Ciphers:** one search for signs that mark the start and end of every word: none found. Empty signs cluster at the start and end of whole letters, not of words (Benavent, search summary).  

**Ordinary Latin handwriting has such marks:** ꝯ con- only at the start, ꝰ -us only at the end, v first and u inside, long ſ inside and round s last. Test `probes/scribal_ties.py`: bits a letter gives about its place (first/middle/last), units of 3+ letters. The abbreviation rules are my simplified set, applied always.  
Latin words 0.18, with v/u and ſ/s 0.31, with abbreviations 0.41; Voynich 0.73. Scribal habits go half the way. Latin cut into syllables 0.58, with scribal signs 0.68. (Corrected: a first run gave 0.70 for plain syllables because the splitter lost the last letter of endings like -nt, -st.)  

Short units tie letters to places by themselves, so the same at equal length. "Kinds" = different units among the first 30,000:  

| signs in the unit | average | kinds | 3 | 4 | 5 | 6 | 7 |  
|---|---|---|---|---|---|---|---|  
| Voynich | 4.5 | 6397 | 0.88 | 0.78 | 0.74 | 0.74 | 0.76 |  
| Tang Chinese in letters (Unihan kTang) | 4.2 | 1449 | 0.91 | 0.69 | 0.71 | 0.71 | 0.84 |  
| Mandarin, pinyin | 3.1 | 385 | 1.02 | 1.04 | 1.22 | – | – |  
| Cantonese, jyutping | 3.2 | 524 | 1.03 | 0.98 | 1.11 | – | – |  
| Tibetan, Wylie | 4.0 | 3678 | 0.70 | 0.48 | 0.48 | 0.39 | – |  
| Latin syllables | 2.2 | 831 | 0.64 | 0.69 | – | – | – |  
| Latin syllables, scribal signs | 2.1 | 825 | 0.75 | 0.74 | – | – | – |  
| Bavarian syllables (Megenberg) | 3.0 | 2681 | 0.57 | 0.48 | 0.44 | 0.41 | 0.63 |  
| Bavarian syllables, scribal signs | 2.8 | 2653 | 0.61 | 0.54 | 0.50 | 0.45 | 0.67 |  
| Latin words, scribal signs | 4.9 | 7249 | 0.78 | 0.54 | 0.47 | 0.52 | 0.41 |  
| Latin words | 5.3 | 7249 | 0.56 | 0.37 | 0.21 | 0.28 | 0.24 |  
| Timm's generated text | 4.2 | – | 0.85 | 0.66 | 0.66 | 0.52 | – |  

- The main session tried coarser sign counts (`probes/sign_divisions.py`): the Voynich tie stays 0.71–0.79, words shrink to 2.9 signs, at 3/4 signs 0.82–1.02 / 0.72–0.87.  
- Latin syllables with scribal signs come near (0.75 / 0.74) but do not reach 0.8; Bavarian ones stay well below (0.61 / 0.54). My syllable cutting is by simple rules and the scribal signs are applied to every syllable, so the Latin row is generous.  
- **Count of kinds speaks against "one word = one syllable" in any of these languages:** 6397 different Voynich words against 385–3678 different syllables. Such a reading must explain the surplus: free spelling, tones or empty signs written out, attached particles. The count is as high as that of whole Latin words.  
- Tang Chinese is still the nearest row for the tie. Caution: it depends on the spelling (pinyin far above, Tibetan far below), and Timm's meaningless text is near for short units. A lead, no proof of Chinese.  
- Weakens melodies in letters further: chant has 0.02 (main session, `probes/positional_ties.py`).  

## Latin under chant notes: written syllable by syllable  
Idea of the main session: Voynich words may be the syllables of longer words, as in the text under neumes. Test `probes/underlay_syllables.py`, texts of the 9,130 GregoBase chants; the division is the modern editors', not that of a medieval scribe.  

| | Voynich words | chant syllables |  
|---|---|---|  
| average length | 4.5 | 2.3 |  
| kinds in 30,000 | 6397 | 890 |  
| tie at 3 / 4 signs | 0.88 / 0.78 | 0.57 / 0.59 (scribal signs 0.68 / 0.69) |  
| link end → next beginning | 7.0 % | 8.5 % |  
| equal neighbours | 0.84 % | 0.38 % |  
| near twins (4+ signs) | 2.22 % | 0.00 % |  

- Only the link agrees. It comes from inside the words: 19.2 % to the next syllable of the same word, 2.8 % to the next word.  
- **New test: do neighbours come back?** Syllables of longer words must keep their neighbours (do-mi, mi-ni). Share of neighbouring pairs seen more than once in the first 10,000 units, real / shuffled: chant syllables 71 / 40 %, Latin syllables 68 / 42, Bavarian syllables 50 / 28, pinyin 51 / 34, Tang 40 / 11, Tibetan 44 / 17, Latin words 26 / 15, Bavarian words 39 / 28. **Voynich 14 / 11**, Timm's generated text 19 / 15.  
- Merging the spelling variants (steps of `probes/word_kinds.py`) does not bring the pairs back: 23 / 19, 26 / 22, 30 / 26, 37 / 33, 42 / 38 %. The gain over chance stays at about 4–5 points; every syllable text gains 16–28 points.  
- So the endings of neighbours are linked, but whole words hardly choose each other. This weakens "Voynich words = syllables of longer words", European or Chinese, for a fixed spelling. Way out: a changing key or free spelling beyond these merges. Limit: only the first 10,000 words (mostly herbal pages) tested.  

Search for syllables written apart (search summaries only): no cipher or shorthand of the 15th c. found that does it. Beginners read by spelling out syllables (*sillibicare*) from Pater noster, Ave and Creed; no medieval manuscript with the text split into syllables found. A Fribourg antiphonary marks split words with thin hyphens.  

Four short ciphers in 14th/15th-c. books, solved on a public site, unreviewed: all simple. Vowel → next letter (Clm 28178, Lichtenthal 77), vowels as figures (Cgm 824, c. 1400), pigpen (Frankfurt Ms. germ. qu. 8, c. 1482), one line of invented signs, only partly read (Lichtenthal 77).  

## The link from word end to next word: known since 1976, stronger in B  
Question of the main session: is a stronger edge rule in Currier B known? **Yes.**  

- **Currier 1976** (read): the effect is "almost exclusively" in language B, above all in the bath pages; words in -y are followed about four times as often by qo-. "In no language I know of does the suffix of a word have anything to do with the beginning of the next word."  
- **Smith & Ponzi 2019** (preprint, read in part): both languages have it, B deviates more. y.q and n.o are frequent across spaces but nearly absent inside words (yq 7 times, no 18 times), so the spaces are not simply cuts in a running text. In A n.o is about as expected; in B o- rises just after -n: they conclude, tentatively, that the ending decides the next beginning.  
- **arXiv 2608.17096 (2026)** (read in part): A 0.137 bits, B 0.248; texts in real languages 0.018–0.120, only a catalogue (Linnaeus) higher, 0.322. Order sits at the word edges, not in whole words, the reverse of every language text. Same picture as our `edge_order.py`.  
- **FAKTA tables, voynich.rfox.eu (2026)** (public measuring project, largely done with AI, unreviewed; read in part): A 0.13, B 0.24; across a line end the link vanishes (B 0.247 → 0.005 bits); the last sign decides, not the word; words between which an optional space can fall make up about half of it; no published text generator makes it. Languages with sound rules at word edges behave alike in type: Greek movable n, Sanskrit and Tamil sandhi. Claims that the link follows the hand, not the language.  

**Own check, `probes/edge_by_hand.py`** (hands after Davis as marked in ZL 3b, 400 pairs per draw, ± = spread of 200 draws):  

```
hand and language             pairs      link, bits  qo- after -y  after others
  hand 1, A                    9106    0.094 ± 0.043          14%            6%
  hand 2, B                    9618    0.216 ± 0.053          32%            6%
  hand 3, A                     673    0.126 ± 0.030          21%           10%
  hand 3, B                    9864    0.209 ± 0.049          31%            8%
  hand 4, ?                     416    0.106 ± 0.028          11%            3%
  hand 5, B                     780    0.111 ± 0.038          16%            5%
  hand ?, B                     416    0.297 ± 0.025          47%           13%

hand, language and section    pairs      link, bits  qo- after -y  after others
  hand 1, A, H                 6804    0.096 ± 0.048          12%            6%
  hand 1, A, P                 2115    0.129 ± 0.045          21%            8%
  hand 2, B, B                 5514    0.253 ± 0.049          40%            7%
  hand 2, B, H                 2107    0.195 ± 0.047          13%            6%
  hand 2, B, T                 1622    0.208 ± 0.043          28%            7%
  hand 3, A, S                  673    0.128 ± 0.031          21%           10%
  hand 3, B, H                  474    0.117 ± 0.024          24%            8%
  hand 3, B, S                 9390    0.214 ± 0.049          32%            8%
  hand 5, B, H                  518    0.122 ± 0.034          14%            3%
  hand ?, B, S                  416    0.301 ± 0.028          47%           13%
```  

- Hands 2 and 3 are alike in B, about twice hand 1 in A.  
- Small groups are all weak (0.11–0.13): hand 3 in A (f58r, f58v), hand 3 in B on herbal pages, hand 5 in B. So neither "the hand decides" (FAKTA) nor "the language decides" fits everything; hand 3 is weak in A and on herbal pages, strong in the stars section.  
- Neither drawings nor short lines make A look weak. Drawings: the link nearly stops there (0.035 bits against 0.192 across a plain space; qo- after -y 4 % against 28 %), but they are only some 6 % of the herbal A pairs (main session, `probes/gap_link.py`). Line length, `probes/edge_by_length.py`, pairs across drawings left out, in bits:  

| | up to 6 words | 7–9 | 10 and more | first pair | between | last pair |  
|---|---|---|---|---|---|---|  
| Currier A | 0.12 | 0.12 | 0.16 | 0.11 | 0.13 | 0.15 |  
| Currier B | 0.21 | 0.23 | 0.24 | 0.27 | 0.24 | 0.25 |  

  The spread of a draw is about 0.04–0.05, so only the A/B difference counts, not the steps inside a row. It is there at every length and place.  
- The last word of a line takes qo- less often after -y (A 8 % against 17 %, B 20 % against 33 %), yet the link as a whole stays.  
- **The link is more than -y → qo-:** herbal B has qo- after -y in only 15 %, like Currier A, and still 0.22 bits, like the rest of B. (The low 0.12 above for hand 3 on herbal pages rests on 474 pairs.)  
- A writing habit alone would not need to vanish at the line end only; but joined writing within a line, or a sound rule spoken in one breath, both would.  

FAKTA has some 30 entries on f57v (`FAKTA` page, search "f57v"), e.g. the 17 signs repeat in 49 of 51 places, and its stock of signs matches the single signs at the margins. Worth reading before any new ring test.  

## Gallows after -y in A, after -l in B: scribe or section?  
Main session (`probes/link_cells.py`): y.k and y.t are common in A, l.k in B. Test `probes/gallows_swap.py`: how much more often than average a word opens with a gallows (󿐢 k, 󿐣 t, p, f) after -y 󿐗 and after -l 󿐚; 90 % range from pages drawn again. Beside it the share of words with the same signs joined inside:  

| hand, language, section | after -y | after -l | words with yk, yt | words with lk, lt |  
|---|---|---|---|---|  
| 1, A, herbal | 2.01 (1.86–2.16) | 0.51 (0.41–0.63) | 4.4 % | 0.2 % |  
| 1, A, pharma | 1.59 (1.37–1.85) | 0.72 (0.42–0.96) | 3.1 % | 0.6 % |  
| 3, A, f58 | 1.65 (1.58–1.78) | 1.04 (0.93–1.14) | 5.6 % | 2.4 % |  
| 2, B, herbal | 1.50 (1.36–1.68) | 1.65 (1.18–2.12) | 5.8 % | 1.7 % |  
| 3, B, herbal | 1.62 (1.31–1.95) | 1.94 (1.00–3.07) | 4.9 % | 4.1 % |  
| 5, B, herbal | 1.38 (1.18–1.57) | 1.11 (0.00–2.06) | 7.8 % | 2.4 % |  
| 2, B, baths | 1.03 (0.93–1.12) | 2.02 (1.76–2.29) | 1.6 % | 4.4 % |  
| 3, B, stars | 0.98 (0.91–1.06) | 2.70 (2.49–2.92) | 1.8 % | 5.6 % |  

- **It is no swap but two separate habits.** Gallows after -y: in A and on all herbal pages, gone in baths and stars. The same hands 2 and 3 do both, so it is not the scribe. Gallows after -l: rare in A, common in B, in hands 2 and 3 alike; so it goes with the language. Herbal B has both.  
- **The spaced pair follows the joined one:** where many words contain yk/yt, gallows also follow a word in -y; where many contain lk/lt, they also follow -l. So y+gallows and l+gallows may be one unit that is written now with, now without a space.  
- Holds without doubtful spaces, without first lines of paragraphs, and after words of 3+ signs only (small groups waver). l + gallows is rare in single groups (herbal B: 21, 8 and 7 cases). Herbal pages and early sheets cannot be told apart here: "section" may also mean time of writing.  

## ★ A scribe who wrote such a rule: Notker of St Gallen  
Question of the main session: does any script, cipher or shorthand change the start of a word after the ending of the one before? (Its `probes/loose_spaces.py`: after -y 󿐗 comes qo- 󿐝󿐔 or l- 󿐚; after -n 󿐁 comes ch- 󿐌󿐏, sh- 󿐊󿐏, o- 󿐔; these pairs are almost never written joined, so they are true rules between words.)  

**Notker's initial-sound law (German, St Gallen, c. 1000).** A word opens with p, t, k at the start of a sentence or clause and after a voiceless sound, with b, d, g after a vowel or l, r, m, n: *ter brûoder* but *unde des prûoder*; *tes koldes* but *unde demo golde*. In a St Gallen manuscript (Cod. 872) he breaks it in only 2–5 % of the words it covers (Lahiri & Kraehenmann, table 6).  
What fits the Voynich: the last sound of any word decides, not grammar; the rule stops at a pause, where a basic form returns (as at line ends and drawings); it is written out by a trained scribe in the Alpine German area. What does not: he swaps one letter for its partner, the Voynich adds or drops qo-/o-; and he is 400 years too early. No 15th-c. text with his rule found; not searched in depth.  

Test `probes/notker_rule.py` on 1,326 words of his Boethius, pairs across punctuation left out, link in bits as above:  

| text | link |  
|---|---|  
| Notker | 0.10 ± 0.05 |  
| same text, rule undone (p t k → b d g) | 0.04 ± 0.05 |  
| Voynich, Currier A | 0.12 ± 0.05 |  
| Voynich, Currier B | 0.24 ± 0.05 |  

So a real sound rule, written out, brings German up to the level of Currier A. B lies well above it, and its true-edge part alone (0.13) is about twice what Notker's rule adds (0.06). Small text, wide spread: an order of size, not a proof. The Voynich rule is also looser than his: after -y only a third of the words in B open with qo-.  

**Celtic mutation:** Irish nasal mutation is set off by certain small grammar words (possessives, numbers, "in"), not by every word with a nasal ending (from general knowledge, no source read). The Voynich rule follows the ending of any word, so this fits less well. Irish monks were there: the Vienna Schottenstift was Irish until 1418, Regensburg longer (search summaries). No Irish-language manuscript written on the continent in the 15th c. found.  
**Ciphers:** none found in which the end of a word decides the start of the next (one search, summaries only).  

## Line start: not a pause form, but signs put in front  
**Does the word above steer the next line?** (question of the main session) **No.** `probes/across_lines.py`, line ends inside paragraphs, against line beginnings dealt again within the page. qo- 󿐝󿐔 at line start after a line ending in -y 󿐗: A 14.4 % (chance 13.0–17.4), B 15.8 % (chance 14.8–17.9); inside the line B 31.7 %. Whole link across the line end: A −0.006, B +0.001 bits. Eight of 90 single cells fall outside the 90 % range, as many as chance gives (9). So the qo- at line start is its own thing.  

**Is y- the pause form of qo- and o-?** (idea of the main session: y- after a pause, qo- after -y, o- after -n/-r.) `probes/pause_prefix.py`, what stands after the prefix:  

| place | y- before k, t | y- before ch, sh | o- before ch, sh | qo- before ch, sh |  
|---|---|---|---|---|  
| line start | 44 % | 45 % | 10 % | 1 % |  
| after a drawing | 80 % | 7 % | 1 % | 4 % (1 of 23) |  
| inside the line | 80 % | 5 % | 1 % | 1 % |  

- After a drawing the idea may hold: y- stands before the gallows, as qo- and o- do.  
- **At line start it does not:** nearly half of the y- stand before ch/sh, where qo- never goes and o- seldom.  
- **What happens at line start:** ch-/sh- words are 29 % of the words inside a line, but bare only 9.5 % at line start; another 15.4 % have y-, d- or s- in front (ych, dch, ysh …; inside the line 0.6 %). Together 25 %, nearly all are back. So the scribe puts a sign y, d or s in front of a finished word. Taken away, the rest is a common word in 66 % (y-), 86 % (d-), 80 % (s-) of cases, but for these prefixes that is hardly more than inside the line (64, 83, 77 %), so this last figure proves nothing by itself.  
- Known before: first words of a line are about one sign longer (Vogt 2012); FAKTA has "marks y/s/d at the line start" in 36–52 % of lines.  
- For a reading: line-initial y, d, s before ch/sh should be taken off before words are compared or read. What picks y, d or s is open.  

## Nulls at line starts: no 15th-century rule found  
Question: did cipher clerks set meaningless signs before words at the line start, as 󿐗 y, 󿐉 d, 󿐄 s stand before ch/sh?  
- Láng and others (2024, p. 418) report that Alberti wanted nulls "particularly at the onset of line composition". His Latin (*De componendis cifris*, chapter X, about 1466) does not say that: "confert utique **maxime principiis et alibi per epistolam** aliquas exscribere veluti **dictiones** vocalibus non intermissis aut consonantibus sublatis aut demum quae **penitus nihil significent**".  
  My reading: it helps, chiefly at the beginnings and elsewhere in the letter, to write some would-be *words* without vowels, or without consonants, or meaning nothing at all. Lines are not named; "beginnings" most naturally means of the letter or its parts.  
- So Alberti attests **whole nonsense words** mixed into the text, not a filler sign fixed to a real word.  
- The same article (after Meister, p. 49): instructions with papal keys from the 1560s on forbid nulls at the start and end of lines and want 8 to 10 scattered per line. A ban suggests that clerks did it, but it is 130 years after the parchment.  
- Florence 1424 and Modena 1435 list nulls in the key; I found no source that says where they were placed.  
- All of this is later than the parchment (1404–38) or silent on place: the filler reading of y/d/s has no direct parallel yet. That is a missing parallel, not evidence against it.  

The small lean (󿐗 y before a next word in o-, 󿐉 d before qo-) is not caused by the marked word's ending, as I had supposed. With marks dealt again only among words of equal ending it is still as strong by chance in just 3.5 % of draws; ending and hand held 1.0 %, ending and section held 4.0 % (`probes/line_marks.py`). A pure filler should not care about the next word, so this speaks weakly against it.  

## The first word of a line belongs to its page  
Question (with the main session): the first word of a line is of its own kind (`probes/line_start_bodies.py`); is the whole word empty, like Alberti's nonsense words?  
Test (`probes/first_word_pool.py`): how often does a word also stand inside another line of the same page, against the same words dealt again among pages of equal section, language and hand. An empty word chosen without regard to the page should give a ratio of 1.0.  

| place in line | exact: real / dealt | ratio | as body | fuzzy (one sign off) |  
|---|---|---|---|---|  
| first | 25.4 % / 23.2 % | 1.09 | 1.10 | 1.10 |  
| second | 46.9 % / 44.7 % | 1.05 | 1.06 | 1.05 |  
| middle | 44.7 % / 42.9 % | 1.04 | 1.05 | 1.06 |  
| last | 26.8 % / 22.8 % | 1.17 | 1.14 | 1.11 |  

- First words are found inside the page's lines less often (25 % against 45 %) because their *forms* are special; but they are tied to their page at least as much as inside words are.  
- Marked words (󿐗 y, 󿐉 d, 󿐄 s before ch/sh) almost never occur whole inside lines (1.2 %), but with the mark and prefix off 52 % do, more than dealt (47 %; ratio 1.10), and 1.11 fuzzy. So the body under the mark is a word of the page: the mark is an addition to a page word.  
- Empty first words chosen freely: weakened. Not excluded: empty words made up by copying from the page just written; they would belong to the page too.  
- The last word is the most page-bound of all in exact form (1.17).  

## Two kinds of opening sign: d and s after any break, y and t only at line start  
The main session's rule (`probes/line_start_rule.py`): a line avoids opening with bare a-, ch-, sh-, o-; missing bare words (30 % of line starts) are balanced by words with a sign in front (33 % too many).  
Does it hold after a drawing in the middle of a line? The same 104 pages compared, share of words with this sign before an a-/ch-/sh-/o- body:  

| place | bare | 󿐗 y | 󿐉 d | 󿐄 s | 󿐣 t |  
|---|---|---|---|---|---|  
| line start | 29.3 % | 5.8 % | 17.8 % | 8.5 % | 7.4 % |  
| after a drawing | 50.8 % | 0.8 % | 15.6 % | 6.9 % | 0.0 % |  
| inside a line | 51.9 % | 0.2 % | 8.7 % | 1.2 % | 1.8 % |  

- 󿐉 d and 󿐄 s in front are signs of a **break**: about as common after a drawing as at line start (all sections: d+ch 26 against 2 expected, s+o 17 against 2, daiin 26 against 13). So daiin itself is partly aiin after a break.  
- 󿐗 y and 󿐣 t in front are signs of the **line start** alone.  
- Avoiding the bare word is a line-start rule: after a drawing bare a-/ch-/sh-/o- words are as common as inside lines.  
- Limits: 653 words after a drawing, mostly on herbal pages; y and d before ch/sh are therefore not free variants after all: they differ in where they may stand.  

**Scribal practice** that makes line openings special:  
- Greek: words are divided so that a consonant opens the new line, and the last consonant of a prefix or even of a separate preposition goes over to the next line before a vowel: κα-τεῖ-δον, κα-τέ-μοῦ. Latin divides by syllable too (dic-tus), some old books in the Greek way (di-ctas). [Thompson's handbook, ch. 5](https://katapi.org.uk/G&LPalaeography/Ch5.html), [Murphy on Greek hyphens](https://grbs.library.duke.edu/index.php/grbs/article/download/3041/5813).  
  This gives openings of the right kind (consonant before a vowel), but the sign would come from the end of the line above, and the line above does not steer the next opening (`probes/across_lines.py`). It also does not explain signs before 󿐌󿐏 ch / 󿐊󿐏 sh if those are consonants, nor signs after a drawing unless the drawing counts as a line end.  
- Hebrew: *vavei ha-amudim*, every column of a Torah scroll opens with the letter vav; known in 13th-century Germany, where Meir of Rothenburg (about 1215–1293) blamed it on the scribe Leontin of Mühlhausen; an eastern scroll of about 1000 already has it (search summaries: [TheTorah.com](https://www.thetorah.com/article/scribing-the-tabernacle-a-visual-midrash-embedded-in-the-torah-scroll), [Erfurt 7 scroll](https://www.researchgate.net/publication/352781953_Inks_Used_to_Write_the_Divine_Name_in_a_Thirteenth-Century_Ashkenazic_Torah_Scroll_Erfurt_7_Staatsbibliothek_zu_Berlin_Ms_or_fol_1216)). A real case of a favoured opening letter, but for columns, and done by spacing the text, not by adding a letter.  
- A rule that forbids opening a line with certain letters, or adds a sign there: not found.  

## Is d- a sound put between two vowels?  
The main session found d- before a-/o- bodies more often after -y, -l, -o than after -r, -s, -d (`probes/break_sign.py`) and thought of a consonant that separates vowels. A rival cause: the ending calls or shuns *any* word in d-, whatever follows the d.  
Observed / expected among all next words inside lines:  

| ending before | 󿐉󿐐 da- | other 󿐉 d- words | bare 󿐐 a- | ending + a written joined |  
|---|---|---|---|---|  
| 󿐗 -y | 1.13 | 1.12 | 0.15 | 13 % |  
| 󿐁 -n | 0.85 | 0.87 | 0.82 | 5 % |  
| 󿐚 -l | 1.47 | 1.47 | 0.49 | 70 % |  
| 󿐃 -r | 0.56 | 0.46 | 2.95 | 39 % |  
| 󿐄 -s | 0.22 | 0.32 | 5.06 | 65 % |  
| 󿐔 -o | 1.24 | 1.42 | 0.72 | 83 % |  

- da- and all other d- words follow the endings in the same way. The word after the d does not matter, so d- is **not** a sound added before vowels: weakened.  
- Before ch-/sh- the main session's own figures show the same order at a lower level (d- 2.7 % after -y, 2.6 % after -o, 0.5 % after -r, 0 % after -s).  
- Bare a- after -r and -s is mostly the loose space: r+a and s+a are often written joined, so "r aiin" may simply be "raiin".  
- What stays: 󿐗 -y shuns a bare a- strongly (0.15), and that pair is seldom joined (13 %); this is a real rule between words.  

**Consonants between vowels in the languages of the region**  
- Italian: ed, ad, od, and older ned, sed, ched before a vowel; *ned* already in Giacomo da Lentini (13th century). For ed, ad, od the d may simply be the old Latin ending (et, ad, aut). [Treccani](https://www.treccani.it/enciclopedia/d-eufonica_(La-grammatica-italiana)/)  
- Venice, late 14th century: "sed el ve plaxe" in a text that seems to be the *Tristano Corsiniano* (search summary only; the [study](https://air.unimi.it/retrieve/dfa8b99a-d341-748b-e053-3a05fe0a3a96/2008_Corsiniano_RIL.pdf) refused access). So the habit existed in North Italy close to the parchment's date.  
- The fit is poor: the Italian d belongs to a handful of small words *before* the gap (e, a, o, se, che), the Voynich 󿐉 stands at the head of the *following* word, after any ending, and also after a drawing or at line start, where there is no vowel before it.  
- German: inside words Old High German fills such gaps with h or w (bluoan, bluohan, bluowen); Alemannic dialects today put a consonant between words, as in "wo ich" ([Freiburg slides, 2010](https://www.frias.uni-freiburg.de/de/das-institut/archiv-frias/school-of-lili/veranstaltungen/Dateien_Veranstaltungen/szcz1)). No medieval written case between words found.  

## After a consonant ending: Latin wants a consonant, not a vowel  
The main session found (`probes/shunned_openings.py`) that words after 󿐁 -n, 󿐃 -r, 󿐄 -s all shun 󿐝󿐔 qo-, the gallows, 󿐚 l- and 󿐃 r-, and favour 󿐔 o-, 󿐗 y-, 󿐌󿐏 ch-, 󿐊󿐏 sh-; it read this as "consonant endings call vowel-like openings". Do real syllables do that? (`probes/coda_and_onset.py`, observed / expected of the next opening after a syllable in n, r or s)  

| text | vowel | stop (p b t d c g q) | l, r | s | m, n |  
|---|---|---|---|---|---|  
| chant Latin (editors' syllables) | 0.90 | 1.29 | 0.37 | 1.22 | 0.71 |  
| … inside one word | 0.06 | 1.79 | 0.30 | 1.57 | 0.51 |  
| … across a word edge | 1.01 | 1.01 | 0.90 | 0.98 | 1.03 |  
| prose Latin | 0.80 | 1.37 | 0.20 | 1.76 | 0.71 |  
| Bavarian | 0.92 | 1.09 | 0.56 | 1.19 | 0.92 |  

- **The other way round:** inside a word a consonant before a vowel belongs to the next syllable (ho-mi-nis), so a syllable that does end in n, r, s is followed by a consonant. After it stops are *favoured* and vowels are *shunned*.  
- **One match:** l- and r- are shunned after n, r, s in all three texts (0.20–0.56), as 󿐚 l- (0.18–0.24) and 󿐃 r- (0.10–0.24) are in the Voynich.  
- Across word edges Latin and Bavarian have almost no preference (0.9–1.1). A strong rule such as the Voynich's looks like the inside of words, or like a rule of writing.  
- So if words are syllables and -n, -r, -s are consonants, the shunned gallows and qo- should not be stops but **vowel openings** (or l, r), and the favoured ch-, sh-, cth- consonants. If the gallows are stops (F, M, P … as in the ring readings), the syllable reading of this rule is weakened.  
- Limits: in prose Latin and Bavarian our splitter itself forbids vowels, l, r and h after a closed syllable inside a word (hence exact zeros); the chant texts are split by editors and carry the argument.  

## ★ The alphabet written backwards: Mantua 1401, and Jerome  
Question from the main session: is a reversed alphabet (A with the last letter, B with the last but one) attested for Latin writers of the time? Its "backward turn 0" (󿐔 o = A, 󿐚 l = U, 󿐉 d = T, …) runs Isidore's 17 letters backwards round the ring. **Yes, twice.**  

**Mantua, key "Cum Simeone de Crema", 1401** (seen by me in the picture, [Kambhatla and others 2023, Figure 1](https://aclanthology.org/2023.findings-eacl.160.pdf); also [Pelling 2016](https://ciphermysteries.com/2016/07/06/fifteenth-century-cryptography)):  

    a b c d e f g h i k l m n o p q r s t u x y z  
    z y x v t s r q p o n l m k i h g f e d c b a  

- The second row is the alphabet backwards (l and m stand in forward order), three years before the earliest date of the parchment (1404–38).  
- Extra signs stand under **a, e, o, u** only, not under i: a also 2, 3, + ; e also three signs like **4**; o also **8**, **9** and one more; u also ff and one or two more (my reading of the picture).  
- So one key from North Italy holds the shapes 4, 8, 9, as in 󿐝 q, 󿐉 d, 󿐗 y, all three as *vowels*: 4 = e, 8 = 9 = o. These shapes were common stock (numbers, the -us/con sign), so this is a parallel in shape, not a key.  

**Jerome on Jeremiah 25:26** (Sesach = Babel): "Sicut apud nos Graecum alphabetum usque ad novissimam litteram per ordinem legitur … rursumque propter memoriam parvulorum solemus lectionis ordinem invertere, et primis extrema miscere, ut dicamus Alpha, O, Betha, Psi", and the same for Hebrew: aleph–thau, beth–sin. [Text](https://monumenta.ch/latein/text.php?tabelle=Hieronymus&rumpfid=Hieronymus%2C+Commentarii%2C+in+Ieremiam&links=1&inframe=1)  
- A medieval Bible gloss repeats it ("alpha – omega, beta – psi") and adds that the prophet hid the name so as not to rouse the Babylonians. [Gloss-e](https://gloss-e.irht.cnrs.fr/php/editions_chapitre.php?id=liber&numLivre=34&chapitre=34_25) So any well-read cleric could know both the method and its purpose, secrecy.  

**What it means for the ring**  
- Backward turn 0 is *exactly* the mirror (A–U, B–T, C–S …) of the main session's older "line before" reading (forward turn 1: 󿐢 k = F, 󿐣 t = M). Every backward placing mirrors one forward placing, so that these two belong together is a 1 in 17 matter: a hint, not proof.  
- Not found: a ring or wheel whose letters run backwards, or Isidore's 17 letters listed in reverse. The reversed alphabet is attested as a *row under a row*, not as a ring.  

## Letters beside a script's signs: values or only labels?  
Backward turn 0 is weakened by the main session's own test: rank 20 of 34 (`probes/ring_vowel_homophones.py`). Its new idea: the ring lists the signs that stand at word edges, and Latin letters go with them only as labels. Is there a 15th-century table like that?  

**Tables of foreign scripts: the Latin letters are meant as values**  
- **Clm 14684, last leaf, verso (f. 100v)**, from St Emmeram in Regensburg, 15th century, [picture](https://www.digitale-sammlungen.de/en/view/bsb00086348?page=202). I read it from the picture: four alphabets, each sign with its Latin letter above.  
  1. "Debossia": Cyrillic, *re-sorted by sound* into the Latin order (о under o, п under p, р under r, с under s, т under t). So the letters above are values.  
  2. "Derassia": a second Slavic script, Glagolitic according to the [list of Glagolitic manuscripts](https://en.wikipedia.org/wiki/List_of_Glagolitic_manuscripts_(1400%E2%80%931499)). After z come signs for abbreviations. I cannot say whether its order is by sound.  
  3. "kaldeorum": Chaldean.  
  4. No name: invented-looking signs (circles, crosses, hooks), a to z, then again signs for abbreviations. It looks like a **secret alphabet** standing among the foreign ones, and it includes signs for abbreviations.  
- Mandeville manuscripts: Latin letter on top, its name below, then the foreign sign (search summary).  
- So this kind of table does **not** back "labels only".  

**A cluster near the parchment in time and place** (from the same list; not checked further):  
- Codex Gigas, Břevnov, 1385–1409; Beinecke MS 650, Austria or Bohemia, early 15th c.; Prague XI A 14, 1434; Prague M 125, 1442; Tegernsee, 1474 (listed as "CLM 188891", surely a misprint).  
- **Sigmund Gotzkircher**, town physician of Munich 1440–1475: foreign alphabets on ff. 41–56v of a Latin manuscript in the University Library Munich (listed as quarto 1810; probably 4° Cod. ms. 810, which other sources connect with Gotzkircher). A physician with 16 leaves of alphabets: worth seeing.  

**Real cases of labels without sound value**  
- **Bede's lunar letters** (*De temporum ratione* 23): the alphabet a–u runs through the whole calendar year, three times in 59 days: plain (a), with a dot after (a.), with a dot before (.a), the last run without u. A letter there means only "this day", and one looks up the moon's age. In use since at least the calendar of Willibrord (about 703–717). [Wallis's translation](https://dokumen.pub/bede-the-reckoning-of-time-9780853236931-0853236933.html)  
  Nearest to the ring in kind: **a run of letters repeated several times round a cycle as position marks**. The number does not fit (59 or 20, not 17 × 4 = 68).  
- **Grosseteste's index**: 440 topics, each with its own invented sign, put in the margins of books and listed in a key (Lyon 414, 13th c.). Signs that stand for matters, not sounds. [Description](https://indexhistory.wordpress.com/2016/04/13/robert-grossetestes-symbolic-search-engine/)  
- Lull's wheels: letters B–K stand for concepts (see above).  

**Result:** letters or signs as pure labels are well attested, in calendars, indexes and wheels, but not in script tables. A ring that repeats its signs four times is closer to a calendar or wheel than to an abecedary.  

## A cycle of 17, or 4 × 17 = 68 places round a circle: not found in the calendar  
Settled with the main session before: the ring is **not** a list of word-edge signs (`probes/edge_signs.py`: ring signs 53 %, others 34 %, both from 0 to 99 %). New view there: the ring holds the free-standing signs and leaves out the parts of fixed groups (ch, sh, qo, aiin).  

**Church calendar (computus):** the cycles in use are 7 (Sunday letters), 19 (golden numbers), 28 (sun), 15 (indiction), 12, 30, 59 (moon) and 532. None is a multiple of 17, so 17 or 68 places cannot come from them. The epact 17 is just one value, for golden number 8, not a cycle. (My arithmetic; the search found no table of 17 either.)  
- Letter rows that do exist beside the calendar: a–u with dots (59 days), A–K and the vowels A E I O V as lunar letters ([Strasbourg 326](https://ivanadob.github.io/aratea-data/desc__strasbourg_bnu_326.html), [BL Cotton Tib. B V](https://ivanadob.github.io/aratea-data/desc__london_bl_cotton_tib_b_v.html); search summaries).  
**Dials and winds:** 8, 12, 16, 24, 32 parts. No circle of 68 found. Lettered dials are attested: 16-part wind roses, 24 lettered hours ([paper on the Norfolk horologium](http://www.flowton-dials.co.uk/wp-content/uploads/2013/07/Portable-Horologium-Bull-24i.pdf), search summary).  
**A wheel with letters, in quarters:** the *rota alphabetalis* described in the pseudo-Lullian *Codicillus* (alchemy): 22 compartments, one alphabet A–Y, letters at the four cardinal points divide the work into stages. One run, not four, and no manuscript drawing known ([paper](https://philarchive.org/archive/GORRTB), search summary; the site refused the full text).  

**Seventeen and the four natures: Jabir ibn Hayyan** (Arabic alchemy, 9th–10th century). In his "balance" everything rests on 17: hot, cold, dry, moist stand as 1 : 3 : 5 : 8, together 17, and the 28 letters of the alphabet are shared out among the four natures and their degrees (Haq, *Names, Natures and Things*; search summaries, [text](https://pdfcoffee.com/names-natures-and-things-the-alchemist-jbir-ibn-hayyn-and-his-kitb-al-ahjr-book-of-stones-pdfdrivecom-pdf-pdf-free.html)).  
- For: the only system found that joins the number 17, a fourfold division and letters.  
- Against: 17 is the sum over all four, **not 17 for each**, so it gives no 4 × 17; the letters are 28; and I found nothing that says this doctrine reached Latin readers.  

**Result:** the ring's 17 does not come from a calendar cycle I know of. Its best source is still a list of 17 things (Isidore's letters, see seventeen_europe.md); the fourfold repeat needs its own reason (four quarters, four figures in the middle).  

## Does the ring list the free-standing signs? Depends on who picks the groups  
Main session (`probes/bound_signs.py`): share of a sign's uses inside a fixed group (c?h, qo, e-runs, i-runs, a + r/l/m/n); one cut puts 16 of 19 signs on the right side. Ring membership dealt at random does as well in 1.4 % of deals.  
But the groups were chosen by hand with the ring in view. Counter-test without any chosen groups (`probes/sign_freedom.py`): how freely does each sign choose its neighbours?  
- Best cut 13 of 19 signs; chance does as well in 36 %. With ch and sh as single signs: 14 of 21, chance 39 %.  
- Ring signs that are tied: y 󿐗 (88 % word end), m (97 % word end), r 󿐃 (79 % word end).  
- Off-ring signs that are free: e 󿐆 and a 󿐐, as free as k 󿐢 and d 󿐉.  

**Result:** the idea is weakened, not dead. What is left: q, n, i, h are tied to one neighbour and absent from the ring; e and a need another reason (both are frequent and choose their neighbours freely).  

## ★ Vowels written as counted strokes: Munich Cgm 811, seen on the page  
Jakob Kebicz's song and recipe book (East Swabian, before 1450), f. 35r, end of a charm for invisibility: [scan](https://api.digitale-sammlungen.de/iiif/image/v2/bsb00103129_00077/full/full/0/default.jpg). Charm lines 8 and 9, looked at enlarged:  
- plain consonants stay; each vowel is a **p whose tail is crossed by 1–5 bars**. Reading ([public post](https://github.com/dbourdeau/cyphersolver/issues/3457), AI-made): *quando tu vis transire invisibiliter*, "when you want to pass invisibly".  
- Checked by eye: the i's in "-sibili-" have three bars, so I = 3 as in the order a 1, e 2, i 3, o 4, u 5. The bars of the other vowels are too faint for me to count safely.  
- Keinz explained the code in 1891 (*Ein Meistersinger des XV. Jahrhunderts und sein Liederbuch*, [Bavarian Academy](https://publikationen.badw.de/en/007458827); not seen by me).  

So counting strokes for vowels was in use in the right region and time. It is the dot cipher with bars.  

**Do our runs behave like that?** (`probes/counted_vowels.py`)  

| | per word | words without any | shares |  
|---|---|---|---|  
| e- and i-runs | 0.58 | 45 % | e 45.5, ii 20.2, ee 19.6, i 12.0, eee 1.7, iii 0.9 % |  
| runs + o, a, y | 2.05 | 3 % | o 31, y 23, a 18, e 13, ii 6, ee 6, i 3 % |  
| Latin vowels | 2.52 | 0 % | e 26, i 25, u 21, a 17, o 11 % |  
| Bavarian vowels | 1.70 | 6 % | e 39, i 22, a 21, u 12, o 7 % |  

- Against: runs stop at 3 (four or more: almost none), a five-vowel count needs 4 and 5; 45 % of words have no run at all; three e's are far too rare for i, the third vowel.  
- For: runs together with o 󿐔, a 󿐐, y 󿐗 fill nearly every word, about as often as vowels do.  

**Result:** the e/i-runs alone are not the five vowels (weakened). They could be a part of the vowels, or lengths/variants of one sound, beside o, a, y.  

## ★ e 󿐆 or a 󿐐? The sign after decides, 95 %: two shapes of one sign?  
Main session (`probes/slot_rivals.py`): words with both an e-run and an a are four times rarer than expected (0.28); Latin and its vowels never do that. Its question: does the sign **before** choose, so that e and a are only vowel marks on a consonant?  

Measured (`probes/filler_choice.py`): how much of the choice disappears once the neighbour is known (0 % = no help, 100 % = decided). e-runs count as one sign, slots at the word start left out:  

| | sign before | sign after |  
|---|---|---|  
| Voynich e or a | 39 % | **95 %** |  
| Latin, any two vowels | 4–19 % | 4–26 % |  
| Bavarian, any two vowels | 7–34 % | 8–30 % |  

- **a** stands before r 󿐃, l 󿐚, m, n and the i-runs. **e** stands before d 󿐉, y 󿐗, o 󿐔. Almost no overlap (d: e 81 %, a 0 %; r: e 0 %, a 59 %, rest o).  
- Before the slot: ch and sh take e rather than a (55 to 5 %, 65 to 4 %); d, l, r, s, p, f take almost no e; but **k 󿐢 and t 󿐣 take both equally** (46/37 %, 36/37 %). So the sign before does not decide.  
- The number of e's (e, ee, eee) is nearly free: before 13 %, after 5 %. If the e-runs carry information, it is in their number.  

**Not vowel marks on a consonant:** in Ethiopic or Indian scripts any mark can go on any consonant; the mark is free and carries the vowel. Here the choice is nearly fixed from outside.  
**Better parallel: letter shapes chosen by the neighbour.** Gothic book hands write round r after a round letter such as o ([Vatican Library](https://spotlight.vatlib.it/latin-paleography/feature/16-1-birth-and-characteristics-of-the-gothic-writing), [R rotunda](https://en.wikipedia.org/wiki/R_rotunda)) and round s at the word end, long s inside ([School of Advanced Study](https://port.sas.ac.uk/mod/book/tool/print/index.php?id=1123)); search summaries. Such shapes are one letter.  
- Second reading: a + ending (aiin, ar, al) and e + ending (edy, ey) are whole units, two families of endings. The figures fit both.  
- Caution: this is the known word grammar in new words; it says the pair e/a carries little information, not what it sounds like.  

**Real attached vowels in Europe:** the syllable signs of north Italian notaries (Genoa, Pavia, Asti, Piacenza, Tortona, Novara) are the nearest, but the latest dated notes there are of the 11th century (Pavia 1040, Asti 1048, Genoa 1075; [Costamagna](https://storiapatriagenova.eu/Docs/Biblioteca_Digitale/SB/396b22c37e8bbc6c44c30828fc127900/Estratti/5da3379585688127e8fad00a1e85eb29.pdf), notes on p. 18). No 15th-century use found.  

**Do the ending families follow the page?** (main session, `probes/ending_family.py`, 8,647 words with k 󿐢 or t 󿐣; e 47 %, a 40 %, o 13 %; 1.41 bits)  
- Explained by section 8 %, hand 6 %, page 20 % (12 % of that is chance), the previous k/t word in the line 7 %. Most of the choice changes from word to word.  
- The o family (kol, tor, kor) is mainly a habit of herbal A: 44 % there, 5–10 % in stars, baths, herbal B and text-only B.  
- What this means: the **choice of ending** varies freely, so it can carry message. It does not speak against "e and a are two shapes of one sign": the ending varies, and e or a follows from it (95 %, table above). The 1.4 bits belong to filler and ending together and must not be counted twice.  

## ★ f67v1, the sun wheel: 18 flames, but 17 texts  
Looked at on the scan (`probes/data/f67v_full.jpg`, enlarged; the note of the main session: [f67v_17_rays.md](f67v_17_rays.md)).  

**The sun has 18 flames.** Sixteen texts stand at the tip of one flame each. Ray 7 (pchodaiin 󿐡󿐌󿐏󿐔󿐉󿐐󿐀󿐀󿐁) has two: each has its own base and two edges, and each runs out in a single line to the foot of the 󿐡.  
- Main session, looking at the same spot: one stretched flame with two edges. Enlarged again: between the two long lines there are two more edges, one belonging to each, so I keep two flames. **The user confirms two flames joined at the tip (2026-12-25).** Drawn so on purpose or to use up a spare flame: cannot be told.  
- Main session: spare rays are common; f67r1 has about 16 spikes for 12 texts. So the number of flames means little. Texts set as rays: 12 on f67r1 and f68v2, 8 on f68r3, f68v1, f68v3; **17 only on f67v1**.  

**Stars, counted again:** 3 3 2 2 2 2 3 2 1 2 2 2 2 3 4 2 2 after ray 1…17, 39 in all: the same as the main session in every gap (I had read its numbers before, so this is a check, not a blind count). The crowded lower left is clear when enlarged. voynich.nu says 1 to 3 stars per segment; the gap after ray 15 has 4.  
- **Green stars: three, in the gaps after rays 13, 15 and 17**, every second gap. So between 13|14, 15|16 and 17|1, all in the part where the rays turn to a-words.  
- The only gap with 4 stars, one of them green, follows ray 15, the ray that ends in dairal 󿐉󿐐󿐀󿐃󿐐󿐚. The only gap with 1 star follows ray 9.  

**Stars as syllables of letter names** (`probes/star_syllables.py`; all turns, both directions):  

| names | best | by chance |  
|---|---|---|  
| classical alpha to rho | 11 of 17 | 35 % |  
| Isidore's own 17 (A B Γ Δ E Z I K Λ M N O Π P Σ T Φ) | 10 of 17 | 54 % |  
| the same with plain "e", "o" and two-syllable jota | 9 of 17 | 65 % |  

- alpha to rho is not Isidore's list: it has eta, theta and xi, and lacks sigma, tau, phi. With the right 17 the match gets worse, not better. Weakened.  

**Is there a medieval wheel with a sun and 17 rays?** Not found. Near: Byrhtferth's wheel of the solar concurrents with the sun as a person in the middle ([article](https://www.cambridge.org/core/journals/early-medieval-england-and-its-n/article/tabernacle-and-theophany-in-byrhtferth-of-ramseys-enchiridion-and-computus/894312CB6D57A5F3DFFAE4DCDD4AAB4E), search summary; no rays mentioned).  
- **12 + 17 = 29**, the days of a short lunar month (my arithmetic; nothing on the page shows the moon).  
- **17 degrees "under the sunbeams"** and an orb of 17 for the sun, 12 for the moon: tempting, but I found it only in Lilly (17th century) and modern books. A Latin text edited in 2020 has 15 degrees ("sub radiis Solis ad 15 gradus", [Mediterranea 5](https://lirias.kuleuven.be/retrieve/7f3cac1a-1ffe-42aa-97bb-b3aa13a07db2), search summary). Not usable before 1600 so far.  

**Greek names in the user's list (17.md):** "Epilmon" and "Coph" look like **episimon** (the sign for 6) and **cophe** (the sign for 90), number signs that are no longer letters. Bede's table of Greek numerals has them; copies write epifimon, episinon, cophe, cosse, copin ([Hawk 2012](https://brandonwhawk.net/wp-content/uploads/2013/09/hawk-a-greco-latin-numerical-list-in-a-st-gall-fragment.pdf), pp. 39–42, read). So that list comes from a **table of Greek numbers**, not a plain alphabet. Episimon is Ϝ in place 6, the place where the ring has 󿐜 and seventeen_europe.md already suspects Ϝ.  
- Bavarian copy to look at: Vienna, ÖNB 795, f. 19r, about 800, Greek alphabet with the number signs "correctly integrated" (Berschin, quoted by Hawk).  

## Is the f57v ring a row of Greek numbers? 17 is no natural cut, 18 is  
Order of Bede's table, read on the plate of St Gall 1395, p. 454a (9th c., [Hawk 2012](https://brandonwhawk.net/wp-content/uploads/2013/09/hawk-a-greco-latin-numerical-list-in-a-st-gall-fragment.pdf)):  

| place | 1–5 | **6** | 7–9 | 10–17 | **18** | 19–27 |  
|---|---|---|---|---|---|---|  
| sign | Α Β Γ Δ Ε | **episimon** | Ζ Η Θ | Ι Κ Λ Μ Ν Ξ Ο Π | **cophe** | Ρ C Τ … 900 |  
| value | 1–5 | 6 | 7–9 | 10–80 | 90 | 100–900 |  

- **17 places reach Π = 80**, as the main session worked out. But the table has no cut there: it goes in nines, 9 ones, 9 tens, 9 hundreds. The natural ends are 9, 18 and 27.  
- **18 would be a real end** (all ones and tens), and its last sign is cophe. The ring has 18 signs only if 󿑫 is split in two (17.md, the user).  

**Shapes on the plate:** episimon (6) is a tall S; cophe (90) is a c joined to a long straight stem, like an open q; 900 is an arrow pointing up (other copies, search summary).  

| our sign | place | like a number sign? |  
|---|---|---|  
| 󿐜 x | 6 | no: Λ with a bar, not an S |  
| 󿑩 | 10 | no; Λ belongs to 12 in this table |  
| 󿑪, 󿑫 | 13, 14 | no |  
| 󿑀 | 17 or 18 | hardly: a Y with a short left arm. Cophe is closed to the left and has a long stem |  

- **One thing worth keeping:** 󿐝 (q) does look like cophe (already in [ring_letters.md](ring_letters.md)), and the user's equation is 󿑀 = 󿐝 at the end of the ring. In an 18-place number row the last sign **is** cophe, the ancestor of Q. Two separate ideas meet there. It needs the split of 󿑫, and the shape of 󿑀 itself does not help.  
- Against numbers as a whole: Isidore's list puts Λ at 9 (󿑩 = L 9 Λ) and C at 15 (line before 󿐅); the number table puts them at 12 and 20. The two best late hits of the ring get lost.  

**Result:** as a row of Greek numbers the ring fits worse than as Isidore's 17 letters. Weakened; only the end sign stays interesting.  

## Do the 17 rays of f67v1 follow the 17 signs of the f57v ring? No sign of it  
**󿑫 is one sign** (main session, looking at all four copies): its first two parts are one pen unit; only the small tail stands apart, in 2 of 4 copies. So the ring keeps 17 places, and the 18-place readings lose their ground.  

**Test** (`probes/ray_ring_match.py`): the first word of ray n against ring sign n, all 17 turns, both directions.  

| compared | best | as good: words dealt again | as good: words of other wheels |  
|---|---|---|---|  
| first sign | 3 of 17 | 81 % | 59 % |  
| last sign | 3 of 17 | 74 % | 84 % |  
| first or last | 4 of 17 | 92 % | 85 % |  
| first or last, missing signs in the user's places | 5 of 17 | 51 % | 42 % |  

The main session found the same for the whole text of a ray (8 of 17, usual 6). Weakened: the two pages share the number 17 and the word dairal 󿐉󿐐󿐀󿐃󿐐󿐚, but the ring does not label the rays by their first or last sign.  

**Misreading in the 2017 transcription (backup/voynich.2017.eva.txt):** ray 9 begins with ykeeo 󿐗󿐢󿐆󿐆󿐔, not ykeey; the scan shows a closed circle at the end, and voynich.zl3b.txt and the v101 file agree. So "rays 5, 9 and 11 have the same shape" holds only for 5 and 11.  

## Coloured stars mark no words; but 17 labelled stars have a drawn centre  
Looked at on [Yale's full-size scans](https://collections.library.yale.edu/catalog/2002046) of f67r to f69r, by eye, with a search for green and blue paint.  

**Green stars** stand on two wheels only:  
- f67v1: three, fully green, in every second gap (after rays 13, 15, 17), with yellow stars between.  
- f68v2: a run of neighbours. Clockwise: the last star of an eight-star field (strong green), the single star between oteoys 󿐔󿐣󿐆󿐔󿐗󿐊 and orasaly 󿐔󿐃󿐐󿐊󿐐󿐚󿐗 (strong green), then about four pale green ones in the next field, fading to yellow.  
- f68r1, f68r2, f68r3: none. On f68v1 and f68v3 one star each only has a blue blot on it; f67r, f67v2 and f69r have no green star.  
- So no word is shared. On f68v2 it looks like a brush running out of green; on f67v1 the even spacing may still be meant. Green as a word marker: weakened.  

**Centres on f68r1 and f68r2:** some stars have a small ring or a filled dot in the middle. The ring's inside is bare parchment and the yellow goes round it, so it was there before the paint: drawn with the star, not a painter's whim.  

| page | labelled stars | ring or dot | labels |  
|---|---|---|---|  
| f68r1 | 29 | 10 | ring: ytchody 󿐗󿐣󿐌󿐏󿐔󿐉󿐗, otydy 󿐔󿐣󿐗󿐉󿐗, cphocthy 󿐌󿐡󿐏󿐔󿐌󿐣󿐏󿐗, otykchs 󿐔󿐣󿐗󿐢󿐌󿐏󿐊, otol 󿐔󿐣󿐔󿐚, oeeodchy 󿐔󿐆󿐆󿐔󿐉󿐌󿐏󿐗, otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗, okshor 󿐔󿐢󿐊󿐏󿐔󿐃; dot: olor 󿐔󿐚󿐔󿐃, ocphy 󿐔󿐌󿐡󿐏󿐗 |  
| f68r2 | 24 | 7 | ring: cheorol 󿐌󿐏󿐆󿐔󿐃󿐔󿐚, olcheesey 󿐔󿐚󿐌󿐏󿐆󿐆󿐊󿐆󿐗, okeeeody 󿐔󿐢󿐆󿐆󿐆󿐔󿐉󿐗, cholar 󿐌󿐏󿐔󿐚󿐐󿐃, odair 󿐔󿐉󿐐󿐀󿐃, chol 󿐌󿐏󿐔󿐚, sheey 󿐊󿐏󿐆󿐆󿐗, otoshol 󿐔󿐣󿐔󿐊󿐏󿐔󿐚 (odair chol is one label) |  

- Together 17 of 53. One star without a label on f68r2 has a dark centre too, so 17 holds only for labelled stars. Probably chance; noted because of the ring of 17.  
- On f68r1 none of the 10 labels has an a 󿐐, against 6 of the other 19 (chance 6 %, seen after looking). On f68r2 it is 2 of 7 against 5 of 17: nothing. Both pages 12 %. Weak.  
- shdar 󿐊󿐏󿐉󿐐󿐃 on f68r2 has a tiny speck, not counted.  

**Does the centre mark better-known stars?** Weakened. Asked of the main session, then recounted here with all 17 labels (its count missed one, probably oeeodchy 󿐔󿐆󿐆󿐔󿐉󿐌󿐏󿐗, written with special codes in ZL 3b):  

| label found again in | marked | plain | by chance |  
|---|---|---|---|  
| running text | 10 of 17 | 16 of 36 | 25 % |  
| zodiac pages | 3 of 17 | 4 of 36 | 40 % |  

**Zodiac:** on the Aries page with "abril" (f70v1, 15 figures) all stars have a plain yellow centre, no ring or dot and no green. The other zodiac pages are not checked yet.  

## Do the 10 rays with o 󿐔 and the 7 without look different on f67v1? No  
Idea of the main session (ten commandments + seven deadly sins, [f67v_17_rays.md](f67v_17_rays.md)). Rays without o at the start: 4, 5, 6, 7, 8, 9, 11.  

**By eye on the scan:** the ink changes in stretches along the wheel and also within single rays (rays 1 and 2 are darker near the sun, paler outside), like a pen running dry and being dipped again. Ray 10 (o) has the ink and size of its neighbours 9 and 11. No line, gap or mark divides the two groups.  

| per ray | 7 without o | 10 with o | chance, any 7 rays |  
|---|---|---|---|  
| stars in the gap after | 2.0 | 2.5 | 17 % |  
| words | 3.7 | 3.1 | 17 % |  
| signs | 20.4 | 17.8 | 24 % |  
| words with a 󿐐 | 0.4 | 1.1 | 17 % |  

- All 3 green stars follow rays with o: 18 % by chance.  
- Nothing on the page supports the split; it rests on the first sign alone. The split itself is not disproved.  

## Llull's wheel of 16 letters round an A: the count holds, the use does not  
Source for all of Llull's figures here: Bonner, The Art and Logic of Ramon Llull, pp. 31–34, 46, 60–65 (link below).  
- **Confirmed:** in the Ars demonstrativa (c. 1283) Figure A is a circle "with A in the center" and sixteen compartments round it. The letters B–R (B C D E F G H I K L M N O P Q R) stand just inside the rim. A + 16 = 17 signs, as the ring has 󿐔 + 16.  
- **Against an easy match:** in Figure A the letters are only handles for the turning wheel; Llull never uses them there in his text. In his own alphabet B–R are the 16 parts of Figure S, the soul (B memory remembering, C intellect understanding, D will loving, E the three together …), and A S T V X Y Z are whole figures. So the full set is 23 letters, not 17. "B = goodness" belongs to the later Art with nine letters.  
- **The 16 fall into 4 × 4** (B–E, F–I, K–N, O–R: four squares). The f57v ring is 4 × 17, one row written four times. Llull writes the row once per circle; his turning wheel has six circles, two of them with the 16 letters. No figure with the row four times on one circle seen.  
- **The A stands in the middle, not in the row.** On f57v the 󿐔 stands in the row, four times. (C) It could be a centre sign repeated at each quarter, but no Llull figure seen so far does that.  
- **Llull in the Alps:** manuscripta.at lists 14 manuscripts with Llull texts at Innichen (one dated 1423, most only "15th c.") and 4 at Fiecht-St. Georgenberg in Tyrol (Italy or southern Germany, 15th c.). One Innichen copy, VIII c 8, has the Ars demonstrativa with a memory hand for the letters of Figure S.  
- **But late there:** the Innichen books came from Nikolaus Pol, physician in Innsbruck, who died in 1532; one of them carried his note "1494". That one was made in northern Italy. So they show Llull in northern Italy in the 15th c., not yet in Tyrol about 1430. Where the 1423 book was written is not checked.  
- **Status:** candidate for the number 17 only; as a key to the signs weakened.  
- Links: https://uberty.org/wp-content/uploads/2015/12/Anthony_Bonner_The_art_and_logic_of_Ramon_Llull.pdf ; https://manuscripta.at/lib.php?libcode=IT4000 ; https://manuscripta.at/lib.php?libcode=AT1700 ; memory hands: https://ojs.uv.es/index.php/scripta/article/view/4494 (abstract) ; Pol's book: https://www.textmanuscripts.com/medieval/raimundus-lullus-illuminated-61008 (search summary)  

## The strokes of 󿑫 at ring place 14: joined in all four copies, by eye  
Image: `probes/data/ring_eye/slot14_all.png`; copies 1, 2 = top row, 3, 4 = bottom row (order assumed). By eye only, no ink measurement.  
- **Stem to 8:** the arch runs into the 8 in all four copies (main session sees the same).  
- **8 to tail loop:** clearly joined in 1, 2 and 4; in copy 1 the dark stroke goes on as a pale one down into the loop. In copy 3 only a pale trace leads towards the tail. The main session read 1 and 3 as separate.  
- **Were the joins added later?** In copies 1 and 2 the arch, the 8 and the join from the 8 are darker than the stem, so a second pass with darker ink is possible there. In copy 4 the join from the 8 to the tail has the same tone as the 8 and the tail, which speaks against adding it later. Dark and pale can also come from a fresh and a nearly dry pen.  
- **The break that does show is elsewhere:** the straight stem is pale in all four copies, and in copy 2 a small gap parts it from the arch. If the sign has two parts, stem | arch + 8 + tail is as good a cut as 8 | tail.  
- **For the count:** on this ring 󿑫 is one sign, so 17. An 18 needs an earlier model (C).  

## One row written four times round a circle: the degree scale of an astrolabe  
The first medieval parallel found for the ring's layout.  
- **Source:** a Spanish astrolabe, perhaps 14th c.: the rim is "numbered four times 0° to 90° starting at the east-west line, numbered by 5°" ([Epact 67529](https://www.mhs.ox.ac.uk/epact/catalogue.php?ENumber=67529&Level=Detail)).  
- **The count (C, own arithmetic):** steps of 5° give 18 labels in each quarter (5, 10 … 90), and 17 if the 90 on the axis is left out (5 … 85). So one real object gives 18 or 17 per quarter, by one simple choice: is the end mark written or not? It also meets the user's 72 × 5 = 360.  
- **Letters as numbers on such scales:** an Islamic astrolabe in Verona has letter numerals every 5° in all four quarters ([Nuncius 39/1, 2024](https://brill.com/view/journals/nun/39/1/article-p163_9.xml), search summary).  
- **Against:**  
  - most scales mirror from quarter to quarter (0–90–0–90–0), e.g. Blakene 1342 ([Epact 67917](https://www.mhs.ox.ac.uk/epact/catalogue.php?ENumber=67917&Level=Detail), search summary); the ring runs the same way in all four. The record of the Spanish piece does not say which way its four runs go;  
  - letter numerals for 5, 10, 15, 20 … are mostly pairs, with the sign for 5 in every second place. The ring has 16 different signs in 17 places, no such rhythm. So its signs would be plain labels, not these numbers;  
  - f57v draws no degree marks that I know of.  
  - **the ring was not laid out as a scale** (main session, measured by eye on the unrolled scan, ±1°, see [f57v_dial.md](f57v_dial.md)): 󿑩 lies off its axis by 4.5°, 0.5°, 0° and 8° (copies A–D), so on the axis only in B and C. Its distance from 󿐔 is steady (42.5–46.5°): it comes near the axis because each run starts on a diagonal and is written at an even pace.  
  - **Order of writing:** A first, D last. Before the 󿐔 of A lies an empty stretch of about 8° with one short upright stroke, where the circle was closed. Without that gap the copies grow narrower one by one: A 98°, B 87°, C 85°, D about 81° (own arithmetic from the measured starts). The writer seems to have saved space after a wide first copy and saved a little too much.  
- **Status:** weakened. It stays as a parallel for one row written four times with 17 or 18 places, copied freehand at best; nothing for the values of the signs. Pelling compared the page with astrolabes before, for the layout: [f57v_astrolabe.md](f57v_astrolabe.md).  
- **Where the axes fall** (from [f57v_dial.md](f57v_dial.md)): the four starts 󿐔 lie on the diagonals, near 10:30. On the axes (12, 3, 6, 9 o'clock) stands 󿑩, place 10.  
  - Against: a degree scale starts its run on an axis, not on a diagonal.  
  - For: a scale has a special mark on the axis, and 󿑩 is a sign found only in the ring. With 18 steps the 10th falls exactly on the axis; then 17 other places lie between one 󿑩 and the next. With 17 steps the middle is place 9, 󿐠/󿐡.  
- Innichen's Llull manuscript of 1423: place of writing not found in a search.  

## The four copies of the ring: A first, and the two variants change once each  
Transcription ZL 3b, line f57v.3; copy A starts at 10:30. Variants found by the main session, checked here.  

| place | A | B | C | D |  
|---|---|---|---|---|  
| 9 | 󿐠 f | 󿐠 f | 󿐡 p | 󿐡 p |  
| 16 | 󿐅 (ZL "I") | 󿐌 c | 󿐌 c | 󿐌 c |  

- **Reading (C):** each form changes once and then stays. That fits a writer who goes from A to D and copies the last run each time; then A is the best witness: place 9 = 󿐠, place 16 = 󿐅.  
- **How strong:** weak. If the same variants fell on the four copies at random, both would look this orderly in 1 of 6 cases (own count). The narrowing of the copies and the closing gap say more.  
- **Not simply haste:** the later form is not the shorter one. 󿐡 p has one loop more than 󿐠 f.  
- **Ink at the seam** (`probes/data/ring_eye/close_304.png`, by eye): the last signs of D are pale, the first two of A dark. So the pen was fresh at A, which fits a start there.  
- **The upright at about 304°:** very pale and thin, not 󿐀 i (main session). In the enlarged picture I see perhaps two faint parallel lines, less than 1° apart; they may mark the start of the circle, or be ruling or a fold of the skin.  
- **Consequence:** 󿐠/󿐡 at place 9 can be one letter in two forms. That is one more case for asking whether f and p differ at all.  

## ★ Are 󿐠 f and 󿐡 p one letter in two forms? The word does not choose between them  
The ring writes 󿐠 and 󿐡 on the same place (9). Test in running text: `probes/gallows_frames.py` + `.out` (paragraph text, 1867 words with one f or p, f 21 %).  

- **Idea:** two letters change the word, so each word would have its own share of f and p. Two forms of one letter do not care about the word.  
- **Result for f/p:** the share is the same from word to word, as if drawn at random inside each page (as uneven by chance in 37 % of shuffles). Examples: 󿐔󿐡󿐌󿐏󿐆󿐉󿐗 opchedy 11 % f, 󿐡󿐌󿐏󿐆󿐉󿐗 pchedy 20 %, 󿐝󿐔󿐡󿐌󿐏󿐆󿐉󿐗 qopchedy 22 %.  
- **Control k/t:** here the word matters strongly (none of 2000 shuffles): 󿐝󿐔󿐢󿐆󿐆󿐗 qokeey 88 % k, 󿐔󿐢󿐐󿐚 okal 52 %. Cut down to as few words as f/p has, k/t still shows it in 98 of 100 samples. So the test could have seen it.  
- **The sign after** does not matter for f/p either (12 %).  
- **The sign before does** (none of 2000 shuffles): f 47 % after 󿐚 l, 37 % after 󿐆 e, but 19 % after 󿐔 o and 17 % at the word start. With k/t the same two signs raise k: 91 % after 󿐚 l, 70 % after 󿐆 e, against 63 % on average.  
- **Reading (C):** f and p look like one letter whose form depends on the sign written just before. A letter form that changes with its left neighbour is known from ordinary handwriting (round r after o). Open: after l and e the plain left leg (󿐠, 󿐢) is preferred over the looped one (󿐡, 󿐣), so the loop itself may be the thing that changes, in both pairs.  
- **Against the swap count as proof** (main session, `probes/gallows_swap.py`): in all text p→f gives 14 % words, t→f 9 %. But f and p stand mostly on paragraph-first lines, and there it is 15 % against 14 %. In the other direction a lead stays: f→p 36 %, t→p 26 %.  
- **Is it the pen?** Probably not only. On f66r the main session found full loops right after 󿐚 l (lpchees, ltsholy) and one plain leg touched by the l (alkey); three cases.  
  - Across a word space, where the pen need not touch, a word opening with k or t still takes k more often after a word in -l: 76 % against 66 % by chance inside the page (none of 2000 shuffles); inside a word it is 91 %. So part of the effect is spelling or sound, or the space is not a real one.  
  - f/p goes the same way after -l, but with too few cases to tell: 11 of 29 (38 %), chance 29 %.  
  - After -n it turns round: k 27 of 54 (50 %) against 67 % (at most 0.15 % of shuffles so low).  
- **Hands and pages:** all five hands use both forms (f 18–33 %), and so do languages A (25 %) and B (21 %). Pages differ a little more than chance (chi-square 135 at 74 degrees of freedom, 75 pages with 8 or more), but none of these pages uses f only. So it is not a habit of one writer.  
- **Limits:** the word test sees only word frames that occur 5 times or more; the words with 󿐚 l or 󿐆 e before the gallows are mostly rarer. Two letters with the same job and the same company would look the same.  
- **Status:** candidate, supported.  

## ★ Which signs can be joined? The word test on eight pairs  
Probe `probes/gallows_frames.py` + `.out`, all paragraph text, the pairs chosen with the main session. No language is assumed.  
- **Idea:** if two signs are free forms of one letter, neither the word nor the neighbours decide between them. If they are forms ruled by their neighbours (like long and round s), the neighbours decide and the word adds nothing. If they are two letters, the word still decides when both neighbours are fixed.  
- **Effect:** 0 = decides nothing, 1 = decides everything. In brackets: how many of 1000 shuffles are as uneven; a high number means no effect.  

| pair | words | word | sign before | word, both neighbours fixed | reading (C) |  
|---|---|---|---|---|---|  
| 󿐠 f / 󿐡 p | 1867 | 0.06 | 0.17 | 0.00 (70.2%) | the word adds nothing, the sign before tilts it: can be joined |  
| 󿐃 r / 󿐊 s | 7717 | 0.64 | 0.70 | 0.10 (3.8%) | neighbours decide nearly all |  
| 󿐐 a / 󿐔 o | 12836 | 0.80 | 0.71 | 0.10 (0.0%) | neighbours decide nearly all |  
| 󿐆󿐆 ee / 󿐆󿐆󿐆 eee | 4249 | 0.25 | 0.26 | 0.11 (3.0%) | neighbours decide most |  
| 󿐚 l / 󿐃 r | 9508 | 0.30 | 0.30 | 0.12 (0.0%) | neighbours decide most |  
| 󿐆 e / 󿐆󿐆 ee | 12225 | 0.49 | 0.39 | 0.13 (0.0%) | neighbours decide most |  
| 󿐌󿐏 ch / 󿐊󿐏 sh | 13504 | 0.27 | 0.18 | 0.18 (0.0%) | the word decides |  
| 󿐀󿐁 in / 󿐀󿐀󿐁 iin | 5550 | 0.19 | 0.07 | 0.20 (0.0%) | the word decides, neighbours hardly |  
| 󿐢 k / 󿐣 t | 15688 | 0.30 | 0.19 | 0.21 (0.0%) | the word decides (control) |  

- **f/p is the only pair where the word adds nothing at all**, and of these pairs the only one the ring writes on the same place.  
- **r/s:** 󿐃 stands after 󿐔 and 󿐐 (94–99 % r), 󿐊 at the word start (as a word of its own 69 % s). What is left once the neighbours are fixed is small (0.10, 3.8 % of shuffles). So r and s can be one letter in two positions. That fits the user's s on ring place 12, the second r. At the word end alone a small clear rest stays (0.14): after cheo- s is commoner (30 %) than after o- (6 %).  
- **a/o:** the same picture inside words (󿐐 before i-runs, l and r after d and k; 󿐔 after ch and before k, t), but a small clear rest stays.  
- **in/iin is not a pen habit:** 󿐀󿐁 is 51 % after qoka-, 40 % after oka-, 21 % after da-. The start of the word goes with the length of the run. Merging them by default loses something.  
- **ch/sh and k/t should stay apart.**  
- **Limits:** signs ruled by neighbours can still be two letters: in many languages some letters rarely meet. So "neighbours decide" allows joining, it does not prove it. Words with both signs of a pair are left out, and so are frames found fewer than 5 times.  

## ★ The lists of 17 and 18 entries without any key: what they say about the endings  
Question of the user (2026-12-25). Probe `probes/list_rules.py` + `.out`. Lists: f67v1 17 rays, f100r 17 labels, f101v 18 labels, f103r 18 paragraphs.  

**Endings.** In running text 87 % of words end in y, l, r or n (󿐗 󿐚 󿐃 󿐁); In the Latin Bible the four commonest last letters (s, m, t, e or i) cover only 64–70 %, and it takes eight to reach about 90 %. So the user is right, by about 20 points.  
- **Labels end differently from text:** -n 󿐁 7 % (one-word labels) against 18 % in the middle of a line; -m 󿐄 6 % against 0.9 %.  
- **-m goes where nothing follows.** After the last a, by place:  

| place | am | aiin + ain | al | ar |  
|---|---|---|---|---|  
| middle of a line | 2 % | 52 % | 17 % | 21 % |  
| line end | 30 % | 37 % | 14 % | 11 % |  
| one-word label | 19 % | 21 % | 29 % | 26 % |  

- facts.md reads line-final -am as a shorthand for lack of room. A label has room, and still has -am. So -am looks like **the form at a stop** (C). It takes its share mostly from -aiin/-ain; at the line end al and ar shrink too.  
- **In labels -am is not just another -al or -ar:** seven times one list has both: 󿐔󿐣󿐐󿐚 otal / 󿐔󿐣󿐐󿐄 otam and 󿐔󿐢󿐐󿐚 okal / 󿐔󿐢󿐐󿐄 okam (f72r2), 󿐔󿐣󿐆󿐉󿐐󿐚 otedal / 󿐔󿐣󿐆󿐉󿐐󿐄 otedam (Rosettes), 󿐉󿐐󿐄 dam / 󿐉󿐐󿐃 dar (f99r), 󿐔󿐣󿐐󿐃󿐐󿐚 otaral / 󿐔󿐣󿐐󿐃󿐐󿐄 otaram and 󿐔󿐣󿐐󿐚󿐐󿐃 otalar / 󿐔󿐣󿐐󿐚󿐐󿐄 otalam (f70v2), 󿐔󿐢󿐆󿐔󿐃󿐐󿐃 okeorar / 󿐔󿐢󿐆󿐔󿐃󿐐󿐄 okeoram (f72v2). -aiin stays possible.  

**Is the ending part of the name?** Mixed.  
- Without the last sign all 17 labels of f100r and all 18 of f101v still differ. The lists do not need the endings to tell the entries apart.  
- Over all 40 label lists, 21 pairs in the same list differ only in the last sign; labels dealt out at random give 7.8. Other small changes are raised as well (one more or less e 8 against 2.7), since pages repeat their own words. The last sign gives the most pairs. So one list likes to use **the same body with two endings**, as a language does with cases, or a list with sub-numbers.  

**★ What chooses the ending after a stem in l or r? Mostly the place** (main session, `probes/ending_choice.py`; 3193 cases of kal, dal, al, chol, tal, tol, ol, ar, or, opening qo-/o- taken off).  

| place | bare | + y | + dy | + am |  
|---|---|---|---|---|  
| line start | 97 % | 2 % | 0 % | 0 % |  
| middle of a line | 94 % | 3 % | 2 % | 0 % |  
| line end | 66 % | 17 % | 9 % | 7 % |  
| one-word label | 47 % | 29 % | 13 % | 9 % |  

- The place decides most (0.049 bits net), the section a little (0.021), the next word hardly (0.008).  
- **Reading (C):** 󿐗 y, 󿐉󿐗 dy and 󿐐󿐄 am are here **forms at a stop**: 󿐉󿐐󿐚 dal in the line, 󿐉󿐐󿐚󿐗 daly or 󿐉󿐐󿐚󿐉󿐗 daldy where nothing follows. Whether they are added at the stop or left off inside the line cannot be told from the counts.  
- **For the key (C):** after l or r, at a line end or in a label, try the word without y, dy, am.  
- **Limits:** only for these stems. Over all words -y does not rise at the line end (38 % against 45 % in the middle), so the y of 󿐌󿐏󿐆󿐉󿐗 chedy or 󿐝󿐔󿐢󿐆󿐆󿐗 qokeey is another matter. The common short words ol, ar, or carry most of the bare cases; a count per stem is still to come.  

**★ A pause in speech, or a form at the end of the line?** (all 11,646 words with a body in l or r: main session, `probes/ending_choice.py`; full and short lines: `probes/list_rules.py`)  

| place | bare | + y | + dy | + am |  
|---|---|---|---|---|  
| middle of a line | 96 % | 3 % | 1 % | 0 % |  
| before a drawing gap | 75 % | 13 % | 8 % | 0 % |  
| line end | 68 % | 17 % | 7 % | 6 % |  
| paragraph end | 69 % | 23 % | 5 % | 1 % |  
| label | 63 % | 24 % | 7 % | 4 % |  

- The rule holds stem by stem: 󿐢󿐐󿐃 kar is bare 99 % in the middle and 50 % at the line end, 󿐉󿐐󿐚 dal 88 and 61 %, 󿐣󿐔󿐚 tol 92 and 29 %.  
- **A drawing gap does not decide between the two** (my question was badly put): a gap is also an edge for the pen.  
- **Paragraph ends do.** In running prose a line breaks anywhere, so a spoken pause should show much more at paragraph ends than at ordinary line ends. It does not: 69 and 68 % bare.  
- **Reading (C):** the form belongs to the **end of the written line** or to a word standing alone, like a final form of a letter. It is a spoken pause only if each line is a unit of its own, as in verse or a list of entries.  
- **󿐐󿐄 am behaves differently: it marks a line that goes on.** Over all words it closes 13.6 % of full lines inside a paragraph, but 7.5 % of full lines at a paragraph end (5.8 % where room is left), against 0.5 % in the middle of a line. Candidate (C): a sign for "the text continues", or a squeezed form at the margin; the 4 % in labels speak against the first. y and dy after l or r come just as often where room is left, so lack of room does not explain them.  
- **For the key (C):** read 󿐉󿐐󿐚 dal and 󿐉󿐐󿐚󿐗 daly as one word first. That they are one word is likely, not shown: place explains only part, and one third of the words at the line end carry the ending, two thirds do not.  

**★ The link between words stops at the line break** (`probes/list_rules.py`, "Ending and next opening"; expected = same page, partners dealt out at random)  

| ending → next opening | inside the line | expected | over the line break | expected |  
|---|---|---|---|---|  
| 󿐗 -y → 󿐝󿐔 qo- | 27.6 % | 16.5 % | 15.6 % | 16.1 % |  
| 󿐚 -l → qo- | 8.2 % | 15.4 % | 15.7 % | 16.0 % |  
| 󿐃 -r → qo- | 5.0 % | 14.2 % | 14.1 % | 14.3 % |  
| 󿐁 -n → qo- | 7.5 % | 15.7 % | 16.2 % | 15.3 % |  
| -n → 󿐌󿐏 ch- | 25.2 % | 17.7 % | 3.8 % | 4.9 % |  

- Inside the line the ending steers the next opening strongly. Over the break nothing is left of it.  
- No words are split over the break either: last + first word give a known word as often as with random partners, after -am 21.9 against 20.9 % (main session, `probes/line_break_join.py`). So "-am = the text goes on" has no support from there.  
- After 󿐐󿐄 -am the next line opens less often with qo- (7.5 %, expected 10.3 %, by chance 1 in 100; one of 15 cells tried). Most of the apparent halving (7 against 13 %) comes from the pages on which -am is common.  
- **Known part:** Currier (1976) called the line "a functional entity", saw that endings steer the next word, and found almost no repeats running over a line end: [Currier's papers](https://www.voynich.nu/extra/curr_main.html). He does not say whether the link between words stops at the break.  
- **Reading (C):** if the link were sound (as in French liaison), it should carry on over the break in running prose. So either each line is a unit of the text (verse, entry), or the writing rule **starts afresh at each line**.  
- **For the key (C):** if signs depend on the word before (a filler, a changing table), begin anew at every line. Test a reading line by line, never across the break.  

**★ The unit is the unbroken stretch of writing: the link stops at a drawing too** (main session, `probes/line_break_join.py`; the bits over all openings: a one-off check by me, not kept as a probe)  

- Over a drawing gap the ending says nothing about the next opening: 0.00 bits (585 cases), against 0.12 inside the line. Samples of the same size cut from inside the line, on the same pages, show the link in 100 of 100 trials, so it would have been seen.  
- Openings after a gap, after -y / after -l, -r, -n: qo- 4 / 3 %, o- 23 / 25 %, ch- 16 / 16 %, d- 21 / 14 %, y- 15 / 16 %.  
- **Both ends of a stretch have forms of their own.** At the start a mark stands in front (󿐗 y-, 󿐉 d-, 󿐊 s-; known here as the line-start rule, `probes/line_start_rule.py`, and before us from Emma May Smith for ych/dch, as reported (search excerpt only) by [Griffonage](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/)). At the end, after l and r, stand y, dy, am. Bare words stand in between.  
- **A gap is not quite a line start** (`probes/list_rules.py`, "The sign in front of the same body"):  

| body | bare inside | bare after a gap | bare at a line start |  
|---|---|---|---|  
| 󿐐 a... (aiin, ar) | 45 % | 12 % | 2 % |  
| 󿐌󿐏 ch... | 97 % | 75 % | 27 % |  
| 󿐊󿐏 sh... | 98 % | 87 % | 47 % |  
| 󿐢 k... | 18 % | 1 % | 5 % |  

- And qo- is common at line starts (16 %) but rare after a gap (3-4 %).  
- **Reading (C):** a drawing cuts a sentence at any point, so a rule of speech (liaison) should run on behind it. That it does not speaks for a **rule of writing**: the writer looks at the sign just written on the left, and at an edge there is none. Speech stays possible only if the text was fitted to the drawings phrase by phrase.  
- **For the key (C):** in each stretch, try the first word without its y-, d-, s- and the last one without -y, -dy, -am. What is left are the bare words of the middle. Open: a word such as 󿐉󿐐󿐀󿐀󿐁 daiin also stands inside lines, so the d- is not a mark everywhere.  

**★ Without their edge signs, are the first and last words the same words as in the middle?** (main session, `probes/edge_words.py`; the control by section is a one-off check by me)  

Share found bare in the middle of lines on the same page, against other pages of the same section, language and similar size:  

| words | same page | like pages | page adds |  
|---|---|---|---|  
| first words, y-, d-, s- off | 45.3 % | 40.8 % | +4.5 |  
| middle words, y-, d-, s- off | 40.3 % | 36.6 % | +3.7 |  
| yardstick: the same bodies truly bare, another copy | 59.2 % | 52.0 % | +7.2 |  
| last words, y, dy, am off | 53.5 % | 45.2 % | +8.3 |  
| middle words, y, dy, am off | 43.2 % | 39.1 % | +4.1 |  
| yardstick: the same bodies truly bare, another copy | 59.7 % | 53.2 % | +6.5 |  

- Against any random page the lead looks large (44 against 24 %), but most of it is the section and the size of the page.  
- **End of a stretch:** 󿐉󿐐󿐚󿐗 daly without y is tied to its page as much as a real 󿐉󿐐󿐚 dal is. That fits one word in two forms.  
- **Start of a stretch:** the tie is weaker, and no clearer than for 󿐉󿐐󿐀󿐀󿐁 daiin in the middle, which is an ordinary word there. This test does not show that the mark can be dropped. The better argument is the balance of the line-start rule: about 1,010 bare words are missing at line starts and about 1,150 marked ones are too many.  
- **For the key (C):** drop y, dy, am after l or r at the end of a stretch first; y-, d-, s- at the start second; inside the line keep both as written until something else speaks for dropping them.  

**★ The labels are the hard case for the stop form** (lists read by eye; counts in `probes/list_rules.py`, "Rules")  

- A label stands alone, so every label should carry the stop form or none. Instead both stand side by side in one list:  
  - f70v2 (Pisces): 󿐔󿐣󿐐󿐚 otal · 󿐔󿐣󿐐󿐚󿐗 otaly · 󿐔󿐣󿐐󿐚󿐉󿐗 otaldy · 󿐔󿐣󿐐󿐚󿐐󿐄 otalam  
  - f72r2: 󿐔󿐢󿐐󿐚 okal · 󿐔󿐢󿐐󿐚󿐗 okaly · 󿐔󿐢󿐐󿐚󿐉󿐗 okaldy  
  - f101v (the page with 18 labels): 󿐔󿐣󿐔󿐚 otol · 󿐔󿐣󿐔󿐚󿐗 otoly and 󿐔󿐃󿐐󿐃 orar · 󿐔󿐃󿐐󿐃󿐐󿐄 oraram  
- 16 pages have such pairs, 22 pairs in all; labels dealt out at random give 11.  
- **For two different entries:** on f101v each label should name another plant or part, and without the ending two pairs could not be told apart.  
- **For one word in two forms:** labels written twice exactly alike are also about twice as many as by chance (21 against 11). The pairs with and without the ending behave just like these repeats.  
- **Reading (C):** place alone does not explain the ending. In labels it is a free choice of the writer, or it says something (number, case, part of a plant).  
- **For the key (C):** in labels read both, the word with and without the ending, and look at what the two pictures share. f101v and f70v2 are the places to look first.  
- **The f101v plants, looked at** (Yale scans [part a](https://collections.library.yale.edu/iiif/2/1006250/full/1300,/0/default.jpg), [part b](https://collections.library.yale.edu/iiif/2/1006251/full/2000,/0/default.jpg)):  
  - 󿐔󿐃󿐐󿐃 orar stands by a plant with rows of red heart-shaped leaves; 󿐔󿐃󿐐󿐃󿐐󿐄 oraram by a large round toothed leaf on a creeping root. The label is written or ar am, with a gap before am. The plants have nothing in common.  
  - Label 3 (ZL: otol) looks like 󿐔󿐣󿐐󿐚 otal to me. Then its partner is its neighbour, label 2 󿐔󿐣󿐐󿐚󿐉󿐗 otaldy, not 󿐔󿐣󿐔󿐚󿐗 otoly, whose third sign ZL itself doubts (o or a). The number of pairs on the page stays two.  
  - otal stands between a plant with curled leaves and one with lobed leaves, otaldy at the plant before. No shared feature seen.  
  - So on this page the ending seems to separate **different plants**, if the labels name plants at all. One page, and which label belongs to which plant is not always certain.  

**Do neighbouring zodiac labels share a stem?** (idea of the main session from f70v2; a one-off check by me over 26 runs of labels, 290 labels, the words dealt out anew within each ring)  

- f70v2 (Pisces): 󿐔󿐣󿐐󿐚󿐉 otald next to 󿐔󿐣󿐐󿐚󿐉󿐐󿐃 otaldar; 󿐔󿐣󿐐󿐚󿐗 otaly, 󿐔󿐣󿐐󿐚.󿐐󿐃󿐐󿐃 otal.arar, 󿐔󿐣󿐐󿐚󿐉󿐗 otaldy in a row; 󿐔󿐣󿐐󿐚󿐐󿐃 otalar next to 󿐔󿐣󿐐󿐚󿐐󿐄 otalam. Neighbours with the same first four signs: 17 % of the pairs, 7 % expected (by chance 2 in 100).  
- The other zodiac pages: 6.1 %, 4.5 % expected (8 in 100). Candidates: f72r2 󿐔󿐢󿐐󿐚󿐐󿐃 okalar, 󿐔󿐢󿐐󿐚 okal, 󿐔󿐢󿐐󿐚󿐗 okaly, okal in a row; f72v3 󿐔󿐢󿐐󿐚󿐗 okaly, 󿐔󿐢󿐐󿐚󿐉󿐗 okaldy; f73r 󿐔󿐢󿐆󿐆󿐗 okeey, 󿐔󿐢󿐆󿐆󿐉󿐗 okeedy.  
- Nine other measures (likeness, first three signs, last sign, second sign, next but one) show nothing. So this is a weak lead, strongest on the page where it was noticed.  
- **Figures on f70v2** ([Yale scan](https://collections.library.yale.edu/iiif/2/1006200/full/1900,/0/default.jpg)): the barrels at otaly, otal.arar and otaldy have different patterns (stripes, small rings, dashes), and I see no feature that sets the otal figures apart. The blue caps run along the right side past labels of every kind.  
- **Reading (C):** a common stem with a changing end for neighbours would suit a **count or a series** (number words, degrees) better than names of single stars or people. Equally possible: the writer varied the label just written.  

**Do the endings of neighbouring labels come in a fixed order?** (list of the main session, 8 pairs; all pairs checked by me)  

- The first list had bare → y → dy in 7 of 8 pairs. It left out pairs the other way round: f75v 󿐉󿐐󿐚󿐉󿐗 daldy directly before 󿐉󿐐󿐚 dal, f70v2 󿐔󿐣󿐐󿐚󿐗 otaly before 󿐔󿐣󿐐󿐚 otal (in otal.arar).  
- All label pairs with one stem on one page: at most two places apart 8 of 11 in that order, further apart 16 of 29. On the large fold-out (fRos) all five go the other way, though the order of its labels is the transcriber's.  
- Running text shows bare before ending in 32 of 40 pairs up to three words apart. That is mostly the line-end rule: without the first and last words of each stretch it is 12 of 17 (up to six words apart: 15 of 23).  
- **So no counting series is shown.** The order bare → y → dy stays a weak lead (C); f72r2 󿐔󿐢󿐐󿐚 okal, 󿐔󿐢󿐐󿐚󿐗 okaly, okal speaks against it.  

**Order.** Entry n of one list does not resemble entry n of another (six comparisons, best 5.5 % by chance), and neighbours in a list are not alike. No shared sequence, so no sign that they list the same 17 things in the same order.  

**f103r closes like a circle (C, seen afterwards, one case):** paragraph 18 opens with the same word as paragraph 1, 󿐡󿐌󿐏󿐆󿐉󿐐󿐚 pchedal, a word found only 5 times in the manuscript. Of 38 pages with five or more paragraphs it is the only one. So 18 = 17 + the first one again, like Isidore's cipher that returns to a after z. Against: 󿐝󿐔󿐢󿐆󿐆󿐗 qokeey also opens two of the paragraphs, so only 16 openings differ; with two such pairs, the chance that one is first and last is about 1 in 75.  

**f101v is built from ol, or, al, ar:** 17 of its 18 labels have no c, sh or e at all, the highest share of 37 label lists (running text 37 % of words), and 1.4 such pieces per label against 0.4 per word in text. 󿐔󿐃󿐐󿐃󿐐󿐄 oraram, 󿐔󿐚󿐐󿐃󿐐󿐁 olaran, 󿐔󿐣󿐐󿐃󿐐󿐃 otarar, 󿐉󿐔󿐚󿐐󿐃󿐗 dolary. These cannot be a stem + one of four endings: the same few closing signs also stand inside.  

**Extra rule that follows (C), corrected after two tests:** three of the closings, 󿐚 l, 󿐃 r and 󿐗 y, close pieces inside words as well as whole words. 󿐁 n and 󿐄 m are true word ends.  
- **Main session** (`probes/piece_rules.py`): -m and -n stand inside a word at only 30 and 67 of 7446 piece boundaries. After l, r and y the next piece inside a word is chosen much as the next word is across a space (r = 0.56 over 28 cells): r likes a and avoids d, l likes k, y likes a gallows. But qo- opens words only, never a piece inside a word.  
- **A piece is not one letter** (`probes/list_rules.py`, own count): even with f = p, e-runs and i-runs as one and the first qo-, o-, y- taken off, 26 different pieces cover half of the text, 151 cover 80 % and 444 cover 90 %. An alphabet has about 20. That size fits syllables or short words.  
- **So:** the words with n or m at the end are closed units; chains with l, r, y may be several units written together. The two groups differ only in **where they can stand**.  
- **They do not differ in what they pass on** (main session, `probes/piece_rules.py`, last block; prediction failed): how strongly an ending steers the next opening, in bits above shuffled lines: r 0.31, n 0.17, m 0.15, y 0.13, l 0.09. So the link between words needs no two kinds of ending.  
- **r before a is no single phrase** (own count, inside lines): 18 % of the words after -r open with a, against 6 % after any word (877 cases, 212 different left words). Without the short ar, or, r it is still 14 %; without aiin and ain as the right word 13 % against 4 %. A rule of the sign, not of one expression.  
- **Doubtful spaces gather at these joins** (main session, `probes/piece_rules.py`; share of commas among the spaces in ZL): l|k 43 %, l|a 33 %, r|a 28 %, y|t 19 %, y|k 18 %; all spaces after r 10 %, after y 4 %, after n 2 %. These are the same pairs that also stand inside words.  
- **But the link is not only word division:** with the certain spaces alone, r still steers the next opening by 0.29 bits (about 0.32 with all spaces; both raw, not net of shuffled lines).  
- **For the key (C):** at l|k, l|a, r|a and y|k/t a space in the transcription is no safe word border; try both, joined and apart.  
- **No rule to close them** (main session, `probes/piece_rules.py`, last block): closing a doubtful space gives a word known elsewhere in 31–57 % of cases at these joins, but halves dealt at random, with the same end, opening and kind of space, do it just as often (r|a 56 against 53 %, l|k 56 against 58 %, y|t 34 against 34 %). A known joined word is therefore no proof that the space is false.  
- **What this shows:** at these joins short pieces combine freely; many words exist simply because both pieces exist.  
- **How free, against Latin?** (main session, `probes/piece_freedom.py`): words of two pieces with a first half of two or more signs, against two-syllable words of the Latin Bible, 2431 running words each. The first half fixes 3.3 % of the second in the Voynich, 27 % in Latin; with the signs at the join kept, 0.4 % against 7.5 %. So on running text the halves hang together about 8 times less than Latin syllables.  
  - An earlier run also took first halves of one sign (l, r, y), where the control must give zero; it is replaced by this one.  
  - Different words counted once: no answer, nearly every pair is then found only once.  
  - The commonest pairs look like stem + ending: kal, dal, tal, ar + y, dy, al.  
  - **Latin cut into stem + ending** stays higher too: the stem fixes 17.5 % of the ending (6.5 % with the join kept), against 3.3 % (0.4 %) in the Voynich.  
  - **The second half is no small set of endings:** 354 different ones in the Voynich, 22 in Latin (a fixed list). The 15 commonest first halves (al, dal, kal, ar, chol, tal …) take 39 different second halves each on average, Latin stems 6. Many second halves are whole words (chedy, keedy, aiin).  
  - **Inside a word and standing free, the same first piece is followed by different things** (main session, same probe, 889 cases each; the link is weak in both places, 3.4 and 2.2 %):  

    | first piece | next inside the word | next word after the free piece |  
    |---|---|---|  
    | kal | y 39, dy 20 | chedy 3, kar 2, dy 2 (only 24 free) |  
    | dal | y 28, dy 18, s 9 | shedy 8, dy 5, lchedy 5, dar 4, daiin 4 |  
    | al | y 19, dy 11, am 10 | ar 8, chedy 8, dar 6 |  
    | chol | y 14, dy 11 | daiin 37, chol 24, ol 9 |  
    | ar | y 18, al 16, ody 11, aiin 9 | aiin 25, al 16, or 8 |  

  - **Reading (C), two kinds of joining:** (1) piece + ending: y, dy, and less often am and s, as in kaly, daldy; these are endings, not a next word written on. (2) piece + short word: chains with ar, al, or, aiin, where the space is optional (araiin / ar aiin). The earlier idea that all these words are two units written together holds only for the second kind.  
  - **Limits:** one Latin text; the automatic cut also makes false stems (tu, qu, me), which are tied to few endings and raise the Latin figure. Compounding languages not yet compared.  
- **The ending reaches only the start of the next word** (main session, `probes/shift_reach.py`, words without prefix): sign 1 0.16 bits, sign 2 0.10, sign 3 0.06, sign 4 0.04, last sign 0.01. That speaks against a cipher where the word before shifts every letter of the next one, and for a joining rule at the opening.  

## ★ The 17 rays of f67v1 never repeat a word (2026-12-25)  

A check on the idea "ten commandments + seven" for the rays (main session, `f67v_17_rays.md`; one-off counts by me).  

- **57 words in the 17 rays, all different.** Stretches of 57 words from the running text repeat 8.6 words on average; only 0.6 % repeat none. Other radial texts of like length do repeat: f69r 13 of 66, f69v 4 of 33, f68r3 3 of 42.  
- **Against the commandments in catechism wording:** "non" stands in 8 of the 10, "tui" in 3, "proximi" and "concupisces" in 2. In rays 1-10 no word comes back and no two rays open with the same word. A key by which one Latin word always gives one Voynich word is then ruled out for this list.  
- **What stays:** a short verse form avoids "non". A Latin-Italian catechism has "Unum crede (cole) Deum, ne(c) iures vana per ipsum …" ([article](https://revistas.agustinosvalladolid.es/index.php/estudio/article/download/516/498); seen only as a search excerpt, the site refused the download). There "parentes" may stand for father and mother, which would cost ray 4 its twin argument. The full wording is still to be found.  
- **The number itself is good:** Augustine's 17 = 10 commandments + 7 gifts of the Spirit is well known. But the one diagram collection checked keeps tens and sevens apart: [Beinecke MS 416](https://pre1600ms.beinecke.library.yale.edu/docs/pre1600.ms416.htm) (Germany, 13th/14th c.) has a wheel of sevens on f. 2v and a table of the commandments on f. 4v.  
- **The twin ray:** 󿐌󿐏󿐔󿐌󿐢󿐏󿐆󿐗 chockhey 󿐌󿐏󿐔󿐌󿐢󿐏󿐗 chockhy is one of three rays with near-twins (ray 2 󿐌󿐏󿐆󿐔󿐉󿐗 cheody 󿐌󿐏󿐆󿐢󿐗 cheky, ray 11 󿐝󿐔󿐢󿐆󿐆󿐗 qokeey 󿐔󿐚󿐔󿐢󿐆󿐆󿐗 olokeey), though the closest of them.  
- **p in rays 7, 9, 10:** a real pattern of the page, but seen after the fact; many other groups of three rays would also have found a story.  
- **Reading (C):** a text without repeats is what a **list of names or of different things** gives, or a writer who varies on purpose. Sentences with small words (non, et, in) do not fit, unless small words are left out or fused into the next word.  

## ★ Four free pieces and a few closers: ar al or ol / ain am om (2026-12-25)  

Words written without a space and made only of these pieces: 75 words, 429 cases (one-off count by me; the 16 labels with spaces come from the main session, `probes/eyeball_lists.py --label-pieces`).  

| piece | first | middle | last |  
|---|---|---|---|  
| 󿐐󿐃 ar | 80 | 6 | 41 |  
| 󿐐󿐚 al | 62 | 7 | 52 |  
| 󿐔󿐃 or | 114 | 2 | 59 |  
| 󿐔󿐚 ol | 156 | 3 | 57 |  
| 󿐐󿐀󿐀󿐁 aiin / ain | 4 | 3 | 146 |  
| 󿐐󿐄 am | 3 | 0 | 45 |  
| 󿐔󿐄 om | 0 | 0 | 15 |  

- **ar, al, or, ol stand anywhere and in every order.** All 16 pairs occur:  

| first \ second | al | ol | ar | or |  
|---|---|---|---|---|  
| 󿐐󿐃 ar- | 23 | 12 | 11 | 6 |  
| 󿐐󿐚 al- | 8 | 9 | 7 | 13 |  
| 󿐔󿐃 or- | 12 | 13 | 11 | 8 |  
| 󿐔󿐚 ol- | 9 | 19 | 18 | 34 |  

- **ain, am, om close the word.** The labels say the same: am never comes first (otar am, okain am), ar stands anywhere.  
- **Reading (C):** the four behave like free **syllables** (or like signs of a count), the closers like an ending. The same split was seen inside longer words: l and r close a piece, n and m only a word.  
- **Against plain Latin syllables:** the same piece stands twice in a row in 46 cases (olol, arar, oror, alal), which Latin hardly ever does.  
- **For the key (C):** read ar, al, or, ol as four units, each with one value, and ain, am as an ending of the whole word. Then try them by eye on f101v: 󿐔󿐃󿐐󿐃 orar, 󿐔󿐃󿐐󿐃󿐐󿐄 or-ar-am, 󿐔󿐚󿐐󿐃󿐐󿐁 ol-ar-an, 󿐐󿐃󿐔󿐄 ar-om.  

## ★ At the line start the front mark avoids the sign above, the word behind it less (2026-12-25)  

Known before (`notes/grammar.md`, "Lines do not rhyme"): a line seldom opens with the sign that opens the line above (8.5 %, 16.2 % expected; the page's own lines dealt out anew). New here: where in the word this sits (one-off count by me, 2,616 pairs of lines, first lines of paragraphs left out). Front mark = 󿐝󿐔 qo-, 󿐔 o-, 󿐗 y-, 󿐉 d-, 󿐊 s-.  

| the same as in the line above | found | expected | ratio |  
|---|---|---|---|  
| front mark (or none) | 15.1 % | 20.9 % | 0.72 |  
| first sign of the body behind it | 13.0 % | 14.9 % | 0.87 |  
| first two signs of the body | 8.0 % | 8.7 % | 0.91 |  
| the whole body | 1.9 % | 1.9 % | 0.97 |  
| the whole word | 0.6 % | 1.0 % | 0.58 |  

- The body repeats below itself as often as chance; the word with its mark does not. So the same body does come twice, but with another mark: 󿐉󿐐󿐀󿐀󿐁 daiin over 󿐊󿐐󿐀󿐀󿐁 saiin (5 times, either way round), 󿐊󿐐󿐀󿐁 sain and 󿐉󿐐󿐀󿐁 dain (5), 󿐝󿐔󿐢󿐆󿐆󿐗 qokeey and 󿐔󿐢󿐆󿐆󿐗 okeey (3), 󿐝󿐔󿐢󿐐󿐀󿐀󿐁 qokaiin over 󿐗󿐢󿐐󿐀󿐀󿐁 ykaiin (2), 󿐉󿐊󿐏󿐆󿐉󿐗 dshedy and 󿐗󿐊󿐏󿐆󿐉󿐗 yshedy (2). 34 such pairs in all.  
- **Correction:** the body is not free of the line above. Its first sign shares 0.03 bits with the opening sign above when the mark is held fixed (1,826 words with a mark), the mark 0.05-0.07 (one-off counts by me; the main session's `probes/mark_above.py` found 0.039 and 0.051). Only the **whole** body repeats as chance has it.  
- Inside the line nothing looks up: 0.002 bits for mark and body, once the word on the left is known (main session, same probe).  
- **Reading (C):** at the line start the mark is chosen partly by the sign above. So it carries less of its own there, which speaks for dropping it, but does not prove it: the choice of the word itself also leans on the line above.  
- **One picture for all the rules of the last days (C):** the writer looks at the nearest sign already written, on the left inside a stretch, above at the start of a line, and lets it choose the opening of the next word.  
- **For the key (C):** at line starts read only the body, also for qo- and o-: 󿐝󿐔󿐢󿐆󿐆󿐗 qokeey = 󿐔󿐢󿐆󿐆󿐗 okeey = keey.  
- **Open:** s- may stand under s- (61 times, 60 expected), so not every mark follows the rule.  

**Marked word first, bare copy after it?** (󿐗󿐌󿐏󿐔󿐃 ychor 󿐌󿐏󿐔󿐃 chor, 󿐗󿐣󿐐󿐚 ytal 󿐣󿐐󿐚 tal; main session, `probes/fused_negation.py`) Mostly the start of the stretch again. Within three words, mark first / bare first: y 18 / 8, o 34 / 27, d 54 / 32, s 15 / 6. Without the first word of each stretch: y 7 / 4, o 26 / 24, d 36 / 28, s 3 / 6 (my count, one-off). qo- leans the other way, 17 / 28. So inside a stretch no clear order is left. Words with one body and different marks do stand close together (1.30 × chance), but identical words do so even more (1.48 ×).  

**a and o in labels** (11 pairs such as 󿐔󿐢󿐐󿐚 okal / 󿐔󿐢󿐔󿐚 okol, list of the main session): joining a and o makes 8 pairs of labels equal in 40 lists, 5.7 expected, no clear excess (`probes/list_rules.py`). Okal and okol name two of the 12 rim fields of f67v1, which speaks for keeping them apart, weakly.  

## If the words are numbers, are they counted off?  
Assumption for this round (user, 2026-12-25): words are spelled-out numbers, one syllable = one digit word. Probe: probes/number_order.py + .out.  
Idea: a count (21, 22, 23 …) keeps one block of the word and moves the other in one direction. That would give the order of the digits without any sign-to-digit key. A count also stays one-way at distance 2 and 3 (21 → 23), while a habit between neighbours does not.  
Measure: mid-line words sharing one block; how one-sided the changes x → y are against y → x. Stirring the words in each line gives about 1.  

| text | distance 1 | 2 | 3 |  
|---|---|---|---|  
| Voynich, end kept, start changes | 1.15 | 1.05 | 1.06 |  
| Voynich, start kept, end changes | 1.17 | 1.03 | 1.03 |  
| German numbers, random order, true spaces (end kept) | 0.80 | 1.10 | 1.09 |  
| same, 5 % of lines counted | 2.48 | 2.24 | 1.45 |  
| German numbers, random order, a third of spaces false (end kept) | 2.91 | 1.04 | 0.99 |  
| same, 5 % of lines counted | 3.22 | 1.18 | 1.16 |  

- **No sign of counting off.** The Voynich is one-way between neighbours (0 of 200 stirred texts reach it), but at distance 2 and 3 almost nothing is left (reached by 9 to 45 of 200). If it holds numbers, they mostly do not stand in rising order in the lines: values or codes, not a counting table.  
- The Voynich has the same shape as uncounted numbers with false spaces: a step between neighbours, then nothing. There the step comes from syllables of one number torn apart. But it is much weaker (1.15 against 2.91), and Latin prose (Caesar) has the same shape too: 1.60, 1.14, 1.05 with the end kept. So the shape does not speak for numbers; it only speaks against counting off.  
- By eye, the strongest steps (there : back, at distance 1, 2, 3):  
  - sh 󿐊󿐏 → qok 󿐝󿐔󿐢 44:14, 9:12, 9:4;  
  - o 󿐔 → l 󿐚 17:2, 0:0, 1:3;  
  - ar 󿐐󿐃 → aiin 󿐐󿐀󿐀󿐁 28:14, 9:15, 7:14;  
  - aiin 󿐐󿐀󿐀󿐁 → al 󿐐󿐚 20:8, 11:9, 12:7.  
  - sh 󿐊󿐏 → qok 󿐝󿐔󿐢 and o 󿐔 → l 󿐚 are the candidates for one unit cut in two.  
- Caveats: the Voynich blocks have more kinds than German syllables, so each pair is seen less often and a small counted share could hide. Lists (labels, rings) were not in this test.  

## If the words are numbers, do the digit roots stand in two places?  
Same assumption (words = spelled-out numbers). Probe: probes/shared_roots.py + .out.  
Idea: number words use one root twice (vier, vier-zig; drei-und-drei-ßig). So the pieces that open a word should come back inside it, and one word may hold the same root twice. A piece = opening signs + first vowel sign.  

| text | first and later pieces, shared part | same piece twice in a word | chance |  
|---|---|---|---|  
| Voynich | 0.14 | 0.6 % | 0.9 % |  
| German numbers, true / false spaces | 0.30 / 0.51 | 47 / 29 % | 54 / 41 % |  
| Italian numbers, true / false spaces | 0.44 / 0.60 | 35 / 22 % | 47 / 34 % |  
| Latin prose | 0.48 | 4.7 % | 6.8 % |  

- **The roots do not come back.** Voynich words open with o 󿐔, qo 󿐝󿐔, che 󿐌󿐏󿐆, y 󿐗 and go on with dy 󿐉󿐗, ke 󿐢󿐆, ka 󿐢󿐐, da 󿐉󿐐, ta 󿐣󿐐: two different sets. "One Voynich word = several digit words from one set" is weakened, also with a third of the spaces false.  
- **A word holds one gallows at most** (k 󿐢 t 󿐣 p 󿐡 f 󿐠): none in 49.6 % of words, one in 49.3 %, two in 1.1 %. So the gallows cannot be digits that stand in two places of one number.  
- Is such a class of four signs ("half the words have one, almost none two") possible in numbers? Best four signs found in each text:  
  - as spelled, German, Italian and Hebrew (no vowel letters): none;  
  - with ligatures, 5 signs per word: German yes (zig, z, ig, l: 69 %), Italian yes (anta, ent, ci, ant: 67 %), Hebrew none;  
  - German with one digit word per written word: yes (c, w, v, b: 53 %);  
  - Latin prose: at most 11 % of the words, with ligatures none.  
- What is left of the number idea:  
  1. gallows = the place word (as -zig, -anta), which a number has only once;  
  2. one Voynich word = ONE digit word with its frame, and a whole number runs over several words.  
- This speaks against the Hebrew skeleton with ligatures, which otherwise fits well (spelled_numbers.md): it offers no such class.  
- Caveats: the four signs were searched for, so a text with many signs has more chances to offer a class. The Voynich pieces depend on where we cut the word. Numbers above 9,999 or with other wording were not tried.  

## If the words are numbers: the commonest words by eye, and numbers over several words  
Same assumption. Probe: probes/top_number_words.py + .out. Numbers 1-9,999, drawn log-uniformly.  

| text | top word | top 10 together | length of the top 24 / of all words |  
|---|---|---|---|  
| Voynich | 2.3 % | 13 % | 4.0 / 5.0 |  
| Hebrew, German, Italian numbers with ligatures | 7.6 % | 26 % | 2.2-2.3 / 4.9 |  
| Latin prose | 2.4 % | 12 % | 2.9 / 6.3 |  

- By eye: the common number words are the bare digits (one, two, three …), and the longer ones are built on them (four, fourteen, twenty-four). They fall off steeply.  
- The common Voynich words are not a short base row. Full-length words such as chedy 󿐌󿐏󿐆󿐉󿐗, shedy 󿐊󿐏󿐆󿐉󿐗, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁 stand among them, all close in frequency (0.6-1.5 % after daiin 󿐉󿐐󿐀󿐀󿐁). They form families with one part changed: chedy 󿐌󿐏󿐆󿐉󿐗 / shedy 󿐊󿐏󿐆󿐉󿐗, chol 󿐌󿐏󿐔󿐚 / chor 󿐌󿐏󿐔󿐃, qokain 󿐝󿐔󿐢󿐐󿐀󿐁 / qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁, ol 󿐔󿐚 / or 󿐔󿐃 / al 󿐐󿐚 / ar 󿐐󿐃.  
- So small whole numbers written as words are weakened. Values spread evenly over a range (codes, name values) would have a flatter top; that was not tried here.  

Numbers over several words (one Voynich word = one digit word): what a word tells about the next one, above chance:  

| text | bits |  
|---|---|  
| Voynich, words / inner words of the line | 0.05 / 0.06 |  
| Voynich, only which gallows or none | 0.03 |  
| German, one digit word per written word | 0.78 |  
| German, one whole number per word | 0.00 |  
| Latin prose | 0.04 |  

- Digit words follow in a fixed order (thousands, hundreds, units, tens), so each one tells much about the next. Voynich words do not. **One word = one digit word is weakened too**; a third of the spaces being false was not added to this control.  
- The gallows alone cannot be the digit: k 󿐢 t 󿐣 p 󿐡 f 󿐠 are four values (six with ckh 󿐌󿐢󿐏, cth 󿐌󿐣󿐏), and a digit needs nine. A key with holes must not be tested against digit shares.  
- What stays open: one word = one whole value, written with one place sign (the gallows), from a flat range rather than small numbers first.  

## A code book of number words, with a front mark chosen by the word before  
Same assumption. Probe: probes/codebook_numbers.py (report_marks) + .out. Question of the main session: which writing habit makes one word depend on the ending before it, and can a number code book take it on?  
- The habit is in our notes already (facts.md → "The prefix follows the ending before it"): qo 󿐝󿐔, o 󿐔, y 󿐗 or nothing stands before the same stem, chosen by the ending of the word before (strength 119 for qo-/o-) and hardly by the word after (2.5). It starts afresh at each line.  
- Test: Latin words → numbers by frequency rank → compact number words of about 4 signs, plus a front mark drawn with the Voynich's own shares after each ending. Control: the same marks without looking back.  

| text | h2 | length | distinct words | start-end | link across the space |  
|---|---|---|---|---|---|  
| Voynich | 2.14 | 5.0 | 20 % | 0.11 | 0.18 |  
| Voynich, front marks taken off | 2.05 | 4.5 | 16 % | 0.16 | 0.13 |  
| German code book, no mark (main session) | 2.22 | 5.0 | 27 % | 0.06 | 0.01 |  
| same, mark without looking back | 2.49 | 4.6 | 41 % | 0.08 | 0.01 |  
| same, mark by the ending before | 2.49 | 4.7 | 41 % | 0.08 | 0.08 |  

- Italian and Hebrew give the same picture: link 0.09, distinct words 40 %, h2 2.51 and 2.78.  
- **The rule brings about half of the link, and breaks the rest of the fit**: twice too many different words, and h2 too high.  
- In the Voynich the marks add only 4 points of distinct words (16 → 20 %). So they do not go freely before every word; they keep to certain stems, above all those with a gallows.  
- **Most of the link remains without the marks** (0.13 of 0.18). It sits between the ending and the body of the next word, e.g. r 󿐃 | a 󿐐, n 󿐁 | ch 󿐌󿐏. A code book by itself cannot make this, since the values know nothing of each other's spelling.  
- Caveats: the number words have no endings like the Voynich's, so each of their last signs was given a Voynich role by frequency. Marks tied to only some of the number words were not tried; that would lower the distinct words, but also the link.  

## ★ The ending itself goes with the next opening, not the kind of word  
Probe: probes/ending_or_class.py + .out. Front marks taken off. After y 󿐗 the next stem tends to open with a gallows (k 󿐢 t 󿐣 p 󿐡 f 󿐠), after n 󿐁, r 󿐃, l 󿐚 with a bench (ch 󿐌󿐏 sh 󿐊󿐏, benched gallows). Do two kinds of word alternate, or does the ending decide?  

| link, bits above stirred lines | next word | two words on | three |  
|---|---|---|---|  
| ending → opening | 0.048 | 0.001 | -0.001 |  
| ending → opening, opening of the first word held fixed | 0.042 | 0.000 | -0.001 |  
| opening → opening | 0.009 | 0.004 | 0.001 |  
| opening → opening, ending held fixed | 0.003 | 0.003 | 0.001 |  

- **It is the ending.** The link is gone two words on, and the kind of word adds almost nothing once the ending is known.  
- **The same body with another ending changes the next word.** Of 50 bodies seen at least 15 times with each ending, the next word has more gallows after -y in 47, and more benches after -n, -r, -l in 44:  

| body | next opens with a gallows: after -y / after -n -r -l | with a bench |  
|---|---|---|  
| che 󿐌󿐏󿐆 | 55 % / 27 % | 18 % / 40 % |  
| ch 󿐌󿐏 | 46 % / 23 % | 30 % / 43 % |  
| she 󿐊󿐏󿐆 | 61 % / 46 % | 16 % / 30 % |  
| qoke 󿐝󿐔󿐢󿐆 | 51 % / 35 % | 26 % / 46 % |  
| qok 󿐝󿐔󿐢 | 28 % / 25 % | 34 % / 48 % |  
| ok 󿐔󿐢 | 34 % / 29 % | 36 % / 40 % |  

- It is weak where the body is only a gallows with its mark (qok 󿐝󿐔󿐢, ok 󿐔󿐢, ot 󿐔󿐣 38 / 37 %), and strong after e 󿐆 and ch 󿐌󿐏.  
- For any reading: the link belongs to the writing or the sound at the join, not to the values or meanings of the words. A number code book, or any word-for-word code, needs a second rule on top. A word stem should be read without the ending as well as without the front mark.  
- Still open: the direction. The ending may pick the next opening, or the writer may already know the next word and choose the ending to suit it. For the front mark the word before decides (facts.md → "The prefix follows the ending before it"); a stem's first sign is harder to see as a free choice, so there the ending may be the part that gives way.  
- The main session tested it (probes/ending_choice.py, joining_form; spelled_numbers.md → "The ending looks ahead"): the choice of -y against -n/-r/-l goes with the next opening (+0.012 bits), hardly with the word before or the place in the line. **But the effect is small:** see the next section.  

## ★ The ending is not just a joining form: the next word explains 1-3 % of it  
Probe: probes/body_stock.py + .out. If front mark and ending were only spelling, the value of a word would sit in its body. What is left then?  

| text | different words | words that make half the text | top 10 | bits per word |  
|---|---|---|---|---|  
| Voynich, whole words | 20 % | 140 | 13 % | 10.2 |  
| without the front mark | 16 % | 69 | 16 % | 9.4 |  
| without the ending | 13 % | 31 | 34 % | 8.4 |  
| body only | 11 % | 15 | 45 % | 7.5 |  
| Latin prose | 27 % | 399 | 12 % | 11.2 |  
| numbers 1-9,999, small ones commoner | 18 % | 93 | 26 % | 9.6 |  
| numbers 1-9,999, evenly drawn | 31 % | 2,985 | 0 % | 13.0 |  

(35,044 Voynich words, 30,880 of the other texts.)  

- **The choice of ending, once the body is known, holds 1.81 bits; the next opening explains 0.025 of them (1.4 %).** For -y against -n/-r/-l alone it is 0.012 of 0.50 bits, about 2.5 %. The link is real, but nearly all of the choice has another reason. So the ending most likely carries content (or grammar), and dropping it everywhere is wrong.  
- By eye: the commonest bodies are k 󿐢, nothing at all, d 󿐉, t 󿐣, che 󿐌󿐏󿐆, ch 󿐌󿐏, kee 󿐢󿐆󿐆, she 󿐊󿐏󿐆. Fifteen of them make half the text. That is too poor for the words of a prose text, and poorer than small numbers.  
- Taking front mark and ending off does not remove the link across the space: 0.18 → 0.08 bits (Latin 0.04). So it is not only in the endings.  
- For the number idea: whole words, or words without the front mark, come nearest to a stock of numbers (69-140 words for half the text against 93); the body alone does not. But the Voynich lacks the steep top (13-16 % against 26 %).  
- For the user's question about the few endings: a small set of endings that carries almost 2 bits per word looks like a **second small sign choice in every word** (a second digit, vowel, case …), not like decoration.  
- Caveat: the list of endings is ours (-aiin, -ain, -al, -ar, -am, -ol, -or, -dy, -y); another cut moves the numbers.  

## ★ The zodiac labels change between Cancer and Leo, the ring text beside them does not  
Probe: probes/zodiac_drift.py + .out. The main session saw the endings change after f72r3 (spelled_numbers.md → "Endings along the lists, by eye"). It is more than the ending: the whole label moves from a 󿐐 to e 󿐆.  

| page | labels with a | labels with e | labels in -ar -al -am -aiin -ain | ring text with a / with e |  
|---|---|---|---|---|  
| f70v2 Pisces | 71 % | 9 % | 51 % | 53 / 48 % |  
| f70v1 Aries | 72 % | 24 % | 40 % | 39 / 56 % |  
| f71r Aries | 71 % | 47 % | 35 % | 32 / 53 % |  
| f71v Taurus | 91 % | 0 % | 55 % | 49 / 47 % |  
| f72r1 Taurus | 83 % | 9 % | 43 % | 52 / 43 % |  
| f72r2 Gemini | 90 % | 13 % | 45 % | 52 / 37 % |  
| f72r3 Cancer | 73 % | 24 % | 54 % | 30 / 62 % |  
| **f72v3 Leo** | 50 % | 44 % | 21 % | 25 / 71 % |  
| f72v2 Virgo | 45 % | 71 % | 26 % | 40 / 56 % |  
| f72v1 Libra | 20 % | 60 % | 7 % | 61 / 38 % |  
| f73r Scorpio | 33 % | 67 % | 20 % | 52 / 64 % |  
| f73v Sagittarius | 26 % | 68 % | 16 % | 37 / 47 % |  

- By eye, before: otal 󿐔󿐣󿐐󿐚, otar 󿐔󿐣󿐐󿐃, okalar 󿐔󿐢󿐐󿐚󿐐󿐃, okaram 󿐔󿐢󿐐󿐃󿐐󿐄, otalaiin 󿐔󿐣󿐐󿐚󿐐󿐀󿐀󿐁. After: okeody 󿐔󿐢󿐆󿐔󿐉󿐗, oteody 󿐔󿐣󿐆󿐔󿐉󿐗, ykeedy 󿐗󿐢󿐆󿐆󿐉󿐗, okeey 󿐔󿐢󿐆󿐆󿐗, oeeoly 󿐔󿐆󿐆󿐔󿐚󿐗. So the bodies are not alike on both sides.  
- **Only the labels change.** The ring text on the same pages goes up and down without a step. So it is not simply the hand, the ink or the "language" of the page. The transcription gives hand 4 for all twelve pages; Davis's own folio table was not found on the web.  
- The first group is not quite even: f71r (17 labels) already has e in 47 %.  
- **Candidate for the meaning: the two halves of the zodiac.** Ptolemy, Tetrabiblos I 17: "the semicircle from Leo to Capricorn to be solar and that from Aquarius to Cancer to be lunar" ([Robbins' translation](https://astrolibrary.org/library/tetrabiblos/tetrabiblos-19/), read as a search excerpt). The change falls exactly on that border. If so, the a-labels would be lunar and the e-labels solar.  
- Other explanations: summer turns there (Cancer/Leo, the solstice months); the scribe turned the big fold-out over at that very point (f72r3 → f72v3) and may have worked from another source or on another day; or the labels simply drift.  
- Caveats: one border on twelve pages can fall on a known one by luck, about 1 in 11. Capricorn and Aquarius, which would test the other border, are on the lost leaf.  
- **The drawings do not change there.** The main session sees the change of the figures at f71v → f72r1 (clothed in tubs → naked). By eye on the page images (small size, f71v to f72v2): on f72r1 the inner circle still has tubs, the outer one not; from f72r2 on no tubs; between Cancer and Leo nothing stands out.  
- **Other label lists are not split into a-lists and e-lists** (main session, spelled_numbers.md → "The a/e break in the zodiac labels"): most lean to a, only the late zodiac leans to e.  

**Are the star labels of f68r the "other half"? No, they are a third kind.** (probes/zodiac_drift.py, star_labels)  

| labels | words | with a | with e | with ch or sh | in -y |  
|---|---|---|---|---|---|  
| stars f68r1-3 | 70 | 27 % | 33 % | 47 % | 49 % |  
| early zodiac | 194 | 78 % | 17 % | 18 % | 36 % |  
| late zodiac | 156 | 35 % | 62 % | 17 % | 58 % |  
| plants, jars, baths | 641 | 46 % | 20 % | 21 % | 39 % |  

- The star labels have few a and few e; they are rich in ch 󿐌󿐏, sh 󿐊󿐏 and o 󿐔: okchor 󿐔󿐢󿐌󿐏󿐔󿐃, dchol 󿐉󿐌󿐏󿐔󿐚, ochory 󿐔󿐌󿐏󿐔󿐃󿐗.  
- Of their 22 longer labels with e, 6.0 have a near match (one sign off) among the late zodiac labels, 3.4 among as many early ones. By eye these are otcheody 󿐔󿐣󿐌󿐏󿐆󿐔󿐉󿐗 (the same on both), okeeeody 󿐔󿐢󿐆󿐆󿐆󿐔󿐉󿐗 ~ okeeody 󿐔󿐢󿐆󿐆󿐔󿐉󿐗, dcheoldy 󿐉󿐌󿐏󿐆󿐔󿐚󿐉󿐗 ~ cheoldy 󿐌󿐏󿐆󿐔󿐚󿐉󿐗, ofcheody 󿐔󿐠󿐌󿐏󿐆󿐔󿐉󿐗 ~ otcheody 󿐔󿐣󿐌󿐏󿐆󿐔󿐉󿐗. A small lean, too few to build on.  
- So the solar/lunar idea gets no support from the stars. It stays a candidate resting on the one border.  

**The mixed page, Leo f72v3, read in ring order by eye** (transcription order, clock positions from ZL): does a run of a-labels hand over to a run of e-labels?  
- Outer circle from 10:00: ocham 󿐔󿐌󿐏󿐐󿐄, orchey, okam 󿐔󿐢󿐐󿐄, okey, otcheody, okyeeshy, …ofaiin, okaly 󿐔󿐢󿐐󿐚󿐗, otoly, ofalals 󿐔󿐠󿐐󿐚󿐐󿐚󿐊, sheeos, daiin chepy, oteey deeal, chealpy, okeeol, okaly 󿐔󿐢󿐐󿐚󿐗, okaldy 󿐔󿐢󿐐󿐚󿐉󿐗, okeolyd.  
- Inner circle from 10:30: choleey, oky, chcthhy, laly 󿐚󿐐󿐚󿐗, oeedy, odairan 󿐔󿐉󿐐󿐀󿐃󿐐󿐁, okary 󿐔󿐢󿐐󿐃󿐗, oeesaiin, oteesed, opal 󿐔󿐡󿐐󿐚, otaly 󿐔󿐣󿐐󿐚󿐗, otaly 󿐔󿐣󿐐󿐚󿐗 yty.  
- **No hand-over point: a and e take turns** in the outer circle; the inner one leans to a towards its end. So nothing here looks like a count that crosses a border at one figure. It looks more like two word stocks mixed on this page.  
- The main session's count test agrees (probes/degree_pages.py): spelled-out degrees 1-360 add pieces when they cross a hundred, but do not make one letter give way to another.  

**Do the labels take their words from the ring text of their own half? No.** (probes/zodiac_drift.py, labels_in_ring_text; labels of 4+ signs, equal amounts of ring text)  

| labels | same word in early / late ring text | at most one sign off, early / late |  
|---|---|---|  
| early (Pisces to Cancer) | 21 / 18 % | 48 / 52 % |  
| late (Leo to Sagittarius) | 22 / 18 % | 71 / 69 % |  

- Both halves of the ring text serve equally well, so the ring text is one stock throughout.  
- **The early labels are the odd ones.** The late labels look like ordinary ring text (okeey 󿐔󿐢󿐆󿐆󿐗, okeody 󿐔󿐢󿐆󿐔󿐉󿐗, oteody 󿐔󿐣󿐆󿐔󿐉󿐗, otedy 󿐔󿐣󿐆󿐉󿐗); half of the early ones have nothing close to them there (okaram 󿐔󿐢󿐐󿐃󿐐󿐄, otaraldy 󿐔󿐣󿐐󿐃󿐐󿐚󿐉󿐗, okaldal 󿐔󿐢󿐐󿐚󿐉󿐐󿐚). So the question is less "why e from Leo on" than "why a up to Cancer".  

**Are the early labels written like other labels, and the late ones like running text? No.** (label_or_text; near match among 517 words of each kind)  

| near match among | early labels | late labels |  
|---|---|---|  
| plant, jar and bath labels | 55 % | 66 % |  
| zodiac ring text | 55 % | 77 % |  
| running text | 40 % | 64 % |  

- The late labels are common word shapes and find a match everywhere, most of all in the ring text.  
- The early labels are rarer shapes. They stand nearer to other labels than to running text (55 against 40 %), but no nearer than to the ring text. Even the other labels match the late list better (66 against 55 %), so there is no shared "label language" (main session's objection, accepted). The early list is a stock of its own. Special names are one possible reason; that is not shown.  
- Shared by both sessions: one stock of words runs through all the ring text; only the label lists pick another part of it after Cancer.  

## f116v "vntzifer": vermin or "decipher"?  

- The user's idea: vntzifer = entziffer, so the page would explain how to decipher the script, with the Latin spell as an example.  
- For vermin: "untzifer" is an attested spelling of Ungeziefer, in the Kuchenmeisterei of 1497; "untziber" is 15th century; "unzifer" is also used for parasites inside the body, which suits "leber innen". https://www.dwds.de/wb/dwb/ungeziefer · https://www.dwds.de/wb/etymwb/Ungeziefer  
- Against decipher: the verb "entziffern" is first attested in 1673, and for reading coded text only in 1750. https://www.dwds.de/wb/dwb2/entziffern  
- Left open: the noun "Ziffer" is in German from about 1400; its secret-writing sense is attested by 1577. https://www.dwds.de/wb/dwb/ziffer  
- "so nim" (then take) is the usual wording of a recipe. The letters of vntzifer are themselves disputed (putrifer, k..pfer, and others).  
- Still useful: the last line sets two Voynich words (aror/oror sheey) directly before German ones. Candidate only: they name the thing the German recipe is about.  

## The magic books and charms against our circles (U asked, 2026-12-26)  

Read: Olsan 1992, the prison charm collection, Juratus and Raziel in the passages on circles, letters and counts (not cover to cover); the two blogs through a page summary.  

**Fits the f57v ring**  
- Four quarters: Raziel says the four letters of God's name are likened to the 4 parts of the world, 4 elements, 4 complexions and 4 natures of beasts. (C) Candidate for why one row stands four times around four figures. The four-part world is common everywhere, so this is weak. https://www.esotericarchives.com/raziel/raziel.htm  
- Drawing: the Seal of God in Juratus has single letters at equal distance between two circles, starting right of a cross at the top, which is called the south. South at the top is one of our two readings of f57v. https://www.esotericarchives.com/juratus/juratus.htm  
- Letters as powers: Raziel gives each of 22 letters a number and an effect (5 honour, 7 riches, 17 health). A row of letters can be a list to look things up in, not a text.  
- Not meant to be spoken: Olsan notes charms made only of signs or letters. One bleeding charm (Sloane 122, f. 48) lays "caractas" on the patient. https://journal.oraltradition.org/wp-content/uploads/files/articles/7i/9_olsan.pdf  

**Does not fit**  
- No list of 17 letters found in any of them. Raziel insists on 22 "and no more"; the Juratus ring also uses 22 different letters.  
- The Juratus ring has 72 places and does not repeat by quarters; f57v has 68 and does.  
- "In annulo" in the prison charm (Cpg 229) is a finger ring, not a drawn circle.  
- pax nax vax, max max pax and the f116v spell carry no number and no circle. The number 17 appears only as an item in long numbered lists.  
- f67v1 (17 rays, 12 rim labels): nothing on 17 rays. Juratus lists angels for the 12 months, which could suit 12 labels; not compared.  

**Result:** they support the kind of object (a circle of powerful letters in four parts), not our number values. Isidore's 17 letters stay the only source for the count.  

## Two consonant series  
- No cipher found in which one series takes vowel marks and the other does not.  
- Cham's Curve-Line System explains half: 󿐃 r and 󿐚 l are built on a line, so the curve 󿐆 e should not follow. 󿐉 d and 󿐊 s are curve signs, so their missing 󿐆 e is not explained by shape.  
- **Inference:** r and l close a unit rather than open one, hence mostly bare.  

## Bavarian target texts  
- Konrad von Megenberg, Buch der Natur (14th c.), Pfeiffer 1861: about 320,000 words of OCR with errors, editor's introduction and notes included, spelling normalised. Downloaded and checked: https://archive.org/download/b24880681/b24880681_djvu.txt  
- Reference Corpus of Middle High German, cleaner but older, contents not checked: Bartholomäus, Munich Cgm 92, soon after 1250 https://www.deutschestextarchiv.de/rem/?d=M302-G1.xml ; Innsbruck Arzneibuch, 12th c. https://www.deutschestextarchiv.de/rem/?d=M016-N1.xml  

## Open  
- The vowel ciphers in 15th-c. South German use: **found**. Munich Cgm 811, Jakob Kebicz of Wemding (secondary sources: second quarter of the century, or before 1450): each vowel is a p with one to five cross-strokes, in an invisibility charm. Munich Cgm 734 (late 15th c.): gunner's recipes in bfk. The readings are by an AI and unreviewed by people; the Cgm 811 key was explained by Keinz in 1891.  
- Fontana's letter wheels: how many letters? The order is reported as the normal alphabet. Next source: the edition by Kranz & Oberschelp 2009.  
- Isidore's 17 Latin and 17 Greek letters side by side or in a circle: not found in the first searches.  
- Nulls that depend on the letter before: no medieval example in a first search. Joining groups across the space: yes, Milan 1466 (above).  
- Mark Knowles, "Before the Battle of Aquila", on the 1424 Milanese cipher: not read yet.  

## Sources  
- Nievergelt, introduction on gloss ciphers (author taken from a search summary, not from the sample itself): https://media.dav-medien.de/sample/9783777626406_p.pdf  
- Isidore, Etymologiae I: https://penelope.uchicago.edu/Thayer/L/Roman/Texts/Isidore/1*.html  
- Zagni, Le scritture tachigrafiche e segrete (2003): https://www.storiapatriagenova.it/Docs/Biblioteca_Digitale/SB/396b22c37e8bbc6c44c30828fc127900/Estratti/00c9e715838651417ac2dcf27e5e4b17.pdf  
- Costamagna, Il segno vocalico soprascritto nella tachigrafia notarile italiana (1990): https://www.anai.org/wp-content/uploads/2023/02/ANAI-Archivi-per-la-Storia_03_02.pdf  
- Tomokiyo, Italian Cryptography: https://cryptiana.web.fc2.com/code/italian.htm ; post of 2026-11-20: http://cryptiana.blogspot.com/  
- Bianco key, sign count: https://fofr.ai/bianco-1466-cipher (from a search summary)  
- Cham, Curve-Line System (2014): https://briancham1994.com/2014/12/17/curve-line-system/  
- CoReMA, Cooking Recipes of the Middle Ages (CC BY 4.0): https://gams.uni-graz.at/context:corema  
- Six coded passages, Cgm 734 and 811: https://github.com/dbourdeau/cyphersolver/issues/3457  
- Neal on Fontana: http://philipneal.net/voynichsources/fontana_cipher_manuscripts/  
- Alberti cipher: https://en.wikipedia.org/wiki/Alberti_cipher  
- Timm, self-citation generator and graphs (MIT): https://github.com/TorstenTimm/SelfCitationTextgenerator ; paper of 2014: https://arxiv.org/abs/1407.6639  
- Somogyi, Caratteristiche strutturali di cifrari monoalfabetici italiani (2016): https://www.epa.oszk.hu/05200/05289/00028/pdf/EPA05289_verbum_2016_1-2_195-217.pdf  
- Medievalia 28.1 (2025) on secret writing in the 16th century: https://ddd.uab.cat/pub/medievalia/medievalia_a2025v28n1/medievalia_a2025v28n1p47.pdf  
- Hogendijk's review of Kranz & Oberschelp: https://research-portal.uu.nl/en/publications/book-review-h-kranz-w-oberschelp-mechanisches-memorieren-und-chif/  
- Crupi, Volvelles of knowledge (2019): https://iris.uniroma1.it/retrieve/e3835321-1611-15e8-e053-a505fe0a3de9/Crupi_Volvelles-of-knowledge_2019.pdf  
- Beck, Reading Runes in Late Medieval Manuscripts (2021, CC BY): https://www.diva-portal.org/smash/get/diva2:1540878/FULLTEXT01.pdf  
- Hayden, Cryptography and the alphabet in the Book of Ádhamh Ó Cianáin (2016): https://mural.maynoothuniversity.ie/id/eprint/17550/1/02hayden%20Final%20Offprint.pdf  
- Voynich Portal, An Enciphered Herbal (2020): https://voynichportal.com/tag/schoenberg-ljs-419/ ; Penn's scans, public domain: https://openn.library.upenn.edu/Data/0001/html/ljs419.html  
- Text over Time: The Written Word in English Charms before 1350 (Sloane 475): https://ojs.folklore.ee/incantatio/article/download/70/110/175  
- Clm 276 and 641, images and names of the runes: http://old.no/runes/manuscript/munich/ ; date: https://www.runesdb.de/find/9600  
- Prague XXIII.F.129: https://handschriftencensus.de/21308  
- Macer Floridus, De viribus herbarum: https://la.wikisource.org/wiki/De_viribus_herbarum  
- Circa instans, wording of the entries: https://dialnet.unirioja.es/descarga/articulo/2874466.pdf  
- Heidelberg, Cpg 182–303: http://archiv.ub.uni-heidelberg.de/volltextserver/8469/1/codpalgerm_bd2.pdf  
- Bischoff, Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters (MIÖG 62, 1954): http://www.mgh-bibliothek.de/dokumente/b/b023446.pdf (read by OCR, key passages checked on the page images)  
- Ivanov 2018, vowel ciphers in recipes: https://tronsky.iling.spb.ru/static/tronsky2018_01.pdf  
- Cpg 597: https://handschriftencensus.de/10300 ; images https://digi.ub.uni-heidelberg.de/diglit/cpg597 ; Lang 2024 https://sarahalang.com/assets/pdf/publ/slang2024-histocrypt.pdf ; AI reading https://cyphersolver.com/heidelberg597.html  
- Kemly's Zürich C 101 on e-codices (from a search summary): https://www.e-codices.ch/en/search/?iCurrentPage=1&sQueryString=&sSearchField=fullText&sSortField=score&aSelectedFacets%5Bdecoration_facet%5D%5B%5D=schematic  
- Ars notoria, Latin and English of 1657: https://www.esotericarchives.com/notoria/notoria.htm ; Liber Juratus: https://www.esotericarchives.com/juratus/juratus.htm  
- Castle, manuscripts of the Ars notoria: https://www.matthiascastle.com/post/where-are-the-original-latin-texts-of-the-ars-notoria-tradition  
- Semiphoras, manuscripts: https://en.wikipedia.org/wiki/Semiphoras_and_Schemhamphorash  
- Lull's table: https://zoboko.com/text/vgrm8656/doctor-illuminatus-a-ramon-llull-reader/34 ; Cusanus and Lull: https://shs.cairn.info/revue-archives-d-histoire-doctrinale-et-litteraire-du-moyen-age-2017-1-page-91?lang=en (both from search summaries)  
- Kemly's charm: https://voynichportal.com/2016/01/04/voynich-folio-116v-a-charming-discovery/ (postscript of 2018)  
- Mohlberg on Zürich C 101: https://www.e-codices.unifr.ch/de/description/zbz/C0101/  
- GregoBase corpus 0.4 (CC0): https://github.com/bacor/gregobasecorpus  
- Notes as cipher: https://ericsams.org/index.php/on-cryptography/333-musical-cryptography ; https://en.wikipedia.org/wiki/Music_cipher ; tablature: https://en.wikipedia.org/wiki/Keyboard_tablature  
- Tironian notes and Trithemius: M. Gamer, Writing the History of the Tironian Notes in the Sixteenth Century: https://www.zora.uzh.ch/server/api/core/bitstreams/2571fef4-0090-49cf-a06a-6bed7f3cb24c/content (read in part)  
- Ars notaria: J. Haines, Did John of Tilbury write an Ars notaria?: https://www.persee.fr/doc/scrip_0036-9772_2008_num_62_1_3985 (first page only)  
- Empty signs in 16th-c. ciphers: Benavent: https://revistes.uab.cat/medievalia/article/download/v28-n1-benavent/pdf-es/3223 (search summary)  
- Sillibicare: https://sites.nd.edu/manuscript-studies/tag/nuns/ ; hyphens in the Fribourg antiphonary: https://scholarlypublications.universiteitleiden.nl/access/item:2892883/view (search summaries)  
- Four short ciphers: https://github.com/dbourdeau/cyphersolver/issues/3486  
- Currier 1976: https://voynich.nu/extra/img/curr_main.pdf  
- Smith & Ponzi, Glyph combinations across word breaks: https://agnosticvoynich.wordpress.com/wp-content/uploads/2019/06/glyph-combinations-across-word-breaks-in-the-voynich-manuscript-preprint.pdf  
- A Glyph Is Not a Letter…: https://arxiv.org/pdf/2608.17096 ; FAKTA: https://voynich.rfox.eu/site/d/docs/FAKTA.html  
- Notker's law: Lahiri & Kraehenmann: https://www.ling-phil.ox.ac.uk/files/notkers_anlautgesetz1.pdf (read in part); examples: https://www.bubenhofer.com/rechtschreibung/strang101000.html (search summary); text: https://www.tha.de/~harsch/germanica/Chronologie/10Jh/Notker/not_boet.html  
- Irish in Vienna: https://elim.univie.ac.at/en/schedule/vienna/schottenstift/index.htm ; https://en.wikipedia.org/wiki/Scots_Monastery,_Regensburg (search summaries)  
- Láng et al. 2024, Cipher key instructions in early modern Europe, Cryptologia: https://doi.org/10.1080/01611194.2024.2396800 (open copy: https://uu.diva-portal.org/smash/get/diva2:1997149/FULLTEXT01.pdf)  
- Alberti, De componendis cifris, Latin text with variants: http://www.apprendre-en-ligne.net/crypto/alberti/decifris.pdf  
