# Task: hard data from the f57v rings and the f66r column (brief for a separate session, 2026-12-31)  
**Goal (user):** "a little detour": look at the ring of f57v again and see whether more hard data can be got from it, by matching it with the margin column of f66r as in the user's picture, or in other ways.  

## The picture  
`/Users/me/Documents/uruk_egypt.nosync/texts/voynich/probes/data/ring_column/f57v_f66r_lines.jpg` (look at it first). Left f57v, right f66r. Lines join words of the rings with words of the f66r margin column. Legend (Czech): celé slovo = whole word; o písmeno vedle = one letter off; ze dvou třetin = two thirds; jen při čtení do 2. 11. (y dar, o r) = only in the reading used until 2 November; na kole nic blízkého = nothing near on the wheel. Seen in it: saly, saiin, doly, okal / qokal, otey / otesy, dary, rary, qor, ykeol. Read the pairs again from the transcription and the scans; do not trust this list.  

## Read first  
- `notes/facts.md`, `17.md`, `18.md`, `notes/theories/seventeen_europe.md`  
- `notes/theories/f57v_f66r_link.md` (what is known of this link), `notes/f57v_ring.md`, `notes/theories/f57v_dial.md`, `notes/theories/ring_letters.md`, `notes/theories/ring_to_script.md`, `notes/theories/f57v_astrolabe.md`, `notes/theories/f57v_72_names.md`, `notes/Negatives/theories/f57v_cipher_wheel.md`, `notes/theories/weakened_ideas.md`  
- existing probes: f57v_lists.py, f57v_alignments.py, alphabet_runs.py, ring_*.py. Extend these, add no new script if one fits.  

## Data (not in git: absolute paths in the main folder)  
- scans: `/Users/me/Documents/uruk_egypt.nosync/texts/voynich/probes/data/yale/` (f57v.jpg, f66r.jpg, ring/ …)  
- transcription: `voynich.zl3b.txt` through `probes/voynich_corpus.py`  

## Questions  
1. Which words and single signs stand in both the rings and the f66r column, each with place (ring, angle; column line)? One table, EVA + glyph.  
2. Is that more than chance? Compare the same column with rings and labels of other pages, and the rings with other word lists as long. saiin, okal, otey are common words: weigh each match by how common the word is. Rare words count most.  
3. Order: do the matches follow each other in the column as they do round the ring (same direction, even steps, 17 places, 4 turns)? Compare with stirred orders.  
4. The single signs beside the column words and the ring sign at the same angle as the ring word: does a word go with one sign in both places? That would be hard data on the ring.  
5. The two leaves: do f57v and f66r lie on one sheet, so that both could be seen at once? Say what is certain (Stolfi's note, see the link note).  
6. Anything else that gives hard data: spacing, start mark, corrections, ink, unequal turns of the 4 × 17 signs.  

## Rules  
- Hard data first, meaning later. Mark each finding (C) certain or (U) uncertain. List single matches too, never drop them for a strict test, but say what chance gives.  
- No reading of single words as European words. Place 11 of the 17 is 󿐃 in its r/s form (•s), not r like place 3 or 4.  
- Findings to `notes/theories/f57v_f66r_link.md`; counts to `notes/statistics.md`; weakened ideas to `notes/theories/weakened_ideas.md`. Do not edit notes/beliefs.md, notes.md, voynich.md, AGENTS.md, CLAUDE.md or README.  
- One heavy process at a time (memory is short, another session runs probes).  
- Your folder is a worktree of the branch voynich-ring. The main branch here is **master**. Commit small steps, no agent names in commits; at the end rebase on origin/master, push to master, and leave the worktree in place.  
- At the end write a full report to the user in plain simple English with the tables, the answer repeated at the end, and put open questions as a multiple-choice popup (10:00–22:00 only).  
