# The 17 signs as musical notes: a detour (2026-12-26)  

Nothing here is proven. It is a set of parallels to the f57v ring and a toy to listen to.  
Player: https://claude.ai/code/artifact/62dab8d6-3d3e-4dad-9b6a-1f43629100f1 (source: probes/melody.html, probes/melody_build.py)  

## Where 17 notes existed  
| | when, where | notes | named by | drawn as |  
|---|---|---|---|---|  
| Safi al-Din al-Urmawi, Kitab al-Adwar, "Book of Cycles" | 13th century, Baghdad | 17 steps, 18 with the first note repeated | abjad letters as numbers, 1 ا to 18 يح | circles, for the modes and the rhythms |  
| Prosdocimus de Beldemandis | Padua 1413 | 7 plain + 5 flats + 5 sharps = 17 | letters A–G with signs | division of a string |  
| Ugolino of Orvieto | second quarter of the 15th century | the same 17 | the same | the same |  

- 17 or 18: with notes both counts are right, the 18th is the first one again.  
- Letters in alphabet order, used as numbers, on a circle: this is al-Urmawi's way and the way of the ring.  

## The sign before A  
- The medieval scale (gamut) starts one step below A with a sign of its own, the Greek Γ: Γ A B C D E F G a b c …  
- The ring does the same if read by shape: 󿐔 stands before 󿐚 = α = A, then 󿐉 = B, 󿐃 = C, 󿐛 = D, 󿐜 = E, 󿐢 = F, 󿐄 = G. This is a reason for "0/1" at 󿐔.  
- Against: 󿐔 does not look like Γ, and the gamut goes on to 20 notes, not 17. After G it starts again with a; the ring goes on with I, L, M.  

## Byzantine music  
- **Note names** Πα Βου Γα Δι Κε Ζω Νη hide Α Β Γ Δ Ε Ζ Η. 󿐛 looks like Δ and stands fourth, as Δι does. But the names date from about 1814, too late.  
- The modes were counted α β γ δ long before, so a Δ for "fourth" is possible in the Middle Ages.  
- **𝁤 = ekstrepton** ("turned out"), a sign for the manner of singing, not a note. It resembles part of 󿑪 (@170). One likeness of shape, no more.  
- **Neumes** say how far to move from the note before (stay, one up, two down), not which note. That is the "gap is the letter" idea (notes/theories/weakened_ideas.md) in real use.  

## Is there a melody in it?  
- For: words are built like groups of notes. In 9,130 chants equal neighbours are about as common as in the Voynich, each line has its own small stock, and the next sign is easy to guess (h2 about 2.4–2.5, Voynich 2.1, Latin prose 3.3).  
- Against: near twins (chedy shedy) are ten times rarer in chant. Voynich signs have fixed places in the word, which we do not know from melodies. No staves, no instruments in the book.  
- No key can be checked by ear: other keys give other tunes that sound no worse. On f78r 56 % of the moves are small with the gamut key squeezed into one octave (forty shuffled keys: 27 to 81 %), and 20 % with all 17 notes (shuffled: 9 to 39 %).  
- What does not depend on the key is the pattern of repeats. If a known chant had the same pattern, that would be a sign. Not tested.  

Details and counts: notes/theories/ping_pong.md, "Melodies written in letters" (probes/chant_letters.py).  

## Can the notes of a word sound together?  
- With the notes in ring order, all 17 shifts and six scales tried, no key turns every word into a chord. (33,544 words with two or more different notes.)  
- Five notes (A C D E G) never clash. At shift +16, 55 % of the words are plain major or minor chords or part of one.  
- White keys: at most 32 % such chords (from A, shift +2); at most 89 % without a clash (from G, shift +14). Half tones: at most 17 % and 29 %.  
- Mixed-up rings do as well as the real one, so this says nothing about the ring. Counts: probes/melody_harmony.out.  
- Idea of the user: the bench is a sharp. There is no separate flat sign, but there are two benches, 󿐌󿐏 (ch) and 󿐊󿐏 (sh) with a plume; the plumed one could be the flat. Both can be heard in the player. Not tested.  

