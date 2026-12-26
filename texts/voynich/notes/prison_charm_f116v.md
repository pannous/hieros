# f116v: a Latin charm against prison  

**Finding (forum, 20 December 2026):** the line "anchiton/michiton oladabas + multas/multos + te + … cere + portas +" on f116v has close parallels in German collections of charms: a magic name, carried on the body, that opens prison doors.  

| manuscript | text (transcriptions from the forum, several tentative) |  
|---|---|  
| Voynich f116v | anchiton oladabas + multas + te + … cere + portas + |  
| Heidelberg Cpg 229 (copied in Cpg 196) | Anthionadabas multas de carcere portas / A quo portatur invictus esse probatur |  
| Berlin Ms. theol. lat. fol. 311, f. 124v | + Anthiona dabas + mltas d…s portas + / + A quo portatur + euictus esse probatur + |  
| Munich Cgm 399 | Arionothabas multos de […] portas / a quo […] invictus esse probatur |  
| Kassel 4° Ms. med. 10 | Archia nadabas, in a passage on protection from imprisonment |  

Sense: the name [opens] many doors out of prison; whoever carries it is proven unconquered. The verb is missing in Cpg 229. The instructions there: carry the name in a ring, so that you are never captured or held in prison.  

## Limits  
- Forum posts, a few days old; no scholarly publication found. Most replies need a login and were not read. The poster says that AI helped to find and transcribe the sources; we have not checked the manuscript images.  
- Cpg 229 is catalogued as Regensburg, first quarter of the 16th century: about a hundred years younger than the Voynich vellum (1404-1438). It is a relative, not the source. The other dates are not checked.  
- It explains one line in Latin letters, not the Voynichese text. Whether the same hand wrote both is open.  

## What follows  
- Whoever wrote f116v knew the German-Latin charm tradition. This supports a German-speaking setting for that page and makes a book of charms more plausible.  
- "It would have been solved long ago" is a weak argument: "carcere portas" was already read in 2005 and 2013, but the charm was recognised only through the parallels.  
- Added later, out of fear of prison? Possible, no evidence. The charm stands in general collections, so it need not point to a real danger.  

## Sources  
- https://www.voynich.ninja/thread-6437.html (parallels), https://www.voynich.ninja/thread-6437-page-2.html (Cpg 229 transcription)  
- https://digi.ub.uni-heidelberg.de/diglit/cpg229 (images, date)  
- http://voynich.net/Arch/2005/09/msg00026.html (reading of 2005)  
- https://scienceblogs.de/klausis-krypto-kolumne/2013/10/11/top-25-der-ungeloesten-verschluesselungen-platz-1-das-voynich-manuskript/ (comments of 2013)  

