# Words typical of each section (tf-idf and similar lists)  
Collected 2026-12-22. Downloads in probes/data/section_words/ (not in git).  

## Our list: each section against the rest of its own language  
Published lists mix up subject and language A/B: whatever is B-only looks like a bath or stars word. This one compares only within a language (probes/section_keywords.py + .out). × = how many times more frequent than in the rest of that language.  
- **Bath (B)**: qol 󿐝󿐔󿐚 ×8.9, sol 󿐊󿐔󿐚 ×12, olkain 󿐔󿐚󿐢󿐐󿐀󿐁 ×8.5, olkedy 󿐔󿐚󿐢󿐆󿐉󿐗 ×7, dol 󿐉󿐔󿐚 ×4.4, qokal 󿐝󿐔󿐢󿐐󿐚 ×4, qokain 󿐝󿐔󿐢󿐐󿐀󿐁 ×3.8, qokedy 󿐝󿐔󿐢󿐆󿐉󿐗 ×3.7, qoky 󿐝󿐔󿐢󿐗 ×3.2, shedy 󿐊󿐏󿐆󿐉󿐗 ×2.9, ol 󿐔󿐚 ×2.8, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗 ×2.6; chedy 󿐌󿐏󿐆󿐉󿐗 only ×1.6  
- **Stars (B)**: cheo 󿐌󿐏󿐆󿐔 ×10, lkeey 󿐚󿐢󿐆󿐆󿐗 ×9, lkain 󿐚󿐢󿐐󿐀󿐁 ×5.2, lkaiin 󿐚󿐢󿐐󿐀󿐀󿐁 ×5, lkeedy 󿐚󿐢󿐆󿐆󿐉󿐗 ×4.8, okeey 󿐔󿐢󿐆󿐆󿐗 ×4.3, l 󿐚 ×3.1, al 󿐐󿐚 ×3, otaiin 󿐔󿐣󿐐󿐀󿐀󿐁 ×2.8, qokeey 󿐝󿐔󿐢󿐆󿐆󿐗 ×1.9  
- **Herbal (B)**: kchdy 󿐢󿐌󿐏󿐉󿐗 ×12, ytedy 󿐗󿐣󿐆󿐉󿐗 ×6.7, okam 󿐔󿐢󿐐󿐄 ×6.7, ykar 󿐗󿐢󿐐󿐃 ×5.7, cheky 󿐌󿐏󿐆󿐢󿐗 ×4.9, chdy 󿐌󿐏󿐉󿐗 ×3.9, dy 󿐉󿐗 ×3, or 󿐔󿐃 ×2  
- **Herbal (A)**: cthor 󿐌󿐣󿐏󿐔󿐃 ×12, qokchy 󿐝󿐔󿐢󿐌󿐏󿐗 ×12, chaiin 󿐌󿐏󿐐󿐀󿐀󿐁 ×11, qotchy 󿐝󿐔󿐣󿐌󿐏󿐗 ×8.3, cthy 󿐌󿐣󿐏󿐗 ×7.2, shy 󿐊󿐏󿐗 ×4.7, chy 󿐌󿐏󿐗 ×4.3, shor 󿐊󿐏󿐔󿐃 ×3.7, sho 󿐊󿐏󿐔 ×3.5, chor 󿐌󿐏󿐔󿐃 ×2.2, daiin 󿐉󿐐󿐀󿐀󿐁 ×1.5  
- **Pharma (A)**: qokeody 󿐝󿐔󿐢󿐆󿐔󿐉󿐗 ×37, olaiin 󿐔󿐚󿐐󿐀󿐀󿐁 ×23, okeol 󿐔󿐢󿐆󿐔󿐚 ×14, qokeor 󿐝󿐔󿐢󿐆󿐔󿐃 ×11, qokeol 󿐝󿐔󿐢󿐆󿐔󿐚 ×9, okeey 󿐔󿐢󿐆󿐆󿐗 ×8.4, cheody 󿐌󿐏󿐆󿐔󿐉󿐗 ×7, cheol 󿐌󿐏󿐆󿐔󿐚 ×4.4  
- **Zodiac** (against sky and cosmological pages, small sample): olaiin 󿐔󿐚󿐐󿐀󿐀󿐁, okaly 󿐔󿐢󿐐󿐚󿐗, otaly 󿐔󿐣󿐐󿐚󿐗, otaiin 󿐔󿐣󿐐󿐀󿐀󿐁, oteody 󿐔󿐣󿐆󿐔󿐉󿐗, oteos 󿐔󿐣󿐆󿐔󿐊, otey 󿐔󿐣󿐆󿐗  
- **Cosmological** (same, small): single signs l 󿐚 d 󿐉 r 󿐃 y 󿐗, qokal 󿐝󿐔󿐢󿐐󿐚, aiir 󿐐󿐀󿐀󿐃, ol 󿐔󿐚  

