# Voynich handover (2026-12-29)  

## Read first  
1. notes/facts.md (slim; a hook repeats its top), then notes/theories.md, notes/theories/weakened_ideas.md (tail), notes/theories/uyghur.md, notes/chinese_facts.md, open-decisions.md  
2. After a fresh start: re-read 17.md, 18.md and notes/theories/seventeen_europe.md in full and look at the f67v / f57v images (user rule)  
3. Memory index (MEMORY.md) holds the user's working rules: insight before test (popup), no word-by-word readings, no Old Mandarin, Bavarian first, ring place 11/12 = •s, no keys with holes, syllable→digit not sign→digit, edit beliefs.md only after agreement  

## Three rival frames  
(a) European cipher (f57v ring + Isidore's next-letter shift), (b) the user's: EVA ≈ plain letters, language Chinese, (c) magic nonsense.  

## What the user decided this session  
- Cipher night loop: leads used up (open-decisions.md); Alberti index, joint rule per page weakened  
- "sad. what about uygur" → all three Uyghur angles → then "Back to Uyghur Chinese" → after tests "Other sign keys by eye" → then **"Back to plain Chinese"** (current direction)  

## Where the work stands (all committed and pushed)  
- probes/uyghur_sutras.txt: 444 whole words / 844 syllables of Yuan-period Chinese sutras in Uyghur letters, typed off the Kyoto edition (texts A–E, G, H; B, D, E are copies of one sutra). Real running Chinese: use it as a control text  
- uyghur_sutra_page.py: fingerprint vs Voynich (distance 1.46, sutras sit with Chinese joined into words 0.8–1.0); `eye` mode reads Voynich lines in Uyghur letters under 5 sign keys → all unreadable  
- silk_road_scripts.py `sutras`: key fit on the running sutras 3.66 bits, mid-pack (Cantonese best 3.50)  
- syllable_contact.py: last block, word-edge link in the sutras 0.048 bits ≈ Latin words, Voynich 444-word stretches median 0.179  
- Weakened this session (weakened_ideas.md): joint rule per page; o as Alberti index; fixed word pairs as Chinese compounds; Turkic harmony language; final -l/-r as Uyghur final vowel; simple sign keys into Uyghur letters; page readings rerun on medical texts only (luck level)  
- More Uyghur-letter text exists only in the paid book Shōgaito et al. 2015 (U 5335, Brepols)  

## Open (plain Chinese)  
- paragraph openers p- as 本 / 凡 (theories/paragraph_openers.md) — single-word reading, ask the user first  
- planet labels shey/sheey = 先, cheey = 千 (planet_labels.md)  
- Voynich word-edge link as written-out tone sandhi or a cipher joining rule over Chinese  
- TODO.md: sequence_fit's "medical" genre includes 西遊記 — rename/drop and rerun  

## Scheduled job (dies with this session — recreate if the user wants it)  
Cron 08724ed2, `7,37 * * * *`, session-only, prompt:  
"Night shift, Voynich plain Chinese reading (texts/voynich; user's choice 2026-12-29: "Back to plain Chinese" after the Uyghur-letter angles were weakened). Work on the European-letter reading of Chinese in the core dialects Min, Wu, Hakka, Cantonese, Tang (no Old Mandarin; trust Dunhuang). Keep probes/uyghur_sutras.txt (444 words of real Chinese in Uyghur letters) as a control text where a real running Chinese text helps. First re-read notes/facts.md and grep notes/ and probes/ (chinese_facts.md, key_search.md, genre_sequence.md, theories/weakened_ideas.md, open-decisions.md) so nothing is measured twice; pick an open point not yet tested; extend existing probes rather than adding scripts. Never word-by-word readings: read across neighbouring words; a Voynich word is neither one European word nor simply one syllable. On anything readable: stop, write it out in full with EVA + glyphs + reading and ask the user by popup before testing. Weakened ideas go to notes/theories/weakened_ideas.md; commit + push progress. If no untested lead is left, say so and do nothing."  

## Uncommitted user edits  
None in texts/voynich at handover time (git status clean).  
