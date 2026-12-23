# Tibetan spelling against the Voynich word (2026-12-23)  

Source: probes/tibetan_spelling.py → probes/tibetan_spelling.out. Compared with:  
- classical Tibetan (probes/data/tibetan.txt, in Wylie, 32 k syllables);  
- Dunhuang Tibetan-letter Chinese (周季文/謝后芳, northwest, 8th–10th century), read over the old texts (622 k syllables, 79 % of the characters covered). This is Chinese written down by ear in Tibetan spelling.  

## Slots  
| | Voynich | classical Tibetan | Dunhuang Chinese |  
|---|---|---|---|  
| prefix before the root | 38.5 % (q/qo/o/y + consonant) | 29.2 % | 10.0 % |  
| finals ≥ 1 % | 9 | 11 | 8 |  
| open ending | 4 % (44 % if final y 󿐗 is a vowel) | 35 % | 46 % |  
| h2 per letter (bits) | 2.18 | 2.85 | 2.38 |  
| unit length in letters | 4.98 (word) | 3.62 (syllable) | 3.12 (syllable) |  

- Prefix rate: the Voynich prefix share is in the range of real Tibetan. Chinese spelled in Tibetan letters uses few prefixes. A Tibetan-trained scribe writing Chinese would not produce o-/qo- this often.  
- Finals, rank-matched (half L1): Voynich–Dunhuang 0.104 (0.093 with y open), Voynich–Tibetan 0.188. The Latin control is 0.150 against Dunhuang and 0.181 against Tibetan. The Voynich endings are nearer to Chinese-in-Tibetan-letters than Latin is, but this measure separates languages only weakly.  
- Entropy: Dunhuang Chinese (2.38) is nearer to Voynich (2.18) than classical Tibetan (2.85) is.  

## How Dunhuang spells the Tang codas  
- -ŋ → ŋ 77 %  
- -n → n 88 %  
- -m → m 68 % (g 23 %)  
- -p → b 92 %  
- -t → r 50 % (open 43 %)  
- -k → g 92 %  
- open → open 70 %, 'V (diphthong ɦi/ɦu) 22 %  

- The stops stay visible as the letters g and b (about 9 % of syllables). The Voynich gallows never end a word, so a Dunhuang-style scribe's -g/-b has no Voynich counterpart, unless it hides in l/r.  
- r/l: Dunhuang r 4.5 % and l 0.1 %, against Voynich -r 15.1 % and -l 15.4 %. All Tang stops together are about 12 % of syllables. So the Voynich l + r (30 %) is too much for stops alone. It would also have to cover something like the off-glides -i/-u (Dunhuang 'V, 12.5 %). That is a lead for our key: l/r = stop or glide ending, not only -t.  
- Final y: read as a vowel, the open share (44 %) matches Dunhuang (46 %). Read as a nasal, open endings are far too rare (4 %). This fits sound_shares.md (open endings −9.6 with y as nasal).  

## Verdict  
This is a weak structural fit for "Tibetan spelling", weakened rather than rejected.  
- The prefix rate looks Tibetan, but Chinese in Tibetan letters lacks such prefixes.  
- The finals and entropy look like Chinese-by-ear (Dunhuang) more than like classical Tibetan.  
- The written stop finals (g/b) are missing.  
- Nothing here singles out Tibetan over Chinese written by ear.  

## Prefix letters one by one (2026-12-23, user: "q/qo/o/y need not all be b")  
The written prefix rate is the same in every Tibetan dialect: the spelling is the classical one. Dialects differ only in how they say the prefixes: silent in Lhasa (they change the tone), a pre-sound in Amdo (b → w/ɣ, ɦ/m → nasal, the rest h/ɣ), real consonants in Balti and Ladakhi. Pre-reform Old Tibetan (Dunhuang) writes more ɦ and m.  

| Tibetan prefix (classical sample, 32,494 syllables) | share | Voynich prefix (39,018 words) | share |  
|---|---|---|---|  
| g | 5.4 % | o 󿐔 | 21.3 % |  
| s | 4.6 % | qo 󿐤󿐔 | 12.8 % |  
| b | 3.7 % | y 󿐗 | 4.2 % |  
| ' (ɦ) | 3.4 % | q 󿐤 | 0.1 % |  
| r, m, d, l, b+s, b+r | 3.4 … 0.6 % each | | |  
| any | 29.2 % | any | 38.4 % |  

Which letter may follow which prefix (Cramér V, 0 = free, 1 = fixed):  
- Tibetan 0.69: hard zeros. d stands only before g/b, m before dz/kh/g, g never before g/b.  
- Voynich 0.34: preferences with few zeros.  
  - qo before k 63 % (1.5× the average)  
  - y before ch 13 % (6.2×), never before l or r  
  - o before l 20 % (1.6×)  
- (U) The Voynich prefixes are concentrated on one sign and only weakly tied to the next letter. A Tibetan-spelling habit would show several prefixes of similar size with hard restrictions. A writer who hears the silent prefixes as one sound could merge them into o, but the qo/y restrictions are then still too weak.  
