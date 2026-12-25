# How the f57v ring links to the running text  
**Answer:** the ring fits the ABC by the *shapes* of about six signs, best with the letter of the line before, but the text read with those letters is not Latin. (Greek words were not searched for.) No simple hand rule I tried (next letter, turning wheel, changing between Latin and Greek row) turns it into Latin, while real Latin written the same ways is found by the same search.  

So either the shapes were only borrowed from the letters, or the text needs something more than one letter per sign. This weakens "ring = key to the text"; it does not kill it.  

Scripts: `probes/ring_to_script.py` (reading), `ring_to_script_rules.py` (rules), `ring_to_script_shapes.py` (pictures), results in the `.out` files beside them.  

## 0. The text read letter by letter  
"Line before" = each sign is the letter one line earlier in the ring table (󿐚 l = A). "Own line" = the letter of its own line (󿐔 o = A). Signs missing from the ring have the homes the user gave them.  

**Herbal, f2r line 3**  
󿐝󿐔󿐣󿐐󿐀󿐀󿐁 󿐌󿐣󿐏󿐆󿐗 󿐗 󿐌󿐏󿐔󿐃 󿐌󿐏󿐗 󿐗󿐉󿐗 󿐌󿐏󿐐󿐀󿐀󿐁  
EVA: qotaiin cthey y chor chy ydy chaiin  
line before: TUMUP SMSSR R SUC SR RBR SUP  
own line: UANAR TNTTS S TAD TS SCS TAR  

**Stars, label, f68r1 line 10**  
󿐔󿐣󿐌󿐏󿐆󿐔󿐉󿐗  
EVA: otcheody  
line before: UMSSUBR  
own line: ANTTACS  

**Bath, f78r line 3**  
󿐣󿐊󿐏󿐆󿐉󿐔󿐃 󿐊󿐏󿐆󿐉󿐗 󿐝󿐔󿐡󿐌󿐏󿐆󿐉󿐗 󿐝󿐔󿐢󿐆󿐉󿐗 󿐉󿐗 󿐝󿐔󿐢󿐔󿐚 󿐔󿐢󿐗  
EVA: tshedor shedy qopchedy qokedy dy qokol oky  
line before: MSSBUC SSBR TUISSBR TUFSBR BR TUFUA UFR  
own line: NTTCAD TTCS UALTTCS UAGTCS CS UAGAB AGS  

**Pharma, f99r line 16**  
󿐊󿐐󿐃󿐔󿐊󿐏󿐗 󿐊󿐏󿐔󿐃 󿐊 󿐊󿐏󿐔󿐃 󿐊󿐏󿐆󿐔󿐚 󿐢󿐔󿐚󿐊󿐏󿐆󿐔󿐚 󿐝󿐔󿐆󿐔󿐚 󿐊󿐏󿐔󿐚󿐢󿐔󿐚 󿐌󿐢󿐏󿐔󿐚 󿐌󿐢󿐏󿐔󿐃󿐗  
EVA: saroshy shor s shor sheol kolsheol qoeol sholkol ckhol ckhory  
line before: NUCUSR SUC N SUC SSUA FUASSUA TUSUA SUAFUA SFSUA SFSUCR  
own line: OADATS TAD O TAD TTAB GABTTAB UATAB TABGAB TGTAB TGTADS  

**Recipes, f103r line 1**  
󿐡󿐌󿐏󿐆󿐉󿐐󿐚 󿐊󿐏󿐉󿐗 󿐗󿐣󿐆󿐌󿐏󿐗󿐡󿐌󿐏󿐗 󿐔󿐣󿐆󿐗 󿐚󿐊󿐏󿐆󿐗 󿐝󿐔󿐣󿐆󿐆󿐗 󿐝󿐔󿐣󿐐󿐚 󿐊󿐏󿐆󿐉󿐗 󿐗󿐊󿐏󿐉󿐐󿐚 󿐉󿐐󿐀󿐁 󿐔󿐢󿐐󿐚 󿐉󿐐󿐚󿐉󿐗  
EVA: pchedal shdy ytechypchy otey lshey qoteey qotal shedy yshdal dain okal daldy  
line before: ISSBUA SBR RMSSRISR UMSR ASSR TUMSR TUMUA SSBR RSBUA BUP UFUA BUABR  
own line: LTTCAB TCS SNTTSLTS ANTS BTTS UANTS UANAB TTCS STCAB CAR AGAB CABCS  

**Last page, f116r line 1**  
󿐢󿐌󿐏󿐉󿐡󿐗 󿐊󿐏󿐆󿐗 󿐝󿐔󿐢󿐐󿐀󿐁 󿐔󿐣󿐐󿐚󿐊󿐏󿐉󿐗 󿐝󿐔󿐣󿐆󿐆󿐗 󿐊󿐏󿐆󿐐󿐃 󿐐󿐀󿐁 󿐔󿐃 󿐚󿐚󿐔󿐃󿐗 󿐀󿐏󿐆󿐐󿐃󿐐󿐄󿐔󿐄  
EVA: kchdpy shey qokain otalshdy qoteey shear ain or llory ihearamom  
line before: FSBIR SSR TUFUP UMUASBR TUMSR SSUC UP UC AAUCR PSSUCUGUG  
own line: GTCLS TTS UAGAR ANABTCS UANTS TTAD AR AD BBADS RTTADAIAI  

