# Test Report: FX Rate Alert App ("Tukar"), Round 1 + Round 2 re-check (expert + simulated)

> Owner: UI/UX Tester. Saved as `projects/fx-rate-alert/04-testing/test-report.md`.
> Date: 2026-12-21 · Design version tested: `fx-rate-alert-v2-G2` (Figma version 2435269023688085663) · Test plan: `test-plan.md` v1 · Scenario prototypes: [05 Test Scenarios](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=1-6), Figma version `fx-rate-alert-v2-test-scenarios-r1` (2435289502084764214)

> **Round 2 (expert re-check of design v3) is in §12.** Figma version `fx-rate-alert-v3-test-scenarios-r2` (2435273601046914798).

> ## **No real participant data. Findings are [EXPERT] / [SIMULATED] and are not user validation.**
> `04-testing/raw-data/` is empty. Nothing below is a participant quote, count, completion rate, timing, SEQ/SUS score or A/B result. Simulated walkthroughs are used only to decide what to test first with real people.

## 0. Data basis (read first)
| Input type | Present? | Source files | Count |
|---|---|---|---|
| Real participant feedback [PARTICIPANT] | No | raw-data/ (empty) | n = 0 |
| Observed behaviour [OBSERVED] | No | raw-data/ (empty) | sessions = 0 |
| Analytics / A/B data [ANALYTICS] | No | — | — |
| Expert review [EXPERT] | Yes | Figma `03 UI Concepts` 27-149, `04 Prototype`, `02 Wireframes`; design-spec v2 | Nielsen heuristics, cognitive walkthrough, WCAG 2.2 AA spot check, claims-standard scan (481 hi-fi text layers) |
| Simulated feedback [SIMULATED] | Yes | — | 1 simulated first-time PP3 walkthrough of SC-01/SC-02; brief simulated passes of SC-04, SC-06, SC-07 |
| Assumptions [ASSUMPTION] | Yes | direction v3, spec §10 DA1–DA16 | Carried into the test plan as hypotheses H1–H15 |

Method notes: every hi-fi frame in the main journey and system states was screenshotted and read; text colours and element sizes were read from the Figma nodes; contrast ratios were computed with the WCAG formula from the token hex values. Wireframe-only screens were checked at wireframe level.

## 1. Executive summary
- **Readiness:** the design is **ready for real moderated sessions once two gaps are filled** (GAP-01 I-sell target/preview, GAP-02 Back between create steps). Without them, the I-sell half of SC1 cannot be tested in hi-fi, and the most likely real error (picking the wrong side) has no recovery path.
- **Strongest parts [EXPERT]:** side-first create flow with consequence copy, the "Best now in your 3 shops" context on the target step, clear data-state vocabulary, the parser-failure "Rate hidden" decision, honest disclosure lines, Inbox fallback, one-tap feedback.
- **Top risks [EXPERT]:** (1) SC1 side errors are made *more* likely by a pre-selected "I buy" and then hard to fix (no Back) (UT-01, UT-02); (2) the plain-sentence preview, which is the mistake-catching step, flips to the shop's point of view ("shops sells USD") (UT-03); (3) the trust loop is likely to produce unusable data: the question appears straight after Call, and the Thanks screen tells every user "You told us you got RM 4.1800", whatever they answered (UT-04, UT-05).
- **Totals:** 26 issues: 0 Critical · 7 High · 12 Medium · 7 Low (all [EXPERT], some with a [SIMULATED] note). 9 design gaps logged.
- **Recommended next step:** Designer answers UT-01…UT-07 and GAP-01/02/04 in the Revision Log; Tester expert re-checks; then the user recruits 5 PP3 + 3 PP1 and runs the `test-plan.md` §6 script.

## 2. Task results *(real data only)*
**Not measured.** No real sessions have been run. Task definitions are in `test-plan.md` §5.

## 3. Findings

Severity: Critical = blocks the task · High = major friction or errors · Medium = slows or confuses · Low = cosmetic or minor. Frequency is "not measured" for every row (no real data). Links point to the Designer's **original** frames; the matching scenario prototype is named in column 3.

