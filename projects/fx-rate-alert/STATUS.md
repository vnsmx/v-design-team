# Status: FX Rate Alert App

**Current phase:** Final (G5): waiting for user sign-off
**Current design version:** `fx-rate-alert-v7-final`
**Iteration #:** 2 (+ pre-G4, pre-G5 and CMO-07 fix rounds)
**Last updated:** 2026-12-21

## Gates
| Gate | Status | Date | Review file |
|---|---|---|---|
| G0 Executive alignment (HoD, CMO) | Approved with conditions (both). Concept, not launch | 2026-12-21 | 05-reviews/g0-head-of-digital.md, g0-cmo.md |
| G1 Research | Approved with conditions (conditions closed 2026-12-21 by showcase defaults) | 2026-12-17 | 05-reviews/review-01.md |
| G2 Ready to test | Proceed to testing | 2026-12-21 | 05-reviews/review-03.md |
| G3 Design review | Approved with conditions (DM-15, DM-16 before G4) | 2026-12-21 | 05-reviews/review-04.md |
| G4 Digital review (Head of Digital) | Approved with conditions (HOD-07, HOD-08 before G5). Not launch-ready | 2026-12-21 | 05-reviews/g4-head-of-digital-01.md |
| G5 Final (CMO + user) | CMO: approved with conditions (concept; internal deck OK after CMO-07, CMO-11; launch not approved). **User sign-off pending** | 2026-12-21 | 05-reviews/final-approval.md |

> Note: G1 ran on 2026-12-17, before the G0 gate was added to the workflow. G0 is run now on direction v2, which reflects the research.

## Active assignments
| Agent | Task | Deliverable | Status |
|---|---|---|---|
| ux-researcher | Desk research, competitor analysis, addendum 01 | 02-research/ | Done |
| head-of-digital | G0 review of direction v2 | 05-reviews/g0-head-of-digital.md | Done: approved with conditions |
| cmo | G0 review of direction v2 | 05-reviews/g0-cmo.md | Done: approved with conditions |
| ui-ux-designer | Foundations, flows & IA, wireframes, spec draft | 03-design/design-spec.md + Figma 01–03 | Done (pass 1); foundations approved with conditions (review-02) |
| ui-ux-designer | Pass 2: DM-01–07, hi-fi UI, prototype | Figma 03–04, spec | Done (v2-G2) |
| ui-ux-tester | Test plan, scenarios, expert/simulated test report | 04-testing/, Figma 05 | Done round 1: 26 issues (0 Critical, 7 High) |
| ui-ux-designer | Iteration 1: answer UT-01–26, GAP-01–09 | Revision Log + Figma | Done: 29 fixed, 3 partial, 4 not fixed/deferred; v3-G3 |
| ui-ux-tester | Expert re-check of iteration 1 | test-report.md (round 2) | Done: 22 resolved, UT-05 (High) partial, UT-27–33 new |
| ui-ux-designer | Iteration 2: UT-05 rule, UT-27–33, DM answers | Revision Log + Figma | Done: v4-G3; UT-18, GAP-08/09/10, SC-11 deferred to iteration 3 |
| design-manager (agent) | G3 design review | 05-reviews/review-04.md | Done: approved with conditions |
| ui-ux-designer | Pre-G4: DM-15–19 (hero frames v4, UT-05 rule details, a11y board, tap area, copy) | Figma + spec | Done: v5-G4 |
| head-of-digital | G4 digital review | 05-reviews/g4-head-of-digital-01.md | Done: approved with conditions |
| ui-ux-designer | Pre-G5: HOD-07 privacy notice, HOD-08 config table, S-06 | Figma + spec | Done: v6-G5 |
| ui-ux-tester | S-05: record the DM-22 check in test-report §12 | test-report.md §12.7 | Done (2 Low leftovers R3-a, R3-b) |
| cmo | G5 final review | 05-reviews/final-approval.md | Done: approved with conditions |
| ui-ux-designer | CMO-07, CMO-08, R3-a, R3-b | Figma v7-final, spec v7 | Done |

