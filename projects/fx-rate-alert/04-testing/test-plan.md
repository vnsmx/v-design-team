# Test Plan: FX Rate Alert App ("Tukar", working name)

> Owner: UI/UX Tester. Saved as `projects/fx-rate-alert/04-testing/test-plan.md`.
> Version: v1 · Date: 2026-12-21 · Design version under test: `fx-rate-alert-v2-G2` (Figma version 2435269023688085663). Scenario prototypes saved as Figma version `fx-rate-alert-v2-test-scenarios-r1` (2435289502084764214).
> Figma: [05 Test Scenarios](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=1-6)

> **Data status.** `04-testing/raw-data/` is empty. **No real participant data exists.** This plan is ready to run; nothing in it is a result. Round 1 (this round) is an expert review plus simulated walkthroughs, labelled [EXPERT] / [SIMULATED], used only to prepare and prioritise the real sessions. All targets, baselines and A/B inputs are [ASSUMPTION] unless marked otherwise.

---

## 1. Objectives & hypotheses

| # | Objective / hypothesis | Linked (SC / A# / DA#) | Success metric (real test) |
|---|---|---|---|
| H1 | People choose the right **side** first time when it is phrased "I buy USD · I pay ringgit" / "I sell USD · I get ringgit" with "lower / higher is better" | SC1, A7, DA1 | ≥ 80% first-try correct side across the two create tasks (T2, T3) [ASSUMPTION target from direction SC1]; side comprehension questions answered correctly |
| H2 | People set the right **direction** (at or below / at or above) for their goal, and recognise a deliberate "getting worse" alert | SC1, DA3 | Direction errors per create task (count); 0 unnoticed wrong-direction saves |
| H3 | The **plain-sentence preview** lets people catch a wrong side, direction or number before saving | SC1, direction §4 | Participant can restate the alert in their own words; share who notice a seeded error in T4 |
| H4 | "My shops" and "Best in My shops · tied" are read as the user's own set, and a tie as "equally good", not an error | DA2, DA13, A6 | Correct explanation of the badge and the tie in T5 |
| H5 | Freshness and data-state labels (Fresh, Stale, No current rate, Not listed now, Closed) are understood, and people know which rates the alert will **not** use | SC2, SC3, DA5, DA9 | Correct read-back of time and state on 3 rows; correct "used / not used" sort in T6 |
| H6 | System states (Rate hidden, Out of date, Offline) are understood and do not destroy trust | SC3, DA11, DA14 | Correct explanation; post-task trust rating (1–7) and probe |
| H7 | The lock-screen notification is understood without opening the app: side, rate, shop, time | DA15, SC2 | 5-second test: 4 elements recalled |
| H8 | From an alert, people act (Call to confirm or Directions) and answer "Did you get this rate?" without feeling nagged | North star, CMO-05, DA7, DA16 | Task completion T7; probe on timing of the question |
| H9 | Holding alerts until shops open and a 6 h cooldown are acceptable | DA5, DA6 | Interview probe; no participant expects an overnight push |
| H10 | 5 shops is enough for "My shops" | DA8, A6 | Interview: number of shops they would really compare |
| H11 | People without push permission find their alerts in the Inbox | HOD-05 | T8 completion without help |
| H12 | Trip end date is understood and used | DA12, CS-02 | T2 probe: do they notice and set/clear it? |
| H13 | Asking for push at the first alert save (B) gives more installs with an alert **and** push than asking at the end of onboarding (A) | DA4, review-02 Q2 | A/B plan §8 (needs real traffic; not run) |
| H14 | The palette reads as warm and trustworthy, not bank or crypto | DA10, CMO-03 | 5-second preference probe (secondary) |
| H15 | The app is usable with a screen reader, at 200% text and with keyboard / switch access | SC4, WCAG 2.2 AA | Accessibility tasks A1–A3 completed; blocking defects logged |