**The ring page, f57v line 4**  
󿐉󿐐󿐀󿐀󿐁 󿐔󿐣󿐆󿐗 󿐔󿐠󿐌󿐏󿐆󿐗 󿐊󿐏󿐆󿐊 󿐔 󿐉 󿐔󿐢󿐆󿐆󿐔󿐉 󿐚 󿐔 󿐚󿐢󿐆󿐆󿐔󿐚 󿐉󿐢󿐆󿐉󿐐󿐃 󿐗󿐠 󿐐󿐃󿐔󿐊 󿐊 󿐗 󿐌󿐏󿐆󿐉󿐐󿐀󿐀󿐁 󿐢 󿐆󿐆󿐆󿐣󿐗 󿐜 󿐉󿐆󿐆󿐔󿐉󿐐󿐚 󿐛󿐔 󿐣󿐌󿐏󿐔󿐃 󿐌󿐏 󿐢󿐆󿐉󿐐󿐃 󿐉󿐐󿐚 󿑀 󿐉󿐐󿐀󿐀󿐁 󿐐󿐀󿐀󿐁 󿐔󿐣󿐐󿐚 󿐉󿐐󿐃󿐔 󿐛  
EVA: daiin otey ofchey shes o d okeeod l o lkeeol dkedar yf aros s y chedaiin k eeety x deeodal vo tchor ch kedar dal 󿑀 daiin aiin otal daro v  
line before: BUP UMSR UISSR SSN U B UFSUB A U AFSUA BFSBUC RI UCUN N R SSBUP F SMR E BSUBUA DU MSUC S FSBUC BUA T BUP UP UMUA BUCU D  
own line: CAR ANTS ALTTS TTO A C AGTAC B A BGTAB CGTCAD SL ADAO O S TTCAR G TNS F CTACAB EA NTAD T GTCAD CAB U CAR AR ANAB CADA E  

More whole passages, also with the second letters, filled-in vowels and ch as two letters: `probes/ring_to_script.out`.  

### What comes out: single words, never a sentence  
| signs | line before | own line |  
|---|---|---|  
| 󿐌󿐏󿐔󿐚 chol | SUA "his, her" | TAB |  
| 󿐝󿐔󿐚 qol | TUA "your" | UAB |  
| 󿐌󿐏󿐔󿐃 chor | SUC, with a vowel SUCI "of juice" | TAD |  
| 󿐔󿐚 ol | UA | AB "from" |  
| 󿐔󿐃 or | UC | AD "to" |  
| 󿐔󿐢󿐐󿐀󿐀󿐁 okaiin | UFUP | AGAR |  
| 󿐉󿐐󿐀󿐀󿐁 daiin | BUP | CAR, with a vowel CARO "flesh" |  
| 󿐌󿐏󿐆󿐉󿐗 chedy | SSBR | TTCS |  

**Best places when the word spaces are ignored**  
- line before, f72r3 line 14: SUARUM SUCUM NUCUM SUAS SUAS SUAS = "of their … juice, of nuts(?), his, his, his". These are finds picked out of a long line; the letters between them make no sense  
- own line, f68v3 line 5: SANA TOTA ARAN CARO AGAR SANA UANA SANA ARAN STAT = "healthy, whole, …, flesh, …, healthy, empty, healthy, …, stands". Also picked out, not continuous  

**Best places when vowels may be filled in** (line before)  
- 󿐌󿐏󿐆󿐔󿐚 cheol and 󿐊󿐏󿐆󿐔󿐚 sheol = SSUA: COCTA "cooked" or CICUTA "hemlock"  
- 󿐉󿐐󿐚 dal = BUA: BETA "beet"  
- 󿐌󿐏󿐔󿐃 chor, 󿐊󿐏󿐔󿐃 shor = SUCI, SUCO "juice"  
- f99r line 16 then gives "juice, in juice, cooked … old (UETUSTA)". It sounds like a recipe, but five of its ten words give nothing, and part of my word list came from Latin herbals, so herb words were likely to turn up  

Common words that give nothing in this reading: 󿐉󿐐󿐀󿐀󿐁 daiin, 󿐐󿐀󿐀󿐁 aiin, 󿐝󿐔󿐢󿐆󿐆󿐉󿐗 qokeedy, 󿐝󿐔󿐢󿐐󿐀󿐁 qokain, 󿐔󿐢󿐐󿐀󿐀󿐁 okaiin.  

Greek row: it differs only in C/G, F/Z, G/I, I/K and U/Φ. Those second letters were allowed in the readings above. The text was compared with Latin words only; **a Greek word list was not tried**.  

*Chance:* with the ring order shuffled, between one ring in three and one in fifteen does as well, depending on how one counts. The finds above do not single out this ring.  

