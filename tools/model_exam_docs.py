#!/usr/bin/env python3
"""Writes a printable student booklet and a teacher key (Markdown) from a model exam file.

    python3 tools/model_exam_docs.py data/model-exams/ap-calculus-bc-u4-exam1.json

Output goes to docs/model-exams/<series>/<label>/ (for example ap-calculus-bc-u4/test-1/), or docs/model-exams/<id>/ for an exam
with no series. Math stays as $...$ LaTeX, which GitHub and most Markdown viewers render.
The JSON file is the source of truth: edit it, then run this again.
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


def header(e, kind):
    mc, fr = e["sections"]; tm = e["suggestedTimeMinutes"]
    return [
        "# %s" % e["title"], "", "**%s**" % kind, "",
        "| Section | Questions | Points | %s |" % e.get("timeLabel", "Suggested time"), "|---|---|---|---|",
        "| %s | %d | %d | %d minutes |" % (mc["title"], len(mc["questions"]), mc["points"], tm["multipleChoice"]),
        "| %s | %d | %d | %d minutes |" % (fr["title"], len(fr["questions"]), fr["points"], tm["freeResponse"]),
        "| **Total** | **%d** | **%d** | **%d minutes** |" % (len(mc["questions"]) + len(fr["questions"]), e["totalPoints"], tm["total"]), "",
        "Calculator: %s. %s" % (e["calculator"], e["calculatorNote"]), ""]


def student(e):
    mc, fr = e["sections"]
    out = header(e, "Student booklet") + ["Name: ______________________________ Date: ______________ Period: ______", "", "---", "",
                                         "## %s (%s)" % (mc["title"], pts(mc["points"])), "", "*%s*" % mc["directions"], ""]
    for q in mc["questions"]:
        out += ["**%d.** %s" % (q["number"], q["stem"]), ""]
        out += ["(%s) %s  " % (L[i], c) for i, c in enumerate(q["choices"])] + [""]
    out += ["---", "", "## %s (%s)" % (fr["title"], pts(fr["points"])), "", "*%s*" % fr["directions"], ""]
    for q in fr["questions"]:
        out += ["### Question %d (%s)" % (q["number"], pts(q["points"])), "", q["stem"], ""]
        if "table" in q: out += [table(q["table"]), ""]
        for p in q["parts"]:
            lab = "(%s) " % p["label"] if p["label"] else ""
            out += ["%s%s *(%s)*" % (lab, p["prompt"], pts(p["points"])), "", "&nbsp;", ""]
    return "\n".join(out).rstrip() + "\n"


def key(e):
    mc, fr = e["sections"]
    out = header(e, "Teacher key and scoring guidelines (do not distribute to students)")
    out += ["## Answer key: %s" % mc["title"], "", "| Question | Answer | Topic | Skill |", "|---|---|---|---|"]
    out += ["| %d | %s | %s | %s |" % (q["number"], L[q["correctAnswer"]], q["topic"], q["skill"]) for q in mc["questions"]]
    out += ["", "### Explanations", ""]
    for q in mc["questions"]:
        out += ["**%d. Answer (%s)** (topic %s, skill %s)" % (q["number"], L[q["correctAnswer"]], q["topic"], q["skill"]), "", q["explanation"], ""]
        out += ["- (%s) %s" % (L[i], c) for i, c in enumerate(q["choiceExplanations"]) if c] + [""]
    out += ["## Solutions and scoring guidelines: %s" % fr["title"], ""]
    for q in fr["questions"]:
        out += ["### Question %d: %s (%s)" % (q["number"], q["title"], pts(q["points"])), "", q["stem"], ""]
        if "table" in q: out += [table(q["table"]), ""]
        for p in q["parts"]:
            lab = "(%s) " % p["label"] if p["label"] else ""
            out += ["**%s%s** *(%s; topic %s, skill %s)*" % (lab, p["prompt"], pts(p["points"]), p["topic"], p["skill"]), "",
                    "*Solution.* " + p["solution"], ""]
            out += ["- **%s:** %s" % (pts(s["points"]), s["criterion"]) for s in p["scoring"]]
            out += ["- *Note:* " + n for n in p.get("scoringNotes", [])] + [""]
    out += ["## Coverage of Unit 4 topics", "", "| Topic | Points |", "|---|---|"]
    out += ["| %s %s | %d |" % (b["topic"], b["name"], b["points"]) for b in e["blueprint"]]
    out += ["| **Total** | **%d** |" % e["totalPoints"], "", "## About this exam", "",
            "- Framework: %s. [%s](%s)" % (e["framework"]["source"], "Course and Exam Description (PDF)", e["framework"]["url"])]
    out += ["- " + s for s in e["framework"]["scopeNotes"]]
    out += ["- Scoring: " + e["scoring"], "- Suggested timing: " + e["suggestedTimeMinutes"]["note"],
            "- Rights: " + e["licenseOrRights"], "- Review status: " + e["reviewStatus"], ""]
    return "\n".join(out)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "model-exams", "ap-calculus-bc-u4-test1.json")
    e = json.load(open(src, encoding="utf-8"))
    d = os.path.join(ROOT, "docs", "model-exams", *([e["series"], e["label"].lower().replace(" ", "-")] if e.get("series") else [e["id"]]))
    os.makedirs(d, exist_ok=True)
    for name, text in (("student-booklet.md", student(e)), ("teacher-key.md", key(e))):
        open(os.path.join(d, name), "w", encoding="utf-8").write(text)
        print("wrote", os.path.relpath(os.path.join(d, name), ROOT))
