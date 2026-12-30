#!/usr/bin/env python3
"""Homonym table by dialect for every Voynich word that has a Chinese candidate, and all combinations of these words (user 2026-12-22: "for every word from now on").
Add a word to WORDS and rerun; writes notes/homonyms.md. Tones ignored, g = k. 'near' = one sound added, dropped or changed, after merging sounds a European would not keep apart.
Combinations: where two of the words stand side by side (or are written together), which pairs of their homonyms in the same dialect are real neighbours in the Chinese texts.
Control: do frequent Voynich pairs match frequent Chinese pairs better than with the characters dealt to the words at random?
usage: PYTHONPATH=. python3 homonyms.py > homonyms.out"""
import re
from collections import Counter, defaultdict
from itertools import product

import numpy as np

from bath_homophones import NOT_ATTESTED, TEXTS
from chinese_varieties import CORE, HAN as HAN_RANGE, european_ear, readings
from dunhuang_labels import dunhuang
from entropy_languages import DATA, HAN, body
from read_aloud import eva_to_unicode
from voynich_corpus import tokens

NOTE = DATA.parent.parent / "notes" / "homonyms.md"
# character: (Voynich spellings, meaning, standing)
WORDS = {
    "水": (["shedy", "shey", "sheey", "sol"], "water", "open, theories/shedy_water.md"),
    "星": (["chedy", "cheedy", "chey"], "star; stands for the whole seŋ family 生 清 精 正 淨 井", "possible, theories/chedy_seng.md"),
    "浴": (["ol", "qol"], "bathe", "open, theories/ol_bathe.md"),
    "月": (["okar", "qokar"], "moon, month", "good lead in the Moon rings, theories/dunhuang_labels.md"),
    "天": (["otaiin", "qotaiin", "oteey", "qoteey"], "sky, heaven", "oteey if final y is a weak nasal (tʰẽ, tʰĩ, 29 % of dialects) or open (23 %), otaiin for the full -n (48 %); theories/planet_labels.md"),
    "本": (["opaiin", "paiin", "qopaiin", "ofaiin"], "root, origin, this; p- in every dialect", "open, theories/p_words.md"),
    "錢": (["kaiin", "okaiin", "qokaiin"], "coin; the weight unit of Song to Ming recipes (一錢); k = plain ts/tɕ in our key; also 煎 decoct, 前 before", "user's idea qian, theories/kaiin_qian.md"),
    "千": (["chaiin", "kchaiin"], "thousand; ch = aspirated tsʰ; also 遷 牽", "user's idea qian, theories/kaiin_qian.md"),
    "兩": (["lchdy", "lshdy", "dchdy"], "two, a pair; also the tael weight of recipes (一兩); chdy = iaŋ; d = N if n/l merge (Min, Gan, Sichuan)", "user's idea, 󿑩 = ∟ (L) + 󿐗 + 󿐛 = 兩五, theories/f57v_dial.md"),
    "龍": (["ldy", "lody", "dody"], "dragon; ody = oŋ; ldy = l + ŋ", "user's question, theories/f57v_dial.md"),
    "器": (["chckhy", "checkhy", "shckhy"], "vessel", "open, theories/returning_word.md"),
    "根": (["kaiin", "okaiin", "qokaiin"], "root (of a plant); also 斤 catty, the weight unit of recipes", "open, theories/p_words.md"),
    "宮": (["okeody", "okeeody", "ykeody", "ykeeody"], "palace; the Chinese word for a zodiac sign, 白羊宮 Aries", "new idea, from the zodiac pages"),
    "東": (["oteody", "oteeody"], "east; or 冬 winter, the same sound in all six dialects", "sound fits well, meaning not shown, theories/planet_labels.md"),
    "青": (["chedy", "cheedy"], "blue-green in 青龍; ch = tsʰ/tɕʰ, cheedy = HEng ≈ qing", "user's question 四象, theories/directions.md"),
    "白": (["pal", "par", "qopal"], "white (白虎 west tiger); stopped -k = -l; same spellings as 北", "user's question 四象, theories/directions.md"),
    "虎": (["cho", "chy", "chor"], "tiger; ch alone = h, Hakka/Cantonese fu; open syllable, so -r not -l", "user's question 四象, theories/directions.md"),
    "朱": (["ky", "oky", "qoky"], "vermilion (朱雀 south bird); k = plain ts", "user's question 四象, theories/directions.md"),
    "雀": (["chal", "chol"], "sparrow, bird; ch = tsʰ, -l = stopped -k", "user's question 四象, theories/directions.md"),
    "玄": (["chaiin", "chain"], "dark (玄武 north tortoise); ch = h, aiin = ian", "user's question 四象, theories/directions.md"),
    "武": (["dy", "do", "dol"], "martial (玄武); d = m, Min bu, Cantonese mou", "user's question 四象, theories/directions.md"),
    "北": (["par", "qopar", "pol", "opol", "por"], "north; stopped -k: -l = stop, -r = open; MC pok, Min pak, Cantonese bak, Dunhuang pug; also 不 and 佛 share these spellings", "user's question 北風, theories/directions.md"),
    "南": (["dam", "odam"], "south; d = N + am; Min lam, Hakka nam, Cantonese naam, Dunhuang nam", "user's question, theories/directions.md"),
    "西": (["sy", "osy", "sey"], "west; Min sai, Hakka si, Cantonese sai, Dunhuang se; final y = vowel", "user's question, theories/directions.md"),
    "度": (["oteo", "oteeo"], "degree; 30 to a zodiac sign", "new idea, from the zodiac pages"),
    "周": (["cho"], "circuit; in choteey = 周天, the full circle of the sky", "new idea, only as first part, theories/planet_labels.md"),
    "麻": (["dar", "dal"], "hemp, sesame; d = m, MC ma, all dialects ma; a recipe and herbal word (麻黃, 麻子仁)", "sound fits the key, 2026-12-23"),
    "名": (["dair"], "name; Hokkien colloquial miâ (dair = Niaʳ with the a/i flip); herbal pages: its name is …", "sound, 2026-12-23"),
    "命": (["dair"], "life, fate; Hokkien miā", "sound, 2026-12-23"),
    "惹": (["dair"], "provoke; Hakka ŋia, MC ɲia", "sound, 2026-12-23"),
    "夜": (["air"], "night; air = yaʳ (Hakka ya, Cantonese je)", "sound, 2026-12-23"),
    "乃": (["dair"], "then, that is; opens a clause, dair is first in its line 28 %; fits worse since the a/i flip (dair = Niaʳ)", "sound + place, 2026-12-23"),
    "米": (["dair", "dar"], "rice; Cantonese mai, Mandarin mi; a recipe word", "sound, 2026-12-23"),
    "內": (["dair"], "inside; Cantonese noi, Hakka nui; 內服 taken internally", "sound, 2026-12-23"),
    "末": (["dal"], "powder; -l = stopped -t (MC mat, Cantonese mut); 為末 grind to powder in recipes", "sound + recipes, 2026-12-23"),
    "麥": (["dal"], "wheat; -l = stopped -k (Cantonese mak)", "sound, 2026-12-23"),
    "馬": (["dar"], "horse; Cantonese maa, Min bé", "sound, 2026-12-23"),
    "那": (["dar", "dal", "da"], "that; the reading of da by our key, d = n", "open, the reading our key gives dar"),
    "也": (["air", "ar", "al"], "also; closes a sentence", "best idea for ar, theories/small_words.md"),
    "藥": (["ar", "aror"], "medicine, drug; ar = Hakka iok, Min ioh, Cantonese joek, Wu iaʔ; aror sheey = 藥油水 / 藥水 on f116v line 4, right before palsen 'balsam'", "user's idea, f116v marginalia, 2026-12-26"),
    "油": (["or", "aror"], "oil; or = Hakka/Min iu, Cantonese jau; 藥油 medicated oil, the Chinese word for a balm", "user's idea, f116v marginalia, 2026-12-26"),
    "下": (["ar", "al"], "under, down", "second idea for ar, theories/small_words.md"),
    "焉": (["aiin"], "in it, there; closes a sentence", "fits the sound, aiin is too frequent, theories/small_words.md"),
    "土": (["oto"], "earth; in otochedy = 土星 Saturn", "user's idea, only as first part"),
    "木": (["dol"], "wood, tree; in dolchedy = 木星 Jupiter", "user's idea"),
    "風": (["pchedy", "fchedy", "pody"], "wind; pchedy = pʰəŋ if ch aspirates, 36 times, mostly baths and recipes", "user's idea, theories/p_words.md"),
    "佛": (["pol", "fol"], "Buddha; pol = pot/pok if final l is an old stop", "user's idea, theories/p_words.md"),
    "不": (["pol", "par", "opar"], "not", "user's idea, theories/p_words.md"),
    "無": (["dor", "do", "dol"], "not have, without; 無毒 'not poisonous' 40 times in the 本草; dor and dol lean to herbal and pharma pages", "user's question, theories/small_negations.md"),
    "未": (["dy"], "not yet; dy = m + i if final y is open", "user's question, theories/small_negations.md"),
    "雨": (["oy", "qoy", "or"], "rain; 0.1–0.7 per 1000 characters, so about 4–27 Voynich words", "user's question, theories/small_negations.md"),
    "一": (["or", "ol"], "one; the second commonest character (14 per 1000); Dunhuang ʔir", "frequency idea, theories/frequent_words.md"),
    "人": (["daiin", "dain"], "man, person (7 per 1000); d = n, aiin = in", "frequency idea, theories/frequent_words.md"),
    "上": (["shdy", "chdy"], "up, on (6 per 1000); shdy = ʂiaŋ by our key", "frequency idea, theories/frequent_words.md"),
    "元": (["yaiin", "ain", "oain", "qoain"], "origin, first; the Yuan dynasty; also 原 圓 園 遠 願", "user's question; y- = ŋ, ain = uan, aiin = ian"),
    "年": (["daiin"], "year; d = n, aiin = ian (the a/i flip)", "user's preference over mian 2026-12-23"),
    "暖": (["dain"], "warm; d = n, ain = uan", "sound only, 2026-12-23"),
    "唔": (["dy"], "not; Cantonese m4, Hokkien 毋 m̄: a syllable with no vowel, like dy = N + ŋ; 276 free-standing dy", "new idea 2026-12-23, user's question"),
    "午": (["dy"], "noon, the 7th earthly branch; Cantonese ng5, the same vowel-less syllable as 五", "user's lead 2026-12-23; fits the f67 branch lists"),
    "黃": (["dy"], "yellow; Hokkien n̂g, a syllable with no vowel; plant colours on herbal pages (147 of 276 dy)", "user's lead 2026-12-23"),
    "五": (["dy", "y"], "five; Cantonese ng5, a syllable with no vowel", "new idea 2026-12-23; y = 二/五 among the f67r2 measures"),
    "各": (["okal", "qokal"], "each; MC kak, -l = stopped; recipes: 各一兩 one tael of each", "eyeball 2026-12-23"),
    "葛": (["okal", "qokal"], "kudzu (葛根); MC kat", "eyeball 2026-12-23"),
    "之": (["okeey", "qokeey"], "of, it; the commonest classical particle, k = plain tʂ", "eyeball 2026-12-23"),
    "雞": (["okeey", "qokeey", "qokey"], "chicken; 雞子 eggs in recipes", "eyeball 2026-12-23"),
    "蒸": (["qokedy", "okedy"], "steam; bath pages", "eyeball 2026-12-23"),
    "更": (["qokedy", "okedy"], "again, further", "eyeball 2026-12-23"),
    "經": (["qokeedy", "okeedy", "keedy"], "meridian, classic; jing (eedy = E + ng)", "eyeball 2026-12-23"),
    "精": (["qokeedy", "okeedy", "keedy"], "essence; jing", "eyeball 2026-12-23"),
    "灌": (["qokain", "okain"], "pour, irrigate; bath pages", "eyeball 2026-12-23"),
    "火": (["chor"], "fire; Hakka/Cantonese fo", "eyeball 2026-12-23"),
    "和": (["chor"], "mix, and", "eyeball 2026-12-23"),
    "合": (["cheol"], "combine; MC hap, -l = stopped", "eyeball 2026-12-23"),
    "起": (["cheey", "chckhy", "checkhy", "shckhy"], "rise", "cheey eyeball 2026-12-23; chckhy open, theories/returning_word.md"),
    "所": (["sho"], "that which", "eyeball 2026-12-23"),
    "熟": (["shol"], "cooked; MC dʑjuk, -l = stopped", "eyeball 2026-12-23"),
    "食": (["shol"], "eat; MC dʑik", "eyeball 2026-12-23"),
    "勺": (["sheol"], "spoon, a measure; MC dʑjak", "eyeball 2026-12-23"),
    "疼": (["otedy"], "pain", "eyeball 2026-12-23"),
    "湯": (["otedy"], "decoction, soup (麻黃湯)", "eyeball 2026-12-23"),
    "大": (["otar", "otal"], "big; with a true t (Min tōa, Hakka tʰai); the d spellings were dropped", "eyeball 2026-12-23"),
    "達": (["otal"], "reach; MC dat", "eyeball 2026-12-23"),
    "地": (["oty"], "earth; 天地 with oteey; Min tē, Hakka tʰi", "eyeball 2026-12-23"),
    "體": (["oty"], "body", "eyeball 2026-12-23"),
    "先": (["saiin", "chaiin"], "first; 先煎 boil first", "eyeball 2026-12-23"),
    "山": (["saiin"], "mountain", "eyeball 2026-12-23"),
    "冷": (["lchedy"], "cold", "eyeball 2026-12-23"),
    "邪": (["chckhy"], "evil (邪氣 evil qi): H + kʰi", "eyeball 2026-12-23"),
    "是": (["s"], "is", "eyeball 2026-12-23"),
    "四": (["s"], "four", "eyeball 2026-12-23"),
    "蒂": (["cthy"], "stem of a fruit; herbal", ""),
    "濕": (["shy"], "damp; MC ɕjip", ""),
    "時": (["shy"], "time", ""),
    "骨": (["qokol", "okol", "okeol"], "bone; MC kwot, -l = stopped", ""),
    "穀": (["qokol", "okol"], "grain; MC kuk", ""),
    "少": (["shor"], "a little; recipes", ""),
    "斷": (["otain", "qotain"], "cut off; tuan", ""),
    "短": (["otain", "qotain"], "short", ""),
    "紅": (["chody", "cheody"], "red; Hakka/Cantonese hung; herbal colour", ""),
    "暗": (["am"], "dark; Cantonese am", ""),
    "花": (["char", "chor"], "flower; Cantonese faa, Hakka fa, Min/Wu hua; herbal; chor = hu(a) with the glide written as o (user 2026-12-23)", ""),
    "化": (["char"], "change, transform; same sound as 花 everywhere (Min/Wu hua, Cantonese faa, Tang χwa)", "user 2026-12-23 glide question"),
    "苦": (["kchor", "ckhor", "okchor", "qokchor"], "bitter (味苦 in every 本草 entry); Middle Chinese khuX, Min khó͘, Wu khu: aspirated kʰ + U + open -r, a direct match (45 of 56 tokens herbal)", "direct kʰu spelling"),
    "鮮": (["chaiin"], "fresh; Cantonese sin, Min sian", "chaiin = xian/qian"),
    "閑": (["chaiin"], "idle; Old Mandarin hjan", "chaiin = xian/qian"),
    "鹹": (["chaiin"], "salty (a taste, 味鹹); Cantonese haam", "chaiin = xian/qian"),
    "前": (["chaiin"], "before; Cantonese cin, Min tsian", "chaiin = xian/qian"),
    "乾": (["chaiin"], "dry (乾地黃 dried rehmannia); Cantonese kin, Min khian", "chaiin = xian/qian"),
    "見": (["kaiin", "okaiin", "qokaiin"], "see; Cantonese gin, Min kian", "chaiin = xian/qian"),
    "間": (["kaiin", "okaiin", "qokaiin"], "between; Cantonese gaan", "chaiin = xian/qian"),
    "堅": (["kaiin", "okaiin", "qokaiin"], "hard; Cantonese gin", "chaiin = xian/qian"),
    "煎": (["kaiin", "okaiin", "qokaiin"], "boil down (a decoction); Cantonese zin, Min tsian", "chaiin = xian/qian"),
    "管": (["qokain", "okain", "kain"], "pipe, tube; pipes stand on f77r, f77v, f78r, f83v", "same sound as 灌 pour, theories/ain_aiin.md"),
    "突": (["otol", "qotol"], "burst out, gush", "open, label at the pipe mouths of f77v, theories/pipe_labels.md"),
    "瀆": (["otol", "qotol"], "ditch, drain", "open, label at the pipe mouths of f77v, theories/pipe_labels.md"),
    "泉": (["qokaiin", "okaiin"], "spring, source", "weak, theories/ain_aiin.md"),
    "漸": (["qokaiin", "okaiin"], "soak; gradually", "weak, theories/ain_aiin.md"),
    "淺": (["qokaiin", "okaiin"], "shallow", "weak, theories/ain_aiin.md"),
    "澗": (["qokain", "qokaiin"], "brook", "weak, theories/ain_aiin.md"),
    "軟": (["rain"], "soft; Mandarin ruan, Wu nyoe", "user 2026-12-23, words starting with r"),
    "熱": (["ral"], "hot (the nature of a drug, 熱 vs 寒); Middle Chinese nyet, stopped -t", "user 2026-12-23, words starting with r"),
    "肉": (["rol"], "flesh; Middle Chinese nyuk, stopped -k", "user 2026-12-23, words starting with r"),
    "日": (["rol", "ral"], "sun, day; Middle Chinese nyit, stopped -t", "user 2026-12-23, words starting with r"),
    "入": (["rol"], "enter, add (an ingredient); Middle Chinese nyip, stopped -p", "user 2026-12-23, words starting with r"),
    "如": (["ror", "ro"], "like, as; open, Mandarin ru", "user 2026-12-23, words starting with r"),
    "茶": (["char"], "tea; ch = tsʰ", ""),
    "毒": (["otol", "qotol"], "poison; MC duk; 無毒 dor/dol otol never occurs (0 vs 0.6)", ""),
    "粟": (["sol"], "millet; MC sjowk", ""),
    "然": (["raiin"], "so, thus; Mandarin ran, r = ʐ", ""),
    "酸": (["sain"], "sour; taste words on herbal pages", ""),
    "散": (["sain"], "powder (a medicine form); Cantonese saan", ""),
    "加": (["kar"], "add; Hakka ka, Cantonese gaa", ""),
    "利": (["oly"], "benefit; 利水 helps water", ""),
    "生": (["shody", "sheedy"], "raw, fresh (生薑); grow", ""),
    "升": (["shody"], "a measure, 一升", ""),
    "鼎": (["oteedy"], "cauldron, tripod; ding (oteedy = ᴵtEng)", "eyeball 2026-12-23"),
    "定": (["oteedy"], "settle, fix; ding", "eyeball 2026-12-23"),
    "者": (["okeol", "qokeol"], "the one who; 204 per 10,000 in the medical texts; Koˡ = zhe/ze", "recipe texts"),
    "則": (["okeol", "qokeol"], "then; 106 per 10,000", "recipe texts"),
    "其": (["cheey"], "its; 168 per 10,000; HEⁿ = qi", "recipe texts"),
    "氣": (["cheey", "kchy", "chckhy", "checkhy", "shckhy"], "qi, steam; 179 per 10,000", "cheey recipe texts; chckhy open, theories/returning_word.md"),
    "治": (["okeey", "qokeey"], "treat (an illness); 53 per 10,000", "recipe texts"),
    "寒": (["chaiin"], "cold (傷寒 cold damage); 73 per 10,000; H + an", "recipe texts"),
    "中": (["qokeody", "okeody"], "middle, inside; 69 per 10,000; Kong = zhong", "recipe texts"),
    "行": (["chedy", "cheedy"], "go, act; 32 per 10,000", "recipe texts"),
    "三": (["saiin", "sheey"], "three; 58 per 10,000; Sian ≈ san; sheey = sen, Wu (Ningbo) sɛn, on f116v", "recipe texts; user 2026-12-26"),
    "二": (["or"], "two; oror sheey on f116v = 二二三; Min and Cantonese ji, Wu also əl", "user 2026-12-26, theories/f49v_numerals.md"),
    "出": (["chol"], "come out; 41 per 10,000; HU = chu", "recipe texts"),
    "去": (["chor"], "remove; 31 per 10,000; qu", "recipe texts"),
    "故": (["qokol", "okol"], "therefore; 55 per 10,000; KU = gu", "recipe texts"),
    "主": (["qokol", "okol"], "govern, main (主治 indications); 46 per 10,000", "recipe texts"),
    "何": (["cheol"], "what, why; 43 per 10,000; Hoˡ = he", "recipe texts"),
}
# how sure we are of each character, as dictionaries of half-read scripts mark a gloss. The whole dictionary is speculative,
# so the marks start one step lighter (user 2026-12-23): no mark = best lead, ~ possible, ? long shot
# all candidates are uncertain and shown without marks (user 2026-12-23); the rank only orders them, best lead first
BEST_LEAD, POSSIBLE, LONG_SHOT = 0, 1, 2
CERTAINTY = {c: BEST_LEAD for c in "天東風元年"} | {c: POSSIBLE for c in "各之月兩水星本錢根宮也一唔五午黃南北西無"}
READING_FIXES = {("Tang", "湯"): "tʰaŋ"}
SHOWN_SAME, SHOWN_NEAR, SHOWN_PAIRS, MIN_PAIR, MIN_CHINESE, GLOSS_LENGTH = 9, 9, 6, 4, 3, 22
SEED, RANDOM_DEALS = 1, 2000
RARE = 0.02  # per 1000 characters; rarer homonyms are left out


