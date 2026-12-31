# Sound shares under the current key (2026-12-23)  

Source: probes/sound_shares.py → probes/sound_shares.out; probes/first_line_gallows.py → probes/first_line_gallows.out.  
Voynich syllables (prefixes left out) against six old varieties reading the old texts (Min 1604, Min today, Wu, Tang, Cantonese, Hakka; token shares). Old Mandarin is left out because it lost the stop endings.  

## Without the novel (2026-12-31): the medical books alone  

The old texts used to include the novel 西遊記. The .out files now hold the medical books only (黃帝內經, 傷寒論, 本草); the table below this section still has the novel in it.  

| group | Voynich | difference with the novel | difference, medical books only |  
|---|---|---|---|  
| l | 9.2 % | +3.2 | +6.2 (varieties 2.7–3.6 %) |  
| t | 12.7 % | +0.2 | +4.8 |  
| vowel i | 8.9 % | −14.6 | −21.5 |  
| stop ending (-p -t -k) | 10.9 % | −3.8 | −8.8 (varieties 17–21 %) |  
| velar, affricate, h | 33.3 % | −6.8 | −11.2 |  
| labial | 4.0 % | −6.8 | −7.8 |  
| -ŋ ending | 17.0 % | −1.8 | −0.9 |  
| open ending | 42.2 % | −9.6 | −7.3 |  

- With medical books our key fits worse: too much l and t, half the stop endings, a third of the i. Only -ŋ and the open endings come closer.  
- The unwritten vowels (+13) no longer fill the whole gap of i (−21.5), only about 60 % of it.  
- The spoken phrases below do not change (一箇 564 words, still above all random phrases).  
- The dialect and variant tests stay blind: Hakka text with 30 % and with 90 % wrong syllables both give +0.03, the Voynich +0.01.  

## Where our key writes too much or too little (Voynich − mean of the varieties)  

| group | Voynich | varieties | difference |  
|---|---|---|---|  
| labial onsets p/b/f | 4.0 % | 9–13 % | −6.8 |  
| velar, affricate, h | 33 % | 35–50 % | −6.8 |  
| n / m (d 󿐉) | 11.3 % (A 14.8) | 2–10 % | +4.9 |  
| l | 9.2 % (B 10.8) | 5–7 % | +3.2 |  
| r as onset | 3.6 % | ~0 % | +3.5 |  
| vowel i | 8.9 % | 16–28 % | −14.2 |  
| unwritten vowel (bare l, s, ch, d) | 13.2 % | — | +13.2 |  
| ə / e | 13.3 % (B 17.8) | 0–24 % | +7.9 |  
| medial i / u | 12 % / 3 % | 7–23 % / 4–13 % | −4 / −4 |  
| open ending | 42 % | 50–55 % | −9.6 |  
| nasal ending, unspecified (final y = ⁿ) | 16.4 % | — | +15.5 |  

Readings:  
- The labial gap is real and not a dialect problem: every variety has 9–13 % labial onsets (半般 方放 分本 聞文 萬), and none of them is well matched. The surplus sits in n/m, l and r (+11.6 together). In Min, old m- became b- and n- became l-, so a d/l pair that also stands for b- would close much of the gap. This is a wiggle to test, not a reading.  
- The missing i (−14) about equals the unwritten vowels (+13): bare l, s, ch, d may carry an inherent i/ɨ. The apical syllables would fit: 子 tsɿ, 是 sɿ, 此, 而 lɨ, 日.  
- Final y read as a nasal (16 %) makes open endings rare (−9.6). If final y is partly just a word-end mark, the two would balance.  
- A and B differ sharply in o/u (35 % against 13 %) and ə/e (5 % against 18 %), which matches the known A/B spelling split.  

## p 󿐡 and f 󿐠 on first lines  

- p appears in 484 per 1000 paragraph-opening words, 159 on first lines overall, and 7 elsewhere.  
- They are added rather than substituted: on first lines t + k stay at 398 per 1000 (414 elsewhere), and p + f come on top.  
- They don't act like t/k: t/k stand before e in 28–40 % of cases, p/f almost never. p/f stand before ch- (≈ 54 %), o- and a-words: pchedy = p + chedy (447×), pol = p + ol (476×).  
- So first-line p/f look like an opening sign put in front of an ordinary word. Candidates are 夫 "now, as for", which opens discussions in the classics, or 凡 "in general", which opens rules. This is untested.  

## Spoken phrases (probes/phrase_strings.py, soft stop hint)  

- 一箇 "a, one" → okar 󿐔󿐢󿐐󿐃 ᴵ·Kaʳ (Hakka it kai) ×140, okor ×35, okeor ×20. That is 563 tokens, above every one of 200 random phrases.  
- okar is spread like a function word, at about the corpus share in each section, which argues against 月 "moon".  
- 那裡 (daly), 一般 and 一樣 reach 92 %. 如何 and 何處 reach 86 %.  

## Variants and the calibration of the dialect test (freq_candidates.py --compare-variants, --calibrate)  

- All 23 other gallows assignments and the four wiggles: match 0.877–0.889, Δρ within ±0.01 of the shuffled control. Best match: d also b-, l also n- (0.889 against 0.882). No variant brings out any frequency signal.  
- The calibration shows the test is nearly blind. The old texts read in Hakka and written with our key give, against Hakka: Δρ +0.100 with no noise; +0.023 with 30 % of the tokens randomised; +0.025 with 90 % randomised. The Voynich itself gives +0.016 against Hakka.  
- So Δρ cannot tell "Hakka with 30 % errors" from "not Hakka at all". The flat Δρ is no evidence against a Chinese reading, and the variant ranking means nothing. A stronger test has to use sequences (which syllables follow which, compounds, held-out prediction), not the syllable inventory.  
