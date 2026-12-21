# Voynich manuscript — bad theories  
Theories we don't follow (with the reason) and refuted ones. Good ones: ../theories.md.  

## Open, but we don't follow them (details in theories/)  
- [hoax / meaningless](theories/hoax_meaningless.md): topic–hand–illustration clusters and cross-line structure argue for meaning  
- [glossolalia](theories/glossolalia.md): untestable; strict word grammar is unlike free babbling  
- [constructed language](theories/constructed_language.md): no a-priori category structure visible  
- [abbreviated Latin](theories/abbreviated_latin.md): entropy and fixed glyph positions are unlike Latin, abbreviated or not  
- [other languages](theories/other_languages.md): German (Carnia), Hebrew, Ukrainian, Nahuatl: no reproducible readings  
- [single author](theories/single_author.md): Davis's paleography and A/B by bifolio point to several scribes  
- [f57v cipher wheel](theories/f57v_cipher_wheel.md): ring order unrelated to text glyph use; ring-only signs never used in text  

## Ruled out by the object  
- modern forgery (Voynich) or 16th-c. hoax (Dee/Kelley): parchment dated 1404–1438, ink matches; only a blank-old-vellum loophole remains  
- Roger Bacon as author: he died 1292, over a century before the parchment; Newbold's "microscopic shorthand" was ink cracks (Manly 1931)  
- New World origin, 1521–c.1576 (Tucker & Talbert): contradicts the radiocarbon date  

## Ruled out by the statistics  
- simple substitution of a European language: letter frequencies and h2 ≈ 2 match no European language  
- homophonic / nomenclator cipher: would flatten frequencies, the text has steep Zipf and fixed glyph positions  
- polyalphabetic cipher: would destroy the word structure and repetitions that are there (Bowern)  
- random word sequence: word order carries information (Amancio et al. 2013)  

## Claimed decipherments  
- Feely 1943, Brumbaugh 1978: substitution keys that only work by free choice of readings  
- Strong 1947 (Ascham): readings picked subjectively, confirmed by his own notes  
- Bax 2014: 10 names and 14 letter values, never produced a readable sentence  
- Kondrak & Hauer 2017 (Hebrew anagrams by AI): anagramming allows almost any reading; experts unconvinced  
- Gibbs 2017 (abbreviated Latin): yields Latin that makes no sense (Davis)  
- Ardic 2018 (Old Turkic): no reproducible key; journal rejected it  
- Cheshire 2019 (proto-Romance): circular readings; his university withdrew support  

## Structural models that do no better than shuffled text (anomaly audit)  
- Stolfi core–mantle–crust word model: shuffled glyphs fit it better (93.6% vs 88.5%)  
- "excess" adjacent word repeats: 2.45× to 1.01× depending only on where the shuffle boundary is drawn  
- Timm & Schinner self-citation generator: misses word-boundary statistics and length autocorrelation  
- f57v ring order = text glyph order or frequency order: no correlation (ρ = −0.06 / −0.10)  
- zodiac nymph labels as a counting sequence: positional agreement equals chance (0.358 vs 0.358)  
- f67r1 labels as numeral month names (十一 = 十 + 一 …): isomorph test at chance (p 0.27) → Negatives/theories/f67r1_numeral_months.md  
- star-circle names (f67r1 sectors, f68r stars) as herbal captions: 0 herbal labels / page- / paragraph-initial uses; pharma label reuse is general to all label sets (~3×) → Negatives/theories/star_labels_as_herbal_captions.md  
- Prefixes none / o- 󿐔 / qo- 󿐝󿐔 as tone marks (2026-12-21, probes/syllable_ideas.py A): the prefix barely depends on the coda (Cramér's V 0.07), while Cantonese tone class depends strongly on it (0.61: entering tone = stop coda; level tone ≈ 65 % before nasals, 31 % on open syllables). Words ending in -l 󿐚 / -r 󿐃, the candidate stop coda, carry all three prefixes (none 71 %)  
- e 󿐆 / ee 󿐆󿐆 keep homophones apart (2026-12-21, syllable_ideas.py D): e/ee minimal pairs share contexts almost like one word (median 0.83 on a per-pair scale; qokeedy/qokedy 0.97, chedy/cheedy 0.80), so they are variants of one word or one word class, not distinct words  
- Prefixes none / o- 󿐔 / qo- 󿐝󿐔 as grammar markers chosen by context (syllable_ideas.py E): the stem predicts the prefix with 0.40 of 1.24 bits, the previous word 0.10, the next word 0.01, line position 0.02 (all beyond a shuffled condition). The prefix belongs to the word; context adds a little  
- Line-final m 󿐄 / g 󿐋 as sentence particles (syllable_ideas.py F): line-final -m words come in 273 types (top 5 only 28 %: am, dam, otam, qokam, okam), -g in 78 types; a particle would be a few types. Their rate varies by section from 8 % (biological) to 25 % (stars)  
