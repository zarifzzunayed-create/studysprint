# Content checks

Scripts for auditing the question bank. They read the files in `data/` and change nothing. Run them from the project root.

| Script | Needs internet | What it checks |
|---|---|---|
| `python3 tools/checks/bank_audit.py [--list]` | no | Every question: quoted phrases that are not in their stimulus, stems that point to a missing or different source, explanations that refer to a choice by letter, placeholder text, interpretations wrapped in quotation marks. Prints per-course answer-cue statistics (how often the key is the longest or shortest choice, key positions, runs in tests, absolute words). `--list` prints items worth a human look. |
| `python3 tools/checks/check_outline.py [course-id]` | yes | Each course outline against College Board's live AP Students page: unit names, topic lists, exam weightings. |
| `python3 tools/checks/check_links.py [course-id]` | yes | Every outside link loads without being redirected; OpenStax section titles match. Sites that block automated requests are reported as UNVERIFIED. |
| `python3 tools/checks/check_quotes.py` | yes | Every public-domain stimulus, word for word, against the OpenStax page it cites. |
| `python3 tools/checks/recompute/<file>.py` | no | Redoes the arithmetic behind keyed answers from the numbers in the questions. `social_science.py` (Macroeconomics, Microeconomics, Psychology) uses only the Python standard library; `biology.py`, `chemistry.py`, `physics_2.py`, `physics_2_added.py` do too; `calculus_bc.py`, `precalculus.py`, `physics_c_mechanics.py`, and `physics_c_em.py` need `pip install sympy`. |
| `python3 tools/checks/recompute/model_exam_calc_bc_u4_test1.py` and `..._test2.py` | no (needs `pip install sympy`) | Recompute every answer in the AP Calculus BC Unit 4 model exams (Tests 1 and 2) from each exam file's own functions and tables. Each check confirms the numbers it uses appear in the question, then works the answer by a separate route: limits with `sympy.limit` rather than L'Hospital's Rule, related rates through the product rule (and the ladder angle through `arccos`), implicit curves with `sympy.idiff`, tangent-line values against the true function values, and table limits from polynomials built to match the table. They also check that no wrong multiple-choice option equals the answer, the 34-point total, and (Test 2) the 42-minute time and the three related-rates problems. |
| `python3 tools/checks/recompute/model_exam_stats_u2_test1.py` | no | Recomputes every answer in the AP Statistics Unit 2 model exam (Test 1) with exact fractions from the exam file's own tables, after checking that row and column totals add up and that the numbers used appear in each question: union, conditional, complement, and independence from the two-way tables, the multiplication rule, Bayes' rule, the probability implied by each digit-assignment choice, and the simulation estimates. It also checks that both simulation tables are close to the exact probabilities of the processes they simulate. |
| `python3 tools/checks/recompute/computer_science_a.py` | no (needs a JDK 11 or later, `java` on PATH) | Compiles and runs the Java that a Computer Science A question shows (its code listing, or the statements quoted in its stem) and compares what happens with the keyed choice: the exact output, a compile error and its reason, an exception, or a loop that never ends. For "which statement or loop is correct" questions it runs every choice and requires that only the keyed one works. Takes about a minute. |

Each script exits with code 1 when it finds a problem, so they can be chained:

    for f in tools/checks/recompute/*.py; do python3 "$f" > /dev/null || echo "FAILED: $f"; done

## What these checks do not show

- They do not prove that a conceptual answer is correct. The recompute scripts cover questions with a calculation; each prints how many questions it covered. Everything else was checked by reading, and a subject teacher's review is still recommended.
- None of them compares an answer key with the script that wrote it. A check like that only shows the file was not edited by accident.
- A passing link check shows that a page loads, not that its content still matches the note beside the link.

Findings from audits, with what was fixed and what remains open, are in `CONTENT_AUDIT.md`.