def glyphs(word, table=eva_to_unicode()):
    out = ""
    while word:
        n = next(n for n in range(len(word), 0, -1) if word[:n] in table)
        out, word = out + table[word[:n]], word[n:]
    return out


def glosses():
    out = {}
    for line in (DATA / "Unihan_Readings.txt").read_text().splitlines():
        if "\tkDefinition\t" in line:
            code, _, text = line.split("\t")
            text = re.sub(r"\([^)]*\)|\[[^]]*\]", "", text)
            parts = [p.strip() for p in re.split("[;,?]", text) if p.strip() and not re.search(f"[{HAN_RANGE}]|radical|surname|pronoun", p)]
            out[chr(int(code[2:], 16))] = (parts or ["?"])[0][:GLOSS_LENGTH]
    return out


def one_edit(a, b):
    if abs(len(a) - len(b)) > 1:
        return False
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return a[i + (len(a) >= len(b)):] == b[i + (len(b) >= len(a)):]


def dialects():
    out = {name: dict(readings(table)) for name, table in CORE.items()}
    out["Dunhuang"] = {c: a.lstrip("ɦ") + b for c, (a, b) in dunhuang()[0].items()} | {"浴": NOT_ATTESTED["Dunhuang"]}
    for (name, character), sound in READING_FIXES.items():
        out[name][character] = sound
    return out