## 1. Can the manuscript decide the shift?  
**No. The shapes favour "line before"; nothing proves it.**  
- **f49v**, checked on the Yale scan: the numbers 1 2 3 4 5 stand beside 󿐔 o, 󿐃 r, 󿐗 y, 󿐆 e and a **turned-round c**. So 󿐔 o is number 1, not 0  
- That group of five comes three times down the margin, (transcriptions differ on one or two of its signs), each time after 󿐠 f or 󿐡 p. The numbers seem to count this group, not the ring. Its order is not the ring order  
- Both facts fit one story: 󿐔 o is the first sign, and A is written with the *second* sign, 󿐚 l. That is "write the next letter"  
- **f1r**, right margin: a later hand (perhaps Marci, 1660s; Davis 2024) wrote an ABC, a column of Voynich signs, and a second ABC moved by one. **Somebody already tried a one-step shift then.** It is a reader's attempt, not a key by the writer. Only 󿐉 d = B and 󿐃 r = C agree with "line before", 󿐃 r = D with "own line"; used as a key it gives no words  
- **f66r** column: line before RUNSRBUIEBSRIIRUBNISEMUACMUEIB, own line SAOTSCALFCTSLLSACOLTFNABDNAFLC. No words. An earlier count slightly favoured the shift  
- **f76r** single signs: line before NBTNUAFCN, own line OCUOABGDO. No words  
- **f69r**: too few single signs to decide  
- **Innermost ring of f57v**: line before U D A C G … B O S I … R A F E A C P. No words  

## 2. Where are E and I?  
**Not found, only candidates.** In Latin nearly every fourth letter is E or I; with the ring they hardly occur.  
- **󿐐 a = E, and 󿐔 o or 󿐆 e = I.** This is what a free search likes best, when each sign may be any letter. But even the best table gives no Latin, and the same search solves real Latin in secret signs completely (17 of 17 letters)  
- **󿐗 y = con- at the start, -us at the end**, like the "9" of Latin scribes. It stands in the right two places: 15,423 times at the end of a word and 1,683 times at the start, of 17,919. With the shift 󿐉󿐗 dy is then B + us = **BUS**, a true Latin ending; 󿐌󿐏󿐉󿐗 chdy could be CIBUS "food", 󿐌󿐏󿐆󿐗 chey SUCUS "juice". Against it: up to 45 of 100 words end in 󿐗 y, in Latin about 7 of 100 end in -us  
- **󿐆󿐆󿐆 eee as one letter:** it stands mostly after 󿐢 k, 󿐔 o, 󿐣 t, 󿐌󿐏 ch and before 󿐗 y, 󿐉 d, 󿐊 s, where a vowel could stand. No value found  
- **The five numbered signs of f49v as A E I O U:** 󿐔 o A, 󿐃 r E, 󿐗 y I, 󿐆 e O, turned c = U. Only an idea: five signs, five vowels. The turned c hardly occurs in the text  

## 3. Is there a rule from shape to sound?  
**None found.**  
| rule | real Latin written so | Voynich |  
|---|---|---|  
| next letter, or any other fixed step | found | no Latin |  
| wheel turned with every sign, word or line, any step, both directions | found, right steps | no Latin; the best result is not turning at all |  
| Latin and Greek row changing with every sign, word or line | found (only tried for a change with every sign) | no Latin |  

*Chance:* shuffled rings do as well or better in 19 of 20 tries for the wheel and 13 of 20 for the two rows.  
Not tried: a wheel turned by a key word, several signs for one letter, empty signs that mean nothing, other languages than Latin.  

## 4. The weak places  
Compared by eye with the letter forms in Cappelli's dictionary of Latin handwriting. Picture: `probes/data/ring_to_script/weak_places.png` (on this Mac only, git ignores that folder).  

| place | sign | wanted | found |  
|---|---|---|---|  
| 4 | 󿐃 r | C/Γ | no C or G like it. It looks like the **round small r** of Latin hands, shaped like a 2 |  
| 6 | 󿐜 x | E | no E like it |  
| 7 | 󿐢 k | F/Z | weak, a little like F with a loop |  
| 8 | 󿐄 m | G/I | **fair**: small g with a loop on top and a tail to the left |  
| 9 | 󿐠 f / 󿐡 p | I/K | **fair** as an ornate capital I; no K |  
| 12 | 󿐃 r | N | no N; the same round r |  
| 13 | 󿑪 @170 | O | no O like it |  
| 14 | 󿑫 @171 | P | fair for the left half only |  

󿐃 r = R would break the ring order: R belongs beside 󿐗 y. I had no plates of 15th-century Greek hands, only older ones (6th–9th c.), so Greek sources remain open.  

## Correction for other notes  
The fifth numbered sign on f49v (@140) is a turned-round c on the scan, not like 󿐛 v or Λ as the older notes say. It affects `notes/facts.md` and `f49v_numerals.md`.  

## Sources  
- f1r margin: Davis 2024, https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/ ; discussion https://www.voynich.ninja/thread-6027.html  
- Latin letters: Cappelli, https://archive.org/details/lexiconabbreviat29capp ; Greek: Thompson, https://archive.org/details/introductiontogr00thomuoft  
- Scans: https://collections.library.yale.edu ; Latin texts: https://la.wikisource.org  
