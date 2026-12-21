---
name: test-cases
description: Write, update, review or export a project's UI/UX test cases — the reviewable test-cases.md file and its downloadable Excel version, test-cases.xlsx. Use when the Tester turns test-plan scenarios into step-by-step test cases, records results after a test round or re-test, when the Design Manager reviews test case coverage at G2 or G3, or when the user asks to see, review, download or get the test cases in Excel.
argument-hint: "<project slug> [write | update results | export | review]"
---

# Test Cases

Written for this design team. A project's test cases live in two files under `projects/<slug>/04-testing/`:

| File | What it is |
|---|---|
| `test-cases.md` | **The master copy.** Built from `templates/test-cases.md`: a coverage table, a summary table (one row per case), then full steps for each case. |
| `test-cases.xlsx` | The Excel version for the user to download and review. It's generated from the master copy by `scripts/test_cases_to_xlsx.py`. **Never edit it by hand**: the next rebuild overwrites it. |

Pick the mode that fits the request.

## Mode 1: Write test cases (Tester)

1. Read `CLAUDE.md`, `01-direction.md`, `03-design/design-spec.md` and the scenario inventory in `04-testing/test-plan.md` §4.
2. If `test-cases.md` doesn't exist yet, copy `templates/test-cases.md` to it.
3. For **every** scenario `SC-NN`, write at least one test case `TC-NN`. Coverage rules:
   - Every **P1 scenario** covers its happy path **and** its main error-recovery path.
   - Cover the scenario types in the test plan: alternative, edge (empty, long content, slow network, permissions), first-time vs returning, content, responsive, and accessibility (keyboard, screen reader, zoom).
   - Number IDs in order, and never reuse a retired ID.
4. Fill in each case completely: scenario, type and priority, what it checks (link the `design-spec.md` section), user or segment, preconditions, **test data** (test data only, never real customer data), start frame (a Figma link on `05 Test Scenarios`), numbered steps with **one expected result per step**, pass criteria and, where relevant, the WCAG 2.2 criteria to check.
5. If a case needs a frame or state the Designer hasn't made, mark it **Blocked**, list it in §3 Gaps, and log it for the Designer. **Don't design it yourself.**
6. Fill in §0 Coverage, set the review status to **Ready for review**, and add a change log row.
7. Export to Excel (Mode 3).

## Mode 2: Record results (Tester, after a round or re-test)

- A case stays **Not run** until it has actually run.
- Mark **Pass** or **Fail** only with the **Method** filled in:
  - **Real:** a participant session. Cite the `04-testing/raw-data/` file and timestamp as evidence.
  - **Expert:** a heuristic or accessibility check, labelled `[EXPERT]`.
  - **Simulated:** a walkthrough, labelled `[SIMULATED]`. Used for preparation only, never as validation.
- **Never write an actual result for a run that didn't happen.** Never invent participant behaviour, timings or pass rates. This follows CLAUDE.md §5.
- Each **Fail** links to its issue (`UT-NN` in `test-report.md`), and that issue lists the test cases that found it.
- On re-test, **add a new row** to the case's results table. Never overwrite an earlier run.
- Update the summary table, §0 Coverage, the review status and the change log, then export to Excel (Mode 3).

## Mode 3: Export to Excel (anyone)

Run this from the repository root:

```bash
python3 scripts/test_cases_to_xlsx.py projects/<slug>/04-testing/test-cases.md
```

- It writes `test-cases.xlsx` next to the Markdown file and prints how many test cases it found, by status. **Check that the count matches** the summary table in `test-cases.md`. If it doesn't, a table is malformed: fix the Markdown and run it again.
- The workbook has these sheets: Read me · Coverage (formulas that update automatically) · Test Cases (one row per case, with filters, drop-down lists and colour-coded statuses) · Steps · Results (every run) · Gaps.
- **When the user asks for the file**, export it first so it's current, then send `test-cases.xlsx` to them (with the SendUserFile tool, where available). Mention that it's generated from the Markdown file, and that comments go to the Tester.
- Re-export every time `test-cases.md` changes. A stale workbook is a defect.

## Mode 4: Review test cases (Design Manager at G2 and G3)

Check, and record each gap as a finding in the review:
- Every scenario in the test plan has at least one test case, and every P1 scenario covers its happy path and its main error-recovery path.
- Expected results match the Design Direction and the design spec, and the pass criteria can be measured.
- No case shows Pass or Fail without a run, a method and evidence. Any case that breaks this is an evidence-integrity failure (CLAUDE.md §5).
- At **G2**, the review status is Ready for review, and blocked cases are logged for the Designer.
- At **G3**, every P1 case has run, every Fail links to a `UT-NN` issue, and re-tests are recorded as new runs.
- `test-cases.xlsx` matches the Markdown file. Re-export if in doubt.
