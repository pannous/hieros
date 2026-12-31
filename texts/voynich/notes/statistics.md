# Statistics of signs and words (already measured, do not count again)  
Summary: facts.md; Chinese: chinese_facts.md; cipher: cipher_facts.md  

How much a word tells about the next one (above chance inside the page, `probes/free_spellings.py`): Voynich A 0.05 bits, B 0.11; after the best merging of signs 0.15 and 0.27. Latin syllables 1.0, Bavarian syllables 0.8, Latin whole words 0.16, Bavarian whole words 0.44.  

## Script and text  
- left to right; ~170,000 glyphs; 37,919 word tokens, 8,114 types (EVA counts vary with transcription)  
- core inventory ~20–25 glyphs + a few dozen rare ones, many hapax  
- four gallows f p k t (+ pedestalled cfh cph ckh cth), ascending above the line  
- word length almost always 2–10 glyphs; binomial-like length distribution  
- Zipf's law holds; ~10 bits per word; second-order conditional entropy h2 ≈ 2 (natural languages 3–4)  
- words repeat up to 5× in a row! ~1,000 labels, rarely repeated, sometimes repeated over different topics, rarely found near their own label in the running text  
- no obvious punctuation  
- strong positional rules (this corpus, probes/ring_sign_profile.py):  
  EVA q 99% word-initial; y 87% final; m 95% final; r 75% final; l 54% final; k t 84–88% medial; c never final  
- line is a unit (Currier 1976): line-initial/-final glyph counts differ from mid-line; S/Z-initial words ~0.1× expected at line start; one glyph (m) 85% line-final; no repeated phrase runs across a line break; first word of a line ~1 glyph longer (Vogt 2012)  
- first signs of neighbouring lines (probes/down_the_page.py avoid; first lines of paragraphs left out, chance keeps the avoidance of equal signs): qo over ch 56 (24), qo over sh 50 (25), o over qo 126 (73), d over qo 122 (81); qo over t 7 (24), y over qo 35 (62), s over ch 1 (12); 0.085 bits for different signs, gone two lines on  
- line-final m/g is a line-wrap effect in language B: 22.2% of B lines that continue the paragraph end in m/g vs 8.4% of paragraph-final lines (ZL 3b, 479 paragraph ends; Bouchard Round 7, matched panels: 24.6% vs 8.4%)  
- within a line, a word after -n starts with o/qo 36.4% of the time, after -l 27.0% (our corpus; Bouchard Round 7: same sign on all 13 comparable sheets)  
- unreliable space before a-: a lone s 󿐊 / r 󿐃 is mostly the detached first sign of the next word. Recipes: lone s → i-run word 19/34 = 56 %, lone r 19/40 = 48 % (average 20 %; 0 of 1000 paragraph shuffles reach it; herbal s 28 % vs 16 %, p < 0.001). saiin / raiin stand as one word 37× / 41× vs split "s aiin" 12× / "r aiin" 13×; after lone s/r the next word starts with a 62–65 % (all words 9 %); after -r words (or, ar) 47–55 % (probes/recipe_weights.py --units, 2026-12-25)  
- soft and hard word ends: of adjacent pairs whose joined form also occurs as one word, after -r/-s/-l/-o 40–56 % before a-/k-/d-/l- (o|r 57 %, s|a 47 %, o|l 46 %, r|a 43 %, l|k 42 %), after -y/-n only 7–12 % (y|k 12 %, n|y 7 %). Commonest: s aiin 58× apart vs saiin 122×, or aiin 54× vs oraiin 31×, ol shedy 24× vs olshedy 22×. Cutting the text only after -y/-n/-m gives units of mean 7.9 signs, 10,122 types vs 10,505 (words shuffled first) and 11,591 (random cuts) (probes/space_reliability.py, 2026-12-25)  
- across a line break the -y → qo- word coupling (Z = +344 within line) vanishes (Z = +0.07) (arXiv 2612.17262)  
- trigram repetition 1.2% vs 23% in a genre-matched medieval herbal (anomaly audit)  
- a bigram chain on the vocabulary regenerates 28.8% of word types vs 3.5–6.6% for matched natural languages (anomaly audit)  