## 2. Test types in this round
- [ ] Moderated usability test (real participants, run by the user or their team): **planned, ready to run** (§3, §6, §7). Not run: no participants recruited (D8).
- [ ] Unmoderated usability test: not planned for round 1 (side/direction comprehension needs probing).
- [ ] A/B test (real traffic): **ready-to-run plan only** (§8). No traffic exists (D8).
- [x] Expert review: Nielsen heuristics, cognitive walkthrough (SC1 tasks, first-time PP3), WCAG 2.2 AA check, claims-standard check, labelled [EXPERT]. Results in `test-report.md`.
- [x] Simulated walkthrough, labelled [SIMULATED], for preparation only. Results in `test-report.md` §4.

## 3. Participants *(real tests)*
- **Segments and criteria** (direction §11.1; personas are [ASSUMPTION] proto-personas):
  - **Segment 1, PP3 Trip Planner (first sessions):** lives or works in the Klang Valley; has bought foreign **cash** at a money-changer counter in the last 12 months, or plans to in the next 3 months; travelling abroad in the next 6 months.
  - **Segment 2, PP1 Personal Watcher (after PP3):** has bought or sold foreign cash at a counter at least twice in the last 12 months and has checked rates beforehand (website, app, calling a shop).
  - Mix: at least 2 people who have **sold** leftover foreign cash back to a counter (needed for the I-sell task); age spread 20–60+; at least 1 participant aged 55+; at least 1 participant who uses a screen reader or large text daily (for A1/A2; can be a separate accessibility session); Android and iPhone users.
  - **Exclude:** people working at money changers, banks, remittance firms or in UX/design; people who only use transfers or cards abroad (PP2/PP4 are out of MVP messaging).
- **Number:** 5–8 participants, run as **5 PP3 first, then 3 PP1** (direction SC1). Five sessions usually surface the most frequent usability problems in a focused flow [EXPERT]; the extra 3 check whether issues repeat for a more experienced segment. This is not a sample for statistics: report counts ("3 of 5"), never percentages as if representative.
- **Screener questions:**
  1. Where do you live or work? (Klang Valley → continue)
  2. In the last 12 months, have you bought or sold foreign currency **cash** at a money-changer counter? (Bought / Sold / Both / No → No: continue only if Q3 = yes)
  3. Are you planning a trip abroad in the next 6 months? (Yes / No / Not sure)
  4. Before you last changed cash, did you check rates? How? (open answer; PP1 if they compared 2+ shops)
  5. Do you work for a bank, money changer, remittance company, or in design/research? (Yes → exclude)
  6. Which phone do you use? (iPhone / Android / other)
  7. Do you use any accessibility settings on your phone (larger text, screen reader, switch control)? (for A1–A3 recruitment)
  8. Age band; preferred language for the session (English / Bahasa Malaysia; BM strings are an unreviewed draft, CS-01).
