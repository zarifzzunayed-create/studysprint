#!/usr/bin/env python3
"""Recomputes every answer in the AP Calculus BC Unit 4 model exam, Test 2 (offline; needs `pip install sympy`).
Run: python3 tools/checks/recompute/model_exam_calc_bc_u4_test2.py

Works the same way as model_exam_calc_bc_u4_test1.py: functions and tables come from the exam file (functions are
checked to appear in the stems), and each answer is worked out here by a route independent of the written solution:
limits with sympy.limit, the ladder angle from theta = arccos(x/13), the cone through the product rule, the implicit
curve with sympy.idiff, and the table limit from polynomials built to match the table. Exit code 1 on any failure.
"""
import json, os, re, sys
import sympy as sp

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
E = json.load(open(os.path.join(ROOT, "data", "model-exams", "ap-calculus-bc-u4-test2.json"), encoding="utf-8"))
MC = {q["number"]: q for q in E["sections"][0]["questions"]}
FR = {q["number"]: q for q in E["sections"][1]["questions"]}
fails, n = [], 0
t, x, y, a = sp.symbols("t x y a", real=True)
sq = lambda s: re.sub(r"\s+", "", s)
key = lambda i: MC[i]["choices"][MC[i]["correctAnswer"]]


def check(name, ok, why=""):
    global n
    n += 1
    if not ok: fails.append("%s: %s" % (name, why))


def shown(where, latex):
    assert sq(latex) in sq(where), "not in the stem: " + latex