## The lone "o" at the end: a Bavarian prefix? (U, 2026-12-26; counts by C)  
- (U) The last sign of f116v, "so nim gas mich o", may show what 󿐔 (EVA o) does in the script: a Bavarian prefix.  
- (C) By sound rather an- or ab- (o'zapft = angezapft, obi = hinab) than auf- (auf/af). "nim … o" would be a split verb, nimm … an/ab, with the particle last as German wants it. Whether 15th-century scribes wrote o for an/ab is not checked.  
- For, paragraph text (35,070 words): 20.1 % start with o-, and in 80 % of them the rest is a word of its own (3 times or more). Stems come bare, with o- and with qo-: keey 50 / 159 / 303, taiin 45 / 141 / 79.  
- For: o also stands alone 147 times, often before a word that takes o- anyway (o kaiin, o tchy, o l), like a prefix written apart.  
- Against: o- picks its next sign, k 29 %, t 26 %, l 21 %, r 8 %, but ch/sh hardly ever (c 2 %). A German prefix goes before any sound.  
- Against: y-, d- and l- come off just as cleanly (79-89 %), so that alone does not make a prefix of meaning. A fifth of all words is also a lot for an- or ab-.  
- Lone o is last in its line once in 147, by chance about 17. It leans on the next word; the split-verb place of f116v is not seen in the text.  
- (U) Bavarian an-, or our Arabic ʿain reading (𐤏, dictionary.tsv line 0/1). (C) Counts: words starting with o- are 21 % of the text but 53 % of the labels; qo- is 15 % of the text but 1 % of the labels; 40 % of all o stand inside words, everywhere.  
  - an- does not suit labels: names of stars or plants rarely start with it.  
  - ʿain as a plain letter suits the o inside words, but not half of all labels starting with it.  
  - The Arabic article al- suits the start best (star and drug names: Aldebaran, alkali), and qo- could be a joined word before it (wa-l- "and the", bi-l- "with the"), which running text needs and labels do not. The article begins with alif, not ʿain; a European ear may not tell them apart.  
  - Against al- too: it would also go before ch/sh, where o- is rare.  

### What was meant: o as a vowel with an n in it (U, 2026-12-26)  
- (U) Not a prefix: the vowel may carry an n sound, as in Bavarian an. There is probably hardly any true Bavarian in the text, because the entropy is too low for it. So this is a hint about the sound of 󿐔 only, not about the language.  
- (C) It joins the ʿain reading: some Jewish traditions speak ʿain as ng (Italy, Amsterdam), and Yiddish Yankev has its n from the ʿain of Yaʿaqov. From memory, no source checked.  
- For (probes/nasal_o.py, paragraph text): n, m, in, iin follow a in 39-50 % of cases, but o in only 1-3 %, as if o had its n already. At word start 70 % of o stand before a gallows sign, where an n is easiest to hear (nk, nt, mp) if the gallows are stops.  
- Against: e and y never take n or m either, so a is the special one rather than o; y- also goes mostly before gallows (61 %).  

## Is "six marix morix vix" in the text with its letters swapped? (U, 2026-12-26; probes/spell_pattern.py + .out)  
- (U) The spell words have the low entropy of the Voynich text: one ending, one letter changed at a time.  
- Pattern: four words in a row with one ending; the middle two differ in one place, the outer two in the first place.  
- One sign per letter: not there, forwards or backwards. So no plain letter swap of this phrase.  
- 1-3 signs per letter: 14 places, against 9.2 when the words of each page are stirred, so mostly chance. By eye the best:  
  - f111r shey oteody oteedy chey (sh/ch outside, o/e inside; only -y in common)  
  - f76r okedy otedy okedy lchedy (-dy)  
  - f82r rshedy qoteedy qokeedy lochedy (-edy)  
- None of them is a crib: they are what the text does everywhere.  
- What stays is the way of making words: spell words by changing one letter would give fixed endings and near-repeats. Open: it does not explain why the end of a word fits the start of the next, nor 35,000 words of it.  
- (U, user's idea) y 󿐗 = x and d 󿐉 = e: then -dy 󿐉󿐗 = -ex, close to the -ix of the spell. y = x goes one letter back, d = e one letter forward.  
  - One rule covers both: neighbours swap places (d↔e, f↔g … x↔y, in the 24-letter alphabet with u and v, without j and w).  
  - By eye only, a few lines of f1r, f2r, f3r, f103r, f111r: nothing readable, with the two letters or with the full swap. shedy → sheex, qokeedy → qokeeex, daiin → eaiin.  
  - Every letter shifted (f1r, f3r, f76r, f78r, f103r, f111r, f116r, by eye): nothing readable. shedy = tidex with neighbours swapped, rgdcx one back, tifez one forward; otedy = psdex, nsdcx, pufez.  
  - Why: o becomes p or n and a becomes b or z, so the commonest vowels are lost. A shift would have to leave them alone.  
  - Against: 40 % of all words would end in x, and it does not help the entropy. For: a fixed ending -ex/-ix is what a spell has.  
- Reading of line 4: ZL 3b has "oror sheey valsch vbren so nim gaf mich o", not "aror … palsen pbren". The idea 藥油水 beside "balsam" needs the second reading.  
- (U) oror sheey as Chinese numbers "er er san" / "yi er san": theories/f49v_numerals.md, last section. Candidate, the vowel of san does not fit.  

## Does this page speak against a cipher? (U, weak belief of the user, 2026-12-26)  
- For the belief: line 4 puts two Voynich words (oror sheey) straight before readable German, in one line. That looks like someone who writes a second script, not like someone who hides a text. A secret would not be left beside plain writing.  
- For the belief: the readable part is itself odd and spell-like (six marix morix vix), so odd words need no key.  
- Against: it is open whether the same hand and time wrote the page as the book; a later reader could have copied two words. Pages of ciphers also carry plain notes.  
- It weighs only against a cipher made to hide. It does not decide between a private script, Chinese by ear, and spells.  

## vntzifer: could "Ziffer" be in it? (U, 2026-12-26; sources in theories/ping_pong.md)  
- The noun Ziffer is in German from about 1400, but its secret-writing sense only by 1577 and the verb entziffern only from 1673. "Decipher" stays a stretch (user agrees).  
- Another split that needs no verb: **vnt zifer** = "and Ziffer", with vnt a common spelling of und. Around 1430 that would be "and number / zero", not "and secret writing".  
- zifer and zero are one word (from memory): Arabic ṣifr "empty" → Latin cifra, German zifer, and also zephirum (Fibonacci 1202) → Italian zefiro, zevero → zero, where the f was lost. Hebrew, looked up 2026-12-26: Abraham ibn Ezra (Sefer ha-Mispar, about 1150) wrote the numbers with the first nine Hebrew letters and a circle o for zero, and called it galgal "wheel" or sifra (the second name only secondhand, Ifrah 1981: https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/). Today sifra ספרה is "digit" (1912) and zero is efes אפס, as the name of the digit only since 1796 (https://www.elongilad.com/en/etymology/%D7%90%D7%A4%D7%A1).  
- It does not suit the liver beside it; vermin (untzifer, printed 1497) does. The letters themselves are disputed (also read putrifer).  

## vntzifer or putrifer? The letters on the scan (C, 2026-12-26, by eye)  
Yale scan https://collections.library.yale.edu/iiif/2/1006277/full/full/0/default.jpg, compared with sure letters of the same hand on the page.  
| letter | looks like | speaks for |  
|---|---|---|  
| 1 | long lead-in stroke, two stems, smeared marks below the line | p (as in pox, portas) slightly more than v (valsch) |  
| 2 | two strokes joined at the bottom, like the v of vix; n is joined at the top here (umen, nim) | u, not n |  
| 3 | stem with a bar to the right | t |  
| 4 | "7" with a small hook, the same shape as the last letter r | r; no sure z on the page to compare |  
| 5-8 | i f e r and a dot | both |  

- **putrifer fits better, mainly by letters 2 and 4.** Latin putri- + -fer would be "bringing rot". vntzifer needs an n joined at the bottom and a z that looks like r.  
- Not settled: letter 1 is smeared and letter 4 stands on a stain. Ultraviolet images were not looked at.  
- The last o of line 4 is a clear, separate, closed ring, larger than the o before nim, with two specks above it (perhaps ö).  

## The "secret name for God" and the number system (U asked, 2026-12-26)  
- **anchiton oladabas** comes from the books of holy names (holy_names.md → The books of holy names): no. 53 of 100 names of God, the one who set sun, moon and stars.  
- **ahia** may be a second name of God: Ehyeh אהיה, "I am" (Exodus 3:14). Latin magic writes it eye, eya, haya. (C) The picture says only "holy?", and other readers see abia, so this is a candidate.  
- Link to our numbers, weak:  
  - Ehyeh = 1 + 5 + 10 + 5 = 21. The innermost ring of f57v opens 󿐔 󿐛 = 1 5, the first half of it, but goes on 2 4 8, not 10 5.  
  - Holy names come in counts: 4, 7, 42, 72, 100. 17.md has aiiin = 42.  
- Link to f57v, better: the same book, the Liber Juratus, holds both a relative of the f116v name and a ring of 72 single letters. It shows one tradition where such a ring and such a charm belong together, not that f57v is from it.  

## What the spell "six + marix + morix + vix" relates to (U asked, 2026-12-26)  
The exact words are found nowhere else. They fit the healing charms around **rex pax nax**, rhyming x-words between crosses. (C) So the line is probably a healing spell put beside the prison charm.  
| words | against | where, when |  
|---|---|---|  
| Rex pax nax in Christo filio | toothache, written on the jaw | Harley 585, 11th c.; John of Gaddesden, 14th c. |  
| pax + nax vax, with the Seven Sleepers | fever | amulet, Prague, 14th c. |  
| + pax nax rex Johannes decolatus est | bleeding | German charm, 15th c. |  
| fres + prares + res + pax + vax + nax | bleeding | Royal Irish Academy 23 D 43, before 1486 |  
| Nox pax mox | fever | shelfmark not found (Voynich Portal 2016) |  
| max, píax, ríax | purpose not given | Iceland, AM 434a, about 1500 |  
| hax pax max Deus adimax | rabies | Wierus 1564 |  

- max → píax → ríax and marix → morix → vix are made the same way: keep -x, change the front. rex and pax are real words (king, peace); nax has no sense, the rhyme made it (Kieckhefer, Olsan).  
- The next words fit too: such charms close with a holy name (in Christo filio), here ahia + maria.  
- Sources: https://ciphermysteries.com/2020/02/21/pax-nax-vax-revisited, https://journal.oraltradition.org/wp-content/uploads/files/articles/7i/9_olsan.pdf, https://voynichportal.com/2016/01/04/voynich-folio-116v-a-charming-discovery/. Mostly read in extracts.  

## Is the whole book marix morix? Samples with y 󿐗 = x and d 󿐉 = e (U, 2026-12-26)  
The runs with the most rhyme, picked by script from 3,006 lines of 7 words or more:  
| page, line | EVA | with x and e |  
|---|---|---|  
| f75r.38 | qokeedy qokeedy qokedy qokedy qokeedy | qokeeex qokeeex qokeex qokeex qokeeex |  
| f84v.14 | otedy okedy okedy qokedy | oteex okeex okeex qokeex |  
| f36v.4 | y ky ty dy | x kx tx ex |  
| f4v.2 | chey chy cthy | chex chx cthx |  
| f108v.34, whole line | tolshey ochey qokeey qotedy choteey qokey cholkeedy lkedy lchedy qokeey | tolshex ochex qokeex qoteex choteex qokex cholkeeex lkeex lcheex qokeex |  
| f82r.17, whole line | dshedy qoteey chedy qokeeey qokedy lteedy qokeedy ralchey | esheex qoteex cheex qokeeex qokeex lteeex qokeeex ralchex |  

- For: these lines rhyme like the spell, one ending kept and the front changed.  
- Against: lines where every word ends in -y are rare, 6 of 3,006. Most lines mix in -aiin, -ol, -ar, which no x-spell has. Real spells are also only 3 to 6 words long.  

## Best substitution from Voynich to magic words (U, 2026-12-26; probes/spell_shift.py + .out)  
(U) Take a plain substitution from Voynich nonsense to magic nonsense, find the best one, and use it as the new prior. By eye only; axiom zero stands.  
One sign = one letter; best = letter pairs, beginnings and endings most like the spells.  

**Key S1** (ch, sh, iin, in as one sign each; target: rhyming spells and Semiphoras names; most signs agree in 7-8 of 8 starts):  
o = a, e = i, y = e, a = o, ch = h, sh = p, k = r, t = l, l = y, r = x, d = c, s = m, q = v, iin = n, in = s  
| place | EVA | S1 |  
|---|---|---|  
| f49v.50 | chol chor ches chkalchy | hay hax him hroyhe |  
| f56v.15 | otchol chol chol daiin chotaiin | alhay hay hay con halon |  
| f15v.10 | sor chor | max hax |  
| f10r.9 | shor chor | pax hax |  
| f49r.5 | chor sheor chey teey qotan | hax piax hie liie valoq |  
| f75r.38 | qokeedy qokeedy qokedy qokedy qokeedy | variice variice varice varice variice |  

- For: o, a, e, y all come out as vowels, unasked. chor, shor, sor are hax, pax, max, the words of the known spell.  
- Against: hax, pax and max were in the target, so the key was built to find them. Spell words stand side by side 35 times, 27 times with stirred lines: chance or a little more. "hax pax max" in a row is nowhere.  
- Fit: 3.54 bits a letter; the spells themselves 3.15, Latin 4.08, German 4.15 with their own best keys. Part of this lead is only the low entropy of the Voynich text.  
- With the rhyming spells alone, y = x comes out in 8 of 8 starts (o = a in 7), as the user guessed; the other signs are not stable. d is not e there: -edy becomes -thx.  
- **It is no shift:** the signs move by different steps, so no single turn of the alphabet gives S1.  

## Does key S1 go with the number system, and does it read labels? (U asked, 2026-12-26; probes/spell_key_checks.py + .out)  
**Numbers: one candidate.** Four signs get the letter that stands at their own ring place, counted in the full Latin alphabet (a b c d e f g h i k l m …):  
| sign | ring place | S1 letter | place in the alphabet |  
|---|---|---|---|  
| 󿐔 o | 1 | a | 1 |  
| 󿐉 d | 3 | c | 3 |  
| 󿐣 t | 11 | l | 11 |  
| 󿐊 s (ring 󿑏) | 12 | m | 12 |  

- m 󿐄 is one off (8, letter g = 7). l r k f p y c q do not fit.  
- Chance: the same letters dealt to the same signs do as well in 0.2 %. S1 was the best of four searches, so about 1 % in fairness. Weaker searches give 1-3 hits. s = m comes in only 2 of 8 starts, d = c in 5, t = l in 6, o = a in all.  
- The spells know nothing of the ring, so this is independent of how S1 was made. It asks for another alphabet than 17.md: 23 letters with o = A, not Isidore's 17 with l = A.  
- The f49v column: only o = a fits. Filling the other signs from their ring places spoils the sound (okedy agicp).  

Keys fitted to other texts (Juratus and Notoria names, Latin, German) give 0-2 matches, as by chance (theories/weakened_ideas.md).  

**Does r have to be x?** No (`probes/spell_key_without_x.py`, + .out). r = x comes only from the target: 45 of the 72 spell words end in -x, 15 % of the Voynich words end in r, and 79 % of all r stand at the word end. With x given to the ring's own x sign, r becomes s: 3.61 bits a letter instead of 3.54. Names of the Semiphoras alone (none ends in -x) also give r = s. In both keys o = a, y = e, a = o, l = y stay.  

**Labels: no reading.** S1 on 1,000 labels against months, zodiac signs, planets, stars and plants, small slips allowed, beside dealt keys:  
- Months: none (dealt keys 1.6). Signs and planets 2 (1.6), stars 2 (2.8).  
- Plants 23 (4.1), but nearly all are one word: otaly = aloye ~ aloe, on f88r among plant parts and also on several zodiac pages, where aloe makes no sense.  
- Holy names 84 (14), but they were in the target. By eye the zodiac labels do sound like such names: aroy, aloy, araye, ariam, alale, eliace.  
- okey = arie(s) is on f72v3, not on the Aries pages.  
- By the way: aiin = on in S1, and On is a name of God in the same books. Two letters, so only a candidate.  

## Line 4 as a balsam test: "palsen probiren, so nim gaismilch" (U asked, web search and scan by C, 2026-12-26)  
**Reading:** [oror sheey] palsen p(ro)b(i)ren, so nim gasmi(l)ch o = "[…] to test balsam, take goat's milk, o(r …)". The idea is from the forum (https://www.voynich.ninja/thread-6450.html, first Helmut Winkler 2018: "palden p(ro)b(i)ren so nim geis mi(l)ch"). It is a recipe, not a charm.  

The test was common knowledge: real balsam makes goat's milk curdle.  
| source | text |  
|---|---|  
| Megenberg, Buch der Natur, Regensburg about 1350 (checked in probes/data/german/megenberg.txt, line 24314) | nem man des balsems ainen tropfen und tuo in in ain gaizein milch, so gerinn si zehant … man erkennt in also vor **valschem balsem** |  
| Schiltberger, travel book, 15th c. (Wikisource, read in extract) | nempt ein silbere schalen oder ein silberen pecher vol gaiß milch |  
| forum, no shelfmarks, unchecked | in geiß milch **oder ander milch**; Eselmilch macht du die nit gehaben, **so nym Gaißmilch**; Von ainer pochs leber **So nimm** ain pochs leber |  

- On the scan (probes/data/f116v_line4_words.png, by eye): word 3 ends in -en, not -sch: pal8en or val8en, 8 = s or d. Word 4 is pbren or vbren. The first Voynich word may be aror or oror.  
- The last o may be "o(der)", or: Panofsky's idea, and the recipe has "or other milk".  
- Needed: an l missing in milch, ei written a, and probiren shortened. Each is possible, all three together weaken it.  

**What stands in recipes where oror sheey stands?**  
| slot | example | fits oror sheey? |  
|---|---|---|  
| "wiltu (den)", if you want to | Wiltu … machen, so nim. In our cookery books (probes/data/corema) 307 of 1,123 "so nim" have wilt/wild in the seven words before | best by grammar; but such an opener should be frequent, and the pair is found only here and on f104r (aror,sheey, line 28, inside a line) |  
| the thing itself | [balsam] valsch? probiren, so nim | only if word 3 is valsch, which the scan does not favour; a rare name would suit a rare pair |  
| a heading | Von ainer pochs leber. So nimm … | possible |  

- No charm found in which an ordinary word stands in this place.  
- Limits: aror sheey is no crib yet. The two words may also be a pen test or a quotation from the book.  

## Line 4 as a prayer in the fire: "… verbren, so nim, Gaist, mich an" (U, 2026-12-26; checked by C)  
- (U) Feuer proben … so nimm, Geist / Gott, mich an?  
- For: the last o becomes a word. Bavarian writes a before n also as o, so on = an, with the n as a stroke above the o (the user's earlier idea that this o carries an n). "nim … mich an" is one split verb, and it ends the line where German puts the "an". Goat's milk leaves the o hanging.  
- For: the page already calls on holy names (line 3), so a prayer fits it.  
- Against, on the scan (probes/data/f116v_line4_end.png, by eye): only two or three specks stand above the last o, no clear stroke. gas has no t, and the a has no i: Gaist needs both. Gott needs an o and t, but a and long s are written.  
- Feuer is not in the letters. Fire can come in by the verb: vbren = v(er)bren, "burn", as others read it (falten, verbrennen). With pbren it is probiren, "test". One word cannot be both.  
- Megenberg tests balsam by fire too, just before the milk: "in anzünd, so prinn er". So fire and test also meet in the balsam reading.  
- No old text with "so nim mich an" found. Nearest: Niklaus von Flüe (1417-1487), "nimm mich mir" (only a modern spelling seen).  
- Beside goat's milk: that one needs an l and ei, has recipes as parallels, but no use for the o except "o(der)".  

### Could "gas" be a Swiss spelling of Gott? (U asked, 2026-12-26; web search by C)  
- No example of gas, gats or gast for Gott found, in Switzerland or elsewhere. Not checked: the main entry "Gott" in the Swiss dictionary (Idiotikon, vol. 2).  
- The a-spelling exists, but in the wrong place: Grimm's dictionary gives gades and similar forms as Middle Low German, so northern, mostly from the 15th century and only in forms with an ending. https://www.dwds.de/wb/dwb/gott  
- Swiss forms that hide the name keep the o: Botz, from "Gotts". https://www.idiotikon.ch/wortgeschichten/gott  
- **The hidden God may stand in line 1 instead:** pox leber as the oath "God's liver". Niklaus Manuel, Switzerland 1528: "sommer boxleber" = "so mir Gotts leber hilfe". Nuremberg 1525: "Das euch pox leber schend". Vienna 1449: Ebendorfer complains of pox oaths, without liver.  
- Against: poxleber is also plain buck's liver, in the town law of Kitzbühel 1503 and an Augsburg fishing book of 1518. All exact examples are later than the vellum. Collected in https://www.voynich.ninja/thread-6088.html (originals not checked).  

### "[furor sheng?] burn, so take me, Spirit, to yourself" (U, pure speculation by the user, 2026-12-26; parallels by C)  
- **A real prayer has the same thought:** "Ure igne Sancti Spiritus renes nostros et cor nostrum, Domine", burn our kidneys and heart with the fire of the Holy Spirit. In the Sarum and Roman missals; age of the prayer not checked. https://sarum.neocities.org/  
- **sengen fits as a word:** a Latin glossary (Diefenbach) has Latin urere = "swelen, senghen", the verb of that prayer (Low German or Dutch form). The noun "sengi", scorching, stands in Des Teufels Netz, a Lake Constance poem of about 1414-1420 (there: scorched vines). https://www.dwds.de/wb/dwb/sengen  
- sheey 󿐊󿐏󿐆󿐆󿐗 as "seng" needs the final y 󿐗 to be n or ng. That comes from our Chinese key, so it is no independent support.  
- furor is rage, not fire. aror, the other reading on the scan, is closer to Latin ardor, "blaze", but the d is missing.  
- Against: sheey is spread evenly through the whole book (function_words.md). A word for scorching should gather in some places.  
- Against: gas still lacks the i and t of Gaist, and "to yourself" is not in the letters (mich o = mich an, "accept me").  
- Status: idea, not a reading. It would gain if a German or Latin charm with ardor / ure and "nim mich an" turned up.  

### sheey 󿐊󿐏󿐆󿐆󿐗 as "sei / sey", be (U, 2026-12-26; checked by C)  
- **Reading:** "[aror] sey palsen? probiren: so nim gaismilch", if [aror] be balsam, test it: so take goat's milk. With valsch as word 3: if [aror] be false. aror 󿐐󿐃󿐔󿐃 would then be the name of the stuff.  
- **The sentence form is real, in the same balsam chapter of Megenberg:** "**ist der balsem valsch** oder ist ez therebinten-zäher, **so wirt** daz wazzer trüeb". He has ist, not sei. No "sei … so nim" found close together in Megenberg or the cookery books.  
- It explains the "so", which needs a clause before it, and why sheey stands evenly through the whole book: a small everyday word may do that. This is better than sengen.  
- The sound is close to our reading of labels (sheey = ʂeiᵝ), but that is our own key again.  
- Against: if sheey is sei, then shey 󿐊󿐏󿐆󿐗 wants to be sei too, and chey, cheey stand beside them in the same way. One word for one word is ruled out for the book as a whole (fact one), so this can hold only for this line, or for a few small words.  
- Against: word 3 ends in -en on the scan, which favours palsen over valsch; balsem with -en is not checked.  
- Status: best grammar so far for line 4, not a crib.  

### Word 4: verbren, not probiren; word 3 back to valsch (U, 2026-12-26; scan by C, by eye)  
- (U) pbren for proben / probiren looks like wrong spelling; vbren = verbren is clearer.  
- **The scan agrees.** The first letter of word 4 has a short stem that hardly goes below the line, and no stroke or curl that would shorten pro. The p of portas has a longer stem and a lead-in stroke. (probes/data/f116v_line4_words.png, f116v_p_v.png)  
- probiren needs a p, a missing abbreviation mark and a missing i. verbren needs only the missing mark for "er".  
- "Burn" is common in Megenberg, but with Bavarian p and double n: verprennet, verprant. So verbren with b and one n is a little less Bavarian. "probieren" is in the cookery books, written out.  
- Word 3 begins with the same letter, so it is v too, and palsen (balsam) loses its p. Its third sign 8 is the s that ends oladabas and portas, not d. Its last letter has a blotted stroke rising at the upper left, so -ch is possible after all: **valsch** or valsen. This takes back the preference for palsen above.  
- **Line 4 now:** "[aror] sei valsch, verbren, so nim gaismilch", if [aror] be false, burn it, then take goat's milk. Megenberg also tests balsam by fire just before the milk. The balsam itself is no longer named in the line.  

### Was "nim mich … an" a common phrase? (U asked, 2026-12-26; second, wider search by C)  
Prayers beginning "nim mich" are old and real; "nim mich an" word for word was not found.  
| text | wording | source |  
|---|---|---|  
| **Bruder Klaus, Switzerland, copy of about 1500** | "O myn got unde min here **nym mich mir** und gyb mich gancz zcu eygen dyr" | https://bruderklaus.com/niklaus-von-fluee-dorothee-wyss/gebete/bruder-klaus-gebet/ |  
| Rolandslied, 12th c. | "nim mich uon disem arbaite" (a prayer) | http://www.mhdwb-online.de/konkordanz.php?lid=47877000&seite=6 |  
| Wizlaw, about 1300 | "nim mich zuo dir" (a love song) | https://wizlaw.de/html/mhd__text.html |  
| Becker psalter, 1602 | "HErr schaff mir Recht, **nim dich mein an**" | https://www.cpdl.org/wiki/index.php/Herr,_schaff_mir_Recht,_nimm_dich_mein_an,_SWV_123_(Heinrich_Sch%C3%BCtz) |  

- With "an" the old prayer wording is mostly "nim **dich mein** an", take care of me (sich eines annemen, many examples in Grimm: https://www.dwds.de/wb/dwb/annehmen). The page has mich, not dich mein.  
- Not searched: the 551 places for annemen in the Early New High German dictionary (https://fwb-online.de), the prayer-book manuscripts, Wackernagel's hymns. A miss on the web says little: most of these texts are not indexed word for word.  

### oror sheey 󿐔󿐃󿐔󿐃 󿐊󿐏󿐆󿐆󿐗 as "Herr, schaff" (U, 2026-12-26; checked by C)  
- (U) HErr schaff ≈ orr sheey ≈ oror sheey, with o 󿐔 ≈ he and y 󿐗 ≈ v/f/b.  
- **Better still without mending: or or = "her her", Lord, Lord.** or 󿐔󿐃 = her is the old short spelling of Herr, and nothing has to be dropped.  
- **The line as a prayer:** "her her, schaff valsch verbren, so nim [Gaist?] mich an", Lord, Lord, make the false burn, so take me [Spirit?] on. schaff explains why verbren is an infinitive. It gives the two halves one thought, like Psalm 42/43 (Iudica me Deus … ab homine iniquo et doloso erue me).  
- schaff as a plea to God is real, but the examples are later: "o herr schaffe, dasz dieser brieff …" (Buch der Liebe, 16th c., in Grimm: https://www.dwds.de/wb/dwb/schaffen), "HErr schaff mir Recht" (Becker 1602).  
- y as v/f/b: 17.md lists ﻭ (waw), 𐤁 and β among the look-alikes of 󿐗; its sound there is R/Ρ. Second support: okary = ʿaqrab, final -b (beliefs.md). o as he: not in 17.md.  
- Against: the values do not carry over to the book. o 󿐔 would put "he" into most words, and y 󿐗 ends more words than -f or -b could. So this may hold for this line only.  
- Against: ee 󿐆󿐆 must be a, but a 󿐐 has its own sign. On the scan the first letter may be a (aror).  
- The other place, f104r line 28: or aror sheey olkeechy or char … or or aiin. "her" three or more times in one line would suit a prayer, but or is common everywhere (366 times).  
- Status: the best sentence so far for line 4 as a prayer; not a crib.  