- **Zodiac against the whole book** (probes/sky_keywords.py): oteos 󿐔󿐣󿐆󿐔󿐊 ×28, oteody 󿐔󿐣󿐆󿐔󿐉󿐗 ×16, oteey 󿐔󿐣󿐆󿐆󿐗 ×4.8, otaly 󿐔󿐣󿐐󿐚󿐗 ×17, otey 󿐔󿐣󿐆󿐗 ×7, oteo 󿐔󿐣󿐆󿐔 ×18, al 󿐐󿐚 ×3, okeos 󿐔󿐢󿐆󿐔󿐊 ×19, oteodar 󿐔󿐣󿐆󿐔󿐉󿐐󿐃 ×33, okaly 󿐔󿐢󿐐󿐚󿐗 ×10  
- **Sun, moon and star pages (f67r1–f68v3)**, weak, no real topic word: daiir 󿐉󿐐󿐀󿐀󿐃 ×8, okeo 󿐔󿐢󿐆󿐔 ×9, okchy 󿐔󿐢󿐌󿐏󿐗 ×6, okol 󿐔󿐢󿐔󿐚 ×3.9, dair 󿐉󿐐󿐀󿐃 ×3, okey 󿐔󿐢󿐆󿐗 ×3.4, dar 󿐉󿐐󿐃 ×1.7  
- **Stars recipes**, also: cheeo 󿐌󿐏󿐆󿐆󿐔 ×14, cho 󿐌󿐏󿐔 ×12, char 󿐌󿐏󿐐󿐃 ×3.5, chol 󿐌󿐏󿐔󿐚 ×2.2, alam 󿐐󿐚󿐐󿐄 (10 uses, nowhere else in B), otair 󿐔󿐣󿐐󿐀󿐃 ×6  

## What stands out  
- **Families, not single words.** Bath: ol with anything before or after it (ol 󿐔󿐚, qol 󿐝󿐔󿐚, sol 󿐊󿐔󿐚, dol 󿐉󿐔󿐚, olkain 󿐔󿐚󿐢󿐐󿐀󿐁, olkedy 󿐔󿐚󿐢󿐆󿐉󿐗). Stars: lk-. Pharma: -eol, -eody. Herbal A: cth-, -chy, -or. A real subject list (as in Alice: queen, hatter, mouse) has unrelated words  
- (C) So a section's words share a *spelling* or *sound*, which looks more like habit of a scribe, dialect or period than like subject. But hand 2 wrote both the bath and herbal B pages, and there qol 󿐝󿐔󿐚 is 16.3 against 0.4 per 1000 words, sol 󿐊󿐔󿐚 5.8 against 0. The scribe alone does not explain it  
- chedy 󿐌󿐏󿐆󿐉󿐗 and daiin 󿐉󿐐󿐀󿐀󿐁 are poor subject words: spread evenly once the language is held fixed (also found by d2kx)  

