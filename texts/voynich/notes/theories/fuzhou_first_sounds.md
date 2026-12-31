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
- Whether Fuzhou did this around 1400: looked up 2026-12-31, no source dates it (linked_syllables.md).  

## Fitted sound classes (user's choice, 2026-12-30): weakened  
Test: `probes/liaison_classes.py` (+ .out). Every ending is one of three kinds: it keeps the next first sound, or changes it by table one or table two. All three must share one stock of plain first signs. Learnt on odd leaves, judged on even leaves. Score: how much of the link the three kinds hold, against a free table with a row for every ending.  

| text | inside the line | line start counted as the kept sound |  
|---|---|---|  
| Currier A | 83 % (luck 57–75) | **56 %** (luck 44–61, 7 of 20 as good) |  
| Currier B | 85 % (luck 61–80) | **72 %** (luck 54–73, 1 of 20 as good) |  
| Fuzhou with its sound changes | 90 % | 89–91 % (luck 48–61) |  

- The line start is what decides. In Fuzhou the sound after a pause is the plain one, and the test finds the right kinds by itself (vowels, ŋ, ʔ) with rules such as t > n, k > ŋ, t > l. In the Voynich the signs at the line start are not the plain stock behind the others.  
- The fitted Voynich tables make no sense as sounds (d 󿐉 > ch 󿐌󿐏, q 󿐝 > l 󿐚) and differ between A and B.  
- The good score inside the line says little: the luck rows share no signs at all, so any text with a common stock of first signs beats them.  
- What stays: three groups of endings hold about 85 % of the link inside the line. In B they are -y 󿐗 -o 󿐔 | -n 󿐁 -r 󿐃 -s 󿐊 | -l 󿐚 -d 󿐉; in A -y -o | -r -s -m -d | -l -n. That is the known habit (after -y qo-, after -n and -r o-, after -l often nothing).  

Weakened: the Voynich word link as first sounds changed in speech, with full sounds after a pause. Not covered: a line start with its own marks (d, s, t, y put in front as a writing habit), which would hide the plain sounds.  

## Line-start marks taken off (2026-12-30, user's choice; `probes/liaison_classes.py marks`)  
d, s, t, y taken off the first word where the word is rarer inside the lines with the mark than without (467 lines in A, 1,056 in B). The fit gets worse: A 49 % (luck as good 18 of 20), B 65 % (14 of 20); with the marks on it was 56 % and 72 %. The marks were not what hid the plain first sounds. Weakened a second time.  
