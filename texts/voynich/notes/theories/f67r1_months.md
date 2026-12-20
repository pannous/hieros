# f67r1: 12 sector labels as month names  
The 12 radial labels (ZL lines 8–19) as month names; here compared with Sino-Tibetan (and Yuan-court Mongolian) month naming. Structure only: sound values are unknown, so any sound match has too many free choices.  

## Labels (ZL order, start unknown)  
1 otaldy · 2 otoky · 3 seeaiir · 4 ykees ary · 5 sosaiir · 6 oteey dar · 7 yto,daiir · 8 sheosam · 9 ykeeody · 10 okeol sal · 11 okeey sar · 12 dalary  
- corpus counts: sar 77, sal 48, dar 300, ary 24, daiir 25, okeey 182, okeol 63; sheosam, seeaiir, sosaiir 1 each (hapax)  

## Month naming in the candidate languages (from memory)  
- Chinese: number + 月 (Old Mandarin ŋiuɛ), but month 1 irregular 正月 and often 11/12 irregular 冬月 / 腊月; 11 and 12 otherwise two numerals 十一 / 十二 sharing 十  
- Tibetan: zla ba + ordinal (dang po "first" irregular, gnyis pa, gsum pa …, bcu gcig pa, bcu gnyis pa); also names after lunar mansions (mchu, dbo, nag pa, sa ga, snron, chu stod, gro bzhin, khrums, tha skar, smin drug = Pleiades, mgo, rgyal)  
- Mongolian (Yuan court, not Sino-Tibetan): number + sar(a) "moon, month", or animal-year names  

## Structural alignment (sketch)  
- numeral naming predicts: one irregular first month, and two adjacent long (two-part) months 11–12 that share an element with month 10  
- the labels have adjacent two-part 10 "okeol sal" and 11 "okeey sar", sharing ok-e-; label 9 "ykeeody" shares -kee-; label 12 "dalary" would be the irregular first month → rotation 9 = 10th, 10 = 11th, 11 = 12th, 12 = 1st, 1 = 2nd …  
- coincidence to note: label 11 ends in the word "sar", Mongolian for month  
- against: -kee- is in 5.8% of all words, sar/sal/dar are common words, and two-part labels also stand at 4, 6, 7 — the pattern is weak; three hapax labels (sheosam, seeaiir, sosaiir) are the ones most likely to be real names  
- isomorph test of numeral naming failed (p 0.27): Negatives/theories/f67r1_numeral_months.md; only non-numeral month names remain  

## Structural match with 20 month-name sets (probes/month_structure.py, 2026-12-20)  
Name-to-name similarity matrix of each calendar vs the labels' matrix, best of 24 readings, p against 2,000 random 12-label sets. Names from memory.  
- Hebrew r 0.44 p 0.024 · Syriac 0.40 p 0.036 · Romance (zodiac annotations) 0.37 p 0.12 · Mongolian numeral 0.32 p 0.22 · Tibetan mansions 0.30 p 0.24 · all others p 0.30–0.98 (Chinese numeral 0.70, literary 0.40, branches 0.40; Korean 0.46; Vietnamese 0.77; Tibetan ordinal 0.55; Mongolian animals 0.31; Japanese 0.98; Persian 0.38; Arabic 0.34; Babylonian 0.44; Latin 0.31; Coptic 0.48)  
- 20 tests: two p < 0.05 are what chance gives (Bonferroni threshold 0.0025) → no calendar fits significantly  
- the best (Hebrew, clockwise from label 9): Nisan ykeeody · Iyyar okeol sal · Sivan okeey sar · Tammuz dalary · Av otaldy · Elul otoky · Tishrei seeaiir · Cheshvan ykees ary · Kislev sosaiir · Tevet oteey dar · Shevat yto daiir · Adar sheosam — the look-alike pair Tevet/Shevat lands on the look-alike pair oteey dar / yto daiir; Hebrew and Syriac share Babylonian-derived names, so they are not two independent hits, and Babylonian itself is at chance (0.44)  
