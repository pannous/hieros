# A Latin-based script: the glyph shapes carry Latin sound values (2026-12-21)  

## Observation (U)  
Our sound map, fitted only to Chinese frequencies, keeps arriving at the EVA letters. EVA's letters were picked by glyph shape, never by sound.  

| glyph | EVA | ours | same? |  
|---|---|---|---|  
| 󿐢 󿐣 󿐡 󿐠 | k t p f | k t p f | yes |  
| 󿐚 󿐃 󿐊 | l r s | l r s | yes |  
| 󿐐 | a | a | yes |  
| 󿐀󿐁 | in | n | yes |  
| 󿐄 | m | m | yes |  
| 󿐊󿐏 | sh | ʂ | yes |  
| 󿐉 | d | nᵈ (n/m, Tang nᵈ) | almost |  
| 󿐗 | y | final iᵝ, onset ŋ- | final yes |  
| 󿐔 | o | 󿐔ᶥ (v/y + i) | close |  
| 󿐆 | e | ə; ee = e/i | close |  
| 󿐌󿐏 | ch | hʰ; aspiration after a consonant | the plume = h |  

## Place among the theories (U, 2026-12-26)  
The opposite of the European cipher: the EVA letters are close to plain text in Latin letters, but the language is Chinese. No key, no shift; the low entropy comes from the short Chinese syllables.  

## Two readings  
- (C) **Shapes carry sounds:** the inventor built the script from a Latin hand and gave the letters roughly Latin values. That fits someone trained in Latin script writing Chinese and Semitic loans, about 250 years before Ricci's romanization. The plume 󿐏 = h marks aspiration, as h does in the later Wade–Giles spellings pʰ/tʰ.  
- (C) **Our own bias:** we split words into EVA units, and where two readings fit about equally we took the familiar one.  

## Shuffle test (probes/eva_shuffle.py)  
The naive EVA map gives each EVA letter its Latin sound (d = t/d stop, y = vowel, ch = affricate, g = k). It was never fitted to Chinese. Each map is compared with 20,000 random reassignments of its own sound classes to the same signs. Score = onset + coda distance, mean of five varieties of 西遊記.  

| map | distance | shuffle median | as good or better |  
|---|---|---|---|  
| naive EVA (Latin sounds) | 0.512 | 0.734 | 90 / 20,000, p ≈ 0.005 |  
| our map, ch = TS | 0.473 | 0.704 | 6 / 20,000, p ≈ 0.0003 (fitted, so no evidence) |  
| our map, ch = K (breathy) | 0.603 | 0.732 | 553 / 20,000 (the classes cannot split k into velar + affricate) |  

- (C) The naive EVA values, chosen by look alone, beat 99.5 % of random assignments against Chinese. So the shapes predict sounds that fit Chinese, and the convergence is not only our tie-breaking.  
- **Against European languages (2026-12-26, output probes/eva_shuffle.out, now with a class for final -s):** the plain Latin sounds fit no European text better than random dealing.  

  | naive EVA against | as good or better by chance |  
  |---|---|  
  | Chinese, mean of five; each alone | 0.3 %; 0.4–2 % |  
  | Latin words / syllables | 75 % / 38 % |  
  | German recipes, 15th c., words / syllables | 27 % / 33 % |  
  | Basque, Finnish, Turkish | 7–27 % |  

- (C) So the fit is not only "Latin letters with Latin values": with these sounds the text looks Chinese, not Latin or German.  
- **It hangs mostly on ch 󿐌󿐏 = ts/tsh.** With ch = k, as in Latin, Chinese falls to 6 % (10 % if o-/qo- also stay in the word), Latin stays at 46–80 %, Finnish 9–15 %.  
- **Not an identification:** it compares only first and last sounds. In plain distance Turkish words come closest (0.37 with o-/qo- kept, Chinese 0.60).  

## Shapes against Latin hands of about 1400–1450 (C, from memory, not checked against scans)  
- 󿐐 a, 󿐔 o: the round a and o of a Gothic/humanist minuscule.  
- 󿐃 r: the 2-shaped r rotunda (ꝛ), written after round letters.  
- 󿐀󿐁, 󿐄: minim strokes, as in Latin i, n, m. iin = n and the tailed m = m follow the Latin minim reading.  
- 󿐆 e, 󿐌 bench: c-shapes; ch = c + c joined, with the h-plume 󿐏.  
- 󿐗 y: the 9-shaped Latin abbreviation ꝯ/ꝰ (con- at the start, -us at the end). Our final iᵝ ("-i plus something") would then be a vowel plus an abbreviated ending.  
- 󿐝󿐔 qo: the 4-shape is like the Latin "4" form and the quod/qui abbreviations; we read qo- as "and + the".  
- 󿐉 d: an 8-shape with no clear Latin source; possibly a round d variant.  
- The gallows 󿐢 󿐣 󿐡 󿐠 have no Latin model; perhaps capital or ligature forms. Yet their sounds came out k t p f, as EVA guessed.  
