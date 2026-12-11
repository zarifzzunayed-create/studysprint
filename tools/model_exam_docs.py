#!/usr/bin/env python3
"""Writes a printable student booklet and a teacher key (Markdown) from a model exam file, plus a review guide when the
exam file has one.

    python3 tools/model_exam_docs.py data/model-exams/ap-calculus-bc-u4-test1.json

Output goes to docs/model-exams/<series>/<label>/ (for example ap-calculus-bc-u4/test-1/), or docs/model-exams/<id>/ for an
exam with no series. Math stays as $...$ LaTeX, which GitHub and most Markdown viewers render.
The JSON file is the source of truth: edit it, then run this again.

Optional features of the exam format that this script renders:
- a multiple-choice section's "sets" (questions that share an introduction and a table) and a question's own "table";
- a free-response part's "table" and "subparts" (each with its own points, prompt, solution, and scoring);
- the exam's "formulaReference" (shown in the student booklet) and "reviewGuide" (written as review-guide.md).
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = "ABCD"


def table(tb):
    out = ["| " + " | ".join(tb["columns"]) + " |", "|" + "---|" * len(tb["columns"])]
    out += ["| " + " | ".join(r) + " |" for r in tb["rows"]]
    return "\n".join(out)


def pts(n):
    return "%d point%s" % (n, "" if n == 1 else "s")


def out_dir(e):
    return os.path.join(ROOT, "docs", "model-exams", *([e["series"], e["label"].lower().replace(" ", "-")] if e.get("series") else [e["id"]]))


def header(e, kind, formulas=False):
    mc, fr = e["sections"]; tm = e["suggestedTimeMinutes"]
    out = ["# %s" % e["title"], "", "**%s**" % kind, "",
           "| Section | Questions | Points | %s |" % e.get("timeLabel", "Suggested time"), "|---|---|---|---|",
           "| %s | %d | %d | %d minutes |" % (mc["title"], len(mc["questions"]), mc["points"], tm["multipleChoice"]),
           "| %s | %d | %d | %d minutes |" % (fr["title"], len(fr["questions"]), fr["points"], tm["freeResponse"]),
           "| **Total** | **%d** | **%d** | **%d minutes** |" % (len(mc["questions"]) + len(fr["questions"]), e["totalPoints"], tm["total"]), "",
           "Calculator: %s. %s" % (e["calculator"], e["calculatorNote"]), ""]
    if formulas and e.get("formulaReference"):
        out += ["**Formulas.** %s" % e.get("formulaReferenceNote", ""), ""] + ["- " + f for f in e["formulaReference"]] + [""]
    return out


def set_intro(mc, q):
    """The shared introduction (and table) of a question set, placed before the set's first question."""
    for s in mc.get("sets", []):
        if s["questions"][0] == q["number"]:
            out = ["*%s*" % s["intro"], ""]
            if "table" in s: out += [table(s["table"]), ""]
            return out
    return []


def label(p, parent=None):
    if parent: return "%s (%s)" % (parent["label"], p["label"]) if parent["label"] else "(%s)" % p["label"]
    return ("Part %s" % p["label"]) if p.get("subparts") else ("(%s)" % p["label"] if p["label"] else "")


def student(e):
    mc, fr = e["sections"]
    out = header(e, "Student booklet", formulas=True) + ["Name: ______________________________ Date: ______________ Period: ______", "", "---", "",
                                                         "## %s (%s)" % (mc["title"], pts(mc["points"])), "", "*%s*" % mc["directions"], ""]
    for q in mc["questions"]:
        out += set_intro(mc, q)
        out += ["**%d.** %s" % (q["number"], q["stem"]), ""]
        if "table" in q: out += [table(q["table"]), ""]
        out += ["(%s) %s  " % (L[i], c) for i, c in enumerate(q["choices"])] + [""]
    out += ["---", "", "## %s (%s)" % (fr["title"], pts(fr["points"])), "", "*%s*" % fr["directions"], ""]
    for q in fr["questions"]:
        out += ["### Question %d (%s)" % (q["number"], pts(q["points"])), "", q["stem"], ""]
        if "table" in q: out += [table(q["table"]), ""]
        for p in q["parts"]:
            lab = label(p)
            if p.get("subparts"):
                out += ["**%s** *(%s)*%s" % (lab, pts(p["points"]), (" " + p["prompt"]) if p["prompt"] else ""), ""]
                if "table" in p: out += [table(p["table"]), ""]
                for s in p["subparts"]:
                    out += ["**%s.** %s *(%s)*" % (s["label"], s["prompt"], pts(s["points"])), "", "&nbsp;", ""]
            else:
                out += ["%s%s *(%s)*" % (lab + " " if lab else "", p["prompt"], pts(p["points"])), "", "&nbsp;", ""]
    return "\n".join(out).rstrip() + "\n"


