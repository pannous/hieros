# Sequence test, calibrated (2026-12-23, probes/sequence_fit.py → probes/sequence_fit.out)  

The question is whether Voynich syllable sequences follow the character sequences of the old texts read through our key. Each old variety (Min 1604, Min today, Wu 1853, Tang, Cantonese, Hakka; no Old Mandarin) writes the old texts with our key: each character becomes our best-matching syllable (freq_candidates.character_classes; a tie goes to the more frequent Voynich spelling). A bigram model is trained on half of the text runs (394k characters) and scores the Voynich stream.  
- **Score:** the bits per syllable that the previous syllable saves.  
- **Negative control:** the same variety with its readings shuffled across characters, 20 times; z is the real score against those shuffles.  
- **Positive control:** the other half of the old texts, written as Hakka, with part of the syllables replaced by random Voynich syllables.  
- **Vocabulary:** 507 syllables. 10,896 Voynich bigrams inside words, 37,908 along lines.  

## Result (z against shuffled readings)  

| variety | Voynich, inside words | Voynich, along lines |  
|---|---|---|  
| Min 1604 | −0.0 | −0.9 |  
| Min today | −0.2 | −0.8 |  
| Wu 1853 | +1.0 | +0.2 |  
| Tang | −0.1 | +0.5 |  
| Cantonese | −0.9 | −1.3 |  
| Hakka | +0.1 | −0.0 |  

Positive control, Hakka text scored by the Hakka model:  

| noise | z |  
|---|---|  
| 0 % | +14.5 |  
| 30 % | +14.3 |  
| 60 % | +6.4 |  
| 90 % | +0.9 |  

Read by the other five varieties' models, the same Hakka text gives at most +1.3.  

## What it means  

- **The test is sensitive.** Unlike the inventory test (fit_calibration.out), it finds a real dialect stream even with 60 % of its syllables wrong.  
- **The Voynich shows nothing.** No variety's sequences predict the Voynich syllable sequences better than its own shuffled readings: not inside words, not along lines. Under the current key, the Voynich is not one of these six varieties written syllable by syllable, at least not with fewer than about 60 % of its syllables misread.  
- **The test is specific to one dialect.** A Hakka text is invisible to the Min, Wu, Tang and Cantonese models. A variety outside these six, or a key that is wrong in a different way for every syllable class, could still escape it. So the Chinese hypothesis is weakened, not rejected.  
- **An unstable early result was noise.** A first run with 5 shuffles and random tie-breaking gave Min today +3.1 inside words. It vanished with 20 shuffles and fixed tie-breaking.  
