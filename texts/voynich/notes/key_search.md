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
