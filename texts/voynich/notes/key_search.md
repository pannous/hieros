# Free fit of the key against the sequence test (2026-12-23)  
User: "Free-fit the key", after the Dunhuang letter spellings showed no sequence signal.  
`probes/key_search.py` → `probes/key_search.out`.  

## Method  
- **The search:**  
  - A key is a rewrite of our syllable sounds, one part at a time: onset, vowel, coda or ending (524 single changes).  
  - Under a key, each character of the old texts goes to the best-fitting Voynich syllable.  
  - A bigram model is trained on half A of the texts and scores Voynich bigrams along the lines.  
  - Greedy hill climbing runs on one half of the lines, which alternate in blocks of 40. The other half is the test.  
- **Controls:**  
  - The same search on the Voynich stream with syllables shuffled within each line (4 runs).  
  - A calibration: a Hakka text read through a random wrong key (3 onset changes).  

## Result (gain = bits per syllable saved by the previous syllable; > 0 means the context helps)  
| stream | test gain before | test gain after | z of the gain against shuffled |  
|---|---|---|---|  
| Dunhuang letters | −2.26 | −0.30 | +12.6 |  
| Hakka | −2.47 | −0.39 | +0.8 (2 of 4 shuffled streams end higher, −0.32) |  
| Min today | −2.44 | −1.02 | 0.0 |  
| Tang (background) | −2.32 | −0.60 | +42 |  
| calibration: Hakka text, wrong key | −0.89 | **+0.09** | true key: +0.26 |  

## Reading  
- **The search can repair a key:** the calibration climbs from −0.89 to a positive gain in 4 steps, undoing most of the wrong onsets.  
- **On the Voynich it only flattens the model.**  
  - The steps it takes are merges: every coda to ŋ or none, every ending to "stop", many onsets to one class (rʰ, pʰ).  
  - These move the model toward "no context", so the gain approaches 0 from below.  
  - Shuffled streams climb the same way.  
- **No variety reaches a positive gain:** for every key found, the previous Voynich syllable still predicts worse than no context at all.  
- **The large z for Dunhuang and Tang is not a signal.** The real stream keeps word-internal order that the within-line shuffle destroys, so it profits more from the same collapse. The Hakka and Min runs show that this margin is not stable.  
- **(U) Verdict:** no relabelling of single key parts gives the Voynich a real sequence fit under Dunhuang, Hakka, Min or Tang. A true text would reach a positive gain, as the calibration does.  
- **Open:** a search scored against shuffled readings (not the raw gain) would stop the collapse. That is the next refinement if this is revisited.  

# v2: a lost dialect (key_search.py --dialect, 2026-12-23)  
The user's question: "create our own theory of a now lost dialect".  
Here the key stays fixed and the dialect is searched.  
- **Source:** the original letter spellings, not reconstructions.  
  - Dunhuang Tibetan letters first, then Old Uyghur letters, then Late Tang 中唐 for the remaining characters.  
  - This covers 15,527 characters with 1,365 distinct spellings.  
- **Dialect:** many-to-one sound changes on onsets (24 values), medials (4), nuclei (8), codas (6) and endings (3: none, stop, liquid).  
- **Score:** gain under the real readings minus the mean gain when the same rules are applied to 3 shuffled readings.  
- **Search:** greedy, 20 rounds, fitted on Voynich half A and tested on half B.  

## Result (test score = gain over shuffled readings, bits per syllable)  
| stream | test score before | test score after | Δ | raw gain after |  
|---|---|---|---|---|  
| Voynich | −0.02 | +0.27 | **+0.30** | −2.22 |  
| Voynich shuffled within lines (4 runs) | −0.01 to −0.03 | +0.14 to +0.21 | +0.16 to +0.24 (mean +0.19) | −2.33 to −2.39 |  
| calibration: text through a wrong dialect | +0.43 | +1.60 | +1.16 | −0.43 |  
| calibration: text as Hakka | +0.12 | +1.90 | +1.78 | −1.10 |  

## Reading  
- **The Voynich beats its shuffled controls, but only slightly.**  
  - The margin is +0.10, z ≈ +2.8 against 4 controls.  
  - The calibrations gain 4 to 6 times more.  
- **The score can be gamed.**  
  - The raw gain barely moves: Voynich −2.41 → −2.22, shuffled −2.50 → −2.33.  
  - Most of the score comes from lowering the shuffled baseline, not from predicting the Voynich better.  
  - The 3 shuffled readings stay the same throughout the search, so rules can be tuned against those particular permutations.  
  - Even in the wrong-dialect calibration the raw gain peaks after one rule (−0.05) and then falls back to −0.43.  
- **Calibration recovery is partial.**  
  - The wrong dialect had 6 rules: ph→s, dz→kh, ɨ→ɑ, i→ɨ, k→b, ŋ→∅.  
  - The search found i→ɨ first and later dz→kh. The other 4 were not recovered.  
- **The Voynich rules are arbitrary, not one sound change.** In order found:  
  - ɑ→ɨ, pʰ→n, p→tʰ, all open syllables→stopped;  
  - b→z, ŋ→l, s→kʰ, v→z, ts→tsʰ, h→n, kʰ→ts, f→p, then n→r, r→n, r→m.  
  - There is no direction: no lenition chain, no regular voicing or devoicing, no single place of articulation.  
  - Some rules reverse earlier ones (kʰ→ts then kʰ→n, n→r then r→n).  
