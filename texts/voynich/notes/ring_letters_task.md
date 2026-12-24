# Task: solve the f57v ring (brief for a separate session, 2026-12-24)  
**Goal (user):** understand the ring before more of the text. If the ring is an alphabet list, it gives us the sound value of every Voynich sign in it. Fill the gaps below. Be creative: internet research, photo analysis, thinking, "some Sudoku".  

## Read first  
- `notes/theories/seventeen_europe.md`: the whole current idea, with tables and sources (most important)  
- `notes/theories/f57v_dial.md`: shapes of each sign from the scan, slots 10, 13, 14, 17 in detail, the layout of the page  
- `notes/facts.md` → "f57v ring"; `number_abc_mapping.txt` (the user's own tentative letter values, read only)  
- `notes/theories/f49v_numerals.md`, `notes/theories/f57v_f66r_link.md`: the other two sign lists  
- `AGENTS.md` and, in the notes folder, how findings are filed  

## Data (not in git, so use the absolute paths)  
- Scans: `/Users/me/Documents/uruk_egypt.nosync/texts/voynich/probes/data/yale/` (f57v.jpg full page; ring_top_left.png, ring_top_right.png; slot10_parts.png; ring/ = the ring unrolled, see `probes/ring_gaps.py`; f66r.jpg)  
- Isidore, Etymologiae I, Latin: `/Users/me/Documents/uruk_egypt.nosync/texts/voynich/probes/data/isidore/etymologiae_1_lacuscurtius.html`  
- Transcription: `voynich.zl3b.txt` through `probes/voynich_corpus.py`  

## What we have  
The ring: 17 signs, written 4×: 󿐔 󿐚 󿐉 󿐃 󿐛 󿐜 󿐢 󿐄 󿐠/󿐡 󿑩 󿐣 󿐃 󿑪 󿑫 󿐗 󿐅/󿐌 󿑀 (EVA o l d r v x k m f/p @169;v t r @170 @171 y c @172).  
Isidore I.iii–iv lists 17 first Greek letters (Α Β Γ Δ Ε Ζ Ι Κ Λ Μ Ν Ο Π Ρ C Τ Φ) and 17 "legitimate" Latin letters (A B C D E F G I L M N O P R S T U), and in the same chapter says that Α rolls on to Ω and Ω folds back to Α.  
Current favourite (user's idea): **each sign is the result of the line before it** (number, Latin letter, Greek letter), the ring closing on itself.  

| line | letters | sign | state |  
|---|---|---|---|  
| 1 | A Α | 󿐚 | good: α turned upright |  
| 2 | B Β | 󿐉 | good: two bowls |  
| 3 | C Γ | 󿐃 | weak |  
| 4 | D Δ | 󿐛 | good: Δ without base |  
| 5 | E Ε | 󿐜 | **gap** |  
| 6 | F Ζ | 󿐢 | weak |  
| 7 | G Ι | 󿐄 | **gap** |  
| 8 | I Κ | 󿐠/󿐡 | weak |  
| 9 | L Λ | 󿑩 | good: L 9 Λ, the full line written out |  
| 10 | M Μ | 󿐣 | good: two posts, two loops |  
| 11 | N Ν | 󿐃 | **gap** |  
| 12 | O Ο | 󿑪 | **gap** |  
| 13 | P Π | 󿑫 | weak |  
| 14 | R Ρ | 󿐗 | weak |  
| 15 | S C | 󿐅/󿐌 | good: lunate sigma |  
| 16 | T Τ | 󿑀 | weak, looks like a small Y |  
| 17 | U Φ | 󿐔 | weak; as Ω it opens "omega, alpha" |  

These judgements are by eye and partly made after the fact. Treat them as open, not as settled.  

## Gaps and open questions  
1. The four gaps and seven weak lines.  
2. Why the step of one line? Other explanations: a zero or start sign; 󿐔 = Ω outside the list; a table with columns read wrongly by a copyist.  
3. Why is only line 9 written out with its number? Do 󿑪, 󿑫, 󿑀 hide a number too (medieval digits, Roman, Greek)?  
4. The rival idea: 󿐜 = the old sixth letter Ϝ, missing in the f49v column (needs a different count).  
5. 󿐃 twice (slots 4 and 12): really the same sign? (the v101 transcription writes copy 1 differently)  
6. Why four copies, and why do slots 9 (f/p) and 16 (and 3 in copy 1) vary?  
7. The innermost ring opens with 18 single signs: o v l r m aiin d @170 c f s y l k x l r @171. The same alphabet in another order? By vowels and consonants, by Isidore's classes (vowels, semivowels, mutes)?  
8. The signs of the text that are not in the ring: 󿐐 a, 󿐆 e, 󿐀 i, 󿐁 n, 󿐊 s, 󿐏 h, 󿐝 q. Variants of ring signs, or H K Q X Y Z?  

## Ideas to start from (use, change or drop them)  
- **How the letters really looked:** drawn alphabets in manuscripts of Isidore, Hrabanus Maurus (De inventione litterarum), Bede (Greek letters as numbers), Greek alphabet tables made by Latin scribes with columns for shape, name, number and Latin value, 9th–15th c. Such tables often have odd shapes. Compare those, not modern print letters.  
- **Medieval digits** of the 13th–15th c. (4 like a loop, 7 like Λ, 5 like 4) and Greek numerals, since 󿑩 has a 9 in it.  
- **Turned, mirrored and joined letters:** a sign on a ring may be rotated; try all quarter turns and mirror images.  
- **Sudoku:** keep the good lines fixed and let the rest move under rules (ring order, one value per sign, 󿐃 twice, f/p in one slot, f49v and f66r order, frequencies in the text).  
- **Blind look:** let fresh subagents name the letter a sign looks like from the bare crop, without telling them the theory. That separates what the eye sees from what we hope for.  
- **Rival alphabets:** full Latin 23, Greek 24, Hebrew, runes, Glagolitic, Georgian, Coptic, other cipher alphabets of 1400–1450. If one fits better than Isidore, say so.  

## How to work  
- List candidates first and look at each one; chance is a side note, not a filter. But say plainly what doesn't fit, and if the whole idea fails, say that.  
- Always show EVA + glyph + letter. Mark (U) for user ideas, (C) for ours, and "from memory" where not looked up. Give sources.  
- Results go to a new file `notes/theories/ring_letters.md`. Don't edit `seventeen_europe.md`, `beliefs.md`, the user's own files or READMEs: the user and the parent session work on them.  
- Scripts in `probes/`, downloads and crops in `probes/data/` (ignored by git). Never /tmp.  
- Generic User-Agent for downloads; never send personal details to websites.  
- You share this folder with the parent session and the user (a separate worktree could not be made). Write only your own new files: `ring_letters.md`, new `probes/ring_letters*.py`, `probes/data/ring_letters/`. Never touch or commit others' changes, never switch branches.  
- Commit small steps on master, only your files by path (`git add F; git commit -m "…" -- F`), without any agent attribution. Push when origin/master is an ancestor: `git fetch -q --no-write-fetch-head origin master:refs/remotes/origin/master; git merge-base --is-ancestor origin/master HEAD && git push -q origin HEAD:master`.  
- At the end put the filled table and the best remaining gaps first in the note and in your last message.  
