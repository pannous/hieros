# The mirror key: shifted ring read backwards, filled by eye to the Latin letter shares (C, 2026-12-25)  

**Short:** reading each word backwards with the shifted ring gives Latin-looking endings (cum, bus, cubus). Filling the missing Latin letters by eye on two whole pages (f44v, Currier A; f103r, Currier B) gives a key whose letter shares come close to Latin and whose commonest B words read **et**, **der**, **des**, **dem**. No sentence yet; the key was tuned on these two pages, so the hits may be made by the tuning.  

Probe: `probes/mirror_page.py [folio]` → `probes/mirror_page_f44v.out`, `probes/mirror_page_f103r.out`. Each line is read right to left (backwards writing reverses the word order too), word by word and run together; Latin words of 4+ letters in the run are put in capitals to help the eye; a letter table (page % beside Vulgate %) closes each key.  

## The steps (any word)  
1. Drop a final 󿐗 y (stop mark), then the front mark (qo, q, o, y).  
2. Read the rest backwards, the line from right to left.  
3. Letters from the shifted ring (Isidore's line before), changed where the letter table showed a gap.  

## The keys tried, in order (each step fills what the table showed missing)  

| sign | ring (shifted) | filled 1 | filled 2 | filled 3 (best so far) |  
|---|---|---|---|---|  
| 󿐔 o | U | U | U | U |  
| 󿐐 a | U | O | O | O |  
| 󿐆 e | silent | E | E | an e-run = one E |  
| 󿐏 h | silent | silent | silent | silent |  
| 󿐢 k | F | T (F was overfull by what T lacked) | T | T |  
| 󿐣 t | M | M | M | M |  
| cth / ckh | S M / S F | – | T (bench gallows as one sign) | T |  
| cph / cfh | S I | – | I | I |  
| 󿐉 d | B | B | B | D (B overfull, D missing) |  
| 󿐊 s, sh | N | N | R (the second r of the ring, place 12) | R |  
| 󿐅 c, ch | S | S | S | S |  
| 󿐚 l | A | A | A | A |  
| 󿐃 r | C | C | C | C |  
| 󿐀 i-run + 󿐁 n | P | P | IN | IN |  
| 󿐄 m | G | G | G | G |  

## What the best key gives  
- f103r (B): qokey / okey / qokeey → **et**; shedy → **der**; chedy → **des**; qotedy → **dem**; qokedy / okedy → det. Line 4 read right to left: "aocodes mua a cods et et det det des"; line 7: "der a de duet et dera rr es inor".  
- f44v (A): otar → cum, otody → dum, ytchear … → TAURI in the run, "inost r a" → NOSTRA across a word space (line 6), AURI, AUES (aves), cust, aut.  
- Letter shares, f103r: E 17.6 % (Latin 10.9), O 10.8 (5.3), D 9.4 (3.2), T 12.3 (8.3) too high; U 5.0 (9.7), I 6.4 (11.7) too low; L, P, B, F missing. f44v: U and A too high, E too low.  

## Against (keep in view)  
- **Tuned on the test pages.** k = T, s = R and d = D were chosen to fill the table, not from the ring. Any key tuned this way will make some Latin-shaped strings.  
- **der, des, dem, det come from one family.** The -edy words (shedy, chedy, qotedy, qokedy) reversed are always D-E + their opening, so whatever the openings map to gives a row of de- words. That is a single fact about Voynich B, not four hits. German articles beside Latin et would also be an odd mix.  
- **et** comes from qokey/okey = T E reversed; it rests on k = T alone.  
- The A and B pages pull e in opposite directions (E too low on f44v, too high on f103r).  

## Blind check: f38v, picked at random, key untouched  
- Letter shares close to Latin for I E T S (11.7 / 9.0 / 8.0 / 6.9 against 11.7 / 10.9 / 8.3 / 7.5); D 13.3 % (Latin 3.2) and O 11.7 % (5.3) far too high, L P B still missing.  
- et again from qokeey / okey / keey: line 3 "inod et et inod cuet et", line 4 "dum emus et ino d et", line 6 "inod inod | inod inod em et et ur". Also dus, dues, iust, aus, notus (line 8 in the run).  
- daiin → **inod** fills the page (daiin daiin → inod inod) and makes most of the D surplus: a non-word as frequent as et. daiin needs another value before any sentence can come out.  

## Longest words, whole manuscript, words contracted (user's request; `probes/mirror_longest.py` → `mirror_longest.out`)  
- Every line read right to left with the best key and run together, so Latin words may cross the word spaces.  
- Longest: **eiusdem** (f46v.11) and **minorem** (f72v1.33), 7 letters, once each, both across spaces; then 6 letters: uester 8×, testes 7×, auerte 4×, nostra 2×, uestri, odisti, asinos, reddet, domino, turrem, cetera, currus, aestus …  
- Control, the same runs with their letters shuffled inside each line: 6-letter words as well (saccos, rectos, durius, rursum, domina, centum …).  
- So the key's runs give Latin words about one letter longer than shuffled letters, and only once each. User's verdict: garbage. Weakened as a reading.  

## All long words, whole corpus, against two controls (`probes/mirror_longest.py --all` → `mirror_longest_all.out`)  
- 39,018 words read; Latin words of 6+ letters inside the right-to-left runs: **38** (36 of 6 letters, 2 of 7, none of 8+). The full list is the 20 words above (eiusdem, minorem, uester 8×, testes 7×, auerte 4×, nostra 2×, uestri 2×, then single hits).  
- Control 1, letters shuffled inside each line: 14 on average. Control 2, word order shuffled inside each line (keeps each word's reading, changes only the joins): 19–37 in 20 runs, mean 29. The real order (38) is above all 20 shuffles, a small excess (about 9 words), carried by nostra (2 against 0.2), auerte (4 against 1.8) and the single 7-letter words.  
- Scale: in Latin about a third of all words have 6+ letters, so a Latin text of this length would give thousands; the key gives 38. The excess over word-order shuffles can come from any structure between neighbouring Voynich words (repeats, line ends), not only from Latin.  

## Joining the in-between pieces: best cut into Latin words (`probes/mirror_segment.py` → `mirror_segment.out`)  
- Each line's right-to-left run cut into Vulgate words of 3+ letters so that the fewest letters are left over.  
- Letters covered by Latin words: **21.4 %** in the real order, 20.4–20.7 % with the word order shuffled (5 runs). A Latin text would be covered almost fully; word order adds about one point.  
- The leftovers are the readings of the commonest Voynich words: d 209, a 188, t 152, i 146, r 135, o 131, od 111, ino 95, inod 64 (daiin), inot 45, dem 47, des 19, der 19, duet 26, aur 24, cot 24, aom 23 … So the gap is not between words: the frequent words themselves read as non-Latin.  
- Sample, f103r.2 cut: "d EST ino CORE taaorsmcoi ESAU reide SIT uaodd ISTE rinod"; f38v.6: "inodinodinodinodemetetur" (no cut possible).  

## Missing letters L, P, B: candidates from the ring (`probes/mirror_missing.py` → `mirror_missing.out`)  
- Where the surplus comes from: a few frequent words, not single signs. daiin alone gives 849 each of D, O and N; then aiin, ar, al, dar, dal (O), chedy, shedy, qokeedy (D), chol, chor, shol (U).  
- Candidates, each the sign's own ring letter in the other reading: **B** = 󿐉 d at the word's start (shifted ring d = B); **L** = 󿐠 f / 󿐡 p (unshifted ring f/p = L); **P** = 󿐁 n (shifted ring n = P, instead of IN). G already has 󿐄 m (rare sign, rare letter); F would be part of 󿐢 k; Q the q front mark (qu-); H the silent e/h.  
- Result (letters covered by Latin words; L / P / B shares, Latin 3.2 / 2.6 / 1.9 %): best key 21.4 % (0 / 0 / 0.1); f/p = L 20.7 % (L 1.5); n = P 18.1 % (P 4.8, too much); start d = B 21.0 % (B 3.0, D falls from 10.3 to 7.5); all three 17.0 %.  
- Each candidate fills its letter share, none makes more Latin. Start-d = B is the cheapest (shares closer, coverage almost unchanged). The frequent words (daiin, aiin, ar, al, chedy) behave like whole-word signs and are the real gap.  

## The commonest words as whole-word signs (sigla) (`probes/mirror_sigla.py` → `mirror_sigla.out`)  
- The 12 commonest words (daiin, ol, chedy, aiin, shedy, ar, chol, or, s, chey, dar, qokeey) each tried as 33 Latin function words (et, in, est, non, qui, quod, omnes, tibi …), one word at a time, keeping the candidate that leaves the fewest letters outside Latin words.  
- The choice is not specific: nearly every word picks qui, omnes, sed or tibi, with the runners-up within 1–2 %. These are the candidates that most easily glue onto neighbouring letters (quia, quid, omne + sin), not translations.  
- Lines with these sigla (readings shown with v for u from now on, user's convenience): f38v.3 "QVI QVI ciod QVI etet QVI cvet SED"; f103r.7 "OMNES OMNES dedvet SED derarr OMNE SIN or"; f103r.4 "aocodesmva OMNES codset SED DET DET des". No sentence.  
- Weakens: sigla for the frequent words on top of the mirror key, at least with Latin function words chosen this way.  

## Next  
- Read a third page, chosen at random, with the best key untouched (no new tuning) and look for et / de- / -um / -us by eye.  
- Decide the o/a split by place in the word instead of by sign.  
- Find L, P and B in the key: three Latin letters (8 % together) are still missing.  
