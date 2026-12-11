#!/usr/bin/env python3
"""Recomputes every answer in the AP Statistics Unit 2 model exam, Test 1 (topics 2.3 to 2.7). Offline; standard library only.
Run: python3 tools/checks/recompute/model_exam_stats_u2_test1.py

Counts come from the tables in the exam file, and the numbers a question uses are checked to appear in its text. Each
answer is recomputed with exact fractions: table probabilities (union, conditional, complement, independence), the
general multiplication rule, the two-sensor union by listing all four outcomes, the inspection question with Bayes'
rule, and each digit assignment's probability read from the choice's own wording. The simulation tables are also
compared with the exact probabilities of the processes they simulate, so that the estimates are realistic. For multiple
choice the script checks that exactly one choice equals the recomputed answer. Exit code 1 on any failure.
"""
import json, os, re, sys
from fractions import Fraction as F
from math import comb

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
E = json.load(open(os.path.join(ROOT, "data", "model-exams", "ap-statistics-u2-test1.json"), encoding="utf-8"))
MC = {q["number"]: q for q in E["sections"][0]["questions"]}
SETS = {s["id"]: s for s in E["sections"][0].get("sets", [])}
FRQ = E["sections"][1]["questions"][0]
A, B = FRQ["parts"]
fails, n = [], 0
sq = lambda s: re.sub(r"\s+", "", s)
key = lambda i: MC[i]["choices"][MC[i]["correctAnswer"]]


def check(name, ok, why=""):
    global n
    n += 1
    if not ok: fails.append("%s: %s" % (name, why))


def shown(where, text):
    assert sq(text) in sq(where), "not in the question: " + text


def grid(tb):
    """Two-way table -> {(row, column): count}, checking that the row and column totals add up."""
    cols = tb["columns"][1:]; g = {}
    for r in tb["rows"]:
        for c, v in zip(cols, r[1:]): g[(r[0], c)] = int(v)
    rows = [r[0] for r in tb["rows"]]
    for r in rows[:-1]: assert sum(g[(r, c)] for c in cols[:-1]) == g[(r, "Total")], "row total " + r
    for c in cols: assert sum(g[(r, c)] for r in rows[:-1]) == g[("Total", c)], "column total " + c
    return g


def mc_value(i, value, digits=3):
    vals = [float(re.sub(r"[^0-9.]", "", c)) for c in MC[i]["choices"]]
    hits = [k for k, v in enumerate(vals) if abs(v - float(value)) < 0.5 * 10**-digits]
    check("MC %d" % i, hits == [MC[i]["correctAnswer"]], "value %.4f matches choices %s" % (float(value), hits))


def in_solution(item, name, value, digits=3):
    sol = sq(item["solution"]); forms = {("%." + str(digits) + "f") % float(value), "%.2f" % float(value)}
    check(name, any(f in sol for f in forms), "%.4f not in the solution" % float(value))


# ---------------- multiple choice ----------------
check("MC 1", "closer and closer to 0.80" in key(1) and "independent" in MC[1]["stem"], "law of large numbers")

def assigned(choice):
    """Probability of 'uses a card' described by a digit-assignment choice."""
    rng = [(int(a), int(b)) for a, b in re.findall(r"(\d+) to (\d+)", choice)]
    width = 10 if choice.startswith("Use one digit") else 100
    yes = rng[0][1] - rng[0][0] + 1
    skipped = sum(b - a + 1 for a, b in rng[2:]) if "skipped" in choice else 0
    return F(yes, width - skipped)

shown(MC[2]["stem"], "35% of customers")
ok2 = [k for k, c in enumerate(MC[2]["choices"]) if assigned(c) == F(35, 100)]
check("MC 2", ok2 == [MC[2]["correctAnswer"]], "choices giving 0.35: %s" % ok2)

t3 = MC[3]["table"]; c3 = dict(zip(t3["columns"][1:-1], map(int, t3["rows"][0][1:-1])))
assert sum(c3.values()) == int(t3["rows"][0][-1]) == 100
shown(MC[3]["stem"], "more than 8 boxes")
mc_value(3, F(sum(v for k, v in c3.items() if k in ("9", "10", "11 or more")), 100), 2)
cdf = lambda k: sum((-1)**j * comb(4, j) * F(4 - j, 4)**k for j in range(5))      # P(all 4 toys within k boxes)
exact = {str(k): cdf(k) - cdf(k - 1) for k in range(4, 11)}; exact["11 or more"] = 1 - cdf(10)
check("MC 3 realism", all(abs(c3[k] - 100 * float(p)) <= 3 for k, p in exact.items()), "simulated counts far from %s" % {k: round(100 * float(p), 1) for k, p in exact.items()})

