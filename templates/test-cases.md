# Test Cases: <Project name>

> Owner: UI/UX Tester. Saved as `projects/<slug>/04-testing/test-cases.md`.
> Version: v1 · Date: · Design version under test: `<project>-v<N>` · Test plan: `test-plan.md` v<N>
> Review status: **Draft** / Ready for review / Approved by Design Manager (review-NN) / In execution / Complete

## How to read this file
- **Section 1** gives the summary: one row per test case. Start here.
- **Section 2** gives the detail: full steps and expected results for each case.
- Each test case belongs to a scenario (`SC-NN`) in `test-plan.md`. Every scenario has at least one test case.
- **Status** is *Not run* until the case is actually run. A case is marked Pass or Fail only after it has run, and the **Method** column says how: real participant session, expert check or simulated walkthrough.
- A failed case links to the issue it raised (`UT-NN` in `test-report.md`).
- **Excel version:** `test-cases.xlsx` sits next to this file. It's generated from this file with `python3 scripts/test_cases_to_xlsx.py <this file>`, so it always matches. Edit this file, not the workbook.

## 0. Coverage
| Measure | Count |
|---|---|
| Scenarios in test plan | |
| Scenarios with at least one test case | |
| Test cases total | |
| By type: happy / alternative / error-recovery / edge / accessibility / content / responsive | / / / / / / |
| By priority: P1 / P2 / P3 | / / |
| By status: Not run / Pass / Fail / Blocked | / / / |
| **Scenarios with no test case (gaps)** | |
| **Test cases blocked by a missing frame** (logged for the Designer) | |

## 1. Test case summary
| ID | Title | Scenario | Type | Priority | Screen / Figma frame | Method | Status | Issue |
|---|---|---|---|---|---|---|---|---|
| TC-01 | | SC-01 | happy | P1 | | — | Not run | — |

**Type:** happy · alternative · error-recovery · edge · accessibility · content · responsive
**Priority:** P1 = must pass before G3 · P2 = should pass · P3 = nice to have
**Method:** Real (participant session) · Expert (heuristic or accessibility check) · Simulated (walkthrough, preparation only) · — (not run yet)
**Status:** Not run · Pass · Fail · Blocked (can't run: say why)

## 2. Test case detail
> Copy this block for each test case.

### TC-01: <Title>
| Field | Detail |
|---|---|
| Scenario | SC-01 <scenario name> |
| Type / priority | happy / P1 |
| What it checks | The user goal or design requirement this case proves (link the `design-spec.md` section) |
| User / segment | For example: first-time prepaid user on Android |
| Preconditions | The state before starting: logged in or out, plan, balance, device, network |
| Test data | The inputs to use, for example the phone number format or an expired card. Use test data only, never real customer data |
| Start frame | Figma link to the starting frame on `05 Test Scenarios` |

**Steps and expected results**
| Step | Action | Expected result |
|---|---|---|
| 1 | | |
| 2 | | |

**Pass criteria:** what must be true for this case to pass (for example: the user reaches the confirmation screen without help, and the total price is visible before paying).

**Accessibility checks** *(where relevant)*: the WCAG 2.2 criteria to check in this case, for example 2.4.7 Focus visible or 1.4.3 Contrast.

**Result** *(fill in only after the case has run)*
| Run | Date | Method | Actual result | Status | Evidence (file / timestamp) | Issue |
|---|---|---|---|---|---|---|
| 1 | | | | Not run | | |

---

## 3. Gaps and blockers
| Test case | Missing frame or state | Logged for Designer | Status |
|---|---|---|---|

## 4. Change log
| Version | Date | Change | Reason |
|---|---|---|---|
| v1 | | First draft | |
