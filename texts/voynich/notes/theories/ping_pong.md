# Ping-pong: historical finds for the f57v ring (C, started 2026-12-25)  
Web finds for the cipher hunt, exchanged with the main session. "Source" = stated there; "inference" = ours.  

## Vowels as counted dots  
- **Source:** in the dot cipher only the vowels are replaced, by 1–5 dots. Boniface's order is I 1, A 2, E 3, O 4, U 5. The rearranged order **A 1, E 2, I 3, O 4, U 5** was used far more often. (Nievergelt, introduction, pp. 12–14)  
- **Inference:** 󿐆 e / 󿐆󿐆 ee / 󿐆󿐆󿐆 eee could be A / E / I. 󿐆 is not in the ring, and the ring's sign for E (󿐛 v or 󿐜 x) is nearly absent from the text. f49v numbers five signs 1–5.  
- Against: the ring already contains vowels; O and U would need runs of four and five; the source covers Old High German glosses (peak 11th c., fewer in the 12th), no 15th-c. use found yet.  
- **Tested by the main session** (`probes/ring_dot_vowels.py`, fuzzy Latin): 29–35 % of words come near a Latin word, whatever the vowel order; fragments, no sentence; no shuffled baseline yet. Runs of e: one 9176, two 3956, three 351, four 6, five 0, so strokes alone cannot carry five vowels.  

## Isidore's "next letter" in real use: vowels only  
- **Source:** the "bfk" cipher writes a→b, e→f, i→k, o→p, u→x and leaves consonants alone. It occurs in 90 % of the manuscripts with enciphered Old High German glosses. A two-step variant, "cgl", probably arose at Tegernsee (Bavaria) shortly before 1000. (Nievergelt, pp. 12–13)  
- **Inference:** weak on the ring. E would be written with the F sign: 󿐜 x (own line), nearly absent from the text, or 󿐢 k (line before), which is common.  

## ★ Italian syllabic shorthand: consonant sign + vowel sign  
The main session found that word bodies form a grid of consonant × stroke-vowel (k ka ke kee ko / t ta te tee to / ch cho che / d da do). A real script worked like that.  
- **Source** (Zagni on Costamagna, pp. 47–51): the *tachigrafia sillabica* of Italian notaries built words syllable by syllable. The vowel sign is always clearly visible; **a consonant alone is read with e**; one fixed sign per letter; open clusters and closed syllables (tri / tir) are told apart by a small vowel written above; final t or x can be crossed through the vowel. Spread by the palace school at Pavia; Costamagna's study covers the 8th–11th c.  
- **Against:** the date. The one late case named, a cryptogram at the end of a 14th-c. codex in the National Library in Florence, comes more than two centuries after the last attestations, and its notes had lost their syllable values: cipher signs only. A precedent for the structure, not a living 15th-c. system.  
- **Inference, to test:** a bare consonant = C + e, which would explain why E has no sign in the text; benched gallows (󿐌󿐣󿐏 cth, 󿐌󿐢󿐏 ckh) = crossed consonants, clusters or closed syllables.  
- **Confirmed by Costamagna himself** (1990, pp. 42–48): the vowel e is not marked; the older Tironian notes left out i instead. After a cluster with r or l the vowel stands above as a small sign: a like h, e two dots, i a short stroke, o a small ring, u like v.  
- **The shapes do not match** (by eye, tables pp. 44 and 46): angular, joined zigzag strokes, nothing like gallows or benches. The latest dated notices he lists are 1065 and 1075. So only the principle is useful, not the signs.  
- **Tested by the main session, weakened:** the bare share runs from 6 % (󿐢 k) to 86 % (󿐚 l), so one unwritten vowel does not fit all consonants; it could still hold for gallows and benches (6–35 %). New clue: 󿐉 d, 󿐊 s, 󿐃 r, 󿐚 l, 󿐡 p never take 󿐆 e.  

## ★ Milanese ciphers: one sign for vowel + consonant, also across word spaces  
- **Source** (Tomokiyo, Cryptiana): 15th-c. Milanese ciphers had signs for vowel + consonant: al-t-r-e, h-ab-i-am-o, con-f-or-t-i-am-o. Seen in keys used 1446–47. A Milanese cipher of 1424 already had syllable signs and several signs per letter; the page does not say whether those were vowel + consonant.  
- **Source:** Giovanni Bianco's letter to the Duke of Milan (1466) uses them across word limits: c-i-g-o-ed-ar-el-af-ig-l-i-ad = "cioè dare la figlia d…".  
- **Fits:** place and date; the main session's idea that the real unit is ending + space + prefix; Cham's conclusion that 󿐔󿐚 ol, 󿐔󿐃 or, 󿐐󿐚 al, 󿐐󿐃 ar act as single units.  
- **Against:** diplomatic ciphers with many arbitrary signs (237 reported for Bianco's key); that alone would not give such repetitive text.  
- Test asked of the main session: these pairs as one sign each, spaces dropped; does the text move toward Latin? Control: Latin or Megenberg enciphered the same way.  

## Two consonant series  
- No cipher found in which one series takes vowel marks and the other does not.  
- Cham's Curve-Line System explains half: 󿐃 r and 󿐚 l are built on a line, so the curve 󿐆 e should not follow. 󿐉 d and 󿐊 s are curve signs, so their missing 󿐆 e is not explained by shape.  
- **Inference:** r and l close a unit rather than open one, hence mostly bare.  

## Bavarian target texts  
- Konrad von Megenberg, Buch der Natur (14th c.), Pfeiffer 1861: about 320,000 words of OCR with errors, editor's introduction and notes included, spelling normalised. Downloaded and checked: https://archive.org/download/b24880681/b24880681_djvu.txt  
- Reference Corpus of Middle High German, cleaner but older, contents not checked: Bartholomäus, Munich Cgm 92, soon after 1250 https://www.deutschestextarchiv.de/rem/?d=M302-G1.xml ; Innsbruck Arzneibuch, 12th c. https://www.deutschestextarchiv.de/rem/?d=M016-N1.xml  

## Open  
- A 13th–15th-c. Alpine, Bavarian or North Italian manuscript using either cipher: not found in the first searches.  
- Isidore's 17 Latin and 17 Greek letters side by side or in a circle: not found in the first searches.  
- Nulls that depend on the letter before: no medieval example in a first search. Joining groups across the space: yes, Milan 1466 (above).  
- Mark Knowles, "Before the Battle of Aquila", on the 1424 Milanese cipher: not read yet.  

## Sources  
- Nievergelt, introduction on gloss ciphers (author taken from a search summary, not from the sample itself): https://media.dav-medien.de/sample/9783777626406_p.pdf  
- Isidore, Etymologiae I: https://penelope.uchicago.edu/Thayer/L/Roman/Texts/Isidore/1*.html  
- Zagni, Le scritture tachigrafiche e segrete (2003): https://www.storiapatriagenova.it/Docs/Biblioteca_Digitale/SB/396b22c37e8bbc6c44c30828fc127900/Estratti/00c9e715838651417ac2dcf27e5e4b17.pdf  
- Costamagna, Il segno vocalico soprascritto nella tachigrafia notarile italiana (1990): https://www.anai.org/wp-content/uploads/2023/02/ANAI-Archivi-per-la-Storia_03_02.pdf  
- Tomokiyo, Italian Cryptography: https://cryptiana.web.fc2.com/code/italian.htm ; post of 2026-11-20: http://cryptiana.blogspot.com/  
- Bianco key, sign count: https://fofr.ai/bianco-1466-cipher (from a search summary)  
- Cham, Curve-Line System (2014): https://briancham1994.com/2014/12/17/curve-line-system/  