g = grid(SETS["set-commute"]["table"]); N = g[("Total", "Total")]
for i in (4, 5, 6): check("MC %d set" % i, MC[i].get("set") == "set-commute", "")
mc_value(4, 1 - F(g[("Total", "Bus")], N), 2)
check("MC 5", "exactly one primary way" in SETS["set-commute"]["intro"] and "=0" in sq(key(5)), "joint probability 0")
mc_value(6, F(g[("Senior", "Car")], g[("Total", "Car")]))
shown(MC[7]["stem"], "8 phone chargers, 3 of which are defective"); mc_value(7, F(3, 8) * F(2, 7))
shown(MC[8]["stem"], "probability 0.9"); shown(MC[8]["stem"], "probability 0.8")
p1, p2 = F(9, 10), F(8, 10)
mc_value(8, sum(a * b for a, d1 in ((p1, 1), (1 - p1, 0)) for b, d2 in ((p2, 1), (1 - p2, 0)) if d1 or d2), 2)
check("MC 9", key(9).startswith("They are not independent"), "mutually exclusive events with positive probability are dependent")
for s_ in ("4% of them are defective", "95% of the defective", "10% of the parts that are not defective"): shown(MC[10]["stem"], s_)
d, fd, fn = F(4, 100), F(95, 100), F(10, 100)
mc_value(10, d * fd / (d * fd + (1 - d) * fn))

# ---------------- free response ----------------
t = grid(FRQ["table"]); T = t[("Total", "Total")]
ai, aii, aiii = A["subparts"]; bi, bii = B["subparts"]
union = sum(v for (r, c), v in t.items() if r != "Total" and c != "Total" and (c == "Online" or r == "Season pass"))
in_solution(ai, "FR A(i)", F(union, T), 2)
check("FR A(i) rule", F(t[("Total", "Online")] + t[("Season pass", "Total")] - t[("Season pass", "Online")], T) == F(union, T), "addition rule")
in_solution(aii, "FR A(ii)", F(t[("Season pass", "Online")], t[("Total", "Online")]))
indep = F(t[("Season pass", "Phone")], t[("Total", "Phone")]) == F(t[("Season pass", "Total")], T)
check("FR A(iii)", indep and "are independent" in aiii["solution"], "P(season | phone) vs P(season)")
check("FR A(iii) contrast", F(t[("Season pass", "Online")], t[("Total", "Online")]) != F(t[("Season pass", "Total")], T), "")

sim = B["table"]; cs = dict(zip(map(int, sim["columns"][1:-1]), map(int, sim["rows"][0][1:-1])))
trials = int(sim["rows"][0][-1]); assert sum(cs.values()) == trials == 200
shown(B["prompt"], "40%"); shown(B["prompt"], "1 to 4 representing a season-pass holder"); shown(bi["prompt"], "8 or more")
est = F(sum(v for k, v in cs.items() if k >= 8), trials)
in_solution(bi, "FR B(i)", est)
binom = {k: comb(10, k) * F(2, 5)**k * F(3, 5)**(10 - k) for k in range(11)}
check("FR B realism", all(abs(cs[k] - trials * float(p)) <= 4 for k, p in binom.items()), "simulated counts far from the exact distribution")
check("FR B(ii)", est < F(5, 100) and bii["solution"].startswith("Yes"), "small estimate should lead to doubting the claim")

# ---------------- structure ----------------
tot = sum(q["points"] for q in MC.values()) + sum(s["points"] for p in FRQ["parts"] for s in p["subparts"])
check("structure", tot == E["totalPoints"] == 15 and len(MC) == 10 and len(E["sections"][1]["questions"]) == 1 and len(FRQ["parts"]) == 2, "total %s" % tot)
check("topics", {q["topic"] for q in MC.values()} | {s["topic"] for p in FRQ["parts"] for s in p["subparts"]} <= {"2.3", "2.4", "2.5", "2.6", "2.7"}, "")
print("model exam answers recomputed: %d checks | failures: %d" % (n, len(fails)))
for f_ in fails: print("  ", f_)
sys.exit(1 if fails else 0)