| ID | Finding | Scenario / screen (Figma link) | Severity | Evidence label | Evidence | Frequency | Recommendation |
|---|---|---|---|---|---|---|---|
| UT-01 | **No Back between create steps in hi-fi.** Steps 2–4 have only Close (×), which discards everything and returns to Rates. The wireframes had "‹ Step N" (15:2, 15:60); hi-fi dropped it. A user who realises at the preview that they chose the wrong side must restart. (Heuristic 3, user control; SC1 recovery) | [Alert/02 29:508](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-508), [Alert/03 29:567](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-567), [Alert/04 30:550](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-550) · SC-01, SC-17 | High | [EXPERT] | Screenshots of P04–P07; prototype reactions: only Close and Next exist on 33:1370, 33:1393, 33:1419 | not measured | Add a 44 px Back (chevron + "Back" or step name) top-left on steps 2–4 that keeps entered values; make each preview line ("I buy USD", shops, number) tappable to jump to its step; confirm before Close discards a partly built alert. GAP-02. |
| UT-02 | **The side is pre-selected ("I buy USD") on step 1**, even when the user arrives from the I-sell list. The one choice SC1 most depends on has a default, so a hurried user can press Next without choosing. | [Alert/01 Side 29:469](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-469) · SC-01, SC-02 | High | [EXPERT] + [SIMULATED] | Screenshot P04: radio "I buy USD" filled on entry. Simulated PP3 (returning with leftover USD): likely to read only the bold line "I buy USD · I pay ringgit" and press Next because the button is already enabled | not measured | No default: both options unselected, Next disabled with the reason "Choose buy or sell". If entering from Rates, you may pre-select the side the user was viewing, but say so ("You were looking at I sell USD") and track `side` vs entry side in `alert_create_step_completed`. |
| UT-03 | **The plain-sentence preview switches to the shop's point of view**: "Tell me when any of my 3 shops **sells** USD for RM 4.1800 or less." The user chose "I buy". For I-sell alerts it would read "…shops **buys** USD…", the reverse of the word the user picked. DM-06 fixed this on the notification and alert detail, but not on the preview, which is the step meant to catch mistakes (direction §4). | [Alert/04 Preview 30:550](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-550), [Permission sheet 30:599](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-599) · SC-01, SC-02 | High | [EXPERT] | Preview and pre-permission body copy; DM-06 in review-02 | not measured | Customer-side sentence: "Tell me when I can **buy** USD for RM 4.1800 or less at any of my 3 shops." / "…when I can **sell** USD for RM 4.2000 or more…". Keep the shop's label as the small secondary line. Note: direction §4's example sentence uses shop-side wording, so the Design Manager should confirm the change. |
| UT-04 | **The Thanks screen misreports the answer.** It says "You told us you got RM 4.1800 at Jalinan Duta" and is the only confirmation; in the prototype all three answers (got it / rate was different / didn't go) and the Feedback/02 "Send" lead to it. A user who reported a different rate is told the opposite. | [Feedback/03 Thanks 32:747](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-747), [Feedback/02 wireframe 16:109](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-109) · SC-04, SC-05 | High | [EXPERT] | Thanks copy; P12 reactions 33:1600–33:1602 all go to P13 | not measured | One confirmation per answer: "Thanks. We'll check RM 4.1950 against the listed RM 4.1800." / "OK. Your alert keeps watching." Draw hi-fi Feedback/02 (rate input). GAP-04. |
| UT-05 | **"Did you get this rate?" is asked straight after Call or Directions**, before the user can have been to the shop. Answers will skew to "I didn't go" or Skip, and the trust KPI (co-equal guardrail, CMO-05) will be computed on the wrong moment. | [Feedback/01 32:683](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-683), [Alert/05 31:680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-680) · SC-04 | High | [EXPERT] | Prototype P11 → P12 on tap; spec §12 event 16 has `min_after_action` but no rule | not measured | Define the trigger in the spec: ask on the next app open at least 2 h [ASSUMPTION] after Call/Directions, or as an Inbox item "Did you get RM 4.1800 at Jalinan Duta?", and not again for the same alert. Keep the immediate sheet only if the user returns after visiting (test in T7 probe). |
| UT-06 | **I-sell target and preview frames don't exist** (hi-fi or wireframe). The sell side of SC1 ("higher is better", At or above, "you get") cannot be prototyped, so the planned I-sell task can only be narrated. | [Rates/02 I sell wireframe 12:133](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-133) · SC-02 (partial) | High (test readiness) | [EXPERT] | Frame inventory of pages 02–04 | not measured | Draw hi-fi Alert/03 and Alert/04 for I sell (At or above default, "Best now in your shops: RM 4.1650 you get", hint "Higher is better when you sell", preview sentence per UT-03). GAP-01. |
| UT-07 | **Inbox "tie" notice is unexplained and shop-worded.** "2 of your shops sell USD for RM 4.1900" sits in the Inbox with a Best badge, but RM 4.1900 does not meet the user's RM 4.1800 alert, so it is unclear what triggered it. That conflicts with "one alert per crossing / calm alerts" and uses shop-side wording (DM-06). | [Inbox/01 32:798](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-798) · SC-03 | High | [EXPERT] + [SIMULATED] | Inbox item 2 copy and badge. Simulated PP1: likely to ask "did my alert fire at 4.19?" | not measured | Decide what this item is. If it is a tie **hit**, it must meet a saved target and read "You can buy USD for RM 4.1800 at 2 of your shops" with the Hit glyph. If it is an informational notice, drop it from MVP (no event or rule defines it). Note it in the engine rules. |
| UT-08 | **Hit items in the Alerts list don't name the shop** ("Hit 3:00 PM at 1 shop"). SC2 requires the shop on every alert. | [Alerts/01 Saved 30:664](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-664) · SC-01, SC-28 | Medium | [EXPERT] | List item copy | not measured | "Hit 3:00 PM at Jalinan Duta · Masjid India" (or "at 2 shops" with the names in detail). |
| UT-09 | **The alert detail has no manage actions** (Edit, Stop watching, Delete), although IA §5 puts them there, and no edit/delete/undo frames exist. A returning user can't change an alert from the screen they land on. | [Alert/05 Hit 31:680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-680), [IA 6:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=6-2) · SC-21 | Medium | [EXPERT] | Frame content vs IA | not measured | Add a "Manage alert" section (Edit · Stop watching · Delete with Undo toast) to the detail, and draw the Watching-state detail and edit entry. GAP-05. |
| UT-10 | **Inline text actions have 20 px tall drawn targets**: "Try again" 63×20 (system banners), "Turn on in Settings" 126×20, and "Change" (end date) is part of a text string with no target of its own. The spec says banner actions are ≥ 44 px, but the frames don't show a hit area, and in the prototype the whole banner is also a target (nested targets). WCAG 2.5.8 (24×24 minimum). | [Push denied 32:1431](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1431), [Source unreachable 32:1145](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1145), [Alert/04 30:550](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-550) · SC-07–SC-10 | Medium | [EXPERT] | Node sizes read from Figma: I33:1657;26:252 (63×20), I33:1710;26:274 (126×20), text 33:1450 | not measured | Give each action a ≥ 44×44 px hit frame (Tertiary button v2) and annotate it; make the banner itself non-interactive; make "Change" a separate Tertiary button on the end-date row. |
| UT-11 | **The "optional" end date is pre-filled** ("14 Feb 2027 (optional) · Change"). The alert will stop on a date the user never chose. | [Alert/04 30:550](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-550) · SC-01 | Medium | [EXPERT] + [SIMULATED] | Preview row. Simulated PP3: likely to miss the line; on 14 Feb the alert quietly ends | not measured | Default "No end date · Add trip date". If kept, ask "When is your trip?" with the date shown in the sentence ("…until 14 Feb"). Tests DA12. |
| UT-12 | **Claims drift in two lines.** Pre-permission: "We'll tell you **as soon as** one of your 3 shops sells…": with unknown update frequency (A9), alerts held until opening and a 6 h cooldown, this implies immediacy close to the banned "real-time". Thanks: "That helps keep listed rates **honest for everyone**": overstates a private signal that "never changes how shops are ordered" and has no correction process. | [Permission 30:599](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-599), [Thanks 32:747](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-747) | Medium | [EXPERT] | Claims scan (§ claims check below); direction §11.2 | not measured | "We'll tell you when one of your shops lists USD at RM 4.1800 or less." · "Thanks. Answers like yours help us spot listed rates that may be wrong." |
| UT-13 | **"Best" rules differ between system states.** Offline keeps "Best in My shops · tied" on cached rows; Source unreachable removes Best. Both show possibly old numbers. | [Offline 32:1357](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1357), [Source unreachable 32:1145](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1145) · SC-08, SC-09 | Medium | [EXPERT] | Screenshots | not measured | One rule: no Best badge on any value that is not currently confirmed fresh (offline cache, out of date), or keep Best with "as of 3:55 PM" in both. Record in §8.4a. |
| UT-14 | **Creating an alert while alerts are paused is undefined.** On Source unreachable and Parser failure the "Alert" button stays active; the target step's "Best now" and already-met check can't work with hidden numbers. | [Parser failure 32:1253](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253) · SC-07, SC-08 | Medium | [EXPERT] | Screenshot S01/S02 | not measured | Either allow it with a note on the target step ("Rates are hidden right now, so we can't show the best rate. Your alert starts when rates are back.") or disable with the reason. Draw the chosen state. |
| UT-15 | **Two times on Parser failure**: banner "Last read 3:30 PM" vs rows "Rate hidden since 3:45 PM". Users must work out that 3:45 is the failed read. | [Parser failure 32:1253](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253) · SC-07 | Low | [EXPERT] | Screenshot | not measured | Rows: "Rate hidden" only; keep one time in the banner ("Last correct read 3:30 PM"). |
| UT-16 | **A real phone number appears unmasked** on the Shop detail wireframe ("+603 2694 6166"), while spec §11 / DM-10 says wireframe numbers are masked. | [Shop detail 12:219](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-219) · SC-27 | Medium | [EXPERT] | Text layer on 12:219 | not measured | Mask as "+603 •••• 6166 (sample)" like 16:46, before any deck export. |
| UT-17 | **"Save My shops (5)" overlaps the home indicator**, and the disabled rows' "Limit reached" reason is in faded text. | [My shops – Limit 28:522](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-522) · SC-12 | Low | [EXPERT] | Screenshot | not measured | Keep 34 px bottom safe area above the button; keep the reason text at text/secondary (inactive controls are exempt from 1.4.3, but the reason is information). |
| UT-18 | **Step 2 doesn't show all shops, and "3 of 5 shops" is ambiguous.** Only 5 of 10 USD shops are listed with no "show all"; two unticked shops (Wawasan Ilham · Hero Market, Jalinan Duta · Bukit Bintang) list the same RM 4.1900 as the user's best. "3 of 5" reads as "3 of the 5 shown" or "3 of max 5". | [Alert/02 29:508](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-508) · SC-01 | Medium | [EXPERT] | Screenshot; real 17 Dec capture values on the frame | not measured | "3 chosen · up to 5"; add "Show all 10 shops"; consider marking shops not in My shops whose rate equals or beats the user's best. |
| UT-19 | **The Rates header button is labelled "Alert"** (a noun; a screen reader says "Alert, button", and "alert" is also a role word). | [Rates/02 27:231](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-231) | Low | [EXPERT] | Button label | not measured | "Set alert" (accessible name "Set an alert for US dollar"). |
| UT-20 | **The lock-screen notification body is 4 lines.** Collapsed notifications on iOS and Android usually show only about 2 body lines, so "Your number…" and "Confirm with the shop…" will be cut off. | [Notification 31:658](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-658) · SC-04 | Low | [EXPERT] | Frame copy; platform behaviour (not checked on device) | not measured | Front-load: title "You can buy USD for RM 4.1800" · body "Jalinan Duta · Masjid India · listed 11:00 AM. Confirm before you go." Test in T0. |
| UT-21 | **Stale rows still show the rate at full row size**, at the top of the scrolled list, above usable rows. A scanning user may read "RM 4.1900" as current. | [Row states 28:255](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-255) · SC-06 | Medium | [EXPERT] + [SIMULATED] | Screenshot; simulated PP1 scanning for the lowest number | not measured | Group non-usable rows under a divider "Not used for alerts right now" below fresh rows, and show their numbers in text/secondary at a smaller size. |
| UT-22 | **"How it fires" uses jargon** ("Once per crossing of RM 4.1800, then it waits for the rate to move back"). | [Alert/04 30:550](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-550) | Low | [SIMULATED] | Simulated first-time PP3: "crossing" and "move back" unclear without an example | not measured | "We tell you once. We tell you again only if the rate goes back above RM 4.1800 and then drops again, at least 6 h later." Probe in T2. |
| UT-23 | **Screen-reader text isn't specified for the create flow.** Spec §9 defines rate-row sentences and glyphs, but not: side options (must include the hint), the direction toggle ("↓" can be read as "down arrow"), the preview sentence as one unit, the "—" on hidden rows, or announcing the system banner before the rows (4.1.3). | [Alert/01 29:469](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-469), [Alert/03 29:567](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-567), [Parser failure 32:1253](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253) · SC-31 | Medium | [EXPERT] | Spec §9 vs frames | not measured | Add an accessibility annotation layer for P04–P08 and S01–S04 with accessible names, roles, states ("I buy US dollars, you pay ringgit, lower is better, radio button, 1 of 2, selected"), "Rate hidden" for "—", and the banner as a live region read first. |
| UT-24 | **Rate rows don't look tappable and aren't wired to Shop detail**: no chevron; the card edge is border/subtle (1.43:1 on canvas); Shop detail exists only as a wireframe. | [Rates/02 27:231](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-231), [Shop detail 12:219](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-219) · SC-27 | Low | [EXPERT] | Contrast computed (§5); prototype has no row reactions | not measured | Add a chevron or "Details" affordance to the Rate row and a hi-fi Shop detail. |
| UT-25 | **There is no path to create an alert from Alerts "+ New"** without a currency: step 1's header assumes "New alert · USD". | [Alerts/01 30:664](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-664), [Alert/01 29:469](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-469) · SC-26 | Medium | [EXPERT] | Flow 3 entry points vs frames | not measured | Add a step 0 "Which currency?" (reuse Rates/01) when entering from Alerts, or have "+ New" open the currency picker first. GAP-06. |
| UT-26 | **The invalid-target error exists only as a component**; the suggested-fix copy "Did you mean RM 4.18?" doesn't fit every case (e.g. "418", "4.18555"). | [Text field Error 23:188](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-188) · SC-16 | Low | [EXPERT] | Component vs screens | not measured | Draw Alert/03 Error with case-specific copy (out of range → "Did you mean RM 4.18?"; too many decimals → "Up to 4 decimals, e.g. 4.1855"). GAP-07. |

Count: 0 Critical · 7 High (UT-01–UT-07) · 12 Medium (UT-08–UT-14, UT-16, UT-18, UT-21, UT-23, UT-25) · 7 Low (UT-15, UT-17, UT-19, UT-20, UT-22, UT-24, UT-26).

### Design gaps (frames needed by scenarios; not drawn by the Tester)
| Gap | Needed for | Related issue |
|---|---|---|
| GAP-01 I-sell Alert/03 Target + Alert/04 Preview (hi-fi) | SC-02 (P1) | UT-06, UT-03 |
| GAP-02 Back between create steps (hi-fi) | SC-17 (P1) | UT-01 |
| GAP-03 Tie alert detail (2 shops hit) | SC-29 | UT-07 |
| GAP-04 Answer-specific confirmation + hi-fi Feedback/02 | SC-05 | UT-04 |
| GAP-05 Alert manage: Watching detail, Edit, Stop watching, Delete + Undo | SC-21 | UT-09 |
| GAP-06 Currency step when creating from Alerts "+ New" | SC-26 | UT-25 |
| GAP-07 Alert/03 invalid-target error screen | SC-16 | UT-26 |
| GAP-08 Ended alert → copy for next trip | SC-22 | — |
| GAP-09 Held alert detail | SC-19 | — |
| (minor) Return from OS Settings with push now on | SC-11 | — |

## 4. Comprehension & friction points

**Real participant feedback:** none. **Observed behaviour:** none.

**Expert, cognitive walkthrough of SC1 tasks, first-time PP3 user [EXPERT]** (four questions per step: will they try the right action, see the control, link it to the goal, and see progress?)
| Step | Right goal? | Control visible? | Linked to goal? | Feedback? | Note |
|---|---|---|---|---|---|
| Welcome → Get started | Yes | Yes | Yes | Yes | Promise line clear; concept label visible |
| How it works → Continue | Yes | Yes | Yes | Yes | — |
| Rates home → "Alert" | Likely | Yes (top right) | Partly ("Alert" noun) | Yes | UT-19 |
| Side | **At risk** | Yes | Yes, if read | Next already enabled | UT-02 |
| Shops | Yes | Yes | Partly | "3 of 5" ambiguous | UT-18 |
| Target & direction | Yes | Yes | Yes: "Best now" plus the better/worse hint are strong | Yes | Strength |
| Preview | Yes | Yes | **At risk**: shop-side verb | Yes | UT-03, UT-11, UT-22 |
| Pre-permission | Yes | Yes | Yes | OS prompt next is announced | UT-12 |
| Recover from a wrong side | — | **No Back** | — | — | UT-01 |

**Simulated walkthrough [SIMULATED], for preparation only.** Persona: PP3 Trip Planner (proto-persona, [ASSUMPTION]), first use, one-handed on the LRT, task "buy USD for RM 4.18 or less"; then the same persona back from the trip with leftover USD.
- *A first-time user would likely* go through onboarding quickly; the welcome notification preview makes the value clear.
- On the Side step, *would likely* press Next on the pre-selected "I buy" for the buying task (correct by luck). In the selling task they *would likely* do the same and get the wrong side, then notice only at the preview, if at all, because the preview says "shops sells" rather than "I sell" (UT-02, UT-03). With no Back, the likely recovery is Close and restart, or giving up (UT-01).
- On the Target step, the "Best now RM 4.1900" card and the green hint *would likely* stop a direction error for the buying task. Whether that holds for selling is unknown (no frames, GAP-01).
- At the preview, the end date *would likely* go unnoticed (UT-11).
- On the notification and alert detail, the customer-side headline *would likely* be understood. Asked "Did you get this rate?" seconds after tapping Call, the persona *would likely* tap Skip or "I didn't go" (UT-05).
These are predictions to test in T2, T3 and T7, not results.

**Assumptions still open:** DA1–DA16 all remain [ASSUMPTION]; none can be closed without real sessions (DA4 and DA16 need real traffic).

## 5. Accessibility findings (WCAG 2.2 AA, expert spot check)

Contrast samples (computed from token hex values with the WCAG formula) [EXPERT]:
| Pair | Where | Ratio | Result |
|---|---|---|---|
| text/secondary #5E5045 on bg/sunken #F3ECE2 | Unselected side label and hint (12 px) | 6.61:1 | Pass 1.4.3 |
| text/secondary #5E5045 on surface #FFFFFF | Meta lines, captions | 7.75:1 | Pass |
| status/stale fg #7A4F00 on #FCEFD3 | "Try again", Out of date banner | 6.25:1 | Pass |
| status/error fg #A3321F on #FBE4DF | Push off / Parser banner link | 5.69:1 | Pass |
| status/fresh fg #1F6B45 on #E3F1E8 | Fresh / Hit badge (12 px) | 5.55:1 | Pass |
| text/primary #2B211A on accent #E9A23B | Best in My shops badge | 7.26:1 | Pass |
| brand/primary #6B3E1F on #FFFFFF | Not now, Skip, Secondary buttons | 9.0:1 | Pass |
| status/neutral fg #3D4A57 on #E8ECF0 | Closed, Not listed, Ended | 7.64:1 | Pass |
| brand/primary #6B3E1F border vs sunken track | Selected side/direction segment | 7.67:1 | Pass 1.4.11 |
| border/strong #8A7A68 on #FFFFFF | Control borders, checkbox | 4.15:1 | Pass 1.4.11 |
| border/subtle #DCCFBF on canvas #FBF7F1 / white | Tappable cards | 1.43:1 / 1.53:1 | OK only where another cue exists (chevron, checkbox); see UT-24 |
| accent #E9A23B bar on white | Best-row left edge | 2.17:1 | Decorative; meaning carried by the badge text. Pass 1.4.1 |

| ID | Issue | WCAG criterion | Severity | Recommendation |
|---|---|---|---|---|
| UT-10 | Text actions drawn 20 px tall; "Change" has no own target; nested banner target | 2.5.8 Target size (minimum) | Medium | ≥ 44×44 hit frames; banner non-interactive |
| UT-23 | Screen-reader names/roles/states not specified for create steps, direction arrows, "—" hidden rate, banner order | 4.1.2 Name, role, value; 1.3.1; 4.1.3 Status messages | Medium | Annotation layer; banner live region read first |
| UT-19 | "Alert" button label ambiguous | 2.4.6 Headings and labels; 2.5.3 Label in name | Low | "Set alert" |
| UT-17 | Disabled-row reason text faded | 1.4.3 (inactive exempt), best practice | Low | Keep reason readable |
| UT-24 | Rate rows look non-interactive | 1.4.11 / affordance | Low | Chevron |
| — | **Colour alone (1.4.1): pass.** Every state seen has a word and a glyph; side and direction selected states use a check, a 2 px border and weight; direction uses arrows plus words. | 1.4.1 | Pass | Keep |
| — | **Focus (2.4.7, 2.4.11): not checkable in the prototype.** Focus variants exist on components (21:15) but no screen shows focus order. Toast on 30:664 overlaps the last list card: it must never cover a focused item (spec §9 says so; verify in build). | 2.4.7, 2.4.11 | Not tested | Verify in build (SC-33) |
| — | **200% text (1.4.4): board 33:2560 checked at board level only;** the full create flow at 200% isn't drawn. | 1.4.4, 1.4.10 | Partially checked | Test A2 in build |
| — | **Targets elsewhere: pass.** Buttons 48 px; feedback answers 48 px; segments ≥ 74 px tall; Close 44 px. | 2.5.8 | Pass | Keep |

Screen-reader and keyboard/switch scenarios (SC-31, SC-33) **cannot be run in a Figma prototype**; they need a coded build and, ideally, real assistive-technology users.

## 6. A/B results
**Not run.** No traffic exists (D8). The ready-to-run plan (push timing, B default vs A at end of onboarding; primary metric: installs with a first alert created **and** push granted within 7 days; n ≈ 1,095 per arm under [ASSUMPTION] inputs) is in `test-plan.md` §8.

## 7. Positive findings (keep these) [EXPERT]
- The side step explains each choice in customer words with a concrete example ("before a trip" / "back with leftover dollars") and "lower / higher is better".
- The Target step shows "Best now in your 3 shops" with names and times, and a computed hint ("RM 0.0100 better than the best now, so we wait for it to drop"). This is the strongest error-prevention element in the flow.
- One consistent state vocabulary (Fresh, Stale, Out of date, No current rate, Not listed now, Closed, Rate hidden), each with word + glyph; ★ only for Best.
- Parser failure hides numbers rather than showing possibly wrong ones; the banner explains why and what happens next.
- The real 17 Dec tie is shown honestly ("Best in My shops · tied") rather than picking one shop arbitrarily.
- Disclosure "Listed rate. Confirm with the shop before you go." on Welcome, How it works, Rates, preview, permission, notification, alert detail and feedback; the concept label on every rate list.
- Call to confirm is the primary action on the alert, with no location permission requested.
- Inbox as the push fallback, stated on the permission sheet before the OS prompt.
- One-tap feedback answers, 48 px each, with a privacy line.

### Claims-standard check (direction §11.2) [EXPERT]
Scan of all 481 text layers in hi-fi section 27-149 for: live, real-time, best rate, guaranteed, only, first, banks, 38, instant, "as soon as", "!", "all money changers", "honest".
- **Banned claims: none found.** Matches for "only"/"first" are factual, not superiority claims ("Lowest first", "Only 2 shops list this currency", "listed by rate only"). No exclamation marks.
- **Drift:** "as soon as" (30:599) and "honest for everyone" (32:747), see UT-12.
- **Required lines:** "Listed rate. Confirm…" present on 9 hi-fi frames; missing on the system-state rate lists S01–S03 and the scrolled All-listed view (28:255) (Low; add to the banner or the list caption). "Not affiliated…" present on How it works (hi-fi) and About (wireframe 17:230); no hi-fi About yet. Concept label present on all rate lists and hero frames. No shop logos. Real phone number unmasked on 12:219 (UT-16).

## 8. Re-test status *(iterations)*
Round 1: no re-test yet. When the Designer answers UT-01…UT-26 in the design-spec Revision Log, each will be re-checked here and labelled "expert re-check" (or "real re-test" once sessions exist).

**Round 2 (2026-12-21): expert re-check of design-spec v3 done. See §12 for every UT and GAP status.** No real re-test has happened.

## 9. Recommendations, prioritised
| Priority | Recommendation | Issue IDs | Owner |
|---|---|---|---|
| 1 | Add Back on create steps; remove the side default; customer-side preview sentence | UT-01, UT-02, UT-03 | Designer |
| 2 | Draw the I-sell target and preview | UT-06 (GAP-01) | Designer |
| 3 | Fix the feedback loop: answer-specific confirmation, deferred trigger | UT-04, UT-05 (GAP-04) | Designer; DM to confirm the trigger rule |
| 4 | Decide and specify the Inbox tie notice | UT-07 | Designer → DM (engine rule) |
| 5 | Target sizes and screen-reader annotations | UT-10, UT-23 | Designer |
| 6 | Claims copy and the unmasked phone number | UT-12, UT-16 | Designer (CMO visibility at G5) |
| 7 | State-rule consistency and creation-while-paused | UT-13, UT-14, UT-21 | Designer |
| 8 | Remaining Medium/Low items and gaps GAP-03, 05–09 | UT-08, 09, 11, 15, 17–20, 22, 24–26 | Designer |
| 9 | Run real sessions (test-plan §6) | H1–H15 | User |

## 10. Limitations
- **No real users.** Every finding is expert judgement or simulation; severity reflects the expected impact, not observed frequency. Real sessions may re-rank them.
- **One reviewer.** A single expert reviewer finds only part of the heuristic issues; a second independent reviewer (design-manager agent at G3) is advised.
- **Prototype fidelity.** Text fields, toggles and checkboxes aren't interactive in Figma; several frames are wireframe-level; the OS permission dialog isn't drawn. Screen-reader, keyboard/switch, 200% text and reduced-motion behaviour cannot be verified without a build.
- **Sample data.** Rates are from one capture (17 Dec 2026); ties and coverage may differ in real use. Notification truncation (UT-20) is based on typical platform behaviour, not checked on a device.
- **Simulation bias.** The simulated persona is an [ASSUMPTION] proto-persona written by the team, so it tends to confirm the team's own expectations.

## 11. Needs from user
1. **Approve recruiting real participants** (direction §9): 5 PP3 Trip Planners, then 3 PP1 Personal Watchers, plus 1–2 screen-reader or large-text users, using the screener in `test-plan.md` §3. Decide the incentive, consent form and recording retention.
2. **Run the sessions** with the script in `test-plan.md` §6 (60 min each) on the `05 Test Scenarios` flows, after the Designer fills GAP-01 and GAP-02. Put notes or transcripts in `04-testing/raw-data/` as `P01-YYYY-MM-DD-pp3.md` plus the task sheet CSV, then say "analyse the test sessions".
3. **A/B test:** only after a real release on a permitted data source (A8). Provide the event export as `raw-data/ab-push-timing-YYYY-MM-DD.csv`.
4. **Accessibility sessions** need a coded build; tell the team when one exists.

## 12. Round 2 re-check (expert re-check of design-spec v3 / iteration 1)

> ## **No real participant data. Findings are [EXPERT] / [SIMULATED] and are not user validation.**
> `04-testing/raw-data/` is still empty. Every status below comes from an **expert re-check** by the Tester. Nobody re-tested the design with real users.

- **Date:** 2026-12-21 · **Design version checked:** `fx-rate-alert-v3-G3` (2435280369900047888), section [42:1358](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1358), annotation board [44:2680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2680), prototype `04 Prototype` (V01 [44:3460](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3460), I sell [44:4112](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4112), Inbox [44:4102](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4102), System [44:4229](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4229)).
- **Method [EXPERT]:** I screenshotted and read every v3 frame named in spec §6.3 and its Revision Log rows. I read layer text and sizes where copy or targets were in question, read the reactions of every v3 prototype frame, and walked each flow again on its new `05 Test Scenarios` copy. Contrast was not recomputed, because v3 uses the same tokens as round 1.
- **Scenario prototypes:** the round-1 flows are kept unchanged in section **"Round 1 (archived)"** [46:1900](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-1900), with flow names prefixed `[R1 archived]`. New section **"Round 2"** [46:1967](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-1967) holds 5 flows built from duplicates of the v3 prototype frames (originals untouched), with reactions re-linked inside each flow: SC-01 r2 [46:2634](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-2634) · SC-02 r2 [46:3663](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-3663) · SC-04/05/21 r2 [46:4232](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-4232) · SC-10 Inbox r2 [46:5136](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-5136) · SC-07/08/09/10b r2 [46:5722](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=46-5722). Figma version `fx-rate-alert-v3-test-scenarios-r2` (2435273601046914798).

### 12.1 Status of every round-1 item
| ID | R1 severity | Designer response (spec §13) | Round-2 status | Checked how | Frames (v3) | Re-check note |
|---|---|---|---|---|---|---|
| UT-01 | High | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1397](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1397), [42:1420](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1420), [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1481](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1481), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | Back (44 px, keeps answers) on steps 2–4 in both branches; "Change buy or sell" and the Shops row jump to their step; Close asks "Leave without saving?" with Keep editing first. Wired in SC-01 r2. Residual: the target number has no jump link from the preview (Back works); not logged. |
| UT-02 | High | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1359](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1359), [42:1378](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1378), [42:1579](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1579) | Nothing pre-selected; Next disabled with the reason in text and linked for screen readers (44:2680). |
| UT-03 | High | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647), [42:1530](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1530) | Customer-side sentence on both previews and the permission sheet; shop label is the secondary line. |
| UT-04 | High | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960), [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000), [42:2040](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2040), [42:1917](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1917) | One confirmation per answer, each restating what the user said; hi-fi rate input. New copy on the "different" confirmation is logged as UT-28. |
| UT-05 | High | Fixed (DM decision) | **Partially resolved** (residual **High**) | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1874](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1874), [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864), [44:2703](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2703) | No longer asked inside the alert detail straight after Call. But note 44:2703 triggers it on "the next time the user opens Tukar after a Call/Directions tap" with no minimum gap. Coming back to the app from the phone call or the maps app (very likely: Call first, then Directions) counts as an app open, so the question can still appear within a minute of calling, which is the round-1 failure. The frame shows a 3 h gap, but the rule does not require one. Recommendation: ask only when at least 2 h [ASSUMPTION] have passed since the tap, and never on the return from the hand-off; otherwise put it in the Inbox. DM to confirm. |
| UT-06 | High | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598), [42:1621](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1621), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647), [44:4112](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4112) | Hi-fi I-sell Shops, Target (At or above, "Higher is better when you sell") and Preview; SC-02 is now fully clickable (SC-02 r2). Consistency points logged as UT-30. |
| UT-07 | High | Fixed (DM decision) | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864), [42:1789](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1789) | Tie notice removed from the Inbox; a tie now appears only inside a hit detail and names both shops. |
| UT-08 | Medium | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | Hit item names the shop. Not carried to the Push denied frame (UT-29). |
| UT-09 | Medium | Partially fixed | Partially resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1758](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1758), [42:1820](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1820), [43:2660](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=43-2660), [42:1851](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1851) | Manage sheet, Watching detail, Undo toast are good. Still missing: an Edit mode of the create steps. Edit now opens a screen titled "New alert · Step 4 of 4" (prototype V11m → V07), so a user could think they are creating a duplicate. |
| UT-10 | Medium | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172), [42:2191](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2191), [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446) | Banner actions are separate 48 px buttons; banners are not interactive; "Add trip date" is its own 48 px button. |
| UT-11 | Medium | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | "None set" + "Add trip date"; list shows "no end date". Not carried to the Push denied frame (UT-29). |
| UT-12 | Medium | Fixed | Resolved · **new issue introduced** (UT-28) | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1530](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1530), [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960), [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000) | "as soon as" and "honest for everyone" are gone. The replacement on Thanks – different adds a new process claim (UT-28). |
| UT-13 | Medium | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) | No Best badge on any value that is not confirmed fresh; Offline rows read "Out of date · as of 3:55 PM". |
| UT-14 | Medium | Fixed | Resolved (pending DM confirmation, spec §14 Q2) | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) | Set alert disabled; the reason is in the banner and in the accessible name. |
| UT-15 | Low | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153) | One time only ("Last correct read 3:30 PM"); rows say "Rate hidden". |
| UT-16 | Medium | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [12:242](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-242) | Layer text read: "Call to confirm · +603 •••• 6166 (sample)". |
| UT-17 | Low | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2114](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2114) | Save clears the home indicator; the reason text is readable and the row has no reduced opacity. |
| UT-18 | Medium | Partially fixed | Partially resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1397](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1397), [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598) | "3 chosen · up to 5" and "Show all 10 shops" are clear. The expanded 10-shop state is not drawn, so the "Show all" task can't be prototyped. I-sell inconsistency: UT-30. |
| UT-19 | Low | Fixed | Resolved · **new issue introduced** (UT-27) | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2080](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2080) | "Set alert" with accessible name. The wider button now covers the currency chevron next to the title (UT-27). |
| UT-20 | Low | Fixed | Resolved (design); device check pending | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1741](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1741) | Title + 2-line body, front-loaded. Real truncation still needs a device (T0). |
| UT-21 | Medium | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:2099](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2099) | Divider "Not used for alerts right now"; stale and closed numbers are smaller and in text/secondary. |
| UT-22 | Low | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | Plain "Once. Again only if…" on both previews. "Crossed" remains on Held items (UT-32). |
| UT-23 | Medium | Fixed (spec) | Resolved (spec); AT verification needs a build | Expert re-check (frame screenshots, layer text, prototype reactions) | [44:2680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2680) | Names, roles, states, focus order, live regions, "—" read as "Rate hidden", arrows hidden. Complete for P04–P08, sheets and S01–S04. Cannot be verified with VoiceOver/TalkBack in Figma (SC-31, SC-33). |
| UT-24 | Low | Not fixed | Not resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [12:219](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-219), [42:2080](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2080) | Waiting on DM approval of the Rate row chevron (spec §14 Q1); Shop detail is still a wireframe. |
| UT-25 | Medium | Fixed | Resolved (not wired) | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1708](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1708) | Currency step exists and reuses Rates/01. Not wired (tab bar not wired), so SC-26 can be checked as a frame only. Back pattern differs (UT-31). |
| UT-26 | Low | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1682](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1682), [44:2702](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2702) | Error state with per-case copy; Next disabled with "Fix your number to continue." |
| GAP-01 | — | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1621](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1621), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | See UT-06. |
| GAP-02 | — | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [44:3570](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3570), [44:3597](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3597), [44:3626](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3626) | Back wired in both branches; checked in SC-01 r2 and SC-02 r2. |
| GAP-03 | — | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1789](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1789) | Tie detail drawn. The "pick a shop" chooser behind Call/Directions is not drawn (GAP-10). |
| GAP-04 | — | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1917](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1917), [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960), [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000), [42:2040](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2040) | See UT-04. Trigger timing is under UT-05. |
| GAP-05 | — | Partially fixed | Partially resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1820](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1820), [43:2660](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=43-2660), [42:1851](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1851) | See UT-09 (no Edit mode). |
| GAP-06 | — | Fixed | Resolved (not wired) | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1708](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1708) | See UT-25. |
| GAP-07 | — | Fixed | Resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1682](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1682) | See UT-26. |
| GAP-08 | — | Not fixed (deferred) | Not resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | Ended → copy for next trip is not drawn; SC-22 is still blocked. |
| GAP-09 | — | Not fixed (deferred) | Not resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864) | Held detail not drawn; SC-19 is still blocked. |
| GAP (minor, SC-11) | — | Not fixed (deferred) | Not resolved | Expert re-check (frame screenshots, layer text, prototype reactions) | — | Return from OS Settings with push on is not drawn. |

