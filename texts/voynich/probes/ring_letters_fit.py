"""Do the 17 ring signs of f57v follow an alphabet? Blind judges scored each sign's likeness to letters without
knowing the ring order (ring_letters.py); here the ring order is laid against each alphabet, at every offset, both
directions, and with skipped letters. The same search on shuffled sign orders shows what luck gives."""
import json
import random
from collections import Counter
from functools import partial
from ring_letters import JUDGES, LINES, SIGNS

DATA = "data/ring_letters/"
SHUFFLES = 3000
LATIN = "A B C D E F G H I K L M N O P Q R S T U X Y Z".split()
GREEK = ("Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu Nu Xi Omicron Pi Rho Sigma Tau "
         "Upsilon Phi Chi Psi Omega").split()
HEBREW = "Alef Bet Gimel Dalet He Vav Zayin Het Tet Yod Kaf Lamed Mem Nun Samekh Ayin Pe Tsadi Qof Resh Shin Tav".split()
ISIDORE_LATIN = "A B C D E F G I L M N O P R S T U".split()
ISIDORE_GREEK = "Alpha Beta Gamma Delta Epsilon Zeta Iota Kappa Lambda Mu Nu Omicron Pi Rho Sigma Tau Phi".split()
ALPHABETS = {  # every place of a list: the letters that count as a hit there
    "Isidore 17 both": list(zip(ISIDORE_LATIN, ISIDORE_GREEK)),
    "Isidore 17 Latin": [(x,) for x in ISIDORE_LATIN],
    "Isidore 17 Greek": [(x,) for x in ISIDORE_GREEK],
    "Latin 23": [(x,) for x in LATIN],
    "Greek 24": [(x,) for x in GREEK],
    "Greek 24 + Digamma": [(x,) for x in GREEK[:5] + ["Digamma"] + GREEK[5:]],
    "Hebrew 22": [(x,) for x in HEBREW],
    "digits 0-9": [(str(x),) for x in range(10)],
}
FAVOURITE = 1  # sign n+1 belongs to line n


def judge_scores(turned):
    """{sign slot: {letter: mean score}}"""
    orders = json.load(open(DATA + "blind_orders.json"))
    means = [{} for _ in SIGNS]
    for judge in range(JUDGES):
        scores = json.load(open(f"{DATA}blind{judge}/scores.json"))
        for i, slot in enumerate(orders[str(judge)]):
            for script in ("latin", "greek", "digits", "hebrew"):
                for letter, pair in scores[f"S{i + 1}"].get(script, {}).items():
                    means[slot][letter] = means[slot].get(letter, 0) + pair[turned] / JUDGES
    return means


def likeness(means, alphabet):
    return [[max(sign.get(x, 0) for x in place) for place in alphabet] for sign in means]


def fixed_offset(table, shift):
    return sum(row[(i - shift) % len(row)] for i, row in enumerate(table))


def best_offset(table):
    """Signs on consecutive places, cyclic, forward or backward: (score, offset, direction)"""
    places = len(table[0])
    return max((sum(row[(offset + step * i) % places] for i, row in enumerate(table)), offset, step)
               for offset in range(places) for step in (1, -1))


def best_in_order(table):
    """Highest total when signs keep alphabetical order but letters and signs may be skipped"""
    best = [0] * (len(table[0]) + 1)
    for row in table:
        new = best[:]
        for j, value in enumerate(row):
            new[j + 1] = max(new[j], best[j + 1], best[j] + value)
        best = new
    return best[-1]


def luck(table, search, observed):
    rng = random.Random(1)
    results = [search(rng.sample(table, len(table))) for _ in range(SHUFFLES)]
    return sum(results) / SHUFFLES, sum(r >= observed - 1e-9 for r in results) / SHUFFLES


def report():
    for turned in (0, 1):
        means = judge_scores(turned)
        print("\n== " + ("quarter turns and mirror images allowed" if turned else "upright only"))
        for slot, sign in enumerate(means):
            top = sorted(sign.items(), key=lambda x: -x[1])[:9]
            print(f"{slot + 1:3} {SIGNS[slot]:5}" + "  ".join(f"{k} {v:.1f}" for k, v in top if v >= .5))
        print(f"\n{'alphabet':20}{'best run':>9} offset dir  luck  share | in order  luck  share")
        for name, alphabet in ALPHABETS.items():
            table = likeness(means, alphabet)
            score, offset, step = best_offset(table)
            mean, share = luck(table, lambda t: best_offset(t)[0], score)
            ordered = best_in_order(table)
            mean2, share2 = luck(table, best_in_order, ordered)
            print(f"{name:20}{score:9.2f}{offset:6}{step:5}{mean:7.2f}{share:7.3f} |{ordered:8.2f}{mean2:7.2f}{share2:7.3f}")
        table = likeness(means, ALPHABETS["Isidore 17 both"])
        for name, shift in (("own line", 0), ("line before", FAVOURITE)):
            search = partial(fixed_offset, shift=shift)
            observed = search(table)
            mean, share = luck(table, search, observed)
            print(f"Isidore, {name}: {observed:.2f}, luck {mean:.2f}, share {share:.3f}; by slot "
                  + " ".join(f"{table[i][(i - shift) % 17]:.1f}" for i in range(17)))


def matching_report():
    """Blind one-to-one matching of signs and lines: how many judges' pairs keep a constant step round the ring?"""
    orders = json.load(open(DATA + "blind_orders.json"))
    line_of = {f"P{i * 7 % 17 + 1}": i for i in range(17)}
    votes, steps = [[] for _ in SIGNS], []
    for judge in range(JUDGES):
        match = json.load(open(f"{DATA}blind{judge}/match.json"))
        assert sorted(line_of[m[0]] for m in match.values()) == list(range(17)), f"judge {judge} is not one to one"
        step_counts = Counter()
        for i, slot in enumerate(orders[str(judge)]):
            pair, confidence, reason = match[f"S{i + 1}"]
            votes[slot].append((LINES[line_of[pair]], confidence, reason))
            step_counts[(line_of[pair] - slot) % 17] += 1
        steps.append(step_counts)
    print("\n== blind one-to-one matching; 'before' = line before, the favourite")
    for slot, sign in enumerate(SIGNS):
        before = LINES[(slot - FAVOURITE) % 17]
        print(f"{slot + 1:3} {sign:5} before {before}: " + " | ".join(f"{'*' if v[0] == before else ''}{v[0]} {v[1]} {v[2]}" for v in votes[slot]))
    print("hits per step (luck: 1 per judge and step), step -1 = line before:")
    for step in range(17):
        hits = [c[step] for c in steps]
        print(f"  {step if step < 9 else step - 17:3} {hits} sum {sum(hits)}")


if __name__ == "__main__":
    report()
    matching_report()