def heard(sound):
    return european_ear(sound).replace("g", "k")


def homonyms(character, sounds, share):
    """(same, near), most frequent first"""
    own = heard(sounds[character])
    others = [(c, heard(s)) for c, s in sounds.items() if c != character and share.get(c, 0) >= RARE]
    ranked = lambda chosen: sorted(chosen, key=lambda c: -share[c])
    return ranked(c for c, s in others if s == own), ranked(c for c, s in others if s != own and one_edit(s, own))


def neighbours():
    """how often two candidate words stand side by side or are written together, and how often expected"""
    spelled = defaultdict(list)  # one spelling can be a candidate for several characters
    for c, (words, *_) in WORDS.items():
        for w in words:
            spelled[w].append(c)
    lines, count = defaultdict(list), Counter()
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line, t.I + t.L].append(t.word)
            count[t.word] += 1
    found, spellings = Counter(), defaultdict(Counter)
    for line in lines.values():
        for a, b in zip(line, line[1:]):
            for pair in product(spelled.get(a, []), spelled.get(b, [])):
                found[pair] += 1
                spellings[pair][f"{a} {b}"] += 1
    for a, b in product(spelled, repeat=2):
        if n := count[a + b]:
            for pair in product(spelled[a], spelled[b]):
                spellings[pair][a + b] += n
    expected = Counter()  # section by section, since the baths are full of several of these words
    for section in {part for *_, part in lines}:
        chosen = [line for (*_, part), line in lines.items() if part == section]
        own = Counter(c for line in chosen for w in line for c in spelled.get(w, []))
        n = sum(map(len, chosen))
        for a, b in product(WORDS, repeat=2):
            expected[a, b] += own[a] * own[b] / n * (1 - len(chosen) / n)
    return found, expected, spellings