## Word and glyph statistics verified on our transcription (probes/voynich_corpus.py)  
- totals: daiin 848, ol 559, chedy 508, aiin 500, or 396, qokeedy 307, qokedy 276, qokaiin 266, dain 216, otedy 163, okedy 119, ain 118  
- daiin thins out from A to B: herbal A 1 word in 21, pharma A 1 in 27, herbal B 1 in 47, bio B 1 in 85, stars B 1 in 91 (Zandbergen)  
- A against B, running words in common (probes/a_to_b.py, all pages / herbal pages; two halves of A 62.0 %): as written 37.5 / 30.8 %, without q- 38.4 / 31.7 %, without qo- o- y- 40.4 / 34.4 %, -edy read as -y 41.9 / 37.0 %, all without e and q- and with -edy = -y 46.2 / 42.8 % (A-A 69.7 %)  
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

## Gallows variants in v101 (probes/gallows_variants.py)  
- v101 does not split EVA k: 96.6 % is v101 h (k 1.8 %, W 1.0 %); EVA t is 98.2 % v101 k. Nobody has transcribed a k shape distinction; finding one needs measurements on the scans  
- v101 splits the plumed gallows: EVA p = g 57 % / j 41 %, EVA f = f 51 % / u 36 % / w 10 %. The split is positional, not by hand (all hands use both): g is in a line-first word 43 % of the time (j 9 %), f 22 % (u 6 %). An initial/ornamental form against a running form, not evidence of two sounds  

## p words on paragraph-first lines (2026-12-21)  
- 73 % of words with p 󿐡 stand on paragraph-first lines. Of the p-words that open a paragraph, 56 % are p 󿐡 + a common word (pchor 󿐡󿐌󿐏󿐔󿐃 = p + chor 198×, pshol 󿐡󿐊󿐏󿐔󿐚 = p + shol 175×, paiin 󿐡󿐐󿐀󿐀󿐁 = p + aiin 496×); elsewhere 79 %  

## l 󿐚 / r 󿐃 as final letters (syllable_ideas.py D, 2026-12-21)  
- Final l/r minimal pairs (22 with both words ≥ 30×) sit at median 0.37 on a per-pair scale (1 = each word with itself, 0 = with words of the same frequency): mostly different words (ol/or 0.21, sal/sar 0.09, okal/okar 0.25), some interchangeable (chol/chor 1.00, cheol/cheor 1.18, dal/dar 0.90). e/ee pairs by contrast sit at 0.83  
- Which vowel comes before final l/r: after a, r is 57 %; after o, 40 %; after eo, 33 %; after ai, 96 %; after i, 93 %. The common vowels take both marks, so the l/r choice is not set by the vowel. -air/-iir (624 words) are the r-twins of -ain/-iin.  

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

## What each part of a word tells about its page (2026-12-26, probes/joint_only.py + .out)  
Bits beyond the ending before and the rest of the word, less chance; in brackets inside one section and hand.  
| | front mark | first sign of body | rest of body | ending |  
|---|---|---|---|---|  
| Currier A | 0.025 (0.023) | 0.029 (0.028) | 0.019 (0.013) | 0.038 (0.032) |  
| Currier B | 0.053 (0.033) | 0.059 (0.039) | 0.038 (0.033) | 0.095 (0.074) |  

- Latin syllables 0.05–0.07 a part, Bavarian 0.10–0.12; a planted joint sign 0.001–0.003.  
- No part of the word is idle.  

## Do endings follow the subject of the page or a habit? (2026-12-26, probes/subject_or_habit.py + .out)  
Same rest of the word: how much more often the part agrees than in the whole group (same section, hand, language), in percent points, z in brackets.  
| Currier B | halves of one page | front and back of a leaf | two leaves of a sheet |  
|---|---|---|---|  
| front mark | 1.6 (2.6) | -0.1 (-0.3) | 0.8 (2.2) |  
| first sign of body | 2.0 (3.7) | 0.2 (0.4) | 0.6 (1.8) |  
| rest of body | 1.7 (3.4) | 2.0 (5.1) | 0.6 (1.7) |  
| ending | 1.6 (4.4) | 1.5 (4.4) | 0.2 (1.0) |  