## Open issues
| ID | Severity | Owner | Status |
|---|---|---|---|
| HOD-01–04, CMO-01, 03, 04 | Must-fix (direction) | Design Manager | Done in direction v3 §11 |
| CMO-02, CMO-05 (loop) | Must-fix | Designer | Due G2 |
| HOD-03 (screens) | Must-fix | Designer | Due G2 |
| HOD-05, HOD-06, CMO-05 (KPIs/events) | Must-fix | Designer, Tester | Due G4 |
| CMO-06 | Must-fix | Researcher (needs user) | Due G5 |
| A8 data permission | Launch blocker | User | Open |

## Waiting on user
- Showcase defaults D1–D10 (00-brief.md) can be overturned at any time.
- G5 sign-off at the end.
- For CMO-06: allow play.google.com or share screenshots of the KL Money Changer app.
- Launch only: data permission (A8), business model, real participants.

## Log
| Date | Event |
|---|---|
| 2026-12-17 | Project set up; brief and direction v1; research; G1 approved with conditions; data source = KL Money Changer; addendum 01 accepted |
| 2026-12-21 | User lifted the design/testing hold: run end to end as a v-design-team showcase. Showcase defaults D1–D10 set. Direction v2. Figma file created: https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid |
| 2026-12-21 | G0: Head of Digital and CMO approved with conditions. Direction v3 (§11) adds positioning, working name "Tukar", claims standard, neutrality, provider independence, KPIs, system states, MVP |
| 2026-12-21 | Designer pass 1: foundations (Tukar), IA + 6 flows, 39 wireframes; Figma version fx-rate-alert-v1-foundations. Design Manager review-02: foundations approved with conditions (DM-01–07) |
| 2026-12-21 | Designer pass 2: 23 hi-fi screens, 3 hero frames, prototype (Main journey, System states), event plan; Figma version fx-rate-alert-v2-G2. G2: proceed to testing (review-03) |
| 2026-12-21 | Tester round 1 (expert/simulated only): 36 scenarios planned, 12 prototyped on 05 Test Scenarios, 26 issues, 9 design gaps, A/B plan for push timing (ready to run, not run) |
| 2026-12-21 | Designer iteration 1: all High issues fixed; Figma version fx-rate-alert-v3-G3; prototype rebuilt (Main journey, I sell, Inbox 3 h, System states) |
| 2026-12-21 | Tester round 2 expert re-check; Figma version fx-rate-alert-v3-test-scenarios-r2. One High (UT-05) partially resolved, blocks G3 |
| 2026-12-21 | Designer iteration 2: UT-05 2 h rule, UT-24, UT-27–33, edit mode; Figma version fx-rate-alert-v4-G3. Tester round 3 re-check folded into the G3 review to save time (noted in review-04) |
| 2026-12-21 | G3: design-manager agent approved with conditions. Pre-G4: DM-15 (hero frames still v2), DM-16 (2 h rule details); DM-20 before any real session |
| 2026-12-21 | Pre-G4 fixes done (Figma fx-rate-alert-v5-G4); hero frames rebuilt; G4 opened |
| 2026-12-21 | G4: Head of Digital approved with conditions; design concept may go to G5; not launch-ready (A8, A9, real SC1 sessions, legal, engineering) |
| 2026-12-21 | Pre-G5: HOD-07 privacy notice, HOD-08 config table, HOD-09–11 events, S-06 (Figma fx-rate-alert-v6-G5). Copy/spec changes only, no flow or layout change, so the Design Manager did not re-open G3. Tester recorded round 3 checks (§12.7). G5 opened |
| 2026-12-21 | G5: CMO approved with conditions. CMO-07 copy fix, CMO-08, R3-a/b done (Figma fx-rate-alert-v7-final). CMO-11 deck guardrails applied by the Design Manager in the showcase deck. Waiting for user sign-off |
| 2026-12-21 | Showcase outputs: SHOWCASE.md (what each agent did and produced) and the team deck (claude.ai artifact, CMO-11 guardrails applied: concept label, no-real-data line, working-name note, Internal footer, no comparative claims) |