def main():
    text = ["".join(HAN.findall(body(f))) for f in TEXTS.values()]
    single = Counter("".join(text))
    total = single.total()
    share = {c: 1000 * n / total for c, n in single.items()}
    double = Counter(t[i:i + 2] for t in text for i in range(len(t) - 1))
    meaning, varieties = glosses(), dialects()
    show = lambda cs, n: ", ".join(f"{c} {meaning.get(c, '?')}" for c in cs[:n]) or "–"
    eva = lambda w: " ".join(f"{x} {glyphs(x)}" for x in w.split())
    out = ["# Homonyms of every candidate word, by dialect", "Written by probes/homonyms.py: add a word to WORDS there and rerun, do not edit here. Tones ignored, g = k; most frequent first (five Chinese texts, 1.5 million characters).  ",
           "Near = one sound added, dropped or changed. English = first meaning in Unihan.  ", ""]
    groups = {}
    for character, (words, english, standing) in WORDS.items():
        out += [f"## {', '.join(map(eva, words))} = {character} {english}?", f"Standing: {standing}  ", "| Dialect | Sound | Same sound | Nearly the same |", "|---|---|---|---|"]
        for name, sounds in varieties.items():
            if character not in sounds:
                out.append(f"| {name} | not listed | | |")
                continue
            same, near = homonyms(character, sounds, share)
            groups[character, name] = [character, *same]
            out.append(f"| {name} | {sounds[character]} | {show(same, SHOWN_SAME)} | {show(near, SHOWN_NEAR)} |")
        out.append("")
    found, expected, spellings = neighbours()
    out += ["## Combinations", f"Two candidate words side by side in the running text ({MIN_PAIR} times or more, or written together), and the pairs of exact homonyms that are real neighbours in the Chinese texts ({MIN_CHINESE} times or more, more often than chance; number = uses).  ",
            "Almost any two groups of homonyms give some real pair, so a pair here is only an idea.  ", "| Voynich | Side by side (expected, section by section) | Commonest spellings | Chinese pairs |", "|---|---|---|---|"]
    lift = lambda a, b, n=total: double[a + b] * n / (single[a] * single[b]) if single[a] and single[b] else 0
    for (a, b), spelling in sorted(spellings.items(), key=lambda x: -found[x[0]] / expected[x[0]]):
        if found[a, b] < MIN_PAIR and not any(" " not in s for s in spelling):
            continue
        cells = Counter()
        for name in varieties:
            for x, y in product(groups.get((a, name), []), groups.get((b, name), [])):
                if double[x + y] >= MIN_CHINESE and lift(x, y) > 2:
                    cells[x + y] = double[x + y]
        pairs = ", ".join(f"{p} {meaning.get(p[0], '?')} + {meaning.get(p[1], '?')} ({n})" for p, n in cells.most_common(SHOWN_PAIRS)) or "none"
        out.append(f"| {a} {b} | {found[a, b]} ({expected[a, b]:.1f}) | {', '.join(f'{eva(s)} {n}' for s, n in spelling.most_common(3))} | {pairs} |")
    names = [c for c in WORDS if c not in "土木宮東度周" and all((c, name) in groups for name in varieties)]  # parts of words, or rare
    random = np.random.default_rng(SEED)
    deals = [np.arange(len(names)), *(random.permutation(len(names)) for _ in range(RANDOM_DEALS))]
    voynich = np.log((np.array([[found[a, b] for b in names] for a in names]) + 1) / (np.array([[expected[a, b] for b in names] for a in names]) + 1))
    out += ["", "## Do the pairs agree as a whole?", f"Attraction between the {len(names)} words in Voynich against attraction between their homonym groups in Chinese; p = share of {RANDOM_DEALS} random ways to deal the characters to the words that agree at least as well.  ", "| Dialect | Correlation | p |", "|---|---|---|"]
    for name in varieties:
        size = {c: sum(single[x] for x in groups[c, name]) for c in names}
        seen = np.array([[sum(double[x + y] for x, y in product(groups[a, name], groups[b, name])) for b in names] for a in names])
        chinese = np.log((seen + 1) / (np.array([[size[a] * size[b] / total for b in names] for a in names]) + 1))
        rank = lambda m: m.ravel().argsort().argsort()
        agree = [np.corrcoef(rank(voynich), rank(chinese[np.ix_(p, p)]))[0, 1] for p in deals]
        out.append(f"| {name} | {agree[0]:+.2f} | {np.mean(np.array(agree) >= agree[0] - 1e-9):.2f} |")
    NOTE.write_text("\n".join(line.rstrip() + "  " if line.strip() else line for line in out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
