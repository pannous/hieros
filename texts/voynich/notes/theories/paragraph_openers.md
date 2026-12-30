# Recurring phrases and paragraph openers (2026-12-21)  

## The question (U)  
Fixed phrases that recur across the culture of the time could anchor a reading: Buddhist formulas (南無阿彌陀佛 "Namo Amitābha", 如是我聞 "Thus have I heard", 佛言 "the Buddha said"), the word Buddha itself, Islamic bismillah, the Bencao formula of Chinese herbals (味甘平無毒 主治 … "taste sweet, neutral, not toxic; treats …").  

## Summary: candidates for the paragraph-initial p 󿐡 (45 % of paragraphs)  
| opener | sound | why | against |  
|---|---|---|---|  
| 佛 Buddha | MC bjut, Min put, Cantonese fat | sutras open "佛言 the Buddha said" | p opens herbal and bath paragraphs too |  
| 本 běn ("pen") | MC pwon | 本草 = the herbal genre; "this" | untested |  
| 凡 fán "every, in general" | MC bjuwm | opener of Chinese recipe and medical rules; fits every section | untested |  
| bismillah | b-s-m | Islamic chapter opener; p = nearest letter for b | untested |  
| decorative capital | — | the usual explanation | gives no word |  

The t-openers (23 %) could be 治 "treats" (MC ɖɨ), the second slot of a Bencao entry.  

## What the text has  
- (C) **No fixed phrase recurs.** The most frequent 3–4-word sequences in running text occur 5× at most: ol s aiin (󿐔ᶥˡ s ian), ol shedy qokedy, chey qol chedy. A recited formula like Namo Amituofo, or a fixed herbal template, would show up dozens of times. Gapped templates (A _ B) in the herbal pages only repeat the most frequent words (chol _ daiin 11×).  
- (C) **Paragraph openers are the one recurring slot.** Of the 736 paragraphs (marked <%> in ZL), 45 % start with p 󿐡, 4 % with f 󿐠, 23 % with t 󿐣 and 10 % with k 󿐢. Most frequent first words: pol 10, tchedy 9, pchedar 7, tol 7, polaiin 7, pcheol 6, pchor 6. Inside paragraphs p is rare (2.7 % of syllable onsets), so a paragraph-initial p is a known oddity that is usually explained as a decorative capital.  
- (C) **Readings of the opener, if it is a word and not a capital:**  
  - 佛 "Buddha" (Middle Chinese bjut, Min put/hut, Cantonese fat): sutra paragraphs open with 佛言/佛告 "the Buddha said/told". pol 󿐡󿐔󿐚 = pᵊ-oˡ ≈ put/fo. 34 of the 54 p/f + o words stand at a paragraph start.  
  - 凡 fán "in general, every" (Middle Chinese bjuwm): the usual opener of Chinese recipe and medical rules.  
  - Islamic bi-smi (b-s-m): every chapter starts with bismillah. p is the nearest letter for b.  
  - (U) 本 běn "root, origin, this (book)", said like "pen": the first character of 本草 "materia medica", the name of the Chinese herbal genre. p + ə + n fits our p with its inherent ə.  
  - t 󿐣 (23 %): 治 "treats" (Middle Chinese ɖɨ), the second slot of a Bencao entry, or 又 "further".  
- (C) Openers by section (<%> paragraphs; section from the page's $I):  

  | section | paragraphs | p | t | k | f |  
  |---|---|---|---|---|---|  
  | herbal | 247 | 38 % | 28 % | 17 % | 6 % |  
  | pharma | 44 | 25 % | 20 % | 18 % | 5 % |  
  | bio | 86 | 55 % | 16 % | 6 % | 0 % |  
  | recipes (stars) | 292 | 54 % | 22 % | 8 % | 5 % |  
  | astro/other | 67 | 37 % | 22 % | 1 % | 1 % |  

  p opens paragraphs in every section. That suits a generic opener (凡 "every", bismillah, or a decorative capital) better than 佛, which should not open herbal entries. The herbal pages have the most k-openers (17 %), the place where a plant name could stand first.  

## Paragraph-first words are one-offs (2026-12-23, probes/o_aspiration.py)  
- (C) About half of all paragraph-first words occur nowhere else in the manuscript: herbal 48 %, recipes 52 %, baths 49 %, pharma 55 %; other words 13 %.  
- (U) The user's reading: each herbal first word names an obscure plant, which is why they don't look like common Chinese words. The one-off rate is just as high in recipes and baths, so it is "a name per entry" rather than herbal only.  

## All openers with a tall sign listed (2026-12-30, probes/paragraph_openers.py → notes/paragraph_openers_list.md)  
- (C) Of 331 paragraphs that open with p 󿐡, 57 % leave a common word (5 uses or more) without the p, 15 % a rare word, 28 % no word.  
- (C) **What follows p is not a free choice of words.** Never qo- 󿐝󿐔 (0 of 331; 16 % of words inside the lines), never l-, k-, r-, t-; ok-/ot- 1 % (12 %). Often ch- 37 % (20 %) and ol 󿐔󿐚 21 % (4.5 %). qokeey, qokeedy, qokain, qokedy and qokaiin, over 200 uses each, never get a p. Openers with t 󿐣 (171) and k 󿐢 (78) have the same gap.  
- (C) So **凡 "every" or 本 "this" as a separate word written in front is weakened**: it would stand before qo- words too. p stands in the place of qo-/k/t, as the first sound of its own word.  
- (U) If p is a sound, the openers in pol 󿐡󿐔󿐚 are the best place to look: 71 of 331, 39 in the star recipes and 22 in the baths. pol alone 10 times (`pol shedy qoeedy qokaiin` f77r.38, `pol or olkain` f80v.30, `pol ar shedy qokaiin` f112r.42), else joined: polchedy 5, polaiin 7, polkeey 2. By our key (-l = old stop) pol = 佛 "Buddha", 不 "not", 復 "again" (Hakka, Cantonese fuk).  
- (U) p + o without l (po, por, pod …, 56 openers) would be 夫 "now, as for" (Cantonese, Hakka, Wu fu; Min hu).  
- Real openers for comparison: 黃帝內經 3,310 paragraphs, 凡 38, 夫 30; 傷寒論 828, 凡 20, 夫 6; 本草 370, 凡 1. The commonest p/f openers are 白 "white" with 5 % (本草) and 凡 with 2 % (傷寒論), and all characters read with p- in Min together open 2 to 10 %. p at 45 % is far above any of them, in every section. A plain sound value for the paragraph p is therefore unlikely; it may be a decorated form of another tall sign.  

## Openers in pol 󿐡󿐔󿐚 read (2026-12-30, user's choice): 佛, 不, 復, 服, 發?  
- (C) All 71 first lines read by eye. After pol alone (10 times) comes a different word each time: olshy, shedy, shar, ol, or, dar, char, keeeo, ar, keeo. No phrase comes back.  
- (C) pol- words: 89 in the whole running text, 71 as paragraph openers, 10 more in first lines, only 8 elsewhere.  
- (C) A Chinese p/f word with an old stop behaves the other way round (不, 發, 服 "take (medicine)", 必, 復, 白): together 4 to 7 % of a medical text, mostly in mid-sentence, and only 2 to 10 % of its paragraphs open with one. pol- is 0.25 % of the Voynich text and hardly leaves the first lines.  
- 傷寒論 opens three paragraphs with 服桂枝湯 "having taken cinnamon-twig soup"; in the star recipes pol = 服 would be the best sense, but no fixed soup name stands behind it.  
Weakened: pol as one Chinese word. The p goes with the place, not with the sound.  
