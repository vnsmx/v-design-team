# Showcase: what each agent did on the FX Rate Alert ("Tukar") project

> Internal. A v-design-team showcase run, 17–21 Dec 2026. **Concept · sample rates captured 17 Dec 2026.** No real participant data: all testing is [EXPERT] / [SIMULATED]. "Tukar" is a working name, not cleared.
> Figma: https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid (final version `fx-rate-alert-v7-final`). Files: this folder, branch `claude/project-thread-2wmefp`.

## The run in one line
Brief → direction → G0 (HoD, CMO) → research (G1) → foundations → wireframes → hi-fi + prototype (G2) → testing → 2 design iterations → G3 (Design Manager) → G4 (Head of Digital) → G5 (CMO) → user sign-off.

## By agent

### 1. Chief Marketing Officer (`cmo` agent): G0 and G5
| What it did | What it produced |
|---|---|
| Judged the direction on brand, segment, differentiation, trust and launch readiness (G0) | `05-reviews/g0-cmo.md`: Approved with conditions. CMO-01–06 |
| Proposed positioning, working name **Tukar**, promise line "Know the rate before you go.", tone and visual direction | Direction v3 §11.1 |
| Set a claims and disclosure standard (never "best rate in KL", "real-time"; always "Listed rate. Confirm with the shop") and a neutrality rule | CMO-02, CMO-04 |
| Upgraded two of the Head of Digital's should-fixes to must-fix (competitor check, trust loop) | Recorded trade-off in g0-cmo §10 |
| Final review at three levels: concept, internal showcase, launch | `05-reviews/final-approval.md`: concept approved with conditions; internal deck OK under guardrails; **launch not approved** |
| Overruled a copy line it couldn't defend ("No shop pays to be listed") | CMO-07, fixed in Figma v7 |

### 2. Head of Digital (`head-of-digital` agent): G0 and G4
| What it did | What it produced |
|---|---|
| Judged feasibility, data supply, KPIs, MVP, privacy and running cost (G0) | `05-reviews/g0-head-of-digital.md`: Approved with conditions. HOD-01–06 |
| Required provider independence and a launch gate on data permission | HOD-01 |
| Required a KPI framework (north star: alerts acted on), system states, MVP cut, push/identity/privacy design, event tracking plan | HOD-02–06 |
| Reviewed the finished design for buildability, measurement and PDPA (G4) | `05-reviews/g4-head-of-digital-01.md`: Approved with conditions; "not launch-ready" |
| Found that the privacy notice didn't match the analytics collected, and that server settings were hard-coded in UI copy | HOD-07, HOD-08, fixed before G5 |

### 3. Design Manager (main session + independent `design-manager` agent): runs the team, G1–G3
| What it did | What it produced |
|---|---|
| Turned the brief into a Design Direction; set showcase defaults D1–D10 | `00-brief.md`, `01-direction.md` v1→v3 |
| Wrote every task for the specialists (inputs, deliverable, acceptance criteria, out of scope) | 11 written delegations |
| Folded executive must-fixes into direction v3 | Direction §11 (positioning, claims, KPIs, states, MVP) |
| Independent agent reviewed foundations and wireframes | `review-02.md`: approved with conditions, DM-01–14, answered 5 designer questions |
| Light G2 gate (main session) | `review-03.md`: proceed to testing |
| Decided escalated questions (preview wording, feedback timing, Inbox rules) | Recorded in delegations and Revision Log |
| Independent agent ran G3 cold, spot-checked fixes itself, caught stale hero frames | `review-04.md`: approved with conditions, DM-15–22 |
| Kept STATUS and gates up to date | `STATUS.md` |

### 4. UX Researcher (`ux-researcher` agent): 17 Dec
| What it did | What it produced |
|---|---|
| Desk research: tested the brief's assumption that Google could be the data source, and found it couldn't (no buy/sell rates, terms risk) | `02-research/research-report.md` |
| Competitor scan of 9 apps; pain points; 4 proto-personas; journey map; recommendations R1–R13 | Same report, labelled evidence |
| Analysed the chosen source (klmoneychanger.com) from full-page captures | `addendum-01-klmoneychanger.md` |
| Found the key design facts: rates differ 1.4–2% by shop; "We Buy/We Sell" are shop-side; a 0.0000 / 1970 placeholder row would fire a naive alert | Findings F3, §2, D2 |

### 5. UI/UX Designer (`ui-ux-designer` agent): 6 rounds
| What it did | What it produced |
|---|---|
| Proposed foundations (no design system existed): 35 variables, 9 text styles, 10→14 components, all AA | Figma `03 UI Concepts` → Foundations |
| IA and 6 user flows | Figma `01 Flows & IA` |
| 39 low-fi wireframes incl. every data/system state | Figma `02 Wireframes` |
| 23 hi-fi screens, 3 marketing hero frames, clickable prototype ("Main journey", "System states") | Figma `03`, `04 Prototype`; version v2-G2 |
| Iteration 1: answered all 26 test issues + 9 gaps; 33 revised frames; prototype rebuilt | v3-G3 |
| Iteration 2 and pre-gate fixes: feedback timing rule, edit mode, hero rebuild, privacy notice, config table, event plan | v4 → v7-final |
| Kept a full Revision Log answering every UT / DM / HOD / CMO ID | `03-design/design-spec.md` (v7) |

### 6. UI/UX Tester (`ui-ux-tester` agent): 3 rounds
| What it did | What it produced |
|---|---|
| Real test plan ready to run: screener, 60-min script, metrics, 36 scenarios | `04-testing/test-plan.md` |
| A/B design for push timing (ready to run, not run): n = 1,095 per arm at stated [ASSUMPTION] inputs | test-plan A/B section |
| Built 12 clickable scenario prototypes from the designer's frames, never editing originals | Figma `05 Test Scenarios` |
| Expert review + simulated walkthroughs + WCAG 2.2 AA + claims scan | `04-testing/test-report.md`: 26 issues (0 Critical, 7 High) |
| Re-checked fixes: 22 resolved, 1 High still partial, 7 new issues found | Round 2 §12 |
| Recorded who checked what in round 3, found 2 leftovers | §12.7 |

## What the gates decided
| Gate | Reviewer | Decision |
|---|---|---|
| G0 | Head of Digital, CMO | Approved with conditions (concept, not launch) |
| G1 | Design Manager | Approved with conditions (17 Dec), conditions closed 21 Dec |
| — | Design Manager (agent) | Foundations approved with conditions |
| G2 | Design Manager | Proceed to testing |
| G3 | Design Manager (agent) | Approved with conditions |
| G4 | Head of Digital | Approved with conditions; not launch-ready |
| G5 | CMO | Approved with conditions; **user sign-off pending** |

## Honest limits of this run
- No real participants, analytics or A/B traffic. Every finding is [EXPERT] or [SIMULATED].
- Data permission from klmoneychanger.com was not sought (launch blocker A8). Update frequency unknown (A9).
- Competitor check of the source owner's own app not done (CMO-06; needs Google Play access or screenshots).
- Two time-savers: a Tester round-3 re-check was done by the Design Manager instead (recorded in review-04 and test-report §12.7).
