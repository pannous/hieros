# Dunhuang spellings and the labels: small hypotheses (2026-12-22)  
All (C), ideas of this session. Every chance below was worked out after seeing the pattern, so real chances are higher.  

## 1. ★ okar 󿐔󿐢󿐐󿐃 = 月 "moon, month"?  
月 is written ɦgwar at Dunhuang and kwr in the Yuan Uyghur-letter sutras. Our k covers g, final -r is old -t.  
- Moon rings: f68r1 "oky 󿐔󿐢󿐗 okchdy 󿐔󿐢󿐌󿐏󿐉󿐗 **okardy 󿐔󿐢󿐐󿐃󿐉󿐗** q?ear oygy 󿐔󿐗󿐋󿐗", f68r2 "okeo 󿐔󿐢󿐆󿐔 **okar 󿐔󿐢󿐐󿐃** …" (some transcribers read okor 󿐔󿐢󿐔󿐃). The Moon of f68r3 has none  
- the Sun texts of the same two pages have none  
- k…ar words: 2 of 23 in Moon rings, 1.4 % in other sky captions; chance about 0.04  
- against: okar 󿐔󿐢󿐐󿐃 is a common word everywhere (about 1 % in every section), not commoner in the sky pages; the vowel should be o/u or wa  
- ykar 󿐗󿐢󿐐󿐃 would be the full spelling ɦgar, if idea 3 holds  

## 2. ★ The month wheel f67r1: names ending in 月?  
Chinese months are number + 月, so all should end alike, in -r.  
- 7 of the 12 labels end in -r or -ry: seeaiir 󿐊󿐆󿐆󿐐󿐀󿐀󿐃, ary 󿐐󿐃󿐗, sosaiir 󿐊󿐔󿐊󿐐󿐀󿐀󿐃, dar 󿐉󿐐󿐃, daiir 󿐉󿐐󿐀󿐀󿐃, sar 󿐊󿐐󿐃, dalary 󿐉󿐐󿐚󿐐󿐃󿐗. Other radial lines 17 %, chance 0.0014; -r alone 5 of 12 against 13 %, chance 0.014  
- this holds up best of the ideas here; but other traditions also have months in -r, and an earlier test found no calendar that fits  
- against: the endings are not the same word, and none is k…ar  

## 3. y 󿐗 = the Tibetan letter འ (ɦ)?  
འ stands before g, d, b, where it marks an old nasal (old ŋ- 96 %, m- 62 %, n- 59 % of spellings), and also after vowels at the end of a syllable. y 󿐗 too lives at word start and word end.  
- y 󿐗 at the start stands before k t p f in 71–74 % of cases, before l r s in 1 %; o 󿐔 stands before l r s in 24–31 %  
- it would give y+k = ŋ, y+t = n, y+p = m, and so the m- we are missing  
- against: qo- avoids l r s nearly as well (2–7 %); yp is only 0.2 % of words, ɦb 2.3 % of syllables; 13–15 % of y 󿐗 stand before ch 󿐌󿐏  

## 4. Planets on f68r1?  
- best of all label matches: otochedy 󿐔󿐣󿐔󿐌󿐏󿐆󿐉󿐗 ~ 土星 Saturn tʰo-seŋ; dolchedy 󿐉󿐔󿐚󿐌󿐏󿐆󿐉󿐗 ~ 木星 Jupiter (mo-seŋ, 木 also ɦbog)  
- the two stars are neighbours at the lower right, near the Moon, and the only labels of the page in -chedy, which would be 星 "star"  
- against: one such good hit is expected among ~250 names tried; Jupiter's fit is weak (p 0.20); -chedy is the commonest ending of B text everywhere, so it can hardly mean "star"  

## 5. All labels against name lists: nothing  
probes/dunhuang_labels.py: 59 star, 80 calendar, 60 plant, 52 body and bath names in Dunhuang pronunciation, tolerant matching, 1,000 random names as control.  
- real names fit no better than random ones (median p 0.42–0.62, 0.5 = chance); stars do not prefer star labels  
- star labels end in -r more often (21 of 84, 25 %, against ~15 %), but few star names end in old -t, so this is not explained  

## Next  
- idea 2 is the one to test cleanly: fix the prediction first (12 names, shared ending), then try it on the 12-part rings of f67r2 and f68v1 not yet looked at for this  

Probes: dunhuang_labels.py, dunhuang_moon.py (+ .out)  
