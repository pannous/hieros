- Reading notation for collapsed sound classes (2026-12-23): capitals as archiphonemes (K = k/g/ts/tɕ, H = h/x/tsʰ, S/Š = s/ʂ/ɕ, E = e/i; nᵈ kept for d = n/m). Alternative: small capitals ᴋ ʜ ꜱ ᴇ, which clash with IPA (ʜ, ɴ are IPA sounds). Pinyin for rhymes (eng, uang, iang) and for onset-less ones (yan, yang, yuan, wang). Change in probes/read_aloud.py constants.  
- y- before a stem (ykaiin, ychedy) as a prefix in our reading (2026-12-24): the word statistics now count y- as a form of the same prefix as o- and qo- (statistics.md → The prefix follows the ending before it), but read_aloud.py still reads it as the sound ŋ. Reading it as a prefix would change the readings in dictionary.tsv, so it is left as it is until decided.  
- Night-shift cipher loop (2026-12-28): the ring + Isidore shift + backwards variants are close to used up. Weakened so far: shifts carried from word to word (ring, small wheels, sums, autokey), a key per page / line / word, a joint that changes per page, the front mark as the joint, sticky choices, pairs of words, o as Alberti's index. Still open: a shift combined with several signs for one letter, a long key that never repeats (a psalm said along), a key that steps with every letter while letters are written with pieces of different length. Recommended next: stop the loop or turn it to the Chinese reading (eyeball pages), since the cipher side gives only weakenings.  

## Next step after the -edy test (2026-12-31; its match with 行 生 更 fell away without the novel)  
- the novel 西遊記 is in the character counts of the other dialect fits too: repeat them on the medical books alone?  
- o before l follows the word before (after -n, -r written, after -y dropped): is o a helping vowel, and is -y then a vowel? (notes/theories/o_joins_words.md)  
- are -edy, -eedy and -ody one ending in several spellings? (after k, t: e or ee; after ch, sh: e; -ody instead of -edy in pharma and herbal)  
- the link stops at the end of a verse line in medieval verse too (theories/linked_syllables.md): are the Voynich lines verse or chant? repeat it on our own verse texts, and on Chinese mantras in characters  
- -l and -r are at least partly one ending, chosen by the next sign (theories/small_word_al_ol.md): read both as one sound in our key?  

## User's choice 2026-12-31, afternoon popup: all four, in this order  
1. o 󿐔 and y 󿐗 as vowels, as a second key beside ours  
2. more hidden structure: number rows and fixed steps in the circles, star pages, plant labels  
3. what makes the word link: Chinese texts or dialects where sounds change before the next word  
4. the older dialect comparisons without the novel, on medical books only  

## User's choice 2027-01-01, morning popup: all four, in this order  
1. fetch more spells: done, 8,545 spells (theories/linked_syllables.md)  
2. Chinese chant or song texts that write filler sounds between the words: done, no link, fillers are fixed phrases (theories/linked_syllables.md)  
3. Min or Fuzhou texts in Latin letters that write the changed sounds as spoken: done, 200 sentences of Matsu link like Currier A (107 against 129), but 18 pairs return (theories/linked_syllables.md)  
4. what kind of writing removes the returning pairs but keeps one joining rule: done, gaps set by chance (two syllables in every third or fourth word) and a few spellings come closest (theories/linked_syllables.md)  
Answered 2027-01-01: the belief 'foreign words in Chinese syllables or linked speech' keeps both halves, the new evidence is added.  
User's choice 2027-01-01, 11:00, in this order:  
1. look inside the words: the made-up Chinese words cut like the Voynich words: done, with four spellings a syllable the halves hide as well  
2. the link as loose as in real Matsu speech, close sounds with one sign: done, one setting fits link, pairs and word counts; the inside of the word is still too hard to guess  
3. more spoken Min texts with the changed sounds written: done, one more writer (essays, 1,549 syllables) who does not link, 8 against 109; no longer text found  
User's choice 2027-01-01, noon, in this order (belief 'written down by ear' added):  
1. look for groups of about four Voynich words that could be spellings of one syllable, written out with glyphs before any test: done, groups of four are there, but joining them brings no pairs back (12 instead of 10)  
2. real letters for the spellings instead of numbers: does the inside of the word become easy?  
3. old Chinese written down from hearing: how many spellings does a syllable get?  
Added 12:50: first join the endings too (every joining of signs, learnt on half the leaves, judged on the other half); last: a kind of Chinese text with few returning pairs by nature.  
Both done: no joining of signs brings the pairs back; Tang poems come nearest but still have 56 fixed pairs against 0 to 5 (theories/linked_syllables.md). Points 2 and 3 are still open.  

## User's choice 2027-01-01, 14:00: all four, in this order (the question on the belief 'four spellings' was skipped, so it stays as it is)  
1. signs that change beside the neighbouring word: the script run stopped after its first row, no result  
2. words out of order: done, no other reading order (theories/expected_pairs.md)  
3. old Chinese written down from hearing: how many spellings does a syllable get?  
4. real letters for the spellings  
Then the user stopped all Python scripts: for now only reading by eye.  
