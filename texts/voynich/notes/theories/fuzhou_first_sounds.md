# The link between words as Fuzhou Min speech: endings that change the next first sound (C, 2026-12-29)  

Idea: in spoken Fuzhou (Eastern Min) the end of a syllable changes the first sound of the next one, but only inside a phrase. A foreigner writing by ear would write the changed sounds. Rules (from general knowledge of the dialect, not yet checked against a grammar):  

| the syllable before ends in | the next first sound changes |  
|---|---|  
| a vowel | p > β, t s > l, k h > nothing, ts > ʒ |  
| ŋ | p > m, t s l > n, k h and no consonant > ŋ, ts > ʒ |  
| ʔ | no change |  

## For  
- Strength of the four word edges, millibits (`probes/word_edges.py chinese liaison`, 西遊記 in Fuzhou readings):  

  | text | end → next start | start → next end | start → next start | end → next end |  
  |---|---|---|---|---|  
  | Currier A | 130 | 2 | 40 | 6 |  
  | Currier B | 239 | 2 | 57 | 9 |  
  | Fuzhou, dictionary readings | 14 | 14 | 23 | 10 |  
  | Fuzhou as spoken, phrases of 1 to 3 syllables | 230 | 6 | 37 | 10 |  
  | Fuzhou as spoken, phrases of 1 to 4 | 307 | 6 | 30 | 10 |  

  The first natural rule of a Chinese dialect that gives the Voynich's pattern; earlier matches needed a planted cipher shift or a planted front piece.  
- It would stop at a pause: the Voynich link stops at the line end and at a drawing.  
- The same stem looks different after a pause and inside the line (`probes/word_edges.py stems`). Share of the bare stem, all others have a sign in front (t, d, y, p, l …):  

  | stem | line start | after -y 󿐗 | after -n 󿐁 | after -r 󿐃 | after -l 󿐚 |  
  |---|---|---|---|---|---|  
  | B shedy 󿐊󿐏󿐆󿐉󿐗 | 10 % | 56 % | 92 % | 93 % | 94 % |  
  | B chedy 󿐌󿐏󿐆󿐉󿐗 | 7 % | 38 % | 74 % | 67 % | 67 % |  
  | B chey 󿐌󿐏󿐆󿐗 | 14 % | 35 % | 82 % | 66 % | 68 % |  
  | A chol 󿐌󿐏󿐔󿐚 | 21 % | 54 % | 82 % | 87 % | 88 % |  

  (words up to two signs longer than the stem)  

## Against  
- The direction does not fit yet. Fuzhou loses first sounds after a **vowel**; the Voynich ch-/sh- stems are bare after -n, -r, -l and dressed after -y. aiin 󿐐󿐀󿐀󿐁 and ol 󿐔󿐚 go other ways again, and aiin after -s, -r is mostly a split word.  
- The phrase length 1 to 3 was picked after seeing the numbers. Start → next start stays below Currier B (37 against 57).  
- A match in strength is not a match in kind: many rules give a joint of this size.  
- The text here is one syllable per word, the Voynich word is not simply one syllable.  
- Whether Fuzhou did this around 1400 is unknown to me; to be looked up.  

## Next (ask the user first)  
Fit which Voynich endings are the vowel, ŋ and ʔ class and which first signs are the plain and the changed sounds, on odd pages, and check the pairs on even pages.  
