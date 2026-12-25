# Task: how do the 17 Latin/Greek letters of the f57v ring link to the Voynich script? (brief for a separate session, 2026-12-24)  
**Question (user):** the ring's correspondence with the 17 Latin and 17 Greek letters looks strong. How does it link to the signs of the running text? Some links are good, others very weak, and there is a strange shift by one line.  

## Write for the user  
Plain, short sentences. No statistics jargon, no abbreviations of your own. Every Voynich sign as glyph + EVA. Start every report with the answer in two sentences. **The last session failed because nobody could understand its tables.** Questions only through AskUserQuestion, and few of them.  

## Read first  
- `17.md`: the user's own current table (read only). Their judgements there count more than ours  
- `notes/theories/seventeen_europe.md` and `notes/theories/letter_mysticism.md`  
- `notes/facts.md`, section "f57v ring"; `number_abc_mapping.txt` (read only)  
- `probes/ring_mapping.py` (tables, HOMES, `--sample`), `probes/ring_sample.out`, `probes/ring_latin_hits.py` + `.out`  

## What we have  
- Shapes that fit the line before: 󿐚 l = A, 󿐉 d = B, 󿐛 v = D/Δ, 󿑩 @169;v = L 9 Λ, 󿐅/󿐌 c = S/C. Fair: 󿐣 t = M, 󿐃 r = Γ. The user now also takes 󿐜 x = E ("hidden sign"), 󿐗 y = R/Ρ perhaps  
- Homes for signs missing from the ring (user): 󿐐 a → 1, 󿐊 s → 12, 󿐀󿐁 i n → 14, 󿐆󿐏 e h → 16, 󿐝 q → 17. With them 99 % of the words can be written  
- Read letter by letter: shifted gives chol = SUA, qol = TUA; unshifted gives ol = AB, ar/or = AD, oly = ABS, okaiin = AGAR. Neither gives a sentence. Hardly any E or I comes out in either  

**⚠️ Allowed again, but the output is checked by eye only, never by statistics or scores, and only on the well-defined lists (f67v1 rim labels and rays, f57v rings, zodiac labels with their month names, the groups of 16, 17 and 18, other label sets), not on the free text (user, 2026-12-25), see the top of [cipher_facts.md](cipher_facts.md).** **Start with simple substitution and see what it produces (user).** It is probably not the whole answer, but the user wants to see the output anyway. Do not argue against it, do not skip it.  

## Questions, in this order  
0. **Read the text letter by letter with the ring letters**, shifted and unshifted: whole paragraphs from every section (herbal, stars, bath, recipes), the labels and the f57v page itself. Try the user's wiggle room: weak places with their second letter (C/Γ, F/Ζ, G/Ι, I/Κ, S/C, U/Φ/T), Greek as well as Latin, vowels filled in, ch as one letter or two. Show the best passages with glyphs, EVA and reading, and say what they could mean  
1. Can the shift be decided from inside the manuscript (other sign lists: f49v, f66r, f1r, f69r, f76r; the inner rings of f57v)?  
2. Where are E and I? One sign for several letters, vowels left out, abbreviation signs (󿐗 as -us or con-), 󿐆󿐆󿐆 as a group?  
3. If the shapes come from letters but the sounds do not: which rule turns one into the other? Try simple rules a person of 1420 could use by hand (next letter, wheel turned for each word or line, Latin and Greek row alternating)  
4. The weak places 6-9 and 12-14: a better source letter in real 14th-15th century Latin or Greek hands, with pictures  
List candidates and show their context. One failed test weakens an idea, it does not kill it. Keep a side note on how often chance does as well.  

## Rules  
- Follow AGENTS.md. Stay in this folder; web research is allowed, never with the user's name or address  
- Write only your own files: `notes/theories/ring_to_script.md`, `probes/ring_to_script*.py` + `.out`, `probes/data/ring_to_script/`. Never touch 17.md, words.md, voynich.md, dictionary.tsv, beliefs.md or files of other sessions  
- Other sessions work in the same folder: commit only your own paths (`git commit -- <paths>`), no agent attribution, push to origin master as described in AGENTS.md. No worktree: `cowtree` fails for this repo  
- No /tmp, no windows, no sandbox  
