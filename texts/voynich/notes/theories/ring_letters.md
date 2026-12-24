# f57v ring as 17 letters: filled table and gaps (C, 2026-12-24)  
Task: ring_letters_task.md. Idea tested: (U) each sign is the result of the line before it in Isidore's two lists of 17 letters.  

## ★ Filled table  
How to read the numbers: four blind judges (AI readers, not people) saw the bare crops in shuffled order and didn't know the idea.  
"Look" = mean likeness 0–3 to the letters of that line, turning and mirroring allowed. "Match" = how many of four judges gave the sign exactly this line when signs and lines had to be paired one to one.  

| slot | sign | EVA | line before | look | match | state | what the eye sees first |  
|---|---|---|---|---|---|---|---|  
| 1 | 󿐔 | o | 17 U Φ | 0.2 | 0 | **gap**, better: start sign, zero or Ω | O, 0 |  
| 2 | 󿐚 | l | 1 A Α | 2.8 | **4** | **good** | α turned; digit 4 |  
| 3 | 󿐉 | d | 2 B Β | 1.5 | **4** | **good** | digit 8; B |  
| 4 | 󿐃 | r | 3 C Γ | 0 | 0 | **gap**; guess: turned C on a Γ foot | digit 2, round r |  
| 5 | 󿐛 | v | 4 D Δ | 0.5 | 0 | weak (was good) | Λ (4 of 4) |  
| 6 | 󿐜 | x | 5 E Ε | 0 | 0 | **gap** | Λ with a bar, T with split foot |  
| 7 | 󿐢 | k | 6 F Ζ | 1.2 (F) | 0 | weak | Π, H, N |  
| 8 | 󿐄 | m | 7 G Ι | 1.0 (G) | 0 | weak (was gap) | S; δ with a loop (4 of 4 in the matching) |  
| 9 | 󿐠/󿐡 | f/p | 8 I Κ | 0 | 0 | **gap** | Φ, F |  
| 10 | 󿑩 | @169;v | 9 L Λ | 0.8 | 0 | **good as a compound: "L + 9 + Λ" seen by 3 of 3 blind readers** | ornate M as a single sign |  
| 11 | 󿐣 | t | 10 M Μ | 0.8 | 0 | weak (was good) | Π with P loops |  
| 12 | 󿐃 | r | 11 N Ν | 0 | 0 | **gap** | digit 2, round r |  
| 13 | 󿑪 | @170 | 12 O Ο | 0 | 0 | **gap**; guess: lying N + dot = lines 11 and 12 | flat Z or lying N, with a dot |  
| 14 | 󿑫 | @171 | 13 P Π | 1.0 (P) | 0 | weak; its left part alone was read as P or Γ | three joined parts |  
| 15 | 󿐗 | y | 14 R Ρ | 2.0 (turned ρ) | 0 | fair | digit 9; small g |  
| 16 | 󿐅/󿐌 | c | 15 S C | 1.2 (C as a letter: 2.0) | 0 | fair, but all four judges chose line 3, C Γ | Γ, C |  
| 17 | 󿑀 | @172 | 16 T Τ | 2.2 (turned) | 0 | fair | Y (2.8) |  

**Count: 3 good (A, B, L), 3 fair (R, S, T), 5 weak, 6 gaps.** Nothing in the table is proven.  

## Best remaining gaps  
1. 󿐃 twice (C Γ and N Ν): nobody sees C, Γ or N in it. It is a plain 2 or round r in both places. No list with every letter once can explain it.  
2. 󿐜 (E Ε): no E in any turning. It looks like Λ with a bar.  
3. 󿐠/󿐡 (I Κ): no I or K. The change from f to p between copies 2 and 3 is unexplained.  
4. 󿑪 (O Ο): N would fit better than O, one place late.  
5. 󿐔 (U Φ): no U or Φ. A start sign is the simpler reading.  
6. 󿐛 is Λ for everyone, but Λ is needed for line 9. As Δ without its base it stays a guess.  

## Does the ring follow Isidore? For and against  
**For**  
- Blind likeness: of all 34 ways to lay the ring on the double list (17 offsets, two directions), "line before" scores best, both upright and turned (probes/ring_letters_fit.out)  
- 󿑩: three readers without any context all named L, 9, Λ. This is the best single piece of evidence  
- Innermost ring, read with the line-before values: **U D A C G · B O S I · R A F E A C P** (the dots are aiin and s, which are not in the outer ring). Vowel and consonant change 10 times in 13, the most of all 17 offsets, and all five vowels occur. 2.3 % of random letter assignments do as well (probes/ring_letters_inner.out)  
- f66r column, same reading: 13 changes in 20, tied for first of 17; random 4.7 %  

