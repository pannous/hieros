# Taurus pages: shor "bull" and alef "ox" (2026-12-21)  
- The Hebrew name of Taurus is שׁור shor, "bull, ox". Aramaic has tora, Arabic thawr.  
- אלף aleph (alef, ʾelef) means "ox, cattle" (Psalm 8:8 "sheep and oxen" = ʾalafim; Aramaic alpa). It is also the first letter, the ox-head sign.  
- The Taurus pages carry both:  
  - Labels char / shar / sharam 󿐌󿐏󿐐󿐃 / 󿐊󿐏󿐐󿐃 (read tɕar / ʂar): 4 of the 5 zodiac labels of this shape (p 0.0012, chosen after seeing).  
  - alef 󿐐󿐚󿐆󿐠 / otalef 󿐔󿐣󿐐󿐚󿐆󿐠: the only l-e/i-f words in the manuscript, on f72r1, read a·lə·fᵊ under our mapping.  
  - On f72r1 char stands right before alif in one label, "shor alef" = "bull, ox".  
- The vowel does not fit: shor has o, the text has a. Ashkenazi and Arabic-influenced readings vary, and Arabic thawr / Aramaic tawra have a.  
- otalef would be the article o- + t + alef: "the …alef". Or ot- is the zodiac-label template, ot-/ok-; see facts.md.  
- Fits the two-layer idea in theories/prefix_article.md: labels can be Semitic names.  

Tests:  
- Look for each sign's Hebrew, Arabic or Aramaic name in its own page's labels with the same eye.  
  - Aries: taleh / ṭalya / ḥamal.  
  - Gemini: teomim / tauma / jawza.  
  - Cancer: sartan.  
  - Leo: aryeh / arya / asad.  
  - Virgo: betulah.  
  - Libra: moznayim.  
  - Scorpio: akrav / aqrab.  
  - Sagittarius: keshet / qaws.  
  - Pisces: dagim / nuna.  
- The automatic skeleton test (calendar_names.py) gave Hebrew signs p 0.022 on f67r1 and 0.137 on the zodiac pages.  

## All twelve signs by eye (2026-12-21)  
The candidates were spotted by eye on the zodiac pages, then counted on all twelve. The pattern is a regex on the word, with an optional o-/y-.  

| sign | name | Voynich words found | on its own page | rank of its page by rate |  
|---|---|---|---|---|  
| Taurus | shor / thawr | char, shar, sharam | 4 of 10 | 1 |  
| Scorpio | ʿaqrab / akrav | kar, okary | 2 of 13 | 1 |  
| Leo | aryeh / arya | orchey | 1 of 2 | 1 |  
| Leo | asad | oteesed | 1 of 1 | 1 |  
| Gemini | taʾoma / tawʾam | otam | 1 of 4 | 2 |  
| Cancer | sartan | osarsheeeo | 1 of 3 | 2 |  
| Aries | taleh / ṭalya | otalchy, otaleky, otaly | 3 of 14 | 3 |  
| Sagittarius | qaws | okeos (also okeos/okeeos on Scorpio) | 1 of 6 | 3 |  
| Virgo | betulah | opalg | 1 of 10 | 6 |  
| Aries | ḥamal | — | 0 | — |  
| Libra | mizan (d = m) | — | 0 | — |  
| Pisces | nuna (d = n) | — | 0 | — |  

- Nine of the twelve signs land in the top three, but the counts are one or two words and the patterns were chosen after looking. Only Taurus has several tokens.  
- Leo's two candidates (orchey, oteesed) are unique words on the Leo page.  
- A clean test needs the patterns fixed before looking: one per sign, from the names' consonants under our mapping, on the reconstructed page order.  
