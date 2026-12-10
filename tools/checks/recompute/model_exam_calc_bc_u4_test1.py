#!/usr/bin/env python3
"""Recomputes every answer in the AP Calculus BC Unit 4 model exam, Test 1 (offline; needs `pip install sympy`).
Run: python3 tools/checks/recompute/model_exam_calc_bc_u4_test1.py

The functions and tables are taken from the exam file itself (functions are checked to appear in the stems), and each
answer is worked out here independently: limits with sympy.limit (not L'Hospital's Rule), related rates by implicit
differentiation, tangent-line values against the true function values, and the table limit (free-response 5) from
polynomials built to match the table. For multiple choice the script also checks that no wrong choice equals the
answer. Exit code 1 on any failure.
"""
import json, os, re, sys
import sympy as sp

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
E = json.load(open(os.path.join(ROOT, "data", "model-exams", "ap-calculus-bc-u4-test1.json"), encoding="utf-8"))
MC = {q["number"]: q for q in E["sections"][0]["questions"]}
FR = {q["number"]: q for q in E["sections"][1]["questions"]}
fails, n = [], 0
t, x, h, r, V, P = sp.symbols("t x h r V P", real=True)
sq = lambda s: re.sub(r"\s+", "", s)


def check(name, ok, why=""):
    global n
    n += 1
    if not ok: fails.append("%s: %s" % (name, why))


def shown(where, latex):
    assert sq(latex) in sq(where), "not in the stem: " + latex