- In B the ending agrees between front and back of a leaf as well as inside one page: more like a habit or a longer passage than one page's subject. Front mark and first sign stop at the page.  
- Currier A: too weak to tell (ending 0.5 and -0.4). Herbal A: ending 3.0 (1.8) inside the page, 0.8 (0.7) on the back.  
- By eye, star pages: whole pages lean to -aiin/-ain (f107v, f113v, f111v) or to -eey/-eedy (f103r, f108v, f111r), and qok-, ok- and lk- lean the same way together. Front and back of f111 lean opposite ways. Tested in the next section.  

## Does a whole page prefer -aiin or -eey? (2026-12-26, probes/page_setting.py + .out)  
Currier B, 4,894 words with a tall sign before the ending, 36 % of them with -aiin/-ain, the others with -(e)ey/-(e)edy.  
- Yes, with every stem alike. Same section, same hand: f108v 11 %, f111r 12 %, f107r 69 % -aiin/-ain. On f108v qo- 5:77, o- 7:45, l- 4:14; on f107r qo- 20:9, o- 20:15, l- 11:3. Bath pages 12 % (f84v) to 68 % (f80r, f80v). Herbal hand 2: 0 % (f26r) to 79 % (f50r).  
- How much more often two words with different stems take the same ending than chance (points): same line 8.9, next line 8.3, 2–3 lines 7.0, 4–8 lines 6.7, 9 and more lines 5.4, other side of the leaf 3.4, other pages −0.6. All far beyond chance.  
- A strict page key would give 32 at every distance and nothing on the other side of the leaf. The text leans, the lean fades slowly with distance and goes on over the leaf.  
- Front and back mostly agree (f80 68/68, f108 12/11, f113 59/60, f106 56/60, f114 54/54). Two star leaves turn over: f105 20/68, f111 12/61.  

## The link over the word space: which side gives way? (2026-12-26, probes/link_direction.py + .out)  
Word = front mark (qo, o, y, none) + body + ending. Bits beyond chance (words dealt inside their page):  
| | ending – next front mark | ending – next body | ending – first sign of the next body | front mark – body before |  
|---|---|---|---|---|  
| Currier A | 0.019 | 0.079 | 0.089 | 0.014 |  
| Currier B | 0.086 | 0.134 | 0.147 | 0.062 |  
| B, words two apart | 0.003 | 0.003 | 0.006 | 0.003 |  
| B dealt, front marks chosen by the ending before | 0.074 | 0.002 | 0.000 | 0.018 |  
| B dealt, endings chosen by the front mark after | 0.036 | 0.008 | 0.008 | 0.000 |  