**Totals, UT-01…UT-26:** 22 Resolved (2 of them introduced a new issue: UT-19 → UT-27, UT-12 → UT-28) · 3 Partially resolved (UT-05, UT-09, UT-18) · 1 Not resolved (UT-24). **High items:** 6 of 7 Resolved; **UT-05 is Partially resolved with a residual High risk.**
**Gaps GAP-01…GAP-09:** 6 Resolved (GAP-01, 02, 03, 04, 06, 07) · 1 Partially resolved (GAP-05) · 2 Not resolved (GAP-08, GAP-09). The minor SC-11 gap is still open. 1 new gap (GAP-10).

### 12.2 New issues (round 2) [EXPERT]
| ID | Finding | Scenario / screen (Figma link) | Severity | Evidence label | Evidence | Frequency | Recommendation |
|---|---|---|---|---|---|---|---|
| UT-27 | **The currency chevron next to the Rates title sits under the wider "Set alert" button.** The title row's chevron (42:2087, x 244–264 in the frame) overlaps the 137 px button (x 237–374), so only a stray "·"-like mark shows after "US dollar · USD", and two targets overlap. This was introduced by the UT-19 fix and repeats on the system-state frames. | [42:2080](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2080), [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) · SC-01, SC-07–SC-09 | Medium | [EXPERT] | Node positions read from Figma; screenshots | not measured | Give the title row a fixed gap to the button, or wrap the title. If the chevron is the currency switch, make it a ≥ 44 px target that doesn't overlap the button (WCAG 2.5.8). Check the BM 200% board as well. |
| UT-28 | **A new claim on Thanks – rate was different:** "Thanks, we'll check it… We'll check it against the next reads from klmoneychanger.com." This promises a check that no process or owner yet does (Designer flagged this as [ASSUMPTION], spec §14 Q3). If nothing visibly happens, it erodes the trust the loop is meant to build. | [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000) · SC-05 | Medium | [EXPERT] | Frame copy; spec §11, §14 Q3 | not measured | Until a review process has an owner, use "Thanks for telling us. Answers like yours help us spot listed rates that may be wrong." and the title "Thanks for telling us". Include it in the CMO claims check at G5. |
| UT-29 | **Fixes not carried over to System/Push denied – Alerts:** the Watching item still says "until 14 Feb" (UT-11) and the Hit item "Hit 3:00 PM at 1 shop" (UT-08). | [42:2191](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2191) · SC-10 | Low | [EXPERT] | Screenshot | not measured | Use the same list items as Alerts/01 – Saved v3 (42:1728). |
| UT-30 | **The I-sell Shops step is inconsistent with the I-buy fix.** The caption says "My shops are ticked", yet KL Remit · Lot 10 (one of the user's 3 shops on the I-buy step) is unticked. Jalinan Duta · Bukit Bintang equals the best "You get" RM 4.1650 but isn't marked "same as your best, not in My shops" as the I-buy step does. | [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598), [42:1397](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1397) · SC-02 | Low | [EXPERT] | Screenshots, real 17 Dec We Buy values | not measured | Tick all My shops by default on both sides, or explain why one isn't ticked (e.g. "doesn't buy USD"). Apply the "same as your best" mark on the sell side too. |
| UT-31 | **The Alert/00 currency step uses a different back pattern:** a bare chevron with no "Back" label, beside a 2-line title, with no step indicator or Close, unlike the UT-01 pattern on steps 2–4. | [42:1708](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1708) · SC-26 | Low | [EXPERT] | Screenshot | not measured | Reuse the create header ("Back" + "New alert · Step 0" or no step count + Close). |
| UT-32 | **The "crossing" jargon survives on Held items:** "Crossed at 11:10 PM · held until shops open" (Alerts list) and "Crossed 11:10 PM" (Inbox). UT-22 removed it from the preview only. | [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728), [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864) · SC-19 | Low | [SIMULATED] | Simulated first-time PP3 would likely not link "crossed" to "hit your number" | not measured | "Hit your number at 11:10 PM. We'll tell you at 10:00 AM when shops open, if it still holds." |
| UT-33 | **Prototype fidelity: one "Leave without saving?" sheet serves both branches.** In the I-sell flow, Close shows the I-buy preview behind the sheet, the sheet says "I buy USD · 3 shops · RM 4.1800", and Keep editing returns to the I-buy preview. A participant who tries Close in SC-02 sees the wrong alert, which would contaminate SC-17/SC-18 observations. | [42:1481](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1481), [44:4187](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4187) · SC-02, SC-18 | Low (test readiness) | [EXPERT] | Prototype reactions 44:4131/4158/4187 → 44:3668 | not measured | Add an I-sell variant of the sheet (over 42:1647, with the I-sell summary) and wire Close on V05s–V07s to it. In SC-02 r2, Keep editing is unlinked until then. |

New gap: **GAP-10:** the "pick a shop" chooser behind "Call to confirm · pick a shop" / "Directions · pick a shop" on the tie detail (42:1789) is not drawn, so SC-29 stops at the detail. Low.

**New issue counts:** 0 Critical · 0 High · 2 Medium (UT-27, UT-28) · 5 Low (UT-29–UT-33) · 1 gap (GAP-10).

### 12.3 Simulated walkthrough, round 2 [SIMULATED], for preparation only
Same proto-persona as round 1 (PP3 Trip Planner, [ASSUMPTION]). These are predictions, not results.
- *A first-time user would likely* stop on the Side step because Next is disabled and the reason is visible. That removes the "correct by luck" path from round 1. Reading two long options on the LRT may add time; time it in T2.
- In the selling task, the I-sell Target hint ("Higher is better when you sell… we wait for it to rise") and the customer-side preview sentence *would likely* catch a wrong side before saving, and Back now lets them fix it without restarting.
- After tapping Call and coming back to the app to tap Directions, the persona *would likely* get "Did you get this rate?" at once and tap Skip (UT-05 residual).
- At the tie detail, "pick a shop" *would likely* raise "which one is closer?". That cannot be tried until GAP-10 is drawn.

### 12.4 Scenario coverage after round 2
Real-tested = 0 for every scenario (no participants yet). "Prototyped r2" = a clickable flow on v3 frames in the Round 2 section. "Expert-checked r2" = re-checked against v3 frames in this round.

| Scenario | Priority | Planned | Prototyped r2 (v3) | Expert-checked r2 | Real-tested |
|---|---|---|---|---|---|
| SC-01 First-time I-buy alert + push | P1 | Yes | **Yes** (SC-01 r2) | Yes | 0 |
| SC-02 Returning I-sell alert | P1 | Yes | **Yes, full** (SC-02 r2; was partial) | Yes | 0 |
| SC-03 Tie in My shops | P1 | Yes | No (r1 flow archived; tie notice removed by design) | Yes (Rates 42:2080, tie detail 42:1789) | 0 |
| SC-04 Alert fires → Call → Yes | P1 | Yes | **Yes** (SC-04/05/21 r2) | Yes | 0 |
| SC-05 Rate was different | P2 | Yes | **Yes**, now all hi-fi | Yes | 0 |
| SC-06 Row states ignored | P1 | Yes | No (r1 flow on v2 frames) | Yes (42:2099) | 0 |
| SC-07 Parser failure | P1 | Yes | **Yes** (system r2) | Yes | 0 |
| SC-08 Source unreachable | P2 | Yes | **Yes** (system r2) | Yes | 0 |
| SC-09 Offline | P2 | Yes | **Yes** (system r2) | Yes | 0 |
| SC-10 Push denied → Inbox | P1 | Yes | **Partial**: Inbox r2 + Push denied in system r2; the "Not now" link at first save is not wired in r2 | Yes | 0 |
| SC-11 Re-enable push | P3 | Yes | No (gap) | — | 0 |
| SC-12 My shops limit | P2 | Yes | No (r1 flow on v2 frames) | Yes (42:2114) | 0 |
| SC-13 Target already met | P2 | Yes | No (r1, wireframe frame) | No change in v3 | 0 |
| SC-14 "Getting worse" alert | P2 | Yes | No (wireframe 15:30) | No change | 0 |
| SC-15 No shop ticked | P3 | Yes | No (wireframe 14:190) | No change | 0 |
| SC-16 Invalid target | P2 | Yes | No (frame only) | Yes (42:1682; gap closed) | 0 |
| SC-17 Wrong side → Back | P1 | Yes | **Yes**, inside SC-01 r2 and SC-02 r2 | Yes (gap closed) | 0 |
| SC-18 Abandon with Close | P3 | Yes | **Yes**, inside SC-01 r2 (Leave sheet) | Yes (UT-33 in the I-sell branch) | 0 |
| SC-19 Held alert | P2 | Yes | No (GAP-09) | Partly (list/Inbox items; UT-32) | 0 |
| SC-20 Alert delayed | P2 | Yes | No (wireframe 16:46) | No change | 0 |
| SC-21 Manage: edit / stop / delete + undo | P2 | Yes | **Partial** (stop, delete + undo in SC-04/05/21 r2; Edit not wired) | Yes | 0 |
| SC-22 Ended → copy | P3 | Yes | No (GAP-08) | — | 0 |
| SC-23 Few shops (THB) | P2 | Yes | No (wireframe) | No change | 0 |
| SC-24 Empty currency | P3 | Yes | No (wireframe) | No change | 0 |
| SC-25 Loading | P3 | Yes | No (wireframe) | No change | 0 |
| SC-26 Create from Alerts "+ New" | P2 | Yes | No (frame drawn, not wired) | Yes (42:1708; UT-31) | 0 |
| SC-27 Shop detail | P3 | Yes | No (wireframe; UT-24) | No change | 0 |
| SC-28 Returning, no hits | P3 | Yes | No | Partly (Watching detail 42:1820) | 0 |
| SC-29 Tie alert fires | P2 | Yes | No (detail drawn; chooser GAP-10) | Yes (42:1789) | 0 |
| SC-30 Trust: About / Privacy | P3 | Yes | No (S05 stand-in only) | No change | 0 |
| SC-31 Screen reader | P1 | Yes | n/a (needs a build) | Yes, spec level (44:2680) | 0 |
| SC-32 200% text | P1 | Yes | n/a | No change (board 33:2560 not updated for v3; UT-27 may worsen at 200%) | 0 |
| SC-33 Keyboard / switch | P2 | Yes | n/a (needs a build) | Yes, spec level (focus order 44:2680) | 0 |
| SC-34 Colour-blind / greyscale | P2 | Yes | n/a | Yes (v3 states keep word + glyph) | 0 |
| SC-35 Reduced motion | P3 | Yes | n/a (build) | — | 0 |
| SC-36 Bahasa Malaysia | P3 | Yes | n/a | No change | 0 |

**Summary:** 36 planned · **11 prototyped on v3** (SC-01, 02, 04, 05, 07, 08, 09, 17, 18 fully; SC-10 and SC-21 partly), in 5 flows. 4 more stay clickable on archived v2 frames (SC-03, 06, 12, 13) · **22 expert-checked in round 2** · **0 real-tested.**

### 12.5 Items for the Designer (iteration 2)
1. UT-05 residual (High): agree the minimum gap with the DM and write it into note 44:2703 and spec §12 event 16.
2. UT-27, UT-28 (Medium).
3. UT-09 / GAP-05 Edit mode; UT-18 expanded shop list; UT-33 I-sell Leave sheet. These are needed for clean SC-02/SC-21 sessions.
4. UT-29–UT-32 copy and consistency; GAP-08, GAP-09, GAP-10, SC-11; UT-24 after the DS decision.

### 12.6 Still needs real participants
Every hypothesis H1–H15 and every task metric. In particular: whether removing the side default adds hesitation (T2), whether I-sell users pick At or above unaided (T3), whether people understand the plain-sentence preview, the timing and answer mix of the feedback question (T7, DA17), and notification truncation on a real device (T0). Screen-reader, keyboard and 200% scenarios (SC-31–SC-33) need a coded build. Recruitment and sessions follow §11 above and `test-plan.md` §3 and §6.

## 12.7 Round 3 (v4/v5): checks done by the Design Manager, not the Tester

> Numbered 12.7 because §12.5 and §12.6 already exist in round 2. This section answers HoD S-05 (`05-reviews/g4-head-of-digital-01.md`) and DM-22 (`05-reviews/review-04.md` §7).
> ## **No real participant data. No Tester round 3 was run on v4/v5. Every status below is [EXPERT], not user validation.**
> `04-testing/raw-data/` is still empty. The rows below come from the design-manager agent's G3 spot-check (review-04 §3, §6), from the main session's DM-22 light check (review-04, "Update 2026-12-21"), and from the Tester's own screenshot check of 2026-12-21 (last two rows). Designs checked: `fx-rate-alert-v4-G3` and `fx-rate-alert-v5-G4`.

| Item | Status as reported in review-04 | Checked by | How checked | Source / frames |
|---|---|---|---|---|
| UT-05 (residual High) | Fixed. Note, spec §4/§12 event 16, DA17, V11c and Inbox copy agree; V11c → "2 h later" → V12 wired | Design Manager (design-manager agent, G3) | DM spot-check at G3 [EXPERT], in full | review-04 §3.1; 44:2703, 44:3888, 44:3895 |
| UT-24 | Chevron on every v4 row; Shop detail still a wireframe (remainder moved to DM-20) | Design Manager (G3) | DM spot-check at G3 [EXPERT], sampled | review-04 §3.3, §6, DM-20; 47:4151, 12:219 |
| UT-27 | Resolved: title and "Set alert" on separate rows, no overlap; residual chevron outside trigger bounds → DM-18 | Design Manager (G3) | DM spot-check at G3 [EXPERT], in full (metadata) | review-04 §3.3, §6; 47:4151, 47:4156 |
| UT-28 | Copy as logged; footer wording follow-up → DM-19 | Design Manager (G3) | DM spot-check at G3 [EXPERT], sampled | review-04 §3.3, §6 |
| UT-29 | Copy as logged | Design Manager (G3) | DM spot-check at G3 [EXPERT], sampled | review-04 §3.3 |
| UT-30 | Correction confirmed against the 17 Dec capture (We Buy 4.1650 / 4.1500) | Design Manager (G3) | DM spot-check at G3 [EXPERT], sample data checked against `02-research/sources/klmc-raw/compare-rates_n_USD.txt` | review-04 §3.2 |
| UT-31 | Copy/pattern as logged | Design Manager (G3) | DM spot-check at G3 [EXPERT], sampled | review-04 §3.3 |
| UT-32 | Copy as logged | Design Manager (G3) | DM spot-check at G3 [EXPERT], sampled | review-04 §3.3 |
| UT-33 | Resolved: Close on V05s/V06s/V07s → V07sx; Keep editing → V07s; Leave → V03; I-sell summary shown | Design Manager (G3) | DM spot-check at G3 [EXPERT], in full (prototype reactions) | review-04 §3.3; 48:6376 |
| UT-09 / GAP-05 | Edit mode accepted at preview level for G3 (one annotated frame); full Edit steps only if SC-21 editing is scripted | Design Manager (G3) | DM spot-check at G3 [EXPERT], sampled; DM decision §9 Q2 | review-04 §1, §9 Q2; 48:6432 |
| DM-15 hero rebuild | Closed: v5 heroes use the customer-side preview, masked names, concept label, claims line | Design Manager (main session) | DM-22 light check [EXPERT], one screenshot of 49:4334 | review-04 "Update 2026-12-21" |
| DM-16 UT-05 rule (last tap, silent Inbox, expiry, server settings) | Reported Fixed by the Designer | — | Accepted on the Revision Log, not re-checked visually | review-04 "Update"; spec v5 §13 |
| DM-17 a11y board for v4 | Reported Fixed by the Designer | — | Accepted on the Revision Log, not re-checked visually | review-04 "Update"; 44:2680 |
| DM-18 trigger bounds, stale layer names | Reported Fixed by the Designer | — | Accepted on the Revision Log, not re-checked visually | review-04 "Update" |
| DM-19 Feedback/01 footer | Reported Fixed by the Designer | — | Accepted on the Revision Log, not re-checked visually | review-04 "Update" |
| **Tester check: hero frames v5** ([49:4334](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=49-4334)) | **DM-15 Resolved (visible content); 2 Low residuals** | UI/UX Tester | [EXPERT] read-only screenshot of 49:4334 and phone screens 49:4568, 49:4464; layer metadata | Visible: Hero/03 customer-side sentence "Tell me when I can buy USD for RM 4.1800 or less at any of my 3 shops."; "None set · Add trip date" (UT-11); plain "How it fires: Once. Again only if…" (UT-22); Back + Close on the step; Hero/02 "Set alert" on its own row (UT-19/UT-27); Hero/01 2-line notification (UT-20); concept label, source/confirm line, masked-names and not-affiliated lines on all three. **Residual R3-a (Low):** layer names behind the masked content still carry real shop names and v2 copy: Hero/02 rate-row instances 49:4477/4478/4479 ("Rate row/Jalinan Duta · Masjid India" etc.), Hero/03 text layers 49:4595 ("Jalinan Duta · Masjid India, T…"), 49:4599 ("Once each time the rate crosse…"), 49:4605 ("14 Feb 2027 (optional) · Chang…"). Not visible on export, but visible to anyone opening the Figma file, and against the UT-19 convention. Rename to the masked/v5 text. **Residual R3-b (Low):** Hero/02 currency trigger 49:4465 is 209 px wide with the chevron 49:4467 at x 209–227, outside its bounds: the DM-18 fix was not carried into the hero clone. Visual only; no interaction in a marketing frame. |
| **Tester check: UT-05 note** ([44:2703](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2703)) | **UT-05 Resolved at expert level; DM-16 confirmed in the note** | UI/UX Tester | [EXPERT] read-only screenshot of 44:2703 | Note text "Trigger rule v5": never straight after Call/Directions or on the return from the phone or maps app; (a) 2 h clock from the LAST Call/Directions tap for that hit; (b) Inbox item from the 2 h mark, silent, no push; (c) expires 48 h after the last tap [ASSUMPTION], removed and logged (event 16/17); (d) 2 h and 48 h are server-side settings; one ask per hit, Skip/dismiss counts as answered. This closes my round-2 residual. Spec §4/§12 and DA17 were not re-read in this check. Timing and answer mix still need real sessions (T7, DA17). |

**Round 3 totals [EXPERT]:** UT-05 Resolved (expert); UT-27 and UT-33 Resolved by DM spot-check; UT-24, UT-28–UT-32, UT-09/GAP-05 sampled by the DM only; DM-15 Resolved (DM check + Tester check, 2 Low residuals R3-a, R3-b); DM-16 now visually confirmed in note 44:2703 by the Tester; DM-17, DM-18 (product frames), DM-19 accepted on the Revision Log, not re-checked visually.

**Coverage after round 3:** 36 planned · 11 prototyped (round-2 flows on v3 frames; no new flows built on v4/v5) · round 3 expert re-checks by the DM (sampled) plus 2 Tester screenshot checks · **0 real-tested.**

**For the Designer:** R3-a rename hero layer names (49:4477–4479, 49:4595, 49:4599, 49:4605); R3-b apply the DM-18 trigger bounds fix to 49:4465. Both Low, not G4 blockers.