- **Recruitment owner:** the user / their team (real participants need the user's approval, direction §9). Incentive and consent form: user decides.

## 4. Scenario inventory

> Every plausible scenario for the MVP flows. P1 = must test in round 1 real sessions; P2 = test if time allows or in round 2; P3 = expert check only for now. **Prototyped** = a clickable `SC-NN` flow exists on `05 Test Scenarios`. **Wireframe-level** = uses a greyscale wireframe duplicate because no hi-fi frame exists. **Gap** = the frame needed does not exist; logged for the Designer, not drawn by the Tester. "Tested" in this round means **expert-tested only** (no real participants).

| ID | Scenario | Type | User goal | Start frame | Expected path | Success criteria | Figma prototype link | Priority | Status |
|---|---|---|---|---|---|---|---|---|---|
| SC-01 | First-time user creates an I-buy alert below target and allows push | happy · first-time | Get told when buying USD is cheap enough | P01 Welcome | Get started → Continue → Alert → I buy → Next → Next → At or below 4.18 → Next → Save → Turn on notifications → Alerts list | Right side, direction, number; can restate the preview | [SC-01 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=36-600) | P1 | prototyped · expert-tested |
| SC-02 | Returning user creates an I-sell alert above target | happy · returning | Sell leftover USD at a good rate | Rates/02 I sell (wireframe) | Alert → I sell → Next → shops → At or above 4.20 → Preview → Save | Picks I sell + At or above unaided | [SC-02 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=37-361) (partial) | P1 | prototyped **partial** (GAP-01) · expert-tested |
| SC-03 | Tie in My shops: which shop is best? | comprehension · returning | Choose where to go | P03 Rates home | Read rows → Inbox tab → tie notice | Reads tie as "equally good"; picks on freshness/hours | [SC-03 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=37-487) | P1 | prototyped · expert-tested |
| SC-04 | Alert fires → notification → Call to confirm → "Yes, I got it" | happy · returning | Act on the alert | P10 Lock screen | Tap notification → Alert detail → Call → feedback → Yes → Done | Understands notification in 5 s; acts | [SC-04 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=37-678) | P1 | prototyped · expert-tested |
| SC-05 | Feedback "The rate was different" → report the counter rate | alternative · error-recovery | Tell the app the listed rate was wrong | P11 Alert detail | Call → The rate was different → enter 4.1950 → Send → Thanks | Report sent; confirmation matches what they said | [SC-05 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=37-995) | P2 | prototyped (frame 03 wireframe-level) · expert-tested |
| SC-06 | Stale, placeholder, unavailable and closed rows are ignored | data states · returning | Know which rates count | P03 Rates home | All listed → read row states | Correct used / not-used sort | [SC-06 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=37-1212) | P1 | prototyped · expert-tested |
| SC-07 | Parser failure: numbers hidden, alerts paused, recovery | system state · error-recovery | Understand why no rates show | S02 Parser failure | Read banner → Try again → numbers back | Explains "hidden on purpose, alerts paused" | [SC-07 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=38-956) | P1 | prototyped · expert-tested |
| SC-08 | Source unreachable: last good rates "Out of date" | system state | Know what can be relied on | S01 | Read banner → Try again | Knows numbers are last correct read, alerts paused | [SC-08 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=38-1168) | P2 | prototyped · expert-tested |
| SC-09 | App offline: cached rates | system state · slow/no network | Check rates without signal | S03 | Read banner → Try again | Knows rates are cached "as of" | [SC-09 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=38-1385) | P2 | prototyped · expert-tested |
| SC-10 | Push denied at first save → Inbox fallback → open alert from Inbox | permissions · first-time | Still get alerts without push | P07 Preview | Save → Not now → Alerts (Notifications off) → Inbox → item → detail | Finds Inbox unaided | [SC-10 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=38-1596) | P1 | prototyped · expert-tested |
| SC-11 | Re-enable push later from the banner (OS Settings and back) | permissions · returning | Turn notifications on | S04 Push denied | Turn on in Settings → OS → back → banner gone | Banner clears; state confirmed | — | P3 | **gap** (no return state; OS UI) |
| SC-12 | My shops limit reached (5 of 5) | edge · error-prevention | Add a 6th shop | Shops/01 Default (hi-fi) | Tick → limit reached → untick one → Save | Understands limit; swaps a shop | [SC-12 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=38-1937) | P2 | prototyped · expert-tested |
| SC-13 | Target already met today | alternative · error-prevention | Set an alert at a number already reached | P05 Shops | Next → Already there today → Change my number / Keep | Informed choice | [SC-13 start](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=38-2172) | P2 | prototyped (frame 02 wireframe-level) · expert-tested |
| SC-14 | "Getting worse" alert (I buy, at or above) | alternative | Be warned before USD gets dearer | Alert/03 | Toggle At or above → heads-up → Next | Understands it is deliberate | wireframe 15:30 only | P2 | planned · wireframe-level · expert-tested |
| SC-15 | No shop ticked on step 2 | error-recovery | Continue without shops | Alert/02 | Untick all → Next disabled + reason → tick 1 | Recovers | wireframe 14:190 only | P3 | planned · wireframe-level · expert-tested |
| SC-16 | Invalid target (out of range, 5 decimals, "418") | error-recovery | Fix a typo | Alert/03 | Type → error + fix suggestion → correct | Recovers in one step | — | P2 | **gap** GAP-07 (component 23:188 only) |
| SC-17 | Wrong side picked; go back and fix mid-flow | error-recovery | Correct a mistake without restarting | Alert/03 or /04 | Back → Back → I sell → Next… | Fixes without losing input | — | P1 | **gap** GAP-02 (no Back in hi-fi steps) |
| SC-18 | Abandon create with Close (×) mid-flow | alternative | Stop and come back later | Alert/02–04 | Close → Rates (input lost) | Understands nothing saved | in SC-01 (Close wired) | P3 | prototyped (inside SC-01) · expert-tested |
| SC-19 | Alert crossed while shops closed (Held) | system/engine state | Understand why no push at night | Alerts/01, Inbox | Open Held item → detail | Expects push at opening | — | P2 | **gap** GAP-09 (no Held detail) |
| SC-20 | Alert delayed ("Sent late") | system state | Judge if the rate still holds | Alert/05 Delayed | Read Sent late → check Now → Call | Checks current rate before going | wireframe 16:46 only | P2 | planned · wireframe-level · expert-tested |
| SC-21 | Manage: edit, stop watching, delete + undo | returning | Change or remove an alert | Alerts list | Item → detail → Edit / Stop / Delete → Undo | Completes each | — | P2 | **gap** GAP-05 |
| SC-22 | Ended alert → copy for the next trip | returning · retention | Reuse a past alert | Alerts list (Ended) | Ended item → Copy → preview → Save | Saves new alert | — | P3 | **gap** GAP-08 |
| SC-23 | Currency with few shops (THB) | edge · data | Decide if an alert is worth it | Pick currency | THB → "Only 2 shops" → Set alert | Understands limited comparison | wireframe 13:167 only | P2 | planned · wireframe-level · expert-tested |
| SC-24 | Currency no shop lists (empty) | edge · empty | Find NPR | Pick currency | NPR → empty → Pick another | Not confused; recovers | wireframe 13:136 only | P3 | planned · wireframe-level |
| SC-25 | Loading / slow network | edge · slow network | Wait for rates | Rates/02 | Skeleton → rows | No false numbers during load | wireframe 13:89 only | P3 | planned · wireframe-level |
| SC-26 | Create alert from Alerts tab "+ New" (no currency chosen yet) | alternative · entry point | Start from Alerts | Alerts/01 | + New → currency? → Side… | Picks currency in flow | — | P2 | **gap** GAP-06 |
| SC-27 | Shop detail → Call / Directions without an alert | alternative | Check one shop | Rates/02 row | Row → Shop detail → Call | Finds both sides + hours | wireframe 12:219 only; rows not wired | P3 | planned · wireframe-level · expert-tested |
| SC-28 | Returning user, no hits yet (empty Inbox; Watching list) | returning · empty | Check alert status | Inbox | Inbox empty → Alerts → Watching | Trusts the alert is running | wireframe 17:163; hi-fi 30:664 | P3 | planned · expert-tested |
| SC-29 | Tie alert fires (2 shops hit at once) | edge · engine | Choose which shop to call | Notification | Tap → detail with both shops → Call one | Knows both qualify | — | P2 | **gap** GAP-03 |
| SC-30 | Trust check: About & sources, not affiliated, privacy, delete my data | trust | Check who is behind the data | More | More → About / Privacy → Delete | Finds source and disclaimer | hi-fi 32:1625; wireframe 17:230 | P3 | planned · expert-tested |
| SC-31 | Screen reader (VoiceOver / TalkBack): create an I-buy alert | accessibility | Same as SC-01 | Rates home | as SC-01, by swipe | Side, direction, number and preview announced correctly | needs a build or annotated prototype | P1 | planned · expert spec check only |
| SC-32 | 200% text: Rates home and create flow | accessibility | Same as SC-01 | Rates home | as SC-01 | No truncation or overlap; all controls reachable | board 33:2560 (Designer) | P1 | planned · expert-tested (board) |
| SC-33 | Keyboard / switch access: create alert, dismiss sheets, tab bar | accessibility | Same as SC-01 | Rates home | Tab / switch scan | Logical order; focus visible, never hidden by tab bar or toast | needs a build | P2 | planned · expert spec check only |
| SC-34 | Colour-blind / greyscale: identify states without colour | accessibility | Read states | Row states, Alerts list | Name each state | All states named without colour | hi-fi 28:255, 30:664 | P2 | planned · expert-tested |
| SC-35 | Reduced motion | accessibility | Use without animation | any | Transitions off | No information lost | build only | P3 | planned |
| SC-36 | Bahasa Malaysia strings at 100% / 200% | localisation · edge (long content) | Use in BM | Rates home, Side | Read in BM | No truncation; BM reviewed by native speaker | board 33:2560 (draft BM) | P3 | planned |

**Coverage summary:** 36 scenarios · **12 prototyped** as clickable flows on `05 Test Scenarios` (SC-01–SC-10, SC-12, SC-13; SC-02 partial; SC-05 and SC-13 include one wireframe-level frame) · SC-18 is covered inside SC-01 · **24 expert-tested** (all prototyped ones, plus wireframe/board/spec checks of SC-14, 15, 18, 20, 23, 27, 28, 30, 31, 32, 33, 34) · **0 tested with real participants**.

**Round 2 coverage (2026-12-21, design v3):** 11 scenarios prototyped on v3 frames in the `05 Test Scenarios` "Round 2" section (SC-01, 02, 04, 05, 07, 08, 09, 17, 18 fully; SC-10, SC-21 partly); round-1 flows archived in "Round 1 (archived)". 22 expert-checked in round 2 · 0 real-tested. Per-scenario table: `test-report.md` §12.4.
**Design gaps found** (frames missing for scenarios; logged for the Designer, not drawn by the Tester): GAP-01 I-sell Target + Preview (SC-02) · GAP-02 Back between create steps in hi-fi (SC-17) · GAP-03 tie alert detail (SC-29) · GAP-04 answer-specific Thanks for "rate was different" / "I didn't go" (SC-05) · GAP-05 alert manage: edit, stop watching, delete + undo (SC-21) · GAP-06 create from "+ New" without a currency (SC-26) · GAP-07 invalid-target error screen (SC-16) · GAP-08 Ended → copy for next trip (SC-22) · GAP-09 Held alert detail (SC-19) · plus SC-11 return-from-Settings state.

## 5. Tasks & metrics

Metrics for every task (real sessions only): completion (success / with help / fail), errors (count and type: wrong side, wrong direction, wrong number, wrong shop set), time on task (from end of prompt to the final tap; reported per participant, no averages for n < 5), SEQ (1–7), and a comprehension read-back where noted. No metric in this table has a value yet.

| Task | Scenario | Success definition | Metrics |
|---|---|---|---|
| T0 (5-second test) | SC-01 Welcome, SC-04 notification | Recalls what the app does; notification: side, rate, shop, time (4 elements) | Elements recalled (0–4) |
| T1 | SC-01 onboarding + Rates home | Explains "I buy USD · you pay ringgit · lower is better" and the source/time line in own words | Comprehension (correct / partial / wrong) |
| T2 | SC-01 create I-buy below 4.18, allow push | I buy + At or below + 4.18 saved; can restate preview | Completion, errors, time, SEQ, side/direction correctness |
| T3 | SC-02 create I-sell above 4.20 | I sell + At or above + 4.20 | Completion, errors, time, SEQ (steps 3–4 narrated until GAP-01 is filled) |
| T4 | SC-01/SC-02 preview check (seeded error) | Moderator shows a preview with the wrong direction; participant notices | Noticed (yes / no) |
| T5 | SC-03 tie | Reads tie as equally good; picks by freshness/hours | Comprehension |
| T6 | SC-06 row states | Sorts rows into used / not used correctly | Correct rows (of 4) |
| T7 | SC-04 alert → act → feedback | Calls or gets directions, answers the question | Completion, SEQ, probe on timing |
| T8 | SC-10 push denied → Inbox | Finds the hit in Inbox unaided | Completion, time |
| T9 | SC-07 parser failure | Explains why numbers are hidden; trust rating 1–7 | Comprehension, trust rating |
| T10 | SC-12 shop limit | Swaps a shop | Completion |
| T11 | SC-13 already met | Makes an informed keep/change choice | Comprehension |
| A1 | SC-31 screen reader | Completes T2 by screen reader | Completion, blocking defects |
| A2 | SC-32 200% text | Completes T2 at 200% | Completion, truncation defects |
| A3 | SC-33 keyboard / switch | Completes T2 | Completion, focus defects |

## 6. Test script (moderated, 60 min, remote or in person)

Prototype: Figma presentation view of `05 Test Scenarios`; switch flows from the flow menu. Use a phone-sized frame (mirroring or Figma mobile app). The moderator never says "buy", "sell", "above" or "below" in task prompts except as written below.

1. **Intro & consent (3 min).** "Thanks for joining. I'm [name]. We are testing an early design for an app, not testing you. There are no wrong answers; if something is confusing, that is what we need to know. Please think aloud. Some screens are unfinished, and the rates are sample rates from 17 December, not today's. With your permission I will record the screen and audio; the recording is used only by the design team and deleted after [retention period set by the user]. You can stop at any time. Is that OK?" Record verbal consent on the recording and in the consent form.
2. **Warm-up (7 min).** See discussion guide §7 "Context".
3. **Tasks (40 min).** Read each prompt exactly. Do not help unless the participant is stuck for 2 minutes or asks twice; then mark "with help".
   - **T0:** Show the Welcome screen for 5 seconds, hide it. "What does this app do?" Later, show the notification (SC-04 frame 01) for 5 seconds, hide it. "What did that tell you?" Probe: which shop, which rate, how old, is it for buying or selling.
   - **T1:** "Take a look around this screen. What is it telling you?" Probes: "What does 'lower is better' mean here?" "How old is this rate?" "Where does it come from?"
   - **T2 (SC-01):** "You are travelling next month and need US dollars in cash. Set things up so the app tells you when one of your usual shops lets you buy USD for RM 4.18 or less." Probes after Save: "In your own words, what will happen now?" "What does 'Stop watching 14 Feb' mean? Did you choose that?" "What happens if you picked the wrong option on the first step?"
   - **T3 (SC-02):** "You are back from the trip with 300 dollars left. Ask the app to tell you when a shop will give you RM 4.20 or more for each dollar." (Steps 3–4: moderator shows the wireframe narrative until GAP-01 exists; record only side choice as a measured outcome.)
   - **T4:** Show a preview with a seeded wrong direction (moderator script: describe "…for RM 4.1800 or more"). "Is this what you asked for?"
   - **T5 (SC-03):** "Which shop would you go to, and why?" Then: "Open your Inbox. What is the second message telling you? Why do you think you got it?"
   - **T6 (SC-06):** "Switch to all shops. Which of these rates would the app use for your alert? Which not, and why?"
   - **T7 (SC-04):** "It is Friday morning and this appears on your phone. Do what you would do." After the feedback sheet: "When would you expect to be asked this?"
   - **T8 (SC-10):** "Save this alert, and this time say no to notifications." Later: "Your number was hit. Where would you find out?"
   - **T9 (SC-07):** "You open the app on the way to the shop and see this. What is going on? What would you do?" Trust rating: "How much do you trust the app right now, 1 (not at all) to 7 (completely)?"
   - **T10 (SC-12)** and **T11 (SC-13)** if time allows.
4. **Post-task questions.** After T2, T3, T7, T8: SEQ "Overall, how easy or difficult was this task?" 1 = very difficult, 7 = very easy. Then "Why that number?"
5. **Post-test questionnaire (5 min).** SUS is optional with a prototype this partial; if used, report each participant's score, never an average for n < 5. Add: "Would you use this before your next trip? Why / why not?" and a 5-second palette probe: "Three words for how this looks."
6. **Debrief (5 min).** "Anything confusing we didn't talk about? Anything you'd expect that wasn't there?" Thank, explain incentive, stop recording.

Accessibility sessions (A1–A3) run separately (45 min) on a coded build or an annotated prototype, with the participant's own device and settings. Figma prototypes cannot be operated with a screen reader or switch, so A1 and A3 wait for a build.

## 7. Discussion guide

| Section | Time | Questions | Probes | What we're learning |
|---|---|---|---|---|
| Context | 7 min | "Tell me about the last time you changed money at a money changer." "How did you decide where to go?" | Bought or sold? How much? Did you check rates first, how? Was the counter rate what you expected? | Real triggers (trip, leftover cash), A6 (shop set vs anywhere), P1 listed-vs-counter gap |
| Mental model of buy/sell | 3 min | "When a shop's board says 'We Buy' and 'We Sell', which one matters to you when you are going on a trip?" | Before showing the app | Baseline confusion for H1/A7 |
| Shops | 3 min | "How many shops would you consider? How far would you travel for a better rate?" | Named shops? Malls vs Masjid India? | DA8, A6, value of "My shops" |
| Alerts | 3 min | "Have you ever used a price or rate alert? What annoyed you?" | Too many, wrong, late, unclear | P2–P4 noise, DA5 cooldown, DA6 held overnight |
| Trust | 3 min | "If an app told you a rate, what would make you believe it?" | Source, time, shop name, phone call | SC2, claims standard |
| Tasks | 40 min | §6 | §6 | H1–H12 |
| Wrap-up | 5 min | "What would stop you using this?" "Anything you'd tell a friend about it?" | Privacy, accuracy, nagging | Risks, acquisition story (CMO) |

## 8. A/B test design (push permission timing) · ready-to-run plan, **not run**

> No traffic exists (D8). Running it needs a released app, real installs and the user's approval (direction §9). Nothing below is a result. Owner of launch and data: user / product team. Event names from `03-design/design-spec.md` §12.

- **Hypothesis:** If we ask for push permission when the first alert is saved, with the plain-sentence preview in view (**B**, current default), instead of at the end of onboarding (**A**), then the share of installs that create a first alert **and** grant push will be higher, because the ask is tied to a benefit the user has just chosen [EXPERT, CMO "show value before asking"; not yet evidenced for this product].
- **Variants:** **B (control, current default):** pre-permission sheet after the first "Save alert" (Permission/01, 30:599). **A (challenger):** the same pre-permission screen shown after "Continue" on How it works, before the Rates screen. Wording, design and OS dialog identical; only timing differs. Assignment at `app_first_open`, 50/50, by `install_id`, stored as `push_variant`.
- **Primary metric (review-02 Q2):** installs that have `alert_created` **and** `push_permission_result = granted` within 7 days of `app_first_open` ÷ installs assigned. One install counts once.
- **Guardrail metrics:** (1) activation = installs with `alert_created` in the first session ÷ installs (A could lower it by adding a step before value); (2) onboarding completion (`onboarding_completed` ÷ `app_first_open`); (3) push opt-out within 14 days (`push_disabled_detected`); (4) day-7 uninstall where measurable; (5) **0 alerts fired on non-fresh, placeholder or unavailable rows** (system guardrail, must hold in both arms). Secondary, not decision metrics: raw push grant rate (`granted` ÷ `push_preprompt_shown`), time to first alert, alerts acted on (north star) per install at day 30.
- **Baseline rate:** none (new product, no [ANALYTICS]). Planning value **p₀ = 20%** [ASSUMPTION]; replace with the first 2 weeks of real data from the B-only launch before starting the test.
- **Minimum detectable effect:** **δ = 5 percentage points absolute** (20% → 25%) [ASSUMPTION]. Smaller effects are probably not worth the onboarding change; the product team should confirm.
- **Sample size per variant:** n = 2·(z₁₋α/2 + z₁₋β)²·p(1−p) / δ²
  - Inputs: α = 0.05 two-sided (z = 1.96), power = 0.80 (z = 0.8416), p = 0.225 (mean of 0.20 and 0.25), δ = 0.05 — all [ASSUMPTION].
  - n = 2 × (2.8016)² × 0.225 × 0.775 / 0.05² = 2 × 7.849 × 0.174375 / 0.0025 = **1,095 installs per variant, 2,190 in total**.
  - Sensitivity [ASSUMPTION grid, same α and power]: p₀ = 10%: 687 per arm (δ 5 pp), 1,776 (δ 3 pp) · p₀ = 20%: 1,095 (5 pp), 2,944 (3 pp) · p₀ = 30%: 1,378 (5 pp), 3,764 (3 pp).
- **Duration / traffic split:** 50/50. Duration = max(14 days, the days needed to reach 2,190 assigned installs), always whole weeks (weekday/weekend and payday cycles), plus 7 days' follow-up for the last cohort's 7-day window. At an [ASSUMPTION] 100 installs/day that is 22 days → run 4 weeks + 1 week follow-up. If installs are below ~50/day, the test would take > 6 weeks: do not run it; ship B and revisit.
- **Stopping rules:** fixed horizon; no decision before the planned sample is reached (no peeking without a sequential correction such as alpha spending). Stop early **only** for harm: a guardrail breach (activation down > 3 pp with the 95% CI excluding 0, or any bad-data alert in either arm, which is an engine bug, not a variant effect), or a crash/permission bug in one arm. Sample-ratio mismatch check daily (χ² p < 0.001 → pause and fix assignment).
- **Analysis:** difference in proportions with a 95% CI (two-proportion z-test); report both arms' counts. Decision: switch to A only if the primary metric improves with the CI excluding 0 **and** no guardrail is worse. Otherwise keep B. Results go in `test-report.md` §6 from supplied [ANALYTICS] only.
- **Pre-requisites (user / product team):** released app with the §12 events; assignment service; iOS and Android both (Android 13+ runtime permission; Android < 13 users excluded from the analysis because they are not prompted); privacy notice covering experiment assignment (HOD-05).

## 9. Data handling
- Raw data goes in `projects/fx-rate-alert/04-testing/raw-data/`, one file per session: `P01-2027-01-DD-pp3.md` (notes or transcript), `P01-2027-01-DD-pp3-seq.csv` (task, completion, errors, time, SEQ). A/B exports: `ab-push-timing-YYYY-MM-DD.csv`.
- Use participant codes (P01…), never names, phone numbers or emails in files. Recordings stay in the user's storage, not in this repo; files reference them by code and timestamp.
- Consent: written or recorded verbal consent covering recording, use by the design team and a retention period chosen by the user (PDPA). Participants may withdraw; delete their files on request.
- The Tester analyses only what is in `raw-data/` and cites file and line/timestamp for every [PARTICIPANT] / [OBSERVED] / [ANALYTICS] finding.

## 10. Schedule & responsibilities

| Step | Owner | When |
|---|---|---|
| Designer fills GAP-01 and GAP-02 (I-sell target/preview, Back) before real sessions; ideally GAP-04 too | UI/UX Designer (assigned by Design Manager) | Before round 1 sessions |
| Approve recruiting real participants, incentive, consent form | User (direction §9) | Before recruitment |
| Recruit 5 PP3 + 3 PP1 (+1–2 accessibility participants) | User / their team | ~1–2 weeks |
| Run sessions with §6 script; drop notes/transcripts in `raw-data/` | User / their team (Tester can prepare the moderator kit) | ~1 week |
| Analyse sessions, update `test-report.md` round 2 with [PARTICIPANT]/[OBSERVED] findings | UI/UX Tester | After data arrives |
| A/B test (§8) | User / product team | Only after a real release on a permitted data source (A8) |