def num(s):
    s = s.replace("$", "")
    m = re.search(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", s)
    if m: return sp.Rational(int(m.group(2)), int(m.group(3))) * (-1 if m.group(1) else 1)
    m = re.search(r"-?\d+(\.\d+)?", s)
    return sp.nsimplify(m.group(0)) if m else None


def mc_value(i, value):
    q = MC[i]; vals = [num(c) for c in q["choices"]]
    hits = [k for k, v in enumerate(vals) if v is not None and sp.simplify(v - value) == 0]
    check("MC %d" % i, hits == [q["correctAnswer"]], "value %s matches choices %s" % (value, hits))


def in_solution(qn, label, value):
    p = [p for p in FR[qn]["parts"] if p["label"] == label][0]; sol = sq(p["solution"])
    forms = {sq(sp.latex(value))}
    if value.is_Rational and value.q in (1, 2, 4, 5, 8, 10, 20, 25, 50, 100): forms.add(str(float(value)).rstrip("0").rstrip("."))
    check("FR %d%s" % (qn, label), any(f in sol for f in forms), "%s not in the solution" % value)


def table(qn):
    tb = FR[qn]["table"]
    return dict(zip([int(c) for c in tb["columns"][1:]], [int(c) for c in tb["rows"][0][1:]]))


# ---------------- multiple choice ----------------
shown(MC[1]["stem"], "T'(50) = 0.4")
rate = 1 / sp.nsimplify("0.4")                                        # (P^-1)'(50) = 1 / P'(T(50))
check("MC 1", rate == sp.Rational(5, 2) and "population is 50 thousand people, it is increasing at a rate of 2.5 thousand" in key(1), str(rate))

shown(MC[2]["stem"], "x_P(t) = t^3 - 6t"); shown(MC[2]["stem"], "x_Q(t) = 2t^2 - 8"); shown(MC[2]["stem"], "at time $t = 1$")
xP, xQ = t**3 - 6 * t, 2 * t**2 - 8
vP, vQ, aP = [e.subs(t, 1) for e in (sp.diff(xP, t), sp.diff(xQ, t), sp.diff(xP, t, 2))]
check("MC 2", abs(vQ) > abs(vP) and vP * aP < 0 and key(2).startswith("Particle $Q$ is moving faster") and key(2).endswith("speed of $P$ is decreasing."), "v_P %s v_Q %s a_P %s" % (vP, vQ, aP))

for s_ in ("increasing at a rate of 3", "decreasing at a rate of 4", "\\ell = 8", "w = 5"): shown(MC[3]["stem"], s_)
lt, wt = sp.Function("l")(t), sp.Function("w")(t)
sub = {sp.diff(lt, t): 3, sp.diff(wt, t): -4}
dA = sp.diff(lt * wt, t).subs(sub).subs({lt: 8, wt: 5}); dPer = sp.diff(2 * lt + 2 * wt, t).subs(sub)
check("MC 3", dA == -17 and dPer == -2 and key(3) == "The area is decreasing at 17 square centimeters per second, and the perimeter is decreasing at 2 centimeters per second.", "dA %s dP %s" % (dA, dPer))

shown(MC[4]["stem"], "13-foot ladder"); shown(MC[4]["stem"], "2 feet per second"); shown(MC[4]["stem"], "5 feet from the wall")
mc_value(4, sp.simplify(sp.diff(sp.acos(x / 13), x).subs(x, 5) * 2))   # dtheta/dt = dtheta/dx * dx/dt

shown(MC[5]["stem"], "x^2y + y^3 = 10"); shown(MC[5]["stem"], "(1, 2)"); shown(MC[5]["stem"], "f(1.13)")
curve = x**2 * y + y**3 - 10
slope = sp.idiff(curve, y, x).subs({x: 1, y: 2})
approx = 2 + slope * sp.Rational(13, 100); mc_value(5, approx)
true_y = [r for r in sp.Poly(curve.subs(x, sp.Rational(113, 100)), y).nroots() if r.is_real][0]
check("MC 5 sanity", curve.subs({x: 1, y: 2}) == 0 and abs(true_y - approx) < 0.01, "f(1.13) = %s" % true_y)

shown(MC[6]["stem"], "D(4) = 6"); shown(MC[6]["stem"], "D'(4) = -0.3"); shown(MC[6]["stem"], "D(3.6)")
d36 = 6 + sp.nsimplify("-0.3") * (sp.nsimplify("3.6") - 4)
check("MC 6", d36 == sp.nsimplify("6.12") and "concave up" in MC[6]["stem"] and key(6) == "6.12 meters, which is an underestimate", str(d36))

shown(MC[7]["stem"], "\\frac{1 - \\cos(2x)}{x \\sin x}"); mc_value(7, sp.limit((1 - sp.cos(2 * x)) / (x * sp.sin(x)), x, 0))

shown(MC[8]["stem"], "\\frac{e^{ax} - 1 - 2x}{x^2}")
finite = {av: sp.limit((sp.exp(av * x) - 1 - 2 * x) / x**2, x, 0) for av in (-1, 0, 1, 2, 3, 4)}
ok_a = [av for av, L in finite.items() if L.is_finite]
check("MC 8", ok_a == [2] and finite[2] == 2 and key(8) == "$a = 2$, and the limit is 2", "finite for a in %s, limit %s" % (ok_a, finite.get(2)))

# ---------------- free response ----------------
v = table(1)
shown(FR[1]["parts"][0]["prompt"], "t = 9"); shown(FR[1]["parts"][1]["prompt"], "2 \\le t \\le 12")
in_solution(1, "a", sp.Rational(v[12] - v[5], 7))
in_solution(1, "b", sp.Rational(v[12] - v[2], 10))
check("FR 1c", v[9] < 0 and v[12] - v[5] < 0 and "moving down" in FR[1]["parts"][2]["solution"] and "speed of the drone is increasing" in FR[1]["parts"][2]["solution"], "signs at t = 9")

shown(FR[2]["stem"], "height 9 feet and radius 3 feet"); shown(FR[2]["stem"], "8\\pi"); shown(FR[2]["stem"], "\\pi h")
ht, rt = sp.Function("h")(t), sp.Function("r")(t)
dr_, dh_ = sp.symbols("dr dh")
dV = sp.diff(sp.pi * rt**2 * ht / 3, t).subs({sp.diff(rt, t): dr_, sp.diff(ht, t): dh_})
depth_rate = lambda d: sp.solve(dV.subs({dr_: dh_ / 3, rt: sp.Rational(d, 3), ht: d}) - (8 * sp.pi - sp.pi * d), dh_)[0]
for prt in FR[2]["parts"][:3]: shown(prt["prompt"], "depth is 6 feet")
dh6 = depth_rate(6); in_solution(2, "a", dh6)
in_solution(2, "b", dh6 / 3)
in_solution(2, "c", sp.simplify(2 * sp.pi * 2 * dh6 / 3))
still = sp.solve(8 * sp.pi - sp.pi * sp.Symbol("H"), sp.Symbol("H"))[0]
check("FR 2d", still == 8 and still < 9 and depth_rate(7) > 0 and depth_rate(8) == 0 and "8 feet" in FR[2]["parts"][3]["solution"], "steady depth %s" % still)

S = table(3); ts = sorted(S)
shown(FR[3]["parts"][0]["prompt"], "3 \\le t \\le 12"); shown(FR[3]["parts"][1]["prompt"], "S'(8) = -0.5"); shown(FR[3]["parts"][1]["prompt"], "S(9)")
in_solution(3, "a", sp.Rational(S[12] - S[3], 9))
tangent = lambda tt: S[8] + sp.Rational(-1, 2) * (tt - 8)
in_solution(3, "b", tangent(9))
when = sp.solve(sp.Eq(tangent(sp.Symbol("u")), 13), sp.Symbol("u"))[0]
in_solution(3, "c", when)
slopes = [sp.Rational(S[ts[i + 1]] - S[ts[i]], ts[i + 1] - ts[i]) for i in range(len(ts) - 1)]
check("FR 3 data", slopes == sorted(slopes, reverse=True) and slopes[3] < sp.Rational(-1, 2) < slopes[2] and S[12] < tangent(12) and "before" in FR[3]["parts"][2]["solution"],
      "table must be concave down with S'(8) = -0.5 between neighbouring secant slopes %s" % slopes)

shown(FR[4]["stem"], "x_P(t) = 2t^3 - 15t^2 + 36t - 20"); shown(FR[4]["stem"], "x_Q(t) = 3t^2 - 18t + 30")
XP, XQ = 2 * t**3 - 15 * t**2 + 36 * t - 20, 3 * t**2 - 18 * t + 30
VP, VQ, AP = sp.diff(XP, t), sp.diff(XQ, t), sp.diff(XP, t, 2)
I = sp.Interval.open(0, 4)
opp = sp.solve_univariate_inequality(VP * VQ < 0, t, relational=False).intersect(I)
check("FR 4a", opp == sp.Interval.open(0, 2), str(opp))
fast = sp.solve_univariate_inequality(VP * AP > 0, t, relational=False).intersect(I)
check("FR 4b", fast == sp.Union(sp.Interval.open(2, sp.Rational(5, 2)), sp.Interval.open(3, 4)), str(fast))
in_solution(4, "c", sp.nsimplify(sp.integrate(sp.Abs(VP), (t, 0, 4))))   # integral used only as an independent check

rows = [[int(c) for c in r] for r in FR[5]["table"]["rows"]]


def hermite(vals):
    cs = sp.symbols("c0:%d" % (2 * len(vals))); p = sum(c * x**k for k, c in enumerate(cs))
    eqs = [p.subs(x, a_) - fa for a_, fa, _ in vals] + [sp.diff(p, x).subs(x, a_) - da for a_, _, da in vals]
    return p.subs(sp.solve(eqs, cs))


fp, gp = hermite([(r[0], r[1], r[2]) for r in rows]), hermite([(r[0], r[3], r[4]) for r in rows])
shown(FR[5]["parts"][0]["prompt"], "\\frac{f(g(x)) - 4}{\\ln x}")
in_solution(5, "", sp.limit((fp.subs(x, gp) - 4) / sp.log(x), x, 1))

# ---------------- structure ----------------
tot = sum(q["points"] for q in MC.values()) + sum(p["points"] for q in FR.values() for p in q["parts"])
check("total points", tot == E["totalPoints"] == 34, str(tot))
check("time", E["suggestedTimeMinutes"]["total"] == 42 == E["suggestedTimeMinutes"]["multipleChoice"] + E["suggestedTimeMinutes"]["freeResponse"], "")
rr = [i for i, q in MC.items() if q["topic"] in ("4.4", "4.5")] + ["FR%d" % i for i, q in FR.items() if set(q["topics"]) & {"4.4", "4.5"}]
check("related rates count", len(rr) == 3, str(rr))
print("model exam answers recomputed: %d checks | failures: %d" % (n, len(fails)))
for f_ in fails: print("  ", f_)
sys.exit(1 if fails else 0)