**Against**  
- Correcting for the free choice of offset, shuffled signs reach the same likeness in 15 % (turned) to 38 % (upright) of cases  
- In the strict one-to-one matching each judge gets 2 lines right (A and B); luck gives 1. Three other steps score higher, up to 3 per judge  
- f49v column: only 1 change in 9, among the worst offsets. All three lists together: still first of 17, but random reaches it in 10 %  
- The values don't read the running text (seventeen_europe.md)  
- I noticed the vowel pattern in the innermost ring before testing it  

**Verdict:** A B at the start and L 9 Λ in the middle are worth keeping. The full 17-letter list is possible but not shown. It is not yet a source of sound values.  

## Rival readings  
| alphabet | fits | fails |  
|---|---|---|  
| Latin 23, Greek 24 (also with Ϝ), Hebrew 22 | nothing beyond luck at any offset or with letters skipped | |  
| Greek 17 alone, letters may be skipped | Α 󿐚, Β 󿐉, Ζ 󿐃, Λ 󿐛, Μ 󿑩, Π 󿐣, Ρ 󿐗, C 󿐅, Τ 󿑀: nine signs in Greek order; random 5 % turned, 19 % upright | eight signs left over |  
| Greek backwards from Ο (R. Sale, voynich.ninja) | Ο 󿐔, Λ 󿐛 in the right distance; Κ 󿐜 if turned | Ξ Ν Μ and everything after Κ |  
| **Digit shapes** | **the first five signs are 0 4 8 2 7 in 15th-c. forms**, later 2 󿐃 and 9 󿐗; clearer to the eye than any letter | the order means nothing I can find; 1 3 5 6 missing |  

The digit row suggests a simpler origin: known shapes (digits, Λ, Y, C) taken for new signs, as cipher makers did. Then likeness to a letter says nothing about the sound.  
Not tested: runes, Glagolitic, Georgian, Coptic.  

## Answers to the open questions  
- **Why one step?** Shape alone prefers it only slightly. New on the scan: **two faint parallel upright lines cross the band just before the first 󿐔** (about 10:30, between copy 4 and copy 1; probes/data/ring_letters/start_mark.png). So the list has a drawn beginning, and 󿐔 is its first sign. That favours "󿐔 = start or zero, 󿐚 = A" over a ring that closes on itself. Shape can't separate the two, since both give the same values from A to T  
- **Hidden numbers in 󿑪 󿑫 󿑀?** None seen by the blind readers; only 󿑩 has a 9. In its copies 3 and 4 the curl runs into the base line in one stroke, so "L + one more sign" stays possible (f57v_dial.md)  
- **The old sixth letter Ϝ?** No support: adding it doesn't improve the Greek fit, and 󿐜 doesn't look like F or ϛ  
- **󿐃 twice, the same sign?** Yes by eye. Copy 1 of slot 12 has a nearly closed loop, which explains the different v101 reading, but the other three copies equal slot 4  
- **Four copies, f/p, slot 16?** Four copies match the four figures. No letter reason found for f/p: other lines where the two lists differ don't vary. Slot 16 varies only in how round the corner is  
- **Innermost ring in Isidore's classes?** No, vowels, semivowels and mutes are mixed. It looks more like syllables than an ordered list  
- **Signs outside the ring (a e i n s h q)?** Not H K Q X Y Z: those letters are rare, these signs are among the commonest. 󿐝 (q) does look like the Greek number sign koppa ϥ = 90 in St Gall 878  

## How scribes really wrote the Greek list  
St Gall, Stiftsbibliothek 878, p. 321 (9th c.), seen on e-codices: three rows of nine, each letter with **Roman number above, name in the middle, Greek letter below**. The scribe adds that three signs, ϛ 6, ϥ 90 and ↑ 900, "belong to the number only".  
- For the L 9 Λ idea: a table with number and letter in one place did exist. This one has no Latin letter column, and Λ is 30, not 9  
- The letters are clear capitals. Nothing in them explains 󿐃, 󿐜, 󿐠 or 󿑪  
- No drawn or later medieval table of Isidore's 17 letters turned up in the web search  

## What would decide it  
- A medieval table with the 17 letters, numbered, Latin beside Greek: the exact source the idea needs  
- The same blind reading by people instead of AI readers. The judges are related models, so their agreement counts for less than four independent people  

## Method and sources  
- probes/ring_letters.py straightens the ring and cuts the crops; ring_letters_fit.py lays the scores on the alphabets; ring_letters_inner.py reads the single-sign lists. Crops, prompts and judges' answers: probes/data/ring_letters/ (not in git)  
- https://www.e-codices.unifr.ch/en/csg/0878 (p. 321)  
- https://penelope.uchicago.edu/Thayer/L/Roman/Texts/Isidore/1*.html  
- https://voynich.ninja/thread-3957.html , https://www.voynich.ninja/thread-2366.html (R. Sale; only the opening posts are public)  
- https://brandonwhawk.net/wp-content/uploads/2013/09/hawk-a-greco-latin-numerical-list-in-a-st-gall-fragment.pdf (Bede's Greek number table)  