- **The best-looking rules also appear in the shuffled controls.**  
  - ɑ→ɨ (raising a to ɨ) is the first rule in all 5 Voynich streams. It reflects how often the syllables occur, not their order.  
  - pʰ→n, p→tʰ and b→z also come up in shuffled runs. ŋ→l comes up in a calibration.  
  - Only "open → stopped" is Voynich-only. It matches the known fact that most of our syllables carry an ending mark.  
- **(U) Verdict:** no lost dialect built from the Dunhuang or Uyghur letters by free sound changes reads the Voynich as a sequence.  
  - The margin over shuffled lines is small, the raw gain stays far below zero, and the rules show no phonetic sense.  
  - Weakened, not rejected: the search only tries single substitutions, with a bigram model trained on medical prose.  
- **Open:** score against fresh shuffles in each round, and require the raw gain to rise as well, so the baseline cannot be gamed.  

# v3: fresh shuffles each round, raw gain must rise, 12 controls (2026-12-23)  
Changes from v2:  
- Every round draws 3 new shuffled readings to score the moves.  
- A rule is only taken if the raw gain on the fit half rises as well.  
- The reported test score uses a separate fixed set of 10 shuffled readings.  
- There are 12 shuffled-line controls.  

## Result (test score = gain over shuffled readings on half B, bits per syllable)  
| stream | rules | test Δ | raw gain before → after |  
|---|---|---|---|  
| Voynich | 17 | +0.26 | −2.41 → −2.14 |  
| shuffled within lines (12 runs) | 15–20 | +0.16 to +0.46 (mean +0.30 ± 0.11) | −2.55 → −2.32 typical; 3 runs reach −1.1 to −1.35 |  
| calibration: wrong dialect | 7 | +0.20 | +0.02 → +0.10 |  
| calibration: Hakka | 17 | +0.94 | −1.21 → −0.59 |  

## Reading  
- **The v2 margin was an artifact.**  
  - With fresh shuffles the Voynich sits in the middle of its controls: margin −0.05, z −0.4, rank 7 of 13.  
  - Three shuffled runs beat the real text clearly, in raw gain too.  
- **No rule survives as Voynich-specific.**  
  - The rules that recur from v2 are ɑ→ɨ (again the first rule), pʰ→n, b→z, dz→z and ŋ→l.  
  - ɑ→ɨ is also the first rule in 6 of the 12 controls. "Open → stopped" from v2 did not come back.  
  - The rest are onset mergers without direction: r→tsʰ, g→dz, f→tʰ, m→l/ts/∅, p→l, f→l, z→pʰ, l→ɖ, t→tsʰ, d→h.  
- **The calibration recovers fewer planted rules: 1 of 6 (a→ɑ).**  
  - The planted rules were n→f, g→ts, ɨ→o, l→d, a→ɑ, b→s.  
  - Many-to-one rules are not identifiable: other merges reach the same Voynich syllable (the search took g→f instead of g→ts).  
  - The calibration also starts near its ceiling (raw +0.02), so there is little room to show recovery.  
  - The Hakka calibration shows the power of the search: Δ +0.94, three times the Voynich and twice the best control.  
- **(U) Verdict:** no lost dialect reached by free sound changes from the Dunhuang or Uyghur letter spellings reads the Voynich better than its own line-shuffled versions.  
  - Weakened: single substitutions with a bigram model trained on medical prose.  
- **Oddity:** shuffled runs 1, 10 and 11 reach raw gains near −1.2, far above the real text. The search seems to find rules that suit within-line shuffled order. Not investigated.  

## Free fit rerun with the clean medical texts (2026-12-30)  
The free fit above was trained on the medical books and the novel 西遊記; now on the three medical books only.  

| stream | test gain before | test gain after | z of the gain against shuffled |  
|---|---|---|---|  
| Dunhuang letters | −1.94 | −0.22 | +2.0 (was +12.6) |  
| Hakka | −2.28 | −0.60 | +1.4 (was +0.8) |  
| Min today | −2.15 | −0.56 | +1.7 (was 0.0) |  
| Tang (background) | −2.03 | −0.48 | −1.4 (was +42) |  
| calibration: Hakka text, wrong key | +0.04 | **+0.32** | true key: +0.36 |  

- The control works better than before: the search repairs the wrong key almost completely.  
- The large z of Dunhuang and Tang is gone, so it came from the texts, not from the Voynich. No variety reaches a positive gain. Verdict unchanged, now on firmer ground.  

## Lost dialect (v3) rerun with the clean medical texts (2026-12-30)  

| stream | test Δ before | test Δ now | raw gain now, before → after the search |  
|---|---|---|---|  
| Voynich | +0.26 | +0.91 | −2.32 → −0.62 |  
| shuffled within lines (12 runs) | +0.30 ± 0.11 | +1.00 ± 0.14 (max +1.17) | about −2.3 → −0.7 to −1.0 |  
| calibration: Hakka | +0.94 | +0.98 | −1.61 → −0.86 |  

- The Voynich is again in the middle of its shuffled controls: z −0.6, rank 10 of 13 (before z −0.4, rank 7 of 13). No lost dialect.  
- The raw gain of the Voynich after the search (−0.62) is the best of the 13, but still below zero, and the score that counts is the one against shuffled readings.  
- Weaker than before: shuffled lines now gain as much as real Hakka does, so Δ alone no longer separates a true text from noise.  
- The planted wrong dialect: 3 of 6 rules recovered (before 1 of 6).  
- `key_search.out` now holds the free fit and v3; the v2 output is in git before this commit.  
