"""Assemble mock papers to the 9FM0 structure.

Papers 1 and 2 (Core Pure, 75 marks, 1 h 30 min): 8-13 questions totalling exactly 75, at least seven of the Core Pure topics, no topic
twice where the bank allows (else at most twice), ordered by difficulty (Edexcel papers start gently and end with the longest questions).
Papers 3 and 4: one option each (3A-3D, 4A-4D), 7-13 questions totalling exactly 75, ordered by difficulty; sets are made for every option.
Reuse across sets is spread evenly (least-used first) and every set is reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, OPTION_SEC

CODES = ["3A", "3B", "3C", "3D", "4A", "4B", "4C", "4D"]


def sec(q):
    return BY_SLUG[q.topic]["module"]


def option_of(q):
    for c, n in OPTION_SEC.items():
        if sec(q) == n:
            return c
    return None


def eligible(q, paper):
    o = option_of(q)
    if paper in (1, 2):
        return o is None
    return o is not None and o[0] == str(paper)


def pick(pool, target, kmin, kmax, rng, used, min_topics=0, tries=600, maxrep=1):
    """Randomised exact subset-sum: candidates are shuffled and the least-used put first, then a 0/1 knapsack finds
    a set reaching `target` marks exactly (the first way found, so least-used questions are favoured).  Sets breaking
    the count, topic-repeat or coverage rules are discarded; the least-used valid set over all tries wins."""
    best = None
    for attempt in range(tries):
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.5)
        par = [-1] * (target + 1)
        par[0] = -2
        for i, q in enumerate(cands):
            for s in range(target, q.marks - 1, -1):
                if par[s] == -1 and par[s - q.marks] != -1:
                    par[s] = i
        if par[target] == -1:
            return []
        sel, s = [], target
        while s > 0:
            q = cands[par[s]]
            sel.append(q)
            s -= q.marks
        reps = Counter(q.topic for q in sel)
        if not kmin <= len(sel) <= kmax or max(reps.values()) > maxrep:
            continue
        if len(reps) < min_topics:
            continue
        score = sum(used[q.id] for q in sel)
        if best is None or score < best[0]:
            best = (score, sel)
        if best[0] == min(used[q.id] for q in pool) * len(sel):
            break
    if not best:
        return []
    return sorted(best[1], key=lambda q: (q.d, q.marks, q.id))


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed + (100 * CODES.index(option) if option else 0))

    def best(pool, target, kmin, kmax, min_topics=0, reps=(1, 2, 3)):
        for rep in reps:          # distinct topics if the bank allows it, else at most two (three) questions per topic
            sel = pick(pool, target, kmin, kmax, rng, used, min_topics, maxrep=rep)
            if sel:
                return sel
        return []
    if paper in (1, 2):
        qs = best([q for q in questions if eligible(q, paper)], 75, 8, 13, min_topics=7)
    else:
        qs = best([q for q in questions if option_of(q) == option], 75, 7, 13, reps=(2, 3, 4, 5))
    ok = bool(qs)
    for x in qs:
        used[x.id] += 1
    marks = sum(q.marks for q in qs)
    tot = marks or 1
    d = round(sum(q.d * q.marks for q in qs) / tot)
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    mid = f"P{paper}-{n:02d}" if not option else f"P{option}-{n:02d}"
    return {"id": mid, "paper": paper, "n": n, "questions": qs, "essays": [], "marks": marks, "sections": [], "option": option,
            "d": max(1, min(5, d)), "topics": topics, "ok": ok}