## One word = one chord (user and assistant agree, 2026-12-26)  
- One sign = one note of a tune makes little sense: signs have fixed places in the word (󿐝 first, 󿐗 last), the notes of a tune do not. A chord is always written in the same order, so fixed places fit it better.  
- In a chord the order of the signs, the place of a held sign and the silent bench are no longer heard: chey and cey sound alike. The player can let the bench roll the chord.  
- A word with a second tall sign, or with 󿐝 further inside, is played as two chords: tchdoltdy (f78r, line 15) = tchdol + tdy. Such words are probably two words written together.  
- Signs written twice in a row strike the same chord twice: olol = ol + ol, oror = or + or (user).  
- A letter that comes twice in one chord, not side by side as a group, is played in both octaves (user).  
- Where o and a share a note (all the ring keys), a sounds one octave away (user), in the nearest octave that no other sign has: mostly below o. One octave above would be the note of m 󿐄 (7 places on), so a and m in dam would sound alike.  
- "Chord: like a harp" plucks the signs one after another in writing order and lets them ring together; e, i and the bench h are short rests between the strings.  
- "Perfect key" (probes/melody_perfect.py): 17 letters, 17 different notes, home note D for 󿐗, open C for 󿐁. 93 % of all words have no clashing notes, in the Isidore key 81 %. Letters were placed freely, so it says nothing about the manuscript.  

## daldy, heard as the end of a song (user, 2026-12-26)  
- 󿐉󿐐󿐚󿐉󿐗 (daldy) in the Byzantine key: same, same, one up, back, a third down (sol sol la sol mi). The first notes of "Silent Night" are sol la sol mi.  
- Where the tune gets too low, the player lifts the last note by an octave: sol sol la sol, then up a sixth (f38v, f68v2, f112v). That is close to "Happy Birthday".  
- 18 times in the manuscript, 9 of them the last word of a line (f13r, f38v, f48r, f68v2, f75r, f81v, f89v1, f103r, f112v). Never in the last line of a page; in the line before it on f38v, f79v, f112v.  
- The steps are guesses, so the tune is ours; the place at the end of the line is the manuscript's.  

## Sources  
- al-Urmawi: https://muslimheritage.com/safi-al-din-urmawi-theory-music/ , manuscript https://www.qdl.qa/en/archive/81055/vdc_100108803339.0x00007a , 17 and 18 https://toc.ui.ac.ir/article_29736_0be7167d32c941d14be0a1ef041a046b.pdf  
- Prosdocimus: https://chmtl.indiana.edu/tml/15th/PROPAR_TEXT.html , Ugolino: https://www.academia.edu/291975/Pythagorean_intonation_and_the_rise_of_the_triad  
- The gamut, the Byzantine note names and the neumes: from memory.  

## Do re mi and the ring (2026-12-26, worked out by hand, no test)  
- In the 1400s there were six syllables, ut re mi fa sol la (Guido). Si and do came only around 1600. Six-note ladders start on G, C and F, so one note has several names (C fa ut).  
- With o 󿐔 = Γ ut, the bottom of the medieval scale: 󿐔 Γ ut, 󿐚 A re, 󿐉 B mi, 󿐃 C fa, (󿐛 D sol), (󿐜 E la), 󿐢 F, 󿐄 G, 󿐠 a, (󿑩 b), 󿐣 c, 󿑏 d, (󿑪 e), (󿑫 f), 󿐗 g, 󿐌 aa, (󿑀 bb). Rare signs in brackets.  
- 󿑩 and 󿑀, an octave apart, fall on b and bb. These are the only two places of the old scale with two notes each (soft b = fa, hard b = mi). The low B has only one (mi), and its sign 󿐉 is common.  
- Against: 󿐛 󿐜 󿑪 󿑫 (D, E, e, f) are just as rare and ordinary notes. Seen only after the fact.  
- daiin 󿐉󿐐󿐀󿐀󿐁 is a clean three-note chord in every seven-note key (n read as 󿑏): B G D here, C A E in the Isidore key.  
- Gam·ut (user): o 󿐔 is only the gamma ("gam"), l 󿐚 is ut. Then 󿐉 re, 󿐃 mi, (󿐛 fa), (󿐜 sol), 󿐢 la, 󿐄 si, 󿐠 ut, (󿑩 re), 󿐣 mi, 󿑏 fa, (󿑪 sol), (󿑫 la), 󿐗 si, 󿐌 ut, (󿑀 re). The word ol 󿐔󿐚 is then gam-ut. Own key in the player, with gam = low G and ut = C (the assistant's choice of pitch).  