- The link is only between direct neighbours. It is not likeness inside a line.  
- It hangs on the first sign of the next body as well as on qo-/o-. That sign alone holds as much as the whole body.  
- Neither planted rule gives this: not "front mark chosen after the ending" (written forwards), not "ending chosen after the front mark" (written backwards).  
- Sought in B: -r [a] 546 for 167 expected, -s [a] 182 for 27, -l [sh] 273 for 144. Avoided: -y [a] 82 for 521, -y [ch] 386 for 634. r and s before a are also the usual pairs inside words, so some of these spaces may cut one word in two.  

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
- All four edge pairs of two neighbouring words (probes/word_edges.py, millibits above the words dealt inside the line; last→first / first→last / first→first / last→last): Currier A 130 / 2 / 40 / 6, B 239 / 2 / 57 / 9; Latin 23 / 33 / 23 / 50, Bavarian 44 / 51 / 41 / 62, German recipes 111 / 90 / 109 / 101 (lines of 10 words). The languages tie every edge, most of all ending to ending (agreement); the Voynich ties only across the space, and the start of a word knows nothing about the end of the next. With each word reversed the Voynich tie would sit at first→last.  
  - Chinese syllables (西遊記) tie all four edges weakly, none above 43: Min 10 / 15 / 19 / 8, Wu 9 / 14 / 35 / 4, Hakka 9 / 9 / 12 / 10, Cantonese 9 / 15 / 23 / 9, Tang 21 / 25 / 43 / 15. Tibetan syllables 137 / 32 / 51 / 51: a strong joint, but the other edges tied too.  
  - Latin with a shift carried over the space (first letter of a word moved by the last plain letter before) 596 / 2 / 14 / 52; shift by the plain letter before 235 / 6 / 14 / 58; autokey on the cipher letter 649 / −5 / 7 / 111. Every carried shift makes start→next end vanish as in the Voynich, but leaves Latin's ending→ending (agreement) of about 50, which the Voynich lacks (6, 9).  
  - first→first with the last sign of the first word held: A 14, B 28 (from 40, 57); last→last with the next first sign held: A 5, B 6. Languages 52–211 and 107–230. So start→start in the Voynich is mostly passed on through the joint.  
  - Chinese readings with a carried shift (user's choice, probes/word_edges_chinese_shifted.out), shift by the plain letter before: Min 251 / 1 / 8 / 22, Wu 254 / 4 / 19 / 31, Hakka 322 / 1 / 9 / 21, Cantonese 288 / 3 / 13 / 24, Tang 607 / 12 / 34 / 70; only over the space: Min 685 / −6 / 8 / 25, Hakka 780 / −6 / 9 / 22, Cantonese 549 / −1 / 13 / 19. Nearer to Currier B (239 / 2 / 57 / 9) than Latin with the same shift (235 / 6 / 14 / 58): ending→ending 19–31 against Latin's 52–58, but still two to three times the Voynich's, and start→start 8–19 lower than the Voynich's 40–57.  
  - Chinese readings with a front piece (Q, O, Y or none) chosen by the last letter of the word before through a fixed table (probes/word_edges_chinese_marks.out): Min 1628 / −11 / 127 / 8, Wu 1634 / −14 / 112 / 4, Hakka 1490 / −10 / 20 / 10, Cantonese 1733 / −16 / 19 / 8, Tang 1968 / −12 / 77 / 15. Ending→ending stays at the Voynich's level (4–15) and start→start reaches it (19–127), but a fixed rule makes the joint 6–8 times too strong: the Voynich joint is a lean, not a rule. Front piece + shift: ending→ending back to 21–70.  
  - Soft front piece (probes/word_edges_chinese_soft.out), the table followed in 10 / 20 / 30 / 50 % of the words, else free: joint 17–23 / 61–80 / 140–174 / 314–426, start→next end 0–8, ending→ending 4–15 throughout, but start→start only −0–19. At 30–40 % joint, start→next end and ending→ending all sit at the Voynich level; start→start (Voynich 40–57) does not.  
  - The Voynich's own lean planted (probes/word_edges_chinese_fitted.out; Chinese finals matched to Voynich endings by rank, the front piece qo-/o-/y-/other drawn from what the Voynich puts after that ending): Min 77 / 9 / 14 / 8, Wu 77 / 8 / 17 / 4, Hakka 73 / 5 / 8 / 10, Cantonese 68 / 9 / 13 / 9, Tang 81 / 17 / 24 / 15. The front mark alone carries about a third to a half of the Voynich joint; the rest sits in the first sign of the body (ch, k, a …).  
  - Fuzhou Min with its spoken sound changes over the joint (probes/word_edges_chinese_liaison.out): phrases of 1–3 syllables 230 / 6 / 37 / 10, 1–4 307 / 6 / 30 / 10, dictionary readings 14 / 14 / 23 / 10 (theories/fuzhou_first_sounds.md).  
  - Same stem bare or with a sign in front, at the line start and after each ending: probes/word_edges_stems.out.  
  - Which first signs follow which, with the ending of the first word held (probes/word_edges_starts.out; observed, excess over chance from the whole hand's counts, so a line's own habit counts as excess): the same start again, A o- o- 341 +74, d- d- 236 +55, ch- ch- 462 +54, sh- sh- 117 +39, q- q- 139 +37; B o- o- 1237 +150, l- l- 138 +66, a- a- 195 +63, q- q- 834 +48. sh- then q- (A 158 +72, B 728 +263) but ch- then q- below chance in A (146 −36); q- then ch-/sh- (B 726 +100, 403 +56). ch- and sh- avoid each other: A sh- ch- −48, ch- sh- −41; B −81, −82. Also avoided: q- a- (B −89), o- q- (B −57), d- o- (A −30, B −61).  
  - Against the words dealt inside their own line the same start again is gone (probes/sticky_choice.out, O/E at distance 1 / 2 / 3): front mark A 1.02 / 1.01 / 0.99, B 1.00 / 1.01 / 0.99; body onset A 1.01 / 1.09 / 1.05, B 1.01 / 1.13 / 1.03; coda A 1.09 / 1.02 / 1.07, B 1.08 / 1.10 / 1.05. So o- o-, ch- ch-, sh- sh- above is a line's habit (a line keeps one choice), not a pull from the word before; only distance 2 shows the same onset again (the A x A rhythm). Across the line break (last 3 words above, words 2–4 below, against another line of the page): onset A 1.12, B 1.06, coda 1.10, 1.09, front 1.02: the line's habit fades into the next line.  
  - Compared with Chinese rhymes: Chinese syllables (西遊記) at distance 1, same rime 1.03–1.09, same initial 1.01–1.05, same initial with another rime 0.96–1.04 (Min, Wu, Hakka, Cantonese, Tang); Latin avoids both (first letter 0.78, last two letters 0.93). The Voynich at distance 1 (coda 1.08–1.09, onset 1.01) is like Chinese, not like Latin; at distance 2 its onset again (1.09–1.13) is not Chinese (0.92–1.02).  
  - Strongest joints (probes/word_edges_examples.out): -o | r-, -o | l-, -s | a-, -r | a- (3–11 times chance: split words like o r, o l, s aiin, or aiin); then -l | k- (B 3.0x), -y | q- (1.6–1.7x, 3,007 times in B), -n | ch- (B 1.7x). Avoided: -y | a- (B 0.15x), -n | l-, -r | l-, -r | q- (0.28x), -n | q- (0.38x), -l | q- (0.48x).  
- A one-unit-one-letter key fitted on odd pages and judged on even pages (probes/key_fit.py) identifies every disguised calibration text, but for the Voynich no language wins: Latin, Arabic, Hebrew and five Chinese readings lie within 0.25 bits, and the best leaves 1.26 bits unexplained. Simple substitution into any tested language does not fit; the row's profile looks like the alphabetic texts, not like Chinese.  
- Under the Chinese key no two-word Chinese term occurs (主治, 北斗, 太陽 … 0-5 times).  

## Findings 2026-12-23 to 12-25, in short  
- Which signs can be joined (frame test: does the word still choose between the two signs once both neighbours and the kind of page are fixed; probes/gallows_frames.py, partner): f/p no (0.00, one letter in two forms, chosen by the sign before); r/s 0.10 and a/o inside words 0.10 almost only by their neighbours; ee/eee 0.11, final l/r 0.12, e/ee 0.13; ch/sh 0.18, in/iin 0.20 and k/t 0.21 (control) are separate. Caveat: two real letters that rarely meet the same neighbours look the same. in/iin go with the word start (in 51 % after qoka-, 21 % after da-).  
- The prefix is not a free filler (probes/prefix_drop.py): beside the previous ending (0.065 bits) it also depends on its own word. On k/t words with the ending and page fixed: +0.027 bits for k against t, +0.036 for the rest of the word, +0.010 for in/iin. Fits an article that changes form with the next sound.  
- h 󿐏 is always joined (99.7 %), like Isidore's H "pro sola aspiratione … aspiratio putatur esse, non littera" (Etym. I.4.11). Isidore's 17 "legitimae" = A B C D E F G I L M N O P R S T U (18.md). Reading the benches as H in a substitution scored worse (theories/weakened_ideas.md).  
- f/p swap: p→f 14 % vs k→f 7 %, f→p 36 % vs k→p 12 % existing words (probes/gallows_swap.py); on paragraph-first lines the p→f lead vanishes. Long j for i is the medieval model of one letter in two shapes, but i/j depends on position and the sign after, f/p on the sign before.  
- Period ciphers (Alberti, Simonetta, Lavinde) used nulls, syllable and word signs and key-change capitals, none chosen by the previous word's ending (cipher_facts.md).  


## Every sign choice leans by page (2026-12-30, probes/page_habit.py + .out)  
Two random halves of a page's words, each word against its own habit, Currier B: ain/aiin +0.74, qo/o +0.71, k/t +0.71, edy/eody +0.72, l/r +0.60, e/ee +0.59, ey/edy +0.58, ch/sh +0.55, a/o before l, r +0.43. Pages dealt again −0.13 to +0.14; Chinese and Latin pages −0.27 to +0.26. Currier A weaker (0.17 to 0.55). Table: theories/ain_aiin.md.  

## The leaves of a sheet lean alike (2026-12-30, probes/page_habit.py + .out)  
All sign choices together, real sheets against every other pairing of the leaves: stars +0.49 (all pairings −0.09, fewer than 1 in 1,000 of 10,395 as good), baths +0.40 (−0.11, 0.004 of 945). Page against word as the source of each choice, joined spellings and German free-spelling manuscripts: theories/page_habit.md.  

## Rare words that cut into two common ones (2026-12-30, probes/joined_syllables.py + .out)  
Currier B, spellings joined: 745 of 1,870 rare words (40 %; made-up words 25 %; Chinese with one pair in ten words 74 to 95 %). Share of all words that are such pairs: last of a line 9.4 %, first 6.2 %, inside 2.8 %. A common word with one sign in front: 25 % of the rest (made-up 13 %). theories/joined_syllables.md.  

## Order of the sheets and starts of the bath labels (2026-12-30)  
- Way through the leans of the sheets (probes/page_habit.py): stars 19.6 against 24.1 stirred (none of 300), baths 17.6 against 19.3 (0.02). Table along the way: theories/original_order.md.  
- 110 bath labels (probes/bath_label_places.py): d- at water 18 of 21, 0.03 as the best of 18 starts inside the pages.  

## First signs of labels, and one line through the book (2026-12-30)  
- o- on labels: women of the baths 79 %, zodiac 77 %, stars and rosettes 64 %, plants 53 %, jars 52 %, bath water 50 %; d- 5, 1, 9, 12, 11, 12, 31 % (probes/bath_label_places.py).  
- Leans of sheets and parts (probes/page_habit.py): distance 103/116 to 79/80 0.78; joint kept in 92 of 100 redraws. theories/original_order.md.  

## al, ar, ol, or as separate words (2026-12-30, probes/gallows_frames.py --words)  
Per 1,000 words all four together: baths 50.9, stars 42.7, other B 56.7, Currier A 25.7. a/o goes with the sign before (2.4 and 4.1 times the chance spread), l/r with the sign after (6.4 and 5.6), not the other way round. Tables: theories/small_word_al_ol.md.  
- ol written qol: after -y 43 % (stars), 57 % (baths), after other signs 4 and 8 %; same rhythm as ok-, ot- words (64, 78 against 30, 35 %).  

## Small words side by side; chckhy words by sheet (2026-12-31)  
- al ar ol or next to each other, against stirred lines: baths 1.05, stars 1.68, other B 1.11, A 1.11; 之 而 也 者 0.17 (黃帝內經), 0.13 (傷寒論). theories/small_word_al_ol.md.  
- chckhy words per 1,000 along the star order 103/116 to 104/115: 37, 23, 11, 8, 2, 6; baths 20 to 38. Frame shey + qokain + chckhy: theories/original_order.md.  
- ol, or close 1 of 476 paragraphs (12 expected), 而 0, 也 twelve times chance. theories/small_word_al_ol.md.  
- chckhy words fall into the lines by chance; before them -ain words 2.7 to 3.7 times chance. theories/original_order.md.  
- Same word family on both sides, ol and or against other words: baths 9.6 / 8.6 %, stars 5.0 / 5.3 %, other B 3.1 / 3.9 %. theories/small_word_al_ol.md.  
- Bath words by star page and by section: theories/original_order.md.  
- olk- and lk- words together per 1,000: baths 23 to 46, stars 27 to 54; olk- alone 16 to 39 and 5 to 19. First sounds before -edy against Chinese rhymes: theories/ang_gap.md.  

## f57v rings against the f66r column (2026-12-31, probes/ring_column.py + .out)  
- Column: 34 single signs (step 68 px), 15 words (160 px), 32 text lines (75 px).  
- Exact shared words 21.1 bits, 81 of 3,380 equal samples of other pages as good; without saly 󿐊󿐐󿐚󿐗 1,311, without saiin 󿐊󿐐󿐀󿐀󿐁 200. One sign off: 1,327 of 3,380.  
- saly 󿐊󿐐󿐚󿐗 5 times in the book: f57v, f66r, f73v, f80v, f116r. dairal 󿐉󿐐󿐀󿐃󿐐󿐚 on 9 pages.  
- Single signs outside f57v 1,319: f66r 35, f49v 33, Rosettes 28, f76r 26, f116r 25. x alone 4 (f66r 3), @172 1 (f66r).  
- Details: theories/f57v_f66r_link.md.  
- f49v column: 26 signs on 26 text lines, three rounds opening o r y c @140; f66r column in f49v order 2 steps, chance 2.4.  

## Loops in the running text and the labels (2026-12-31, probes/weight_ring.py loops → weight_ring_loops.out)  
Searched: the first and the last signs of the lines on every page, of the words in every line, of the labels; any period from 3 to 17, against the same row stirred. The two known loops (f57v, f49v) are found.  
- (C) No new loop of several signs. Rows below 1 % chance: 21 of 2,659, about 27 expected.  
- (C) **f78v 󿐝󿐔- every third line.** The text lines 5, 8, 11, 14, 17, 20, 23, 26 open with qo- 󿐝󿐔, eight lines running, straight over the paragraph break before line 20. Of the page's 32 lines only line 3 does so besides. ZL and v101 agree. Openings: qor, qokedy, qol, qolkeshdy, qol, qofcheol, qol, qokaiin.  
- (C) **f76r goes the same way:** text lines 16, 19, 22, 25, 28, 31 (every third), before that 4, 6, 8, 10, 12 (every second). Counted without the single margin signs.  
- (C) By chance, qo- lines dealt again on every page, never two running where the page has none: a run as long as on f78v somewhere in the book 3.8 %, a second page as long as f76r 4.6 %.  
- (C) Every second line is common elsewhere (f83v, f84v, f77r), as neighbouring lines avoid the same opening.  
- (U) A rhythm of three, or only the known wish to change the opening on pages where a third of the lines have qo-. Both pages are in the same hand and quire (hand 2, quire 13).  

### What others say about it (web search 2026-12-31)  
- (C) No source found that names the every-third-line qo- 󿐝󿐔 of f78v or f76r. The search was short, and forum replies need a login.  
- **Closest: line openings depend on the line above** (tavie 2024, https://www.voynich.ninja/thread-4343.html). In the baths q under q is avoided, ch or sh under q and q under d are liked. tavie asks: a wish not to repeat, a rule system, fillers without meaning, or no meaning at all? A repeat count (https://github.com/coforfe/voynich-decipherment-tests) finds the link too, no rhyme, no hidden counter, no such link in verse; it says the link breaks at each paragraph. Our run on f78v goes across one.  
- Repeated strings of openings down the margin (https://www.voynich.ninja/thread-4939.html): self-copying (Rafal, after Timm), an acrostic (Rafal), or luck because few signs open lines (oshfdk, Stolfi).  
- Acrostic group on f84v, f82v, f79v, f78v, only listed as "observed" (https://thevoynich.org/resources/tools/substrate/static/folio-f78v.html).  
- Wild ideas about the page, none about its lines: ḍākinīs making medicine for the seven Medicine Buddhas (https://historymedieval.com/why-folio-78v-changes-everything-about-the-voynich-manuscript/), pools of a second birth in a Cappadocian monastery (https://medium.com/@zzzyzzyva/the-enigma-unraveled-decoding-the-voynich-manuscript-as-a-cappadocian-monastic-guide-to-healing-bc3c3117a190), rain made by the Pleiades and Hyades (https://www.scribd.com/document/583209116/Voynich-8-The-Misinterpretation-and-Reinterpretation-of-the-Voynich-Manuscript). A poem about baths is guessed for the neighbouring block of text (https://ciphermysteries.com/2014/12/07/introducing-the-block-paradigm-for-voynich-manuscript-research-part-1), page not checked.  
- (C) **The three steps of the beat:** lines 11 to 22 of f78v open qo sh d | qo ch l | qo ch l | qo ch o. So ch or sh stands under qo four times running. tavie's pairs (ch/sh under q, q under d) would make such a round of three by themselves. Not tested: how often those pair habits alone give eight in a row.  

### Can the habit "each opening is chosen by the line above" make the beat? (2026-12-31, weight_ring.py loops) Hardly  
Pages of the same length written with the baths' own pair habit, f78v and f76r left out of the table.  
| run of evenly spaced qo- lines | pair habit | openings without any habit |  
|---|---|---|  
| f78v, as long as found | 0.08 % of pages | 0.03 % |  
| f76r, as long as found | 1.9 % | 0.9 % |  
| both somewhere in 20 pages | 0.5 % | |  
- (C) The habit makes such runs two to three times as likely, but still rare. Elsewhere in the baths ch- or sh- stands under qo- 󿐝󿐔 only 28 times in 172 (s- 40, d- 31); on f78v four times running.  
- (C) Caution: the pattern was picked after searching the whole book; there a run like f78v's comes by chance in about 4 of 100 books.  
- (C) **The groups of three lines do not hold together on f78v:** neighbouring lines share fewer words inside a group (0.11) than across its border (0.19), and shared pieces of three signs do not differ (0.34 / 0.38). On f76r the pieces do (0.44 inside, 0.30 across), but that is 18 lines. No difference in length or last words that stands out. First words left out.  
- (U) So the beat stays unexplained. It sits in the openings only, it is not a stanza that shows in the rest of the text.  

## Ring sizes, fixed distances, star paragraphs (user's choice "more hidden structure", 2026-12-31, probes/weight_ring.py sizes → weight_ring_sizes.out)  
- (C) **Star pages:** opening sign, number of lines and number of words of the 290 paragraphs go round with no period from 3 to 17, neither page by page nor through the whole section (15 to 19 % by chance).  
- (C) **Rings:** the numbers of words and signs of 80 rings show no common measure. f68r3 and f68v3, the two sides of one leaf, both have an outer ring of 216 signs (ch and sh counted as one); with 80 rings two equal numbers are common, so nothing follows from it.  
- (C) **The same sign again at one fixed distance:** only f57v is sure (the known ring of 17). With words stirred over the page 13 of 275 texts lie below 1 %, but most of that is the known likeness of neighbouring lines and words.  
- (U) **Candidate f67r1, two pairs of lines run side by side.** At 84 signs, two lines on, the same pieces stand at the same places; 27 of 87 signs agree:  

  | lines 1 and 2 | lines 3 and 4 |  
  |---|---|  
  | osaiin 󿐔󿐊󿐐󿐀󿐀󿐁 | cheos aiin 󿐌󿐏󿐆󿐔󿐊 󿐐󿐀󿐀󿐁 |  
  | …aiin daiir 󿐐󿐀󿐀󿐁 󿐉󿐐󿐀󿐀󿐃 | dalaiin dam 󿐉󿐐󿐚󿐐󿐀󿐀󿐁 󿐉󿐐󿐄 |  
  | qoekeey sar 󿐝󿐔󿐆󿐢󿐆󿐆󿐗 󿐊󿐐󿐃 | chekeey s ar 󿐌󿐏󿐆󿐢󿐆󿐆󿐗 󿐊 󿐐󿐃 |  

  9 of 20,000 stirred pages do as well; with 207 pages of text, one such page turns up by chance in about one book in ten. f22r (33 signs, 4 of 4,000) and f27v (113 signs, 3 of 8,000, no long pieces) are alike in strength. So: worth looking at, not proved.  
- (C) **f67r1 on the scan (2026-12-31, probes/data/f67r_full.jpg):** four plain lines above the wheel, no gap, mark or change of ink between lines 2 and 3, and the matching pieces do not stand under one another. By eye lines 1 and 4 also begin alike (teeodaiin 󿐣󿐆󿐆󿐔󿐉󿐐󿐀󿐀󿐁, cheodaiin 󿐌󿐏󿐆󿐔󿐉󿐐󿐀󿐀󿐁), which breaks the pairing 1–3, 2–4. The search had gone over all pages, so no other page is built the same way. The candidate is weakened: likeness of neighbouring lines, as elsewhere.  