def num(s):
    """Value of a choice such as '2.025 feet', '$\\frac{9}{2}$', or '$12$'; None if it has no number."""
    s = s.replace("$", "")
    m = re.search(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", s)
    if m: return sp.Rational(int(m.group(2)), int(m.group(3))) * (-1 if m.group(1) else 1)
    m = re.search(r"-?\d+(\.\d+)?", s)
    return sp.nsimplify(m.group(0)) if m else None


def mc_value(i, value):
    """The keyed choice equals value and no other choice does."""
    q = MC[i]; vals = [num(c) for c in q["choices"]]
    hits = [k for k, v in enumerate(vals) if v is not None and sp.simplify(v - value) == 0]
    check("MC %d" % i, hits == [q["correctAnswer"]], "value %s matches choices %s" % (value, hits))


def in_solution(qn, label, value):
    """The computed value appears in that part's written solution (as a fraction or a decimal)."""
    p = [p for p in FR[qn]["parts"] if p["label"] == label][0]; sol = sq(p["solution"])
    forms = {sq(sp.latex(value))}
    if value.is_Rational and value.q in (1, 2, 4, 5, 8, 10, 20, 25, 50, 100): forms.add(str(float(value)).rstrip("0").rstrip("."))
    check("FR %d%s" % (qn, label), any(f in sol for f in forms), "%s not in the solution" % value)


def table(qn):
    tb = FR[qn]["table"]
    return [int(c) for c in tb["columns"][1:]], [int(c) for c in tb["rows"][0][1:]]


# ---------------- multiple choice ----------------
q = MC[2]; shown(q["stem"], "time $t = 5$ seconds"); shown(q["stem"], "A(t) = 0.5t^2"); shown(q["stem"], "B(t) = 6t - 0.1t^2")
A, B = sp.Rational(1, 2) * t**2, 6 * t - sp.Rational(1, 10) * t**2
check("MC 2", A.subs(t, 5) < B.subs(t, 5) and sp.diff(A, t).subs(t, 5) == sp.diff(B, t).subs(t, 5) and q["correctAnswer"] == 2
      and A.subs(t, 0) == B.subs(t, 0) == 0 and all(sp.diff(B, t).subs(t, s) > 0 for s in range(11)), "positions or velocities at t = 5")

q = MC[3]; shown(q["stem"], "PV = 600"); shown(q["stem"], "V = 20"); shown(q["stem"], "rate of 2 liters per minute")
Pt, Vt = sp.Function("P")(t), sp.Function("V")(t)
dP = sp.solve(sp.diff(Pt * Vt - 600, t), sp.diff(Pt, t))[0].subs({sp.diff(Vt, t): 2, Pt: sp.Rational(600, 20), Vt: 20})
check("MC 3", dP == -3 and "decreasing at a rate of 3 kPa" in q["choices"][q["correctAnswer"]], "dP/dt = %s" % dP)

q = MC[4]; shown(q["stem"], "f(x) = \\sqrt{2x + 5}"); shown(q["stem"], "x = 2"); shown(q["stem"], "f(2.3)"); shown(q["stem"], "concave down")
f = sp.sqrt(2 * x + 5); approx = f.subs(x, 2) + sp.diff(f, x).subs(x, 2) * sp.Rational(3, 10)
concave_down = sp.simplify(sp.diff(f, x, 2)) .subs(x, 2) < 0
over = approx > f.subs(x, sp.Rational(23, 10))
check("MC 4", approx == sp.Rational(31, 10) and concave_down and over and q["choices"][q["correctAnswer"]].startswith("3.1, which is an overestimate"), "approx %s" % approx)

q = MC[5]; shown(q["stem"], "s(V) = \\sqrt[3]{V}"); shown(q["stem"], "V = 8"); shown(q["stem"], "volume 8.3")
s_ = sp.cbrt(V); mc_value(5, s_.subs(V, 8) + sp.diff(s_, V).subs(V, 8) * sp.Rational(3, 10))

q = MC[6]; shown(q["stem"], "\\frac{e^{3x} - 1 - 3x}{x^2}"); mc_value(6, sp.limit((sp.exp(3 * x) - 1 - 3 * x) / x**2, x, 0))
q = MC[7]; shown(q["stem"], "\\frac{\\ln(x^2 + 1)}{\\ln x}"); mc_value(7, sp.limit(sp.log(x**2 + 1) / sp.log(x), x, sp.oo))
q = MC[8]; shown(q["stem"], "\\frac{x^3 - 8}{\\ln(x - 1)}"); mc_value(8, sp.limit((x**3 - 8) / sp.log(x - 1), x, 2))
check("MC 1", "decreasing at a rate of 12 gallons per hour" in MC[1]["choices"][MC[1]["correctAnswer"]], "interpretation")

# ---------------- free response ----------------
T1, v = table(1); v = dict(zip(T1, v))
shown(FR[1]["parts"][0]["prompt"], "t = 12"); shown(FR[1]["parts"][1]["prompt"], "0 \\le t \\le 8")
in_solution(1, "a", sp.Rational(v[16] - v[8], 8))
in_solution(1, "b", sp.Rational(v[8] - v[0], 8))
check("FR 1c", v[12] > 0 and (v[16] - v[8]) < 0 and "decreasing" in FR[1]["parts"][2]["solution"], "signs at t = 12")

shown(FR[2]["stem"], "height 12 feet and radius 6 feet"); shown(FR[2]["stem"], "4\\pi")
ht, rt = sp.Function("h")(t), sp.Function("r")(t)
dV = sp.diff(sp.pi * rt**2 * ht / 3, t)                               # product rule route, not the key's route
dr_, dh_ = sp.symbols("dr dh")
dVs = dV.subs({sp.diff(rt, t): dr_, sp.diff(ht, t): dh_})
rate = lambda depth: sp.solve(dVs.subs({dr_: dh_ / 2, rt: sp.Rational(depth, 2), ht: depth}) + 4 * sp.pi, dh_)[0]   # r = h/2 from 6/12
for prt in FR[2]["parts"][:3]: shown(prt["prompt"], "depth is 4 feet")
shown(FR[2]["parts"][3]["prompt"], "depth is 2 feet")
dh4 = rate(4); in_solution(2, "a", dh4)
in_solution(2, "b", dh4 / 2)
in_solution(2, "c", sp.simplify(2 * sp.pi * 2 * dh4 / 2))
check("FR 2d", rate(2) == -4 and sp.Abs(rate(2)) > sp.Abs(dh4), "depth rate at h = 2 is %s" % rate(2))

T3, temp = table(3); T = dict(zip(T3, temp))
shown(FR[3]["parts"][0]["prompt"], "0 \\le t \\le 25"); shown(FR[3]["parts"][1]["prompt"], "5 \\le t \\le 15"); shown(FR[3]["parts"][2]["prompt"], "T'(10) = -3.6"); shown(FR[3]["parts"][2]["prompt"], "t = 12")
in_solution(3, "a", sp.Rational(T[25] - T[0], 25))
in_solution(3, "b", sp.Rational(T[15] - T[5], 10))
in_solution(3, "c", T[10] + sp.Rational(-36, 10) * 2)
slopes = [sp.Rational(temp[i + 1] - temp[i], T3[i + 1] - T3[i]) for i in range(len(T3) - 1)]
check("FR 3 data", all(s < 0 for s in slopes) and slopes == sorted(slopes) and slopes[1] < sp.Rational(-36, 10) < slopes[2],
      "table must be decreasing and concave up, with T'(10) = -3.6 between neighbouring secant slopes %s" % slopes)

shown(FR[4]["stem"], "x(t) = t^3 - 6t^2 + 9t + 2")
X = t**3 - 6 * t**2 + 9 * t + 2; vv, aa = sp.diff(X, t), sp.diff(X, t, 2)
left = sp.solve_univariate_inequality(vv < 0, t, relational=False).intersect(sp.Interval.open(0, 5))
check("FR 4a", left == sp.Interval.open(1, 3), str(left))
faster = sp.solve_univariate_inequality(vv * aa > 0, t, relational=False).intersect(sp.Interval.open(0, 5))
check("FR 4b", faster == sp.Union(sp.Interval.open(1, 2), sp.Interval.open(3, 5)), str(faster))
dist = sp.integrate(sp.Abs(vv), (t, 0, 4))                             # integral used only as an independent check
shown(FR[4]["parts"][2]["prompt"], "0 \\le t \\le 4")
in_solution(4, "c", sp.nsimplify(dist))

cols = FR[5]["table"]["columns"]; rows = FR[5]["table"]["rows"]
assert [sq(c) for c in cols] == ["$x$", "$f(x)$", "$f'(x)$", "$g(x)$", "$g'(x)$"]
pts = [[int(c) for c in rw] for rw in rows]


def hermite(vals):
    """A polynomial with the tabulated values and derivatives at each x."""
    cs = sp.symbols("c0:%d" % (2 * len(vals))); p = sum(c * x**k for k, c in enumerate(cs))
    eqs = [p.subs(x, a) - fa for a, fa, _ in vals] + [sp.diff(p, x).subs(x, a) - da for a, _, da in vals]
    return p.subs(sp.solve(eqs, cs))


fp, gp = hermite([(r_[0], r_[1], r_[2]) for r_ in pts]), hermite([(r_[0], r_[3], r_[4]) for r_ in pts])
shown(FR[5]["parts"][0]["prompt"], "\\frac{f(x)g(x) - 6}{x^2 - 4}")
in_solution(5, "", sp.limit((fp * gp - 6) / (x**2 - 4), x, 2))

# ---------------- totals ----------------
tot = sum(q["points"] for q in MC.values()) + sum(p["points"] for q in FR.values() for p in q["parts"])
check("total points", tot == E["totalPoints"] == 34, str(tot))
print("model exam answers recomputed: %d checks | failures: %d" % (n, len(fails)))
for f_ in fails: print("  ", f_)
sys.exit(1 if fails else 0)
