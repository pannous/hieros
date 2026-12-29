# ★ Old Uyghur: the second very good lead (U)  
User: Uyghur has a 17–18 letter alphabet, and so has the f57v ring, even if it looks different; not everything matches, but close enough.  

## What matches  
1. **Number of signs.** Unicode proposal L2/20-191 (2020): 18 letters, the first 17 "basic"; the 2018 proposal had 17; Clauson: "all the eighteen letters". Ring: 17, or 18 with one sign split. The attested spellings of Chinese use exactly 17 different letters, not counting dots (859 characters, 1,425 spellings).  
2. **Whole Chinese texts exist in this alphabet**, from the Yuan period, Polo's time: 15 leaves in St. Petersburg, U 5335 in Berlin (Shōgaito). Monks read Chinese sutras aloud this way.  
3. **They wrote words, not single syllables.** Page SI Kr. IV 266: t'ycwnk 大中, kyncwnk 顕中, cy'wqwd'y 持於廣大. This corrects our older note that syllables always stood apart.  

| syllables per word | 1 | 2 | 3 | 4 |  
|---|---|---|---|---|  
| Uyghur page (82 words) | 33 % | 52 % | 13 % | 1 % |  
| Uyghur sutras, 7 texts (444 words) | 27 % | 56 % | 15 % | 1 % |  
| Voynich B, our cut | 41 % | 49 % | 9 % | 1 % |  
| Voynich A, our cut | 53 % | 38 % | 8 % | 1 % |  
| Voynich, plain vowel cut | 66 % | 30 % | 3 % | 0 % |  

4. **ŋ is written with two letters**, n + g or n + k (49 % of the spellings of old -ŋ), like the two signs of our -dy 󿐉󿐗 = ŋ, where d is already N.  
5. **Endings of the page:** y (i) 34 %, n 18 %, w (o/u) 16 %, nk (ŋ) 13 %; of all 444 typed words: y 31 %, w 23 %, nk 11 %, n 11 %, ' 6 %, q 5 %, k 5 %, r 4 %, l 0 %. Voynich: -y 󿐗 22.5 %, -dy 󿐉󿐗 18.1 %, -iin 󿐀󿐀󿐁/-in 󿐀󿐁 16.0 %. The commonest ending is an i-sound in both if final y is iᵝ.  
6. **Teeth.** Uyghur a (aleph) and n are the same small stroke inside a word, and only the end of the word tells them apart: compare -ain 󿐐󿐀󿐁, -aiin 󿐐󿐀󿐀󿐁, where strokes are counted before a tailed end sign.  
7. **A silent letter at the start.** Words beginning with o/u are written aleph + w. That is a sign which stands only at the start before one vowel, as q does before o in qo- 󿐝󿐔. (C) Against: only 2 of 82 words of the page (2.6 % of syllables in the word list) start so, but 9% of Voynich A and 17% of B words start with qo-  

## What does not match  
- letter key: Uyghur spellings fit Voynich **worst** of ten models (3.81 bits; Arabic 3.52, Min 3.55, Latin 3.64). So the text is not simply Uyghur letters in disguise, at least not this mix of spellings and centuries  
- the letter shapes differ  
- words of the page have 4.8 letters, Voynich words 3.6; on all 444 typed words 5.0, with a wider length spread (1.9 against 1.3)  
- on 444 words the sutras sit with Chinese joined into words in any spelling (distance 0.8–1.0), Voynich A and B far off (1.46, 1.47): Voynich is more predictable from sign to sign (h1−h2 1.6–1.8 against 0.9) and repeats near-same neighbours four times as often (0.05 against 0.014); probes/uyghur_sutra_page.out  
- nothing in the page ends like -l 󿐚 and -r 󿐃 (30 % of Voynich words); -r is 1 %  
- low letter predictability (h2 2.18 on the page, Voynich 1.9–2.0) is shared by Chinese in every spelling (2.16–2.51), other languages 2.6–3.0: it supports Chinese, not Uyghur  
- point 3 depends on our cut (o- as a syllable), on one page, ± 5 points, damaged words left out  
- points 4–7 were found by looking for likenesses, so they are ideas to test, not evidence  

## Also useful  
- reading tradition: m- without a nasal ending became p/b (蜜 pyr, 默 pyk), n- became t/d (南 t'm), -ŋ was lost after a and e (當 tw, 長 cw, 明 my) but kept in 中 cwnk  
- this could explain why the Voynich text has no clear sign for m- (C)  

## Next  
- DONE: typed off the Kyoto paper into probes/uyghur_sutras.txt (444 whole words of texts A–E, G, H; B, D, E are copies of one sutra) and reran the counts  
- DONE: key fit against the running sutras (silk_road_scripts.py sutras, every model text cut to its 2,660 units): 3.66 bits, better than the mixed Uyghur word list (3.77) but in the middle of the pack, behind Cantonese 3.50–3.57, Hakka, Wu, Min, Arabic and Latin (3.61–3.65). No sign that the key is Uyghur letters  
- DONE, weakened: final -l/-r read as the Uyghur final vowel, by eye (weakened_ideas.md)  

- more running text: the full Berlin booklet U 5335 is edited only in a paid book (Shōgaito et al. 2015, Berliner Turfantexte 34, Brepols, ISBN 978-2-503-56541-5). Yakup 2023 (Acta Orientalia Hung. 76, saved as aorient2023_U5335_qianziwen.pdf) is Chinese in characters read the Uyghur way, not Chinese in Uyghur letters, so it adds nothing to type  

## Data in probes/data/foreign_spellings/uyghur/  
| file | what |  
|---|---|  
| Shogaito_Ondoku_Kundoku.pdf | English; the clean page and the sound rules — https://www.jstage.jst.go.jp/article/gengo/Supplement.1/0/Supplement.1_155/_pdf |  
| kyoto_87993 …, kyoto_260261 … | Shōgaito: the Chinese sutras in Uyghur script, 98 + 31 pages — https://repository.kulib.kyoto-u.ac.jp/dspace/handle/2433/87993 |  
| kyoto_87799 …, 87789 …, 87839 … | 禮懺文, Āgama, Thousand Character Classic |  
| Wilkens_Handwoerterbuch_CC-BY-SA.pdf | whole Old Uyghur dictionary — https://doi.org/10.17875/gup2021-1590 |  
| Pandey_L2_20-191 …, L2_18-126 … | alphabet, letter forms — https://www.unicode.org/L2/L2020/20191-old-uyghur.pdf |  
| ../../mcpdict/突厥-回鶻文唐宋西北方音.tsv | 1,819 spellings with letters and source |  

Not obtained: Berlin U 5335 edition (Brepols 2015, print), VOHD XIII,25 medical catalogue and Danka on the abecedaries (servers sent error pages).  
Probes: silk_road_scripts.py, uyghur_sutra_page.py (+ .out)  
