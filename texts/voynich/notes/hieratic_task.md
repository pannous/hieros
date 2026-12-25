# Task: give the hieratic font and docs/hieratic.md some love (spawned by the Voynich session, 2026-12-25)  

The user asked for this: "Do we have the same for hieratic? hieratic.md doesn't look like it does. Spawn another agent that gives that font and that file a bit of love."  

"The same" is what the "Egyptian Demotic Unicode font" session just did for demotic: it added the 36 numerals to fonts/Demotic/Demotic.ttf at U+102781–1027B9. Codepoint = base + 0x10 per power of ten + digit. Values are in signs.tsv as "num-20", drawings in signs/num-*.png, installed in ~/Library/Fonts. Look at fonts/Demotic (build_font.py, fetch_signs.py, signs.tsv) and its git log for how it was done.  

## What exists  
- Hieratic fonts in /Users/me/Documents/uruk_egypt.nosync/fonts:  
  - EgyptianHieratic33000.ttf (signs at U+33000+, mirroring the hieroglyph codepoints U+13000+);  
  - EZGlyph hieratic*.otf, Khemitic-Hieratic.ttf;  
  - scripts map_ezglyph_hieratic_33000.py and jsesh_hieratic_pua.py.  
- docs/hieratic.md: the user's file, 1131 lines of hieroglyph ↔ hieratic pairs. It is in the docs submodule. docs/hieratic_13000.md is a near-copy. docs/demotic.md is the model.  
- PDFs in /Users/me/Documents/uruk_egypt.nosync/PDFs: Roberson, "A Very Brief Introduction to Hieratic" (Table 10 has numbers 1–900, Middle Kingdom and Ramesside); HieraticPalaeo_I/II (Möller's palaeography?); HieraticLesen.  
- Source for the numerals: Kurt Sethe's table "Hieroglyphic, hieratic, and demotic numeral symbols", fig. 5 in Cajori, A History of Mathematical Notations I (public domain on Commons). Copy: /Users/me/Documents/uruk_egypt.nosync/texts/voynich/probes/data/demotic_numerals/sethe_numerals.png. Its hieratic columns hold 1–9, 10–90, 100–900 and 1000–9000.  

## Wanted  
1. Hieratic numerals 1–9, 10–90, 100–900, 1000–9000 in a hieratic font.  
   - Check first whether EgyptianHieratic33000 already holds them at the hieratic twins of the hieroglyph numeral codepoints (Z15–Z16 strokes, V20 10, V1 100, M12 1000 …).  
   - If they are missing, add them in the demotic way: one value per codepoint, recorded with its value, drawn from Sethe (and Roberson, Möller where better).  
   - Install the font in ~/Library/Fonts.  
2. Love for docs/hieratic.md:  
   - a clear header saying which font and range it uses;  
   - a numerals section;  
   - fill obvious gaps;  
   - fix broken entries.  
   - Never delete or rewrite the user's own lines or comments (the "!", "??", "≠", "≈" marks are the user's). Add, don't replace. Put open questions in a list at the end.  
   - Decide with the user whether hieratic_13000.md is a stale duplicate. Don't delete it unasked.  
3. Tell the user the codepoint ranges when done. Optionally tell the Voynich session too (session name contains "Voynich-tingly-piglet"). It compares the numerals with Voynich signs.  

## Rules  
- The docs submodule has uncommitted changes that are not yours. Commit only your own files there (`git commit -- <paths>`). Never stash, reset or revert.  
- Commit + push small steps. No agent attribution in git metadata.  
- Licences: check every source you draw from. Commons lists the 1928 Sethe table as public domain.  
- Questions to the user only as multiple-choice popups.  
