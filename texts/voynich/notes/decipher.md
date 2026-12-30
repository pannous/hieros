# Copy-free decipherment (2026-12-23)  
Probe: probes/decipher.py → probes/decipher.out. No parallel text. One Voynich word = one character; its sound is its first readable syllable. Sound = graded similarity, best of Hakka, Min 1604, Wu 1853, Cantonese, Tang, Dunhuang letters. References: medical (sampled), buddhist, dharani, verse.  

## Verdict  
(C) Neither method can decide anything at this corpus size: both fail their own calibration. The Voynich results are null, but so are the results on a Chinese text written in Hakka through our key. Weakened, not rejected (theories/weakened_ideas.md).  

## A Function words by position profile  
Each word or character gets a profile from the text alone: position in the line (first, second, middle, second-last, last), how frequent its left and right neighbours are, its own frequency, and how evenly it spreads. Grammar characters (之 也 以 不 其 者 而 於 為 所 乃 則 曰 此 一 二 三 …, ≥ 20 occurrences) are paired one to one with the 60 most frequent words by profile. Then: do the pairs sound alike?  

| cipher | medical | buddhist | dharani | verse |  
|---|---|---|---|---|  
| Voynich | +0.2 | −1.4 | −0.5 | +0.1 |  
| Voynich shuffled within lines | +0.5 | +0.1 | −0.6 | +0.1 |  
| planted Hakka, 30 % noise | +1.2 | +1.0 | −0.4 | +0.9 |  
| planted Hakka, 60 % noise | +0.9 | +2.8 | −0.5 | +1.9 |  

The cells are z of the pairs' mean sound against 1000 random pairings.  

- The planted text, deciphered against another part of the same genre, barely finds its own function characters. Profiles of 15 numbers do not single out 之 or 也, partly because our key merges homophones into one Voynich syllable.  
- Voynich pairs are at chance. Examples with medical text: ol 󿐔󿐚 ᴵˡ ↔ 有 (Hakka iu, Wu ɦiɤ, Cantonese jau; sound +2.98); okeey 󿐔󿐢󿐆󿐆󿐗 ᴵKEⁿ ↔ 此 (+2.48); cheey 󿐌󿐏󿐆󿐆󿐗 HEⁿ ↔ 則 (+1.49). The rest sound unlike their partners. ol ↔ 有 and okeey ↔ 此 are curiosities, not anchors.  

## B Joint decipherment (Snyder, Barzilay & Knight 2010, simplified)  
- Context vectors: 400 units per corpus, ±1 neighbours, PPMI, SVD 30.  
- Procrustes alignment on 40 mutual-best anchors, 10 rounds. Score = standardised cosine + standardised sound.  
- The mapping is fitted on half A of the folios. Half B is used to test it, and is also fitted separately.  

| run | held-out bigram z | A/B agreement | A/B agreement, context only | sound of the context-only mapping |  
|---|---|---|---|---|  
| Voynich / medical | +2.8 | 0.21 (z +25) | 0.01 (z +0.8) | z +0.3 |  
| Voynich / buddhist | +4.4 | 0.23 (z +27) | 0.01 (z +0.8) | z −1.1 |  
| Voynich / dharani | −1.5 | 0.17 (z +22) | 0.00 | z +1.0 |  
| Voynich / verse | +2.6 | 0.09 (z +11) | 0.00 | z +0.0 |  
| shuffled within lines (4 genres) | +0.8 … +4.9 | 0.12–0.24 (z +15 … +29) | ≤ 0.01 | z −1.7 … +1.3 |  

Columns:  
- held-out bigram z: the mapping's translation of half B, scored by Chinese character bigrams, against the same characters permuted over the words.  
- A/B agreement: the share of the 100 most frequent words that the two halves, fitted apart, map to the same character.  
- sound of the context-only mapping: do the pairs found by context alone sound alike?  

What the columns show:  
- The high A/B agreement comes from the sound prior alone: both halves pick the best-sounding character. Shuffled text agrees just as well, and the context-only fits agree on 0–1 %.  
- The held-out bigram z is noisy and as high for shuffled text.  
- Calibration recovers 21–33 % of the true mapping with sound and context together (chance 0.2–0.8 %), but only 0–2 % with context alone.  
- Power of the context part alone: Procrustes fitted on half of the true pairs of the planted text (38–55 anchors) puts the true character among the 10 nearest for the other half in 0.25 (medical, no noise) and otherwise 0.00–0.06 (chance 0.025). Context spaces of ~10⁴–10⁵ tokens, with homophones merged by the key, are not similar enough to align, even when the language is right.  

## What would give it power  
Several things could:  
- far larger reference corpora, and a cipher text of the same size;  
- wider contexts, or document-level co-occurrence (section, folio) instead of ±1 neighbours;  
- a syllable-level rather than word-level cipher unit;  
- seeding with secure anchors, such as numbers, labels with pictures, or month names.  

The section-topic and label approaches (probes/topic_labels.py, separate) provide exactly that last kind of anchor.  

## Rerun with the clean medical texts (2026-12-30)  
Without the novel in the medical part the Voynich is still like its own stirred lines. Context plus sound, z of the top line: Voynich +0.4, stirred lines +0.5, planted Hakka with 30 % errors +9.6 (before +2.8, +2.7, +4.7). Function words, sound z: Voynich +2.1, stirred −0.1, planted Hakka +3.0 at 30 % and +1.1 at 60 % errors (before +0.2, +0.5, +1.2, +0.9); the pairs behind the +2.1 change with the text (cheey 󿐌󿐏󿐆󿐆󿐗 was 則, is now 有), so nothing to read from it. Conclusion unchanged.  