def scored(item, lab):
    """Prompt, solution, points, and notes of a part or subpart, for the teacher key."""
    out = ["**%s%s** *(%s; topic %s, skill %s)*" % (lab + " " if lab else "", item["prompt"], pts(item["points"]), item["topic"], item["skill"]), "",
           "*Solution.* " + item["solution"], ""]
    out += ["- **%s:** %s" % (pts(s["points"]), s["criterion"]) for s in item["scoring"]]
    return out + ["- *Note:* " + n for n in item.get("scoringNotes", [])] + [""]


def key(e):
    mc, fr = e["sections"]
    out = header(e, "Teacher key and scoring guidelines (do not distribute to students)")
    out += ["## Answer key: %s" % mc["title"], "", "| Question | Answer | Topic | Skill |", "|---|---|---|---|"]
    out += ["| %d | %s | %s | %s |" % (q["number"], L[q["correctAnswer"]], q["topic"], q["skill"]) for q in mc["questions"]]
    out += ["", "### Explanations", ""]
    for q in mc["questions"]:
        out += set_intro(mc, q)
        out += ["**%d. Answer (%s)** (topic %s, skill %s)" % (q["number"], L[q["correctAnswer"]], q["topic"], q["skill"]), "", q["stem"], ""]
        if "table" in q: out += [table(q["table"]), ""]
        out += [q["explanation"], ""]
        out += ["- (%s) %s" % (L[i], c) for i, c in enumerate(q["choiceExplanations"]) if c] + [""]
    out += ["## Solutions and scoring guidelines: %s" % fr["title"], ""]
    for q in fr["questions"]:
        out += ["### Question %d: %s (%s)" % (q["number"], q["title"], pts(q["points"])), "", q["stem"], ""]
        if "table" in q: out += [table(q["table"]), ""]
        for p in q["parts"]:
            if p.get("subparts"):
                out += ["#### %s (%s)" % (label(p), pts(p["points"])), ""] + ([p["prompt"], ""] if p["prompt"] else [])
                if "table" in p: out += [table(p["table"]), ""]
                for s in p["subparts"]: out += scored(s, label(s, p))
            else:
                out += scored(p, label(p))
    out += ["## Coverage of topics", "", "| Topic | Points |", "|---|---|"]
    out += ["| %s %s | %d |" % (b["topic"], b["name"], b["points"]) for b in e["blueprint"]]
    out += ["| **Total** | **%d** |" % e["totalPoints"], "", "## About this exam", "",
            "- Framework: %s. [%s](%s)" % (e["framework"]["source"], "Course and Exam Description (PDF)", e["framework"]["url"])]
    out += ["- " + s for s in e["framework"]["scopeNotes"]]
    out += ["- Scoring: " + e["scoring"], "- Timing: " + e["suggestedTimeMinutes"]["note"],
            "- Rights: " + e["licenseOrRights"], "- Review status: " + e["reviewStatus"], ""]
    return "\n".join(out)


def guide(e):
    g = e["reviewGuide"]
    out = ["# %s" % g["title"], "", "*%s*" % e["title"], "", g["intro"], ""]
    for s in g["sections"]:
        out += ["## %s %s" % (s["topic"], s["title"]), ""] + ["- " + p for p in s["points"]] + [""]
        out += ["**Example.** " + s["example"]["prompt"], "", "*Solution.* " + s["example"]["solution"], ""]
        out += ["**Common mistakes**", ""] + ["- " + m for m in s["mistakes"]] + [""]
    out += ["## Showing your work", ""] + ["- " + w for w in g["workShown"]] + [""]
    out += ["## Checklist before the test", ""] + ["- [ ] " + c for c in g["checklist"]] + [""]
    return "\n".join(out)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "model-exams", "ap-calculus-bc-u4-test1.json")
    e = json.load(open(src, encoding="utf-8"))
    d = out_dir(e); os.makedirs(d, exist_ok=True)
    docs = [("student-booklet.md", student(e)), ("teacher-key.md", key(e))] + ([("review-guide.md", guide(e))] if e.get("reviewGuide") else [])
    for name, text in docs:
        open(os.path.join(d, name), "w", encoding="utf-8").write(text)
        print("wrote", os.path.relpath(os.path.join(d, name), ROOT))