## ★ qol 󿐝󿐔󿐚  
- 104 of 142 uses are in the baths, on 19 of its pages (most on f75v and f78v, 12 each)  
- the word after qol 󿐝󿐔󿐚 starts with ch 󿐌󿐏 or sh 󿐊󿐏 in 48 % of cases (22 % expected), with qok 󿐝󿐔󿐢 in 1 % (16 % expected). After ol 󿐔󿐚 the same: 41 % and 3 %. So both stand *before* chedy 󿐌󿐏󿐆󿐉󿐗 / shedy 󿐊󿐏󿐆󿐉󿐗 and behave like one word with and without q  
- before it: often chedy 󿐌󿐏󿐆󿐉󿐗 (12) and shedy 󿐊󿐏󿐆󿐉󿐗 (7), or the start of a line (13)  
- (U) o- = "the", qo- = "and the" would make ol 󿐔󿐚 "the l" and qol 󿐝󿐔󿐚 "and the l"  
- (C) if final -l is a stop: ol = ok / uk, compare 浴 "bathe" (Tang and Cantonese juk, Hakka iuk, Shanghai yoh, Min ik). Tested in theories/ol_bathe.md: open. ol 󿐔󿐚 is common in every section, so at best one of several homophones  

## Published lists  
| Source | Method | Typical bath words / top words | File |  
|---|---|---|---|  
| [Adelaide, group 44, 2014](https://www.eleceng.adelaide.edu.au/personal/dabbott/wiki/index.php/Semester_B_Final_Report_2014_-_Cracking_the_Voynich_code), slide 22 | tf-idf by illustration type | see below | adelaide_2014_seminar.pdf |  
| [Montemurro & Zanette 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0066344), table 1 | information about position in the book | by section: daiin 󿐉󿐐󿐀󿐀󿐁, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, shedy 󿐊󿐏󿐆󿐉󿐗, chedy 󿐌󿐏󿐆󿐉󿐗, chor 󿐌󿐏󿐔󿐃, chol 󿐌󿐏󿐔󿐚, qokedy 󿐝󿐔󿐢󿐆󿐉󿐗, cthy 󿐌󿐣󿐏󿐗, qol 󿐝󿐔󿐚 | montemurro_2013.pdf |  
| [Amancio et al. 2013](https://arxiv.org/abs/1303.0347), table V | bursts | cthy 󿐌󿐣󿐏󿐗, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, shedy 󿐊󿐏󿐆󿐉󿐗, qokain 󿐝󿐔󿐢󿐐󿐀󿐁, chor 󿐌󿐏󿐔󿐃, lkaiin 󿐚󿐢󿐐󿐀󿐀󿐁, qol 󿐝󿐔󿐚, lchedy 󿐚󿐌󿐏󿐆󿐉󿐗, sho 󿐊󿐏󿐔, qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁 | amancio_2013.pdf |  
| [Bloem](https://peterbloem.nl/blog/what-is-the-vms-about) | clustering of positions | shedy 󿐊󿐏󿐆󿐉󿐗, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, qol 󿐝󿐔󿐚, qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁, chor 󿐌󿐏󿐔󿐃, cthy 󿐌󿐣󿐏󿐗, qokedy 󿐝󿐔󿐢󿐆󿐉󿐗, chedy 󿐌󿐏󿐆󿐉󿐗 | bloem.html |  
| [Sterneck, Polish & Bowern 2021](https://arxiv.org/abs/2107.02858), [code](https://github.com/rachelsterneck/voynich-topic-modeling) | tf-idf → 6 topics | qokain 󿐝󿐔󿐢󿐐󿐀󿐁, shedy 󿐊󿐏󿐆󿐉󿐗, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, chedy 󿐌󿐏󿐆󿐉󿐗, qokeey 󿐝󿐔󿐢󿐆󿐆󿐗, ol 󿐔󿐚, qol 󿐝󿐔󿐚, qokal 󿐝󿐔󿐢󿐐󿐚 | voynich-topic-modeling/ |  
| [Merrill & Baum](https://github.com/viking-sudo-rm/voynich2vec) | tf-idf by page, word vectors | code and plots only, no printed list | voynich2vec/ |  
| [d2kx](https://github.com/d2kx/voynich-research) | excess idf within language and section | even: sor 󿐊󿐔󿐃, qoteedy 󿐝󿐔󿐣󿐆󿐆󿐉󿐗, sol 󿐊󿐔󿐚, chedy 󿐌󿐏󿐆󿐉󿐗; bursty: cheal 󿐌󿐏󿐆󿐐󿐚, shcthy 󿐊󿐏󿐌󿐣󿐏󿐗, lkain 󿐚󿐢󿐐󿐀󿐁, qotchedy 󿐝󿐔󿐣󿐌󿐏󿐆󿐉󿐗, okey 󿐔󿐢󿐆󿐗. The repo also claims plant identifications: use with care | voynich-research/ |  
| [Zandbergen](https://www.voynich.nu/extra/lang.html) | 40 commonest words of six page groups | shedy 󿐊󿐏󿐆󿐉󿐗, chedy 󿐌󿐏󿐆󿐉󿐗, qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁, ol 󿐔󿐚, qokedy 󿐝󿐔󿐢󿐆󿐉󿐗, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, qol 󿐝󿐔󿐚 | zandbergen_lang.html |  
| [Stolfi 1997](https://www.ic.unicamp.br/~stolfi/EXPORT/00-EXPORT/97-12-10-word-maps/) | every repeated word × 32 blocks of text | qol 󿐝󿐔󿐚 24 20 24 20 27 12 in the six bath blocks, 0–5 in nearly all others (he counts similar spellings together) | stolfi_words_by_block.map |  

**Adelaide tf-idf list**  
| Section | Words |  
|---|---|  
| Biological (bath) | qol 󿐝󿐔󿐚, qolkeedy 󿐝󿐔󿐚󿐢󿐆󿐆󿐉󿐗, qokedy 󿐝󿐔󿐢󿐆󿐉󿐗, qokain 󿐝󿐔󿐢󿐐󿐀󿐁, shedy 󿐊󿐏󿐆󿐉󿐗, lchedy 󿐚󿐌󿐏󿐆󿐉󿐗 |  
| Pharma | daiin 󿐉󿐐󿐀󿐀󿐁, okeol 󿐔󿐢󿐆󿐔󿐚, ctheol 󿐌󿐣󿐏󿐆󿐔󿐚, olchor 󿐔󿐚󿐌󿐏󿐔󿐃, qoor 󿐝󿐔󿐔󿐃, shockhey 󿐊󿐏󿐔󿐌󿐢󿐏󿐆󿐗 |  
| Recipes (stars) | qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁, lchedy 󿐚󿐌󿐏󿐆󿐉󿐗, lkaiin 󿐚󿐢󿐐󿐀󿐀󿐁, lkain 󿐚󿐢󿐐󿐀󿐁, qokain 󿐝󿐔󿐢󿐐󿐀󿐁 |  
| Herbal | daiin 󿐉󿐐󿐀󿐀󿐁, chor 󿐌󿐏󿐔󿐃, cthor 󿐌󿐣󿐏󿐔󿐃, ctho 󿐌󿐣󿐏󿐔, qotchor 󿐝󿐔󿐣󿐌󿐏󿐔󿐃, qotchy 󿐝󿐔󿐣󿐌󿐏󿐗 |  
| Astrological | osar 󿐔󿐊󿐐󿐃, oteody 󿐔󿐣󿐆󿐔󿐉󿐗, oteotey 󿐔󿐣󿐆󿐔󿐣󿐆󿐗, eody 󿐆󿐔󿐉󿐗, okalar 󿐔󿐢󿐐󿐚󿐐󿐃, okeodaly 󿐔󿐢󿐆󿐔󿐉󿐐󿐚󿐗 |  
| Cosmological | single signs v, k, x and rare signs; ytaiin 󿐗󿐣󿐐󿐀󿐀󿐁 |  

**Sterneck topics (6)**  
- bath, some stars: qokain 󿐝󿐔󿐢󿐐󿐀󿐁, shedy 󿐊󿐏󿐆󿐉󿐗, qokeedy 󿐝󿐔󿐢󿐆󿐆󿐉󿐗, chedy 󿐌󿐏󿐆󿐉󿐗, qokeey 󿐝󿐔󿐢󿐆󿐆󿐗, ol 󿐔󿐚, qol 󿐝󿐔󿐚, qokal 󿐝󿐔󿐢󿐐󿐚, shey 󿐊󿐏󿐆󿐗  
- herbal A: daiin 󿐉󿐐󿐀󿐀󿐁, chol 󿐌󿐏󿐔󿐚, chor 󿐌󿐏󿐔󿐃, chy 󿐌󿐏󿐗, shol 󿐊󿐏󿐔󿐚, cthy 󿐌󿐣󿐏󿐗, sho 󿐊󿐏󿐔, shor 󿐊󿐏󿐔󿐃, dain 󿐉󿐐󿐀󿐁, cthor 󿐌󿐣󿐏󿐔󿐃  
- herbal B, text pages, some stars: aiin 󿐐󿐀󿐀󿐁, or 󿐔󿐃, ar 󿐐󿐃, chdy 󿐌󿐏󿐉󿐗, okaiin 󿐔󿐢󿐐󿐀󿐀󿐁, okar 󿐔󿐢󿐐󿐃, qokaiin 󿐝󿐔󿐢󿐐󿐀󿐀󿐁  
- pharma: okeol 󿐔󿐢󿐆󿐔󿐚, ol 󿐔󿐚, cheol 󿐌󿐏󿐆󿐔󿐚, qokeol 󿐝󿐔󿐢󿐆󿐔󿐚, or 󿐔󿐃, daiin 󿐉󿐐󿐀󿐀󿐁, cheor 󿐌󿐏󿐆󿐔󿐃, chol 󿐌󿐏󿐔󿐚, okeey 󿐔󿐢󿐆󿐆󿐗  
- herbal B and rest of the bath: qokedy 󿐝󿐔󿐢󿐆󿐉󿐗, shedy 󿐊󿐏󿐆󿐉󿐗, chedy 󿐌󿐏󿐆󿐉󿐗, okedy 󿐔󿐢󿐆󿐉󿐗, otedy 󿐔󿐣󿐆󿐉󿐗, ol 󿐔󿐚, qotedy 󿐝󿐔󿐣󿐆󿐉󿐗, dar 󿐉󿐐󿐃  
- zodiac: al 󿐐󿐚, ar 󿐐󿐃, oteos 󿐔󿐣󿐆󿐔󿐊, oteey 󿐔󿐣󿐆󿐆󿐗, aiin 󿐐󿐀󿐀󿐁, oteody 󿐔󿐣󿐆󿐔󿐉󿐗, dal 󿐉󿐐󿐚, air 󿐐󿐀󿐃  

The lists by section agree on qol 󿐝󿐔󿐚, qokain 󿐝󿐔󿐢󿐐󿐀󿐁, shedy 󿐊󿐏󿐆󿐉󿐗 for the bath; lkaiin 󿐚󿐢󿐐󿐀󿐀󿐁 / lkain 󿐚󿐢󿐐󿐀󿐁 for the stars, okeol 󿐔󿐢󿐆󿐔󿐚 / cheol 󿐌󿐏󿐆󿐔󿐚 for pharma and cthy 󿐌󿐣󿐏󿐗 / chor 󿐌󿐏󿐔󿐃 for herbal A are confirmed by our own list.  
