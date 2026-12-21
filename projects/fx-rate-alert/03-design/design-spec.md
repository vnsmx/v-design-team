# Design Specification: FX Rate Alert App ("Tukar", working name)

> Owner: UI/UX Designer. Saved as `projects/fx-rate-alert/03-design/design-spec.md`.
> Version: **v4** · Date: 2026-12-21 · Status: **Submitted for review (G3)**. **Iteration 2 (v4):** targeted revision from the Tester's round-2 expert re-check (`04-testing/test-report.md` §12) and the Design Manager's decisions (UT-05 2 h rule, §14 answers). See §6.4 and the v4 rows in §13. Iteration 1 (v3): revised from the Tester's round-1 report (`04-testing/test-report.md`, UT-01…UT-26, GAP-01…GAP-09) and the Design Manager's decisions on UT-03, UT-05/GAP-04 and UT-07. Builds on v2 (G2, `05-reviews/review-03.md`).
> Figma file: https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid · Figma version saved: **`fx-rate-alert-v4-G3`** (version id 2435281187028789650). Previous: `fx-rate-alert-v3-G3` (2435280369900047888). Earlier: `fx-rate-alert-v2-G2` (final version id 2435269023688085663; an earlier save of the same name is 2435271673693977879). Earlier: `fx-rate-alert-v1-foundations` (2435244528945653924).

> **Evidence status.** No real participant data yet. Every design decision below is grounded in [VERIFIED] desk research and source captures, [EXPERT] judgement, or an [ASSUMPTION] that is flagged for testing. Nothing in this spec is user-validated. The v3 and v4 changes respond to Tester findings that are themselves [EXPERT] / [SIMULATED]; no real participant has seen v2, v3 or v4. Rates shown in wireframes, hi-fi screens and hero frames are **sample rates captured 17 Dec 2026** from klmoneychanger.com unless the frame says **ILLUSTRATIVE**.

Pass 1 scope: foundations proposal, IA, user flows, low-fi wireframes of every MVP screen and state.
Pass 2 scope (this version): review-02 must-fix DM-01…DM-07 and should-fix DM-08…DM-14 applied to components, IA, flows and wireframe vocabulary; components v2; 23 hi-fi screens (390×844); 3 CMO hero frames (CS-04); clickable prototype with two flows; event tracking plan (HOD-06, CMO-05). Out of scope: `05 Test Scenarios`, test plan (Tester), any real user data.

---

## 1. Design summary

Tukar is a calm, honest alert app for Klang Valley people about to change **cash** at a money-changer counter. The user picks up to 5 shops ("My shops"), says whether they **buy** or **sell** the foreign currency, sets a number and a direction, and Tukar tells them when the best rate among those shops crosses it, with the shop, the time it was updated and the source. From the alert they can **Call to confirm** or get **Directions**, and afterwards Tukar asks **"Did you get this rate?"**.

How the design meets the Design Direction (01-direction.md v3):

| Direction objective | How pass 1 answers it |
|---|---|
| O1 Fast and hard to get wrong (side, direction, shops) | 4-step create flow: **Side first** in customer words with "lower / higher is better" spelled out → Shops (My shops pre-ticked, max 5) → Target with explicit ↓/↑ direction + "better / worse for you" hint → **plain-sentence preview** before save |
| O2 Every rate trustworthy | Every rate row carries shop · side · unit · last-updated (absolute + relative) · source; "Listed rate. Confirm with the shop before you go." on rate lists, detail and alert screens |
| O3 Alert is actionable | Alert detail shows rate at hit vs now, open/closed, **Call to confirm** and **Directions** (hand-off to Maps, no location permission) |
| O4 Never act on bad data | Five row states and five system states designed; the engine only fires on fresh + open rows; parser failure hides numbers rather than risk a wrong one |

---

## 2. Research → design traceability

Research IDs: report `I`/`P`/`O`/`R` = research-report.md; `F`/`Add-D`/`R` (addendum) = addendum-01 (its D-risks are written `Add-D1…D9` to avoid clashing with brief defaults D1–D10); HOD/CMO = G0 reviews; D1–D10 = brief showcase defaults.

| Research item | Design decision | Where in Figma | Evidence label |
|---|---|---|---|
| Addendum §2, I6, P6, R3 (shop-side "We Buy / We Sell" labels; customers think in their own terms) | Customer wording everywhere: "I buy USD / I sell USD", "you pay / you get". Shop label only as a secondary line ("Shop's 'We Sell' rate") | [Alert/01 Side](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-127), [Rates/02 I buy](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-60), [Side toggle](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-50) | [VERIFIED] mapping (addendum §2) · [ASSUMPTION] that it removes confusion (A7 → DA1) |
| Addendum §2, R4 (better direction flips with side) | "Lower is better" under I buy, "Higher is better" under I sell; sort order flips with side (I buy lowest first, I sell highest first) | [Rates/02 I sell](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-133), [Alert/03 Target](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-2) | [VERIFIED] (addendum §2) · [EXPERT] |
| I8, R4 (either direction is the core ask; unfavourable must look intentional) | Direction toggle ↓ At or below / ↑ At or above; a "getting worse" heads-up when the target is unfavourable for the chosen side | [Alert/03 – Worse-for-you](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-30) | [EXPERT] gap · [ASSUMPTION] demand (DA3) |
| P5, R3 (direction confusion), direction §4 | Plain-sentence preview before save, customer side (v3, UT-03, DM decision): "Tell me when I can buy USD for RM 4.1800 or less at any of my 3 shops." / "Tell me when I can sell USD for RM 4.2000 or more at any of my 2 shops." Shop label is the secondary line | [Alert/04 Preview](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) | [VERIFIED] P5 forum reports (anecdotal) · [EXPERT] |
| R5 (fire on crossing; warn if already met) | "Already there today" warning with choice: alert on next crossing, or change number | [Alert/03 – Already met](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-60) | [EXPERT] |
| F10 (1.4–2% spread across shops; the shop is part of the rate), D4 option C | My shops (max 5), "Best in My shops" scoped badge, shop named on every alert | [Shops/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-5), [Rates/02 I buy](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-60) | [VERIFIED] F10 · [ASSUMPTION] A6 (DA2) |
| Add-D1, F9 (outlets updated hours apart; frequency unknown) | Freshness on every row: "Updated 3:00 PM (1 h ago)"; Stale badge after 24 h, excluded from Best and alerts | [Row states](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2), [Flow 6](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-61) | [VERIFIED] timestamps · [ASSUMPTION] 24 h threshold (A9, DA5) |
| Add-D2 (0.0000 / 1970-01-01 placeholder rows) | Placeholder shown as "—  No data … ignored", never used for Best or alerts | [Row states](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2), [Rate row component](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=5-62) | [VERIFIED] (maxmoney capture) |
| Add-D3 (units vary: 1 USD vs 100 EGP) | Unit printed next to every rate ("per 1 USD", "per 100 THB"); target entered in the displayed unit | [Few shops (THB)](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-167), [Alert/03](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-2) | [VERIFIED] |
| Add-D5, P1, R7 (listed ≠ counter rate) | Call to confirm (primary on alert detail) + Directions; disclosure line; "Did you get this rate?" loop | [Alert/05 Hit](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-17), [Feedback/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-78) | [VERIFIED] source disclaimer · CMO-05 |
| Add-D6, R9 (shop hours vary, some past midnight) | Open / Closed now / Opens at badges; alerts held until opening | [Row states](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2), [Flow 4](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-71) | [VERIFIED] hours · [EXPERT] |
| Add-D7, R13 (outlets drop out) | Unavailable state ("Not listed now"); alerts on it tell the user | [Row states](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2) | [VERIFIED] mismatch F4 |
| Add-D9, F3 (coverage narrower than claimed) | Currency list shows real shop counts where captured ("10 shops list it") and "not captured" otherwise; "Only N shops" and empty states | [Rates/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-5), [Empty](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-136), [Few shops](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-167) | [VERIFIED] F3 |
| P2, P3, P4, O3, O4, R6, R8 (alerts unreliable / unclear lifecycle / noise) | One alert per crossing, re-arm, 6 h cooldown, written out on the preview; states Watching · Hit · Held · Ended; Inbox as fallback; "Sent late" state | [Alert/04](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91), [Alerts/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-6), [Delayed](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-46) | [VERIFIED] P2/P3 forum reports · [ASSUMPTION] 6 h (DA5) |
| P7, Objective 4, HOD-03 (bad data must not fire) | Server-side decision tree (Flow 6); parser failure hides numbers and pauses alerts | [Flow 6](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-61), [Parser failure](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-89) | [VERIFIED] P7 (single report) · [EXPERT] |
| PP3 Trip Planner, CS-02 | Optional "Stop watching after" date; Ended state + "Planning another trip?" | [Alert/04](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91), [Flow 5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-2) | [ASSUMPTION] proto-persona (DA12) |
| CMO-01, CMO-03 (positioning, name, tone) | Welcome leads with the promise line; calm copy, no exclamation marks or urgency; warm kopi/saffron palette | [Welcome](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-5), [Foundations](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=3-48) | [EXPERT] (CMO) · [ASSUMPTION] brand fit (DA10) |
| HOD-04, HOD-05 (no account, no location, pre-permission, Inbox) | Anonymous; Directions hands off to Maps; pre-permission before OS prompt; Inbox tab | [IA](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=6-2), [Pre-permission](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-46) | [EXPERT] (HoD) |

---

## 3. Concept options

Two decisions are genuinely open. I recommend one for each; both are flagged for testing.

| Option | Description | Pros | Cons | Recommendation |
|---|---|---|---|---|
| **Push ask A** | Pre-permission at the end of onboarding (after How it works) | Simple; every user sees it once; matches the brief's onboarding order | Asks before the user has seen any value or made an alert; likely lower opt-in [EXPERT] | Keep as test variant (DA4) |
| **Push ask B** | Pre-permission when the **first alert is saved**, with the plain-sentence preview in view | Ask tied to a concrete benefit the user just chose; CMO "show value before asking" [EXPERT] | Users who never save an alert are never asked (acceptable: nothing to notify) | **Recommended**. Shown in [Flow 1](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-2) |
| **Parser failure X** | Hide all numbers, show "—  Rate hidden", pause alerts | Never shows a possibly wrong number (Objective 4) | Screen looks empty during an outage | **Recommended** ([frame](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-89)) |
| **Parser failure Y** | Show last good numbers marked "may be wrong" | More informative | A wrong number on screen is the trust failure we are designing against | Not recommended; DM to confirm (DA11) |

**Decided in review-02 (§9 Q2, Q3):** push ask **B** is the default and is the only path in the prototype; A exists only as the variant in the Tester's ready-to-run A/B plan (needs real traffic, D8). Parser failure **X** is confirmed: numbers hidden ("Rate hidden"), alerts paused. Source unreachable keeps the last values that were read correctly, labelled "Out of date".

---

## 4. User flows

All on page `01 Flows & IA`. Greyscale diagrams: white = screen, grey rounded = decision, dashed = system/server step, grey = OS/external, dark = end state, yellow = note/alternative.

| Flow | Steps | Figma link | Entry points | Exit / success state |
|---|---|---|---|---|
| 1 Onboarding & push | Welcome → "Get started" → How it works (+ not affiliated) → "Continue" → Pick currency → Rates list → first alert "Save alert" → Permission/01 pre-permission → "Turn on notifications" → OS prompt (Allowed / Don't allow) · "Not now" (edge labels match the buttons, DM-04) | [8:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-2) | First launch | Alert saved with push on, or Inbox-only with "Notifications are off" banner |
| 2 Pick currency → My shops | Rates tab → Pick currency → any shop lists it? → All listed → Add to My shops → already 5? | [8:60](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-60) | Rates tab | My shops updated (toast); Empty; Few shops; Limit reached |
| 3 Create alert | Side → Shops → Target & direction → already met? → Preview (+ optional end date) → Save → first alert? → pre-permission | [9:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-2) | Alerts tab "+ New", Rates list "Set an alert" | Alerts list + toast; branches: 0 shops ticked, worse-for-you hint, already met. **v3:** no side pre-selected; Back on steps 2–4 keeps answers; preview lines jump to their step; Close asks "Leave without saving?" once anything is chosen; "+ New" from Alerts starts with a currency step (Alert/00) |
| 4 Alert fires → act → feedback | Server check → fresh & real? → crossed & armed? → open? → cooldown over? → push + Inbox → notification → Alert detail → Call / Directions → Did you get this rate? | [9:71](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-71) | Push notification, Inbox | Feedback recorded; branches: skip row, held until opening, wait, Inbox only, sent late, rate was different. **v4 trigger rule (DM decision, UT-05 iteration 2):** the question is never shown straight after Call/Directions and **never on the return to Tukar from the phone or maps app**. It is asked only when the user opens Tukar **at least 2 h after the Call/Directions tap** [ASSUMPTION, DA17]. If they don't open the app, it waits as an Inbox item from the 2 h mark. One ask per alert hit; Skip/dismiss counts as answered. (Replaces the v3 "next app open / 3 h" rule.) Thanks copy matches the answer (UT-04) |
| 5 Manage alerts & Inbox | Alerts list → detail → Edit / Stop watching (→ Ended) / Delete (Undo); Ended → copy for next trip or watch again; Inbox → detail. User Pause removed from MVP (DM-02) | [10:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-2) | Alerts tab, Inbox tab | Alert edited, paused, deleted (undoable), copied |
| 6 Data & system states | Source reachable? → rows parse? → placeholder? → still listed? → within 24 h? → open now? → Fresh; device row: offline, push denied, delayed. Parser failure node now reads "We can't read rates right now", numbers hidden, alerts paused; "Last read" = time of the last fully valid read; numbers return on the first fully valid read (DM-05) | [10:61](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-61) | Every server check | Each row/system state, see §6 |

---

## 5. Information architecture

Sitemap: [IA / Sitemap](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=6-2).

```
Tukar (anonymous, device-bound; no account, no location)
├── Onboarding (first launch): Welcome → How it works (+ not affiliated). No push ask here (option B)
├── Tab 1 Rates (default)
│   ├── Pick currency (coverage-driven)
│   └── Rates for <CCY>: I buy / I sell · My shops / All listed
│       ├── Shop detail (both sides, hours, Call, Directions, source)
│       └── My shops editor (max 5 per currency)
├── Tab 2 Alerts: list (Watching · Hit · Held · Ended) → Create / edit (4 steps) → Save → [first alert only] Push pre-permission → OS prompt
│   ├── Currency step (only when started from "+ New", v3 UT-25)
│   └── Alert detail (Call to confirm · Directions · ⋯ Manage alert: Edit · Stop watching · Delete with Undo)
├── Tab 3 Inbox: every alert and system notice, push or not → Alert detail
├── Tab 4 More: Settings (notifications on/off, Inbox fallback) · About & sources · Privacy notice · Help. "Quiet hours" removed (not MVP, DM-04)
└── Push notification (OS) → Alert detail → "Did you get this rate?"
```

Navigation decisions: 4 tabs only (HoD keep-it-small); Inbox is a tab, not a buried menu, because it is the fallback channel when push is off (HOD-05) [EXPERT].

---

## 6. Wireframes & UI concepts

Page `02 Wireframes`, 39 frames at 390×844, greyscale, grouped in 7 sections. Naming `<Flow>/<NN Step> – <State>`. Annotation under each frame gives the rationale and IDs.

| Screen | States designed | Figma link |
|---|---|---|
| Onboarding/01 Welcome | Default | [11:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-5) |
| Onboarding/02 How it works | Default (not-affiliated line, disclosure) | [11:20](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-20) |
| Permission/01 Push pre-permission (renamed from Onboarding/03, DM-04) | Default · Denied (Inbox only) | [11:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-46) · [11:69](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-69) |
| Rates/01 Pick currency | Default (real counts for USD/SGD; "not captured" otherwise) | [12:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-5) |
| Rates/02 USD list | I buy · My shops (Best in My shops) · I sell · All listed · Row states (fresh, closed now, stale, placeholder, unavailable; ILLUSTRATIVE) · Loading · Empty (no shop lists NPR) · Few shops (THB, ILLUSTRATIVE) | [12:60](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-60) · [12:133](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-133) · [13:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2) · [13:89](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-89) · [13:136](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-136) · [13:167](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-167) |
| Rates/03 Shop detail | Default (both sides, hours, Call, Directions) | [12:219](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-219) |
| Shops/01 My shops | Default (3 of 5) · Limit reached (disabled with reason) · Empty | [14:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-5) · [14:47](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-47) · [14:90](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-90) |
| Alert/01 Side | Default | [14:127](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-127) |
| Alert/02 Shops | Default · Error (none ticked, disabled + reason) | [14:151](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-151) · [14:190](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-190) |
| Alert/03 Target & direction | Default · Worse-for-you hint · Already met | [15:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-2) · [15:30](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-30) · [15:60](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-60) |
| Alert/04 Preview | Default (sentence, engine rules, optional end date) | [15:91](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) |
| Notification/01 Push | Lock screen (ILLUSTRATIVE rate) | [16:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-5) |
| Alert/05 Detail | Hit · Delayed (sent late) | [16:17](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-17) · [16:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-46) |
| Feedback/01–03 | Did you get this rate? · Rate was different · Thanks (success) | [16:78](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-78) · [16:109](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-109) · [16:130](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-130) |
| Alerts/01 List | Default (Watching, Hit, Held, Ended) · Saved (success toast) · Empty | [17:6](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-6) · [17:56](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-56) · [17:86](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-86) |
| Inbox/01 List | Default · Empty | [17:114](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-114) · [17:163](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-163) |
| More/01–03 | Settings · About & sources · Privacy notice | [17:189](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-189) · [17:230](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-230) · [18:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-2) |
| System states | Source unreachable · Parser failure · Offline · Push denied (alert delayed = Alert/05 Delayed) | [18:26](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-26) · [18:89](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-89) · [18:145](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-145) · [18:206](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-206) |

Direction §11.6 coverage check: row states fresh / stale / placeholder / unavailable / closed now ✓ (13:2, component 5:62) · system states source unreachable ✓ · parser failure ✓ · offline ✓ · push denied ✓ (11:69, 18:206) · alert delayed ✓ (16:46) · empty states ✓ (13:136, 14:90, 17:86, 17:163).

**Sample data.** USD rows use the real 17 Dec 2026 capture (`sources/klmc-raw/compare-rates_n_USD.txt`): e.g. Jalinan Duta · Masjid India You pay RM 4.1900 / You get RM 4.1650, updated 3:00 PM; KL Remit · Lot 10 RM 4.1950 / 4.1500, 12:17 PM; Taj Muhabath · Leisure Mall RM 4.1900 / 4.1650, 10:45 AM. Screen "now" is 4:00 PM on 17 Dec so ages are real (1 h, 4 h, 5 h). Anything not in the capture (hit at RM 4.1800, stale/closed/unavailable staging, SGD/THB/GBP alerts, THB rates) is labelled ILLUSTRATIVE on the frame. Shop names are shown as sample data only, never in promotional assets (CMO G0 §6c).

### 6.2 Hi-fi UI (pass 2, v2) · page `03 UI Concepts` (rows superseded in v3 are listed in §6.3; their v2 frames are in `99 Archive`)

Section [Hi-fi screens · pass 2 (G2)](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-149). All frames 390×844, built from Components v2 instances with colour, spacing and radius bound to `Tukar Foundations` variables and text styles applied. Screen "now" is 4:00 PM, 17 Dec 2026 (real capture). The alert hit (RM 4.1800 at 11:00 AM, 18 Dec), the stale/closed/unavailable staging, the system-state scenarios, SGD/THB/GBP alerts and Inbox items are **ILLUSTRATIVE** and say so on the frame.

| # | Screen | What it shows | Frame |
|---|---|---|---|
| 1 | Onboarding/01 Welcome | Promise line, product preview (ILLUSTRATIVE notification), Info banner "Concept · sample rates captured 17 Dec 2026", "Get started" | [27:151](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-151) |
| 2 | Onboarding/02 How it works | 3 steps, "No shop pays to be listed or ranked", not-affiliated disclosure, "Continue" | [27:189](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-189) |
| 3 | Rates/02 USD – I buy · My shops | Real 17 Dec rows: Jalinan Duta · Masjid India and Taj Muhabath · Leisure Mall both RM 4.1900 → both "Best in My shops · tied" (DM-07); KL Remit · Lot 10 RM 4.1950 "Fresh · 4 h ago"; source + time on every row; sort and disclosure line | [27:231](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-231) |
| 4 | Rates/02 – All listed · row states (scrolled) | Stale, Closed, Not listed now (ILLUSTRATIVE staging) and the real 0.0000 placeholder "No current rate" | [28:255](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-255) |
| 5 | Rates/01 Pick currency | Real counts (USD 10, SGD 9); "Only 2 shops list this currency" (THB, ILLUSTRATIVE); not-captured group | [28:374](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-374) |
| 6 | Shops/01 My shops – Default | 3 of 5 ticked, rates + update times, neutrality line | [28:457](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-457) |
| 7 | Shops/01 My shops – Limit reached | 5 of 5; other rows disabled with the reason in text | [28:522](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-522) |
| 8 | Alert/01 Side | Radio rows in customer words with "lower / higher is better" and the shop label as secondary | [29:469](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-469) |
| 9 | Alert/02 Shops | My shops pre-ticked, rate + age per shop, "3 of 5 shops" | [29:508](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-508) |
| 10 | Alert/03 Target & direction | "Best now in your 3 shops RM 4.1900 (tied)", direction toggle, target field (stored RM 4.1800, DM-08), better/worse hint | [29:567](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-567) |
| 11 | Alert/04 Preview | Plain sentence "Tell me when any of my 3 shops sells USD for RM 4.1800 or less." + shops, firing rules (crossing, re-arm, 6 h), freshness/opening rule, optional end date | [30:550](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-550) |
| 12 | Permission/01 Push pre-permission (option B) | Bottom sheet over the preview at first save: why, example notification, Inbox fallback, "Turn on notifications" / "Not now" | [30:599](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-599) |
| 13 | Alerts/01 List – Saved | Watching · Hit · Held · Ended list items (DM-02) + success toast above the tab bar | [30:664](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-664) |
| 14 | Notification/01 Lock screen | "You can buy USD for RM 4.1800 at Jalinan Duta · Masjid India" (customer side first, DM-06), shop's "We Sell" as the secondary line, time, source; labelled ILLUSTRATIVE | [31:658](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-658) |
| 15 | Alert/05 Detail – Hit | Rate hero, at-hit vs now, open hours (text only), re-arm line, disclosure, **Call to confirm** + **Directions** (no phone number on screen, no location permission) | [31:680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-680) |
| 16 | Feedback/01 Did you get this rate? | One-tap answers (DM-12): Yes, I got it · The rate was different · I didn't go · Skip; private-use line | [32:683](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-683) |
| 17 | Feedback/03 Thanks | Success state, what happens next | [32:747](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-747) |
| 18 | Inbox/01 List | New hit, **tie notice** "2 of your shops sell USD for RM 4.1900" naming both shops (DM-07), Held, Out of date system notice | [32:798](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-798) |
| 19 | System/Source unreachable | Banner "Rates out of date since 3:30 PM"; rows keep last good values with "Out of date · last read 3:30 PM"; no Best badge; alerts paused | [32:1145](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1145) |
| 20 | System/Parser failure (X) | Banner "We can't read rates right now"; rows "Rate hidden", numbers replaced by "—"; "Last read" defined; when numbers return (DM-05) | [32:1253](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253) |
| 21 | System/Offline | Banner "You're offline"; cached rows "as of 3:55 PM" | [32:1357](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1357) |
| 22 | System/Push denied | Alerts list with "Notifications are off · Alerts will only show in your Inbox · Turn on in Settings" | [32:1431](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1431) |
| 23 | More/03 Privacy notice (HOD-05, PDPA) | What we keep / don't collect / how long and choices; "Delete my data"; marked "Draft for review" | [32:1625](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1625) |

**Marketing hero frames (CMO CS-04)** · section [Marketing hero frames](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2194) · 1600×900 each, each carrying "Concept · sample rates captured 17 Dec 2026", the disclosure line and the not-affiliated line. Shop names inside the phone are **masked** ("Sample shop A · city centre" etc.) so no real shop name or phone number appears in promotional assets (DM-10, CMO G0 §6c).

| Hero | Frame |
|---|---|
| Hero/01 Alert notification ("Know the rate before you go.") | [32:2195](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2195) |
| Hero/02 My shops comparison ("Your shops. Your number.") | [32:2228](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2228) |
| Hero/03 Plain-sentence preview ("Alerts in plain words.") | [32:2339](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2339) |

**Not drawn in hi-fi (remain at wireframe level, wording updated):** Shop detail (12:219), Alert/03 worse-for-you and already-met states (15:30, 15:60), Alert/02 none-ticked error (14:190), Alert/05 Delayed (16:46), Feedback/02 rate-different input (16:109), empty and loading screens (13:89, 13:136, 14:90, 17:86, 17:163), Settings and About (17:189, 17:230). The components to build them all exist in v2 (Rate row Loading, Text field Error, Status banner, Badge New).

### 6.3 Hi-fi UI v3 (iteration 1) · page `03 UI Concepts`

Section [42:1358](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1358) "Hi-fi screens · v3 (G3) · iteration 1". Frames not listed here are unchanged and stay in section [27:149](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-149) (Welcome, How it works, Pick currency, My shops default, Privacy). Superseded v2 frames were moved, not deleted, to `99 Archive` section [44:2705](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2705); the round-1 links in the test report now open those archived originals.

| Screen (v3) | Frame | What changed | Answers |
|---|---|---|---|
| Alert/01 Side – Default (nothing chosen) | [42:1359](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1359) | Both options unselected; Next disabled with the reason "Choose buy or sell to continue. Nothing is picked for you." | UT-02 |
| Alert/01 Side – I buy chosen / I sell chosen | [42:1378](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1378) · [42:1579](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1579) | Selected states after a tap | UT-02, GAP-01 |
| Alert/02 Shops – I buy | [42:1397](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1397) | Back; "3 chosen · up to 5"; "Show all 10 shops that list USD" (48 px); a shop not in My shops that equals your best is marked "same as your best, not in My shops" | UT-01, UT-18 |
| Alert/02 Shops – I sell | [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598) | "You get" rates (real 17 Dec We Buy values), highest first, 2 chosen | GAP-01 |
| Alert/03 Target – I buy | [42:1420](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1420) | Back; heading "Tell me when I can buy USD for…" | UT-01 |
| Alert/03 Target – I sell | [42:1621](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1621) | At or above selected; "Best now in your 2 shops RM 4.1650" (tied); "Higher is better when you sell. RM 4.2000 is RM 0.0350 better than the best now, so we wait for it to rise." | UT-06, GAP-01 |
| Alert/03 Target – Error (invalid number) | [42:1682](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1682) | Text field Error state, "RM 418 is outside the usual range… Did you mean RM 4.18?", Next disabled with reason; per-case copy in note 44:2702 | UT-26, GAP-07 |
| Alert/04 Preview – I buy | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446) | Customer-side sentence; shop label secondary; "Change buy or sell" (48 px); Shops row tappable (→ step 2); "How it fires" in plain words; Stop watching "None set" + "Add trip date" (48 px) | UT-01, UT-03, UT-10, UT-11, UT-22 |
| Alert/04 Preview – I sell | [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | "Tell me when I can sell USD for RM 4.2000 or more at any of my 2 shops."; shop's "We Buy" as secondary line | UT-03, UT-06, GAP-01 |
| Alert/04 – Leave without saving? sheet | [42:1481](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1481) | Close on steps 2–4 once anything is chosen: "Keep editing" (first) / "Leave and discard" | UT-01, GAP-02 |
| Permission/01 Push pre-permission | [42:1530](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1530) | Customer-side copy; "as soon as" removed | UT-03, UT-12 |
| Alert/00 Currency – from Alerts "+ New" | [42:1708](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1708) | "New alert · which currency?" reusing Rates/01, then step 1 | UT-25, GAP-06 |
| Alerts/01 List – Saved | [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | Hit item names the shop; Watching item "no end date" | UT-08, UT-11 |
| Notification/01 Lock screen | [42:1741](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1741) | Title "You can buy USD for RM 4.1800"; 2-line body "Jalinan Duta · Masjid India · listed 11:00 AM. Confirm with the shop before you go." | UT-20 |
| Alert/05 Detail – Hit | [42:1758](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1758) | ⋯ Manage alert (44 px) in header | UT-09, GAP-05 |
| Alert/05 Detail – Hit, tie at 2 shops | [42:1789](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1789) | "per 1 USD at 2 of your shops (tied): Jalinan Duta · Masjid India and Taj Muhabath · Leisure Mall"; both opening hours; Call/Directions "pick a shop" | UT-07, GAP-03 |
| Alert/05 Detail – Watching | [42:1820](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1820) | Watching badge; best now vs your number ("RM 0.0100 to go"); Edit alert / Stop watching | UT-09, GAP-05 |
| Alert/05 – Manage alert sheet | [43:2660](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=43-2660) | Edit alert · Stop watching · Delete alert · Cancel | UT-09, GAP-05 |
| Alerts/01 List – Deleted (Undo toast) | [42:1851](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1851) | Toast v2 Undo | GAP-05 |
| Inbox/01 List | [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864) | Hits + system notices + one-time feedback question ("Did you get RM 4.1800 at Jalinan Duta · Masjid India?"); tie notice removed; "none were missed" removed | UT-07, UT-05 |
| Feedback/01 – App opened ≥ 2 h after Call (still current in v4) | [42:1874](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1874) | Asked at 2:15 PM after an 11:05 AM Call; names the call and the listed rate | UT-05, GAP-04 |
| Feedback/02 Rate was different – input | [42:1917](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1917) | Hi-fi rate input (Text field v2), Send / Cancel | UT-04, GAP-04 |
| Feedback/03 Thanks – Got it / Rate was different / Didn't go | [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960) · [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000) · [42:2040](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2040) | One confirmation per answer; "honest for everyone" removed | UT-04, UT-12 |
| Rates/02 USD – I buy · My shops | [42:2080](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2080) | Header button "Set alert" (accessible name "Set an alert for US dollar") | UT-19 |
| Rates/02 – All listed · row states | [42:2099](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2099) | Divider "Not used for alerts right now"; stale/closed numbers smaller and in text/secondary | UT-21 |
| Shops/01 My shops – Limit reached | [42:2114](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2114) | Save button clear of the home indicator; reason text at text/secondary | UT-17 |
| System/Source unreachable · Parser failure · Offline | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134) · [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153) · [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) | Banner action is a separate 48 px Tertiary button (banner not tappable); Set alert disabled with the reason in the banner; no Best on unconfirmed values (Offline rows now "Out of date · as of 3:55 PM"); Parser rows "Rate hidden" only, banner "Last correct read 3:30 PM"; disclosure line added | UT-10, UT-13, UT-14, UT-15, claims check |
| System/Push denied – Alerts | [42:2191](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2191) | "Turn on in Settings" as a 48 px Tertiary button | UT-10 |
| A11y annotations board | [44:2680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2680) | Names, roles, states, focus order for P04–P08, sheets and S01–S04 | UT-23 |

Sample data: sell-side values are the real 17 Dec 2026 "We Buy" capture (Jalinan Duta · Masjid India 4.1650, Taj Muhabath · Leisure Mall 4.1650, KL Remit · Lot 10 4.1500, Jalinan Duta · Bukit Bintang 4.1500, Wawasan Ilham · Hero Market 4.1450). The RM 4.2000 sell target, the 11:05 AM call and the 4.1950 reported rate are ILLUSTRATIVE.

### 6.4 Hi-fi UI v4 (iteration 2) · page `03 UI Concepts`

Section [47:4150](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4150) "Hi-fi screens · v4 (G3) · iteration 2". The v3 frames these replace were moved, not deleted, to `99 Archive` section [48:5330](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=48-5330); the round-2 links in the test report now open those archived v3 frames. v3 frames not listed here are unchanged and stay in section 42:1358.

| Screen (v4) | Frame | What changed | Answers |
|---|---|---|---|
| Rates/02 USD – I buy · My shops | [47:4151](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4151) | Currency title + chevron on its own full-width 44 px row; source caption and "Set alert" share the row below, so no target overlaps. Rate rows show a trailing chevron (Rate row v2 main component) | UT-27, UT-24 |
| System/Source unreachable · Parser failure · Offline | [47:4170](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4170) · [47:4191](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4191) · [47:4212](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4212) | Same header fix; chevron on rows | UT-27, UT-24 |
| System/Push denied – Alerts | [47:4233](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4233) | Same list items as Alerts/01: "no end date", hit names the shop, plain Held wording | UT-29, UT-32 |
| Alerts/01 List – Saved | [47:4247](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4247) | Held: "Hit your number at 11:10 PM. We'll tell you at 10:00 AM when shops open, if it still holds." | UT-32 |
| Inbox/01 List | [47:4260](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4260) | Question item: "You tapped Call at 11:05 AM. We ask once, at least 2 h after you call. One tap to answer."; Held item in plain words | UT-05, UT-32 |
| Alert/00 Currency – from Alerts "+ New" | [47:4270](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4270) | Create header (Back + "New alert · choose a currency" + Close), title "Which currency?" | UT-31 |
| Alert/02 Shops – I sell | [47:4290](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4290) | All 3 My shops ticked ("3 chosen · up to 5"); Taj Muhabath · Econsave Balakong (real We Buy 4.1650 = best) marked "same as your best, not in My shops" | UT-30 |
| Alert/03 Target – I sell · Alert/04 Preview – I sell | [47:4317](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4317) · [47:4346](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4346) | "Best now in your 3 shops"; "…at any of my 3 shops"; shop list adds KL Remit · Lot 10 | UT-30 |
| Alert/04 Preview – I sell – Leave without saving? | [47:4388](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4388) | I-sell preview behind the sheet; "I sell USD · 3 shops · RM 4.2000 or more" | UT-33 |
| Alert/04 Edit alert – I buy (Edit mode) | [47:4430](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4430) | Header "Edit alert · USD" (no step count, progress hidden), title "Edit your alert", button "Save changes" | UT-09, GAP-05 |
| Feedback/03 Thanks – Rate was different | [47:4472](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4472) | Title "Your answer is saved"; body "Thanks. This helps us spot rates that may be out of date. You told us you got RM 4.1950; the listed rate was RM 4.1800." No promise of a check | UT-28 |
| Note: UT-05 trigger rule | [44:2703](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2703) | Rewritten to the 2 h rule (stays beside Feedback/01 [42:1874](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1874), which is still current: Call 11:05 AM, asked on open at 2:15 PM) | UT-05 |
| Component: Rate row v2 | [24:174](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-174) | Trailing chevron (decorative, hidden from screen readers) in a 40 px right gutter on every state except Loading; row role = button, hint "Opens shop details". Restyles every instance, including archived ones | UT-24 (DM approved §14 Q1) |

Sample data v4: the I-sell list uses the real 17 Dec 2026 We Buy capture; Taj Muhabath · Econsave Balakong 4.1650 is in the capture (`sources/klmc-raw/compare-rates_n_USD.txt`). Note for the Tester: Jalinan Duta · Bukit Bintang's We Buy is 4.1500 in the capture, not 4.1650, so it is not "same as your best"; the shop that is equal is Econsave Balakong.


---

## 7. Prototype

- **Page:** `04 Prototype` ([page](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=1-5)), rebuilt in v3 from clones of the v3 hi-fi frames (instances stay linked to Components v2). The v2 prototype frames, with their reactions, are in `99 Archive` section [44:3459](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3459).
- **Flow "Main journey"** · start **V01 Welcome** [44:3460](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3460):
  V01 → *Get started* → V02 → *Continue* → V03 Rates home → *Set alert* → V04 Side (nothing chosen) → tap *I buy* → V04b → *Next* → V05 Shops → *Next* → V06 Target → *Next* → V07 Preview → *Save alert* → V08 Push pre-permission → *Turn on notifications* → V09 Alerts – Saved → (tap the toast or wait 3 s) → V10 Notification → *tap* → V11 Alert detail → *Call to confirm* / *Directions* → V11c stand-in "calling (simulated)" → *2 h later: open Tukar again* (v4) → V12 "Did you get this rate?" on an app open ≥ 2 h after the call → *Yes* → V13a / *The rate was different* → V12b input → *Send* → V13b / *I didn't go* → V13c → *Done* → V03.
  **Back links (GAP-02):** V05 → V04b, V06 → V05, V07 → V06; V07 *Change buy or sell* → V04b, Shops row → V05. **Close** on V05–V07 → V07x "Leave without saving?" (*Keep editing* → V07, *Leave and discard* → V03). **Manage:** V11 ⋯ → V11m (*Edit alert* → V07, *Stop watching* → V09, *Delete alert* → V09d Undo toast → V09, *Cancel* → V11). Also: *Not now* on V08 → S04; *Skip* on V12 → V03.
- **Flow "Create alert · I sell"** · start **V04c** [44:4112](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4112) (also reached by tapping *I sell* on V04): V05s Shops → V06s Target (At or above) → V07s Preview → *Save alert* → V09, with Back on each step.
- **Flow "Inbox · feedback question (from 2 h after Call)"** (renamed in v4) · start **V14** [44:4102](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4102): question item → V12; hit item → V11.
- **v4 prototype changes (edited in place; the v3 state is kept in version `fx-rate-alert-v3-G3` and in the Tester's round-2 copies):** V03 and S01–S03 header fix (UT-27); rate rows show the chevron (UT-24); V09, V09d, V14, S04 copy (UT-29, UT-32, UT-05); V11c stand-in now says the question is not asked on the return from the call or maps, button "2 h later: open Tukar again" (UT-05); V13b copy (UT-28); V05s–V07s show 3 shops (UT-30). **New V07sx** [48:6376](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=48-6376) I-sell Leave sheet: Close on V05s, V06s, V07s → V07sx; Keep editing (and the sheet header) → V07s; Leave and discard → V03 (UT-33). **New V11e** [48:6432](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=48-6432) Edit alert: V11m *Edit alert* → V11e; Back/Close → V11; Save changes → V09 (UT-09). The Main journey flow is unchanged in its path and still runs V01 → V13.
- **Flow "System states"** · start **S01** [44:4229](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4229): *Try again* steps S01 → S02 → S03 → S04; *Turn on in Settings* → S05 Privacy; Back → S01.
- **Transitions:** push left/right for steps and Back, move-in from top for Create alert and notification, dissolve for sheets and system steps.
- **Known gaps:** Call and Directions are stood in by V11c (the phone and maps apps are not drawn). The OS permission dialog is not drawn. Tab bar items are not wired. Text fields and checkboxes are not interactive. Close on V05–V07 shows the I-buy sheet (V07x); Close on V05s–V07s shows the I-sell sheet (V07sx). The 2 h wait is shown by the V11c stand-in button, not by a timer.

## 8. Design system usage

- **Library used:** **Tukar Foundations**, approved with conditions in review-02 (§9). Foundations: [3:48](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=3-48). Components v2: [21:15](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=21-15). The v1 component board was moved to `99 Archive` ([4:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-2)), not deleted. Wireframes stay greyscale; hi-fi uses the tokens.
- **Pass 2 additions** (minor, listed for DM sign-off): variable `color/focus/ring` (alias of brand/primary, scopes stroke and fill) and text style `Caption/Strong` 12/16 Semi Bold (badges, small labels).

### 8.1 Colour tokens (Figma variables, collection "Tukar Foundations", mode Light)
Warm and trustworthy: kopi brown + saffron on cream. Avoids bank red/blue and crypto neon (CMO-03). Contrast computed with the WCAG formula [EXPERT].

| Token | Value | Use | Contrast |
|---|---|---|---|
| color/bg/canvas | #FBF7F1 | App background | – |
| color/bg/surface | #FFFFFF | Cards, sheets | – |
| color/bg/sunken | #F3ECE2 | Inputs, segmented track | – |
| color/border/subtle | #DCCFBF | Dividers (decorative only) | – |
| color/border/strong | #8A7A68 | Control borders | 3.89:1 on canvas (≥3:1 non-text) |
| color/text/primary | #2B211A | Body, numbers | 14.74:1 on canvas |
| color/text/secondary | #5E5045 | Meta, captions | 7.26:1 canvas · 6.61:1 sunken |
| color/text/on-brand | #FFFFFF | Text on primary | 9.0:1 on brand/primary |
| color/brand/primary | #6B3E1F | Primary buttons, selected state | 8.43:1 as text on canvas |
| color/brand/accent | #E9A23B | Fill behind ink only ("Best in My shops" badge, step numbers, decorative edge). **Never** text, an icon on canvas or a sole boundary: 2.03:1 on canvas (DM-09) | 7.26:1 with ink |
| color/focus/ring | → brand/primary #6B3E1F | Focus ring: 2 px ring, 2 px canvas gap (DM-03) | 8.43:1 on canvas, 9.0:1 on surface, ≥ 3:1 against every adjacent fill |
| color/status/fresh fg/bg | #1F6B45 / #E3F1E8 | Fresh, hit | 5.55:1 |
| color/status/stale fg/bg | #7A4F00 / #FCEFD3 | Stale, warnings | 6.25:1 |
| color/status/error fg/bg | #A3321F / #FBE4DF | Errors, push off | 5.69:1 |
| color/status/neutral fg/bg | #3D4A57 / #E8ECF0 | Closed, unavailable, placeholder, info | 7.64:1 |
| color/inverse bg/text | #2B211A / #F6EBDD | Toast | 13.37:1 (accent "Undo" 7.26:1) |

### 8.2 Type (Inter, 9 text styles)
Rate/Hero 40/48 Bold · Rate/Row 20/28 Semi Bold · Heading/H1 28/34 Semi Bold · Heading/H2 22/28 Semi Bold · Heading/H3 18/24 Semi Bold · Body/Default 16/24 Regular · Body/Strong 16/24 Semi Bold · Label/Default 14/20 Medium · Caption/Default 12/16 Regular (minimum size). Rates use tabular figures in build (Inter `tnum`; not settable on the Figma style via the API, noted for handoff).

### 8.3 Spacing and radius
Spacing (4-pt): 0, 4, 8, 12, 16, 20, 24, 32, 40, 48 (`space/*`). Radius: sm 4, md 8, lg 12, xl 16, pill 999 (`radius/*`).

### 8.4 Components v2 (pass 2)

| Component | Variants | Link |
|---|---|---|
| Icons | 33 drawn 24 px glyphs, one per meaning (map below) + UI icons (chevrons, bell, phone, directions, plus, info, offline, tabs, search, arrows, check, close, shield, share, refresh) | [21:16](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=21-16) |
| Badge v2 | Fresh · Stale · Out of date · No data · Unavailable · Closed · Best · Best tied · Hidden · Watching · Hit · Held · Ended · New · In My shops | [22:83](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=22-83) |
| Button v2 | Primary / Secondary / Tertiary × Default / Disabled / Focus; props Label, Show icon, Icon (swap). Disabled = sunken fill + dashed subtle border + secondary text, clearly unlike Secondary default (DM-09) | [22:120](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=22-120) |
| Side toggle v2 | I buy / I sell × Default / Focus; border/strong track outline (DM-09); hints wrap | [23:71](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-71) |
| Direction toggle v2 | At or below / At or above × Default / Focus | [23:112](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-112) |
| Chip v2 | Default / Selected / Focus | [23:122](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-122) |
| Selectable row v2 (approved gap) | Checkbox / Radio × Off / On / Disabled / Focus | [23:168](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-168) |
| Text field v2 (approved gap) | Empty / Filled / Focus / Error | [23:194](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-194) |
| Rate row v2 | Fresh · Best · Best tied · Stale · Out of date · No data · Unavailable · Closed · Hidden · Focus · Loading (DM-14); wraps at 200% text (DM-13) | [24:174](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-174) |
| List item v2 | Watching · Hit · Held · Ended · Focus (DM-02) | [24:230](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-230) |
| Bottom tab bar v2 | Active = Rates / Alerts / Inbox / More; Focus | [26:237](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=26-237) |
| Status banner v2 | Info · Out of date · Hidden · Offline · Push off | [26:275](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=26-275) |
| Toast v2 | Success · Undo | [26:283](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=26-283) |
| Sheet header v2 (approved gap: bottom sheet) | Title prop, grabber, 44 px Close | [26:284](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=26-284) |
| Device chrome (not design system) | Status bar Dark / Light, Home indicator | [26:303](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=26-303) |

### 8.4a State vocabulary and glyph map (DM-01)

One word, one glyph, one token per meaning, used on components, hi-fi, wireframes (Unicode placeholder in brackets) and the About legend. Glyphs are decorative (hidden from screen readers) because the word is always shown; the screen-reader text is the full sentence.

| Meaning | Word on screen | Glyph (wireframe placeholder) | Token (fg / bg) | Screen-reader text |
|---|---|---|---|---|
| Rate is current (≤ 24 h, read correctly) | Fresh · 1 h ago | check-circle (✓) | status/fresh | "Fresh, updated 3 PM, 1 hour ago" |
| Shop's rate older than 24 h | Stale · 27 h ago | triangle (▲) | status/stale | "Stale, updated 27 hours ago, not used for best or alerts" |
| Source unreachable, last good value shown | Out of date · last read 3:30 PM | clock (◷) | status/stale | "Out of date, last read 3:30 PM, alerts paused" |
| Shop shows 0.0000 or no date | No current rate | minus-circle (—) | status/neutral | "No current rate, not used for alerts" |
| Shop dropped off the source | Not listed now | x-circle (✕) | status/neutral | "Not listed now, not used for alerts" |
| Outside opening hours | Closed · opens 10:00 AM | moon (◐) | status/neutral | "Closed, opens 10 AM, alerts wait" |
| Best fresh rate in My shops | Best in My shops | star (★) | brand/accent fill + text/primary | "Best in My shops" |
| Tie for best (equal at 4 dp, fresh rows only) | Best in My shops · tied | star (★) | brand/accent fill + text/primary | "Best in My shops, tied with 1 other shop" |
| Parser failure, number hidden | Rate hidden | eye-off (⊘) | status/error | "Rate hidden, we can't read rates right now" |
| Alert is armed | Watching | eye (◉) | bg/sunken + text/primary | "Watching" |
| Alert crossed the number | Hit / Hit your number | target (◎) | status/fresh | "Hit your number at 11 AM" |
| Crossed while shops closed | Held · shops closed | hourglass (⧗) | status/stale | "Held until shops open" |
| End date passed or stopped | Ended | flag (⚑) | status/neutral | "Ended" |
| Unread Inbox item | New | dot (●) | brand/primary + on-brand | "New" |
| Shop is in My shops | In My shops | bookmark (▮) | bg/sunken + text/primary | "In My shops" |

Rules: ★ is used **only** for Best (DM-01). **v3 (UT-13): no Best badge on any value that is not confirmed fresh right now** (offline cache, source unreachable, parser failure). Offline cached rows use "Out of date · as of 3:55 PM", the same word and glyph as source unreachable. "Open now" is shown as text with no glyph. Fresh/"Updated", No data/"No current rate", Unavailable/"Not listed now" and "May be out of date"/Stale are unified as above.

### 8.4b Precision and input rule (DM-08)
Rates display at 4 decimals. A target typed as "4.18" is stored as **4.1800** and shown as "RM 4.1800" in the preview, alert detail, notification and list. Input: numeric keypad, up to 4 decimals, plausible range per currency and unit (USD per 1: RM 3.00–6.00 for the showcase [ASSUMPTION], from the source's range in practice), error copy "Enter a rate between RM 3.00 and RM 6.00, up to 4 decimals. Did you mean RM 4.18?" (Text field Error, [23:188](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-188)). Ties are judged at the displayed 4 dp.

### 8.5 Design-system gaps
1. Selectable row, text field, bottom sheet and the drawn icon set: **approved** in review-02 §9 and built (§8.4).
2. New for sign-off (small): `color/focus/ring` variable and `Caption/Strong` text style (§8 header). A "few shops" badge was **not** added; "Only N shops list this currency" is plain text in the subtitle so no glyph is reused.
3. Dark mode: out of MVP (review-02).
4. **New, for DM approval (v3):** (a) Status banner v2 `Action=None` variant. In v3 the inline 20 px action text is hidden on each instance and a 48 px Tertiary button sits under the banner (UT-10); a variant would make this the standard. (b) Rate row v2 trailing chevron, so rows read as tappable (UT-24). **v4: both approved by the DM (iteration 2).** (b) is applied to the Rate row v2 main component [24:174](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-174) (chevron in a 40 px right gutter, decorative). (a) is approved as standard; the existing instances already hide the inline action, so no frame changed; the variant itself will be added to Status banner v2 with the next component pass.

---

## 9. Accessibility notes (WCAG 2.2 AA)

- **Contrast:** all text pairs in §8.1 are ≥ 4.5:1 (lowest 5.55:1); control borders 3.89:1 (≥ 3:1, 1.4.11). Wireframe greys are low-fi only; hi-fi uses the tokens.
- **Not colour alone (1.4.1):** every state is a glyph + word (Fresh, Stale, No data, Unavailable, Closed now, Best in My shops, Watching, Hit, Held, Ended). Side and direction selected states use a ✓ glyph, a 2 px border and bold weight as well as colour. Direction uses ↓/↑ arrows plus words. Disabled buttons always have a reason in text next to them.
- **Targets (2.5.8):** buttons 48 px tall; segmented options, list items, banner actions and back links ≥ 44 px; checkbox rows ≥ 56 px. Minimum 24×24 is exceeded everywhere.
- **Focus order:** top to bottom as drawn: header/back → state banner (if any) → side toggle → scope toggle → rows → primary action → tab bar. Banners announcing system states come first so screen-reader users hear "Rates may be out of date" before any number.
- **Screen reader labels (planned for hi-fi spec):** rate rows read as one sentence, e.g. "Jalinan Duta, Masjid India. You pay 4.19 ringgit per 1 US dollar. Fresh, updated 3 PM, 1 hour ago. Source klmoneychanger.com." The raw number "RM 4.1900" is never read alone; side and unit are always included (PP1 accessibility need). Glyphs are decorative (hidden) because the word follows.
- **Status messages (4.1.3):** toasts are polite live regions, visible ≥ 6 s, and never the only record (the list or Inbox holds the state).
- **Errors (3.3.1, 3.3.3):** "Tick at least 1 shop", "Already there today" are text, next to the control, with a suggested fix.
- **Content and expansion (CS-01):** all text wraps; no fixed-width labels; long shop names wrap rather than truncate (checked on "Wawasan Ilham · Hero Market Puchong"). Bahasa Malaysia strings expected to run longer [ASSUMPTION]; to be checked in pass 2.
- **Focus (DM-03, 2.4.7 / 2.4.11 / 2.4.13):** Focus variants on Button, Side and Direction toggles, Chip, Selectable row, Text field, Rate row, List item and Tab bar: 2 px `color/focus/ring` with a 2 px canvas gap (≥ 3:1 against all adjacent colours). The sticky tab bar (80 px) never covers a focused item: scroll containers carry 96 px bottom padding and scroll the focused item into view; toasts sit above the tab bar and never take focus.
- **200% text and BM strings (DM-13, CS-01):** checked on board [33:2560](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=33-2560). At 200% the side toggle hint wraps inside the segment; the rate row now wraps (shop name keeps ≥ 180 px, the rate drops below it, the unit drops below the badge) instead of breaking words; tab labels fit. BM strings ("Saya beli USD", "Terbaik di Kedai Saya · seri", "Peti masuk") fit at 100%. BM copy is an unreviewed draft [ASSUMPTION], not a translation.
- **Non-text contrast (DM-09):** segmented tracks have a border/strong outline (3.89:1); unselected segments no longer rely on the 1.10:1 fill. Disabled Secondary is visibly different from default. brand/accent is never text, an icon on canvas or a sole boundary.
- **Motion:** none required; skeleton loading has no shimmer requirement. Prototype transitions are 0.25–0.3 s; reduced-motion users get instant changes in build.
- **Glyphs:** Unicode placeholders remain only in the greyscale wireframes; hi-fi uses the drawn icon set (§8.4a).

---

- **v3 additions (UT-10, UT-23):** banner actions ("Try again", "Turn on in Settings"), "Change buy or sell", "Add trip date" and "Show all 10 shops" are now separate Tertiary buttons, 48 px tall, and the banners themselves are not interactive (no nested targets). Back on create steps is 44 px tall, ≥ 67 px wide. The full screen-reader and focus-order spec for the create flow, sheets and system states is on the annotation board [44:2680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2680) [EXPERT]; it needs verification with VoiceOver/TalkBack in a build.

## 10. Assumptions to test

| # | Assumption | Linked screen | Suggested test |
|---|---|---|---|
| DA1 | "I buy / I sell" with "lower / higher is better" lets people pick the right side first time (A7, SC1) | [Alert/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-127), [Rates/02](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-60) | Comprehension task: "You fly to the US next week" / "You're back with USD" → which side? (5–8 real participants) |
| DA2 | People understand "My shops" and "Best in My shops" as their own set, not all KL (A6) | [Shops/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-5) | Ask participants to explain the badge in their own words |
| DA3 | Explicit ↓/↑ + "better / worse for you" prevents wrong-direction alerts; worse-for-you alerts are wanted | [Alert/03](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-2), [15:30](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-30) | Mixed tasks (buy-below, sell-above, buy-above); count direction errors |
| DA4 | Asking for push at first alert save (B) gives higher opt-in than at onboarding end (A) | [11:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-46), [Flow 1](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-2) | Ready-to-run A/B plan only (needs real traffic, D8) |
| DA5 | 24 h freshness and 6 h cooldown are right | [Alert/04](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91), [13:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2) | Needs update-frequency data (A9, blocked by D10) |
| DA6 | Holding alerts until the shop opens is acceptable to users | [Alerts/01](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-6) | Interview probe |
| DA7 | "Did you get this rate?" is answered and not felt as nagging (CMO-05) | [16:78](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-78) | Diary study / post-launch response rate |
| DA8 | A cap of 5 shops is enough (USD had 10 outlets on 17 Dec) | [14:47](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=14-47) | Interview: how many shops would you consider? |
| DA9 | Absolute + relative time ("3:00 PM (1 h ago)") is read correctly | rate rows | Usability test read-back |
| DA10 | The kopi/saffron palette reads as warm and trustworthy, not bank or crypto (CMO-03) | [Foundations](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=3-48) | 5-second / preference test in pass 2 |
| DA11 | Hiding numbers on parser failure is better than showing "may be wrong" numbers | [18:89](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-89) | DM decision; later interview probe |
| DA13 | "Best in My shops · tied" on two rows is read as "both equally good", not as an error (DM-07) | [Rates home](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-231), [Inbox tie notice](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-798) | Ask participants which shop is best and why |
| DA14 | People understand "Rate hidden" (parser failure) and still trust the app afterwards | [Parser failure](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253) | Expert walkthrough, then interview probe |
| DA15 | The notification is understood without opening the app: side, rate, shop, time (DM-06, SC1) | [Notification](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-658) | 5-second test on the lock screen |
| DA16 | One-tap feedback is answered more often than the radio version (CMO-05) | [Feedback](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-683) | Post-launch response rate (needs real use) |
| DA17 | Asking "Did you get this rate?" only when Tukar is opened at least 2 h after Call/Directions (never on the return from the call or maps; otherwise an Inbox item from the 2 h mark) gets more, and more accurate, answers than asking straight after Call (UT-05, DM decision, v4). The 2 h value is an [ASSUMPTION] | [Feedback/01 v3](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1874), [Inbox v3](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864) | T7 probe; post-launch response rate by trigger (needs real use) |
| DA18 | With no side pre-selected, fewer people save the wrong side, at little cost in time (UT-02) | [Alert/01 v3](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1359) | SC1 buy and sell tasks (T2/T3); count wrong-side saves and Back use |
| DA19 | The customer-side preview sentence ("…when I can sell USD for RM 4.2000 or more…") catches side errors before save (UT-03) | [Preview I sell](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | Ask participants to read the sentence back before saving |
| DA12 | Trip end date is understood and used (PP3). v3: no end date by default; "Add trip date" is optional | [15:91](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) | Usability task with a trip scenario |

---

## 11. Claims and disclosure copy applied (CMO-02, direction §11.2)

| Required copy / rule | Where applied |
|---|---|
| "Listed rate. Confirm with the shop before you go." | How it works (11:20), Rates/02 (12:60), Shop detail (12:219), Alert/04 (15:91), Alert/05 (16:17, 16:46), About (17:230), Status banner component (5:163) |
| Source on every rate ("klmoneychanger.com") | Every rate row meta line; screen subheads "Rates from klmoneychanger.com"; notification body |
| "Not affiliated with the shops listed or with klmoneychanger.com." | Onboarding/02 (11:20), About & sources (17:230) |
| "Concept · sample rates captured 17 Dec 2026" | Welcome (11:5), Rates/01 (12:5), More (17:189), Info banner component (5:163); every wireframe section subtitle |
| No shop logos | None used; shops are text only |
| "Best in My shops" allowed (scoped) | Badge component (4:33), Rates/02 (12:60) |
| Neutrality (CMO-04): ordered by rate only | Rates/02 sort captions; About "No shop pays to be listed or ranked" (17:230) |
| **Never** list ("best rate in KL", "guaranteed", "real-time", "live", "all money changers", "banks", "38 currencies", "first", "only" as a claim) | Checked across all frames: none used. "Only 2 shops list THB" is a coverage statement, not a superiority claim. Currency list avoids "38 currencies" |
| Operational promises tagged (DM-10) | "Your alerts still run on our server" (Offline banner) was **removed in v3** (banner now: "Showing rates from 3:55 PM… They may have changed."); in v2 it was **[ASSUMPTION]**, pending HoD/engineering confirmation (review-02 §10b). "Our team has been told" removed from hi-fi; parser-failure copy no longer promises it until the S-02 owner exists **[ASSUMPTION]**. "Device data is removed 90 days after you last open Tukar" (Privacy) = **[ASSUMPTION]**, pending HOD-05/legal; the screen is marked "Draft for review" |
| Real shop names and phone numbers in showcase assets (DM-10) | Hero frames mask shop names ("Sample shop A/B/C"); no phone number appears on any hi-fi or hero frame (Call button only); wireframe numbers masked "+603 •••• 6166 (sample)". Real names remain in product screens as labelled sample data, pending the CMO decision (review-02 §10) |
| Hero frames carry the concept label (CS-04) | All three heroes: "Concept · sample rates captured 17 Dec 2026" + disclosure + not-affiliated line |
| v3 claims fixes (UT-12) | "as soon as" removed from the pre-permission sheet (now "We'll tell you when you can buy USD for RM 4.1800 or less at one of your 3 shops"); "honest for everyone" removed from Thanks (now "Answers like yours help us spot listed rates that may be wrong"); Inbox "none were missed" removed. ~~"We'll check it against the next reads" (Thanks – different)~~ **v4 (UT-28, DM §14 Q3):** replaced by "Thanks. This helps us spot rates that may be out of date." No promise of a check; include in the CMO claims check at G5 |
| Tone: calm, no exclamation marks, no urgency | Checked: no "!" in UI copy; notification "Confirm before you go" rather than "Hurry" |

---

## 12. Event tracking plan (HOD-06, CMO-05)

> Plan only. No data exists; nothing here is a result. Targets stay [ASSUMPTION] until set with evidence (direction §11.5). Owner of the A/B plan: Tester (ready-to-run only, D8).

**Common properties on every event:** `install_id` (random, device-bound, no PII), `session_id`, `ts` (UTC), `platform` (ios/android), `app_version`, `locale` (en/ms), `system_state` (none / out_of_date / rate_hidden / offline / push_off), `push_variant` (B default; A only inside a live A/B). **Never collected:** name, phone, email, precise location, contact list. `shop_id` is the public listing ID.

| # | Funnel step (direction §11.5) | Event | Fires when | Key properties | Feeds |
|---|---|---|---|---|---|
| 1 | Install | `app_first_open` | First launch | `install_source` (after launch: organic / paid / unknown) | Install count, acquisition mix |
| 2 | (all) | `screen_viewed` | Every screen | `screen_name`, `previous_screen` | Funnel, drop-off |
| 3 | Onboarding done | `onboarding_completed` | "Continue" on How it works | `duration_s` | Onboarding completion |
| 4 | — | `currency_selected` | Pick currency | `currency`, `shops_listed`, `few_shops` (bool) | Coverage demand (Add-D9) |
| 5 | — | `my_shops_saved` | Save My shops | `currency`, `shop_count`, `hit_limit` (bool) | DA8 (cap of 5) |
| 6 | First alert (start) | `alert_create_started` | Alert / + New / empty state / copy for next trip | `entry_point`, `currency` | Create funnel |
| 7 | First alert (steps) | `alert_create_step_completed` | Next on each step | `step` (currency / side / shops / target / preview), `side` (buy/sell), `entry_side` (side the user was viewing, if any), `back_used` (bool), `direction`, `shop_count`, `target_vs_best` (better / worse / already_met), `error_shown` | SC1 proxy, DA1, DA3 |
| 8 | **First alert created (activation)** | `alert_created` | Save alert | `currency`, `side`, `direction`, `shop_count`, `target_rate` (4 dp), `target_gap_pct`, `has_end_date`, `is_first_alert`, `already_met_choice` | Activation, DA12 |
| 9 | Push permission | `push_preprompt_shown` | Permission/01 shown | `trigger` (first_alert_save) | Opt-in funnel |
| 10 | Push permission | `push_preprompt_answered` | Turn on / Not now | `choice` | Opt-in funnel |
| 11 | **Push permission granted** | `push_permission_result` | OS dialog closes | `os_result` (granted / denied / provisional) | Opt-in; A/B primary metric = first alert created **and** push granted per install (review-02 Q2) |
| 12 | **Alert fired** (server) | `alert_fired` | Engine sends | `alert_ref` (hashed), `currency`, `side`, `direction`, `matched_shops` (≥ 2 = tie), `rate`, `rate_updated_at`, `freshness_state` (must be fresh), `shop_open` (must be true), `channel` (push / inbox_only), `held_min`, `delay_min` | Fired count; **guardrail: 0 fired on non-fresh, placeholder or unavailable rows** |
| 13 | Alert delivered (server) | `alert_delivered` | Push provider receipt | `latency_s`, `channel` | Delay state, reliability |
| 14 | **Alert opened** | `alert_opened` | Notification, Inbox or list tap | `source`, `min_since_fired` | Open rate |
| 15 | **Call / Directions (north star)** | `call_tapped` · `directions_tapped` | Button tap | `alert_ref` (nullable), `shop_id`, `from_screen` (alert_detail / shop_detail), `rate_shown` | North star = alerts acted on |
| 16 | Trust loop | `feedback_prompt_shown` | v4 rule: on an app open at least 2 h after a Call/Directions tap on a hit alert, never on the return from the phone or maps app; otherwise as an Inbox item from the 2 h mark [ASSUMPTION]; once per alert hit | `trigger` (app_open_2h / inbox_2h), `min_after_action` (always ≥ 120), `alert_ref` | Response rate, DA7, DA16, DA17 |
| 17 | **Trust (co-equal guardrail)** | `feedback_submitted` | One tap | `answer` (got_it / different / didnt_go / skip), `shop_id`, `listed_rate`, `reported_rate` (only if "different") | Trust = got_it ÷ (got_it + different); "rate was different" reports. Private, never changes ordering (review-02 Q4) |
| 18 | Retention | `alert_edited` · `alert_stopped` · `alert_deleted` · `alert_delete_undone` · `alert_create_abandoned` | Manage actions; Leave and discard (v3) | `alert_ref`, `field_changed`, `state_before` | Alert hygiene |
| 19 | Retention | `alert_copied_for_new_trip` | Copy on an Ended alert | `currency`, `days_since_end` | Second trip within 6 months |
| 20 | Guardrail | `push_disabled_detected` | App open finds push off after it was on | `days_since_grant` | Notification opt-out rate |
| 21 | Guardrail | `system_state_shown` | Banner shown | `state`, `duration_s` | Source / parser reliability (S-02) |
| 22 | Acquisition (Phase 2, CS-03) | `rate_shared` | Share a rate (not in MVP UI) | `channel` (whatsapp / other), `currency`, `shop_id`, `includes_source_and_time` (must be true) | Share-a-rate KPI |
| 23 | Compliance | `privacy_viewed` · `data_delete_requested` | Privacy screen / Delete my data | — | PDPA requests |

**KPI formulas** (definitions only): activation = installs with `alert_created` in the first session ÷ `app_first_open`; push grant = `push_permission_result:granted` ÷ `push_preprompt_shown`; north star = `alert_opened` followed by `call_tapped` or `directions_tapped` within the same session ÷ `alert_opened`; trust = see row 17; retention = installs with a Watching alert at day 30. Data retention for event data follows the privacy notice (90 days after last open) **[ASSUMPTION, pending HOD-05/legal]**.

---

## 13. Revision Log

**v4 summary (iteration 2, Tester round 2 + DM decisions):** 17 rows. Fixed 10 (UT-05 iteration 2, UT-24, UT-27–UT-33, UT-09/GAP-05) · No change/approved 2 (UT-14 confirmed, Status banner variant approved) · Deferred to iteration 3, 5 (UT-18, GAP-08, GAP-09, GAP-10, SC-11), all Low or P2/P3. **No Critical or High item is open.** All Fixed rows are ready for the Tester's expert re-check.

**v3 summary (iteration 1, Tester round 1):** 36 items answered (26 UT, 9 GAP, 1 minor gap) plus 1 claims-scan note. Fixed 29 · Partially fixed 3 (UT-09, UT-18, GAP-05) · Not fixed 4 (UT-24 awaiting DS approval; GAP-08, GAP-09 and the minor SC-11 gap deferred to iteration 2). All 7 High items are Fixed. Every Fixed/Partially fixed item is ready for the Tester's expert re-check; the v3 frames carry the issue IDs in their section labels.

| Iteration | Source | Issue | Response | What changed / reason | Figma link | Ready for re-check |
|---|---|---|---|---|---|---|
| v1 | HOD-01 | Provider independence, source named per rate, launch gate | **Partially fixed** (design side) | Every rate names its source; About states "our server reads it; your phone never contacts the site"; Flow 4/6 show server-side checks. Pluggable provider and launch gate are engineering/business items, not screens | [17:230](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-230), [10:61](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-61) | Yes (design part) |
| v1 | HOD-02 | Digital KPI framework | **Partially fixed** | Funnel steps have a screen each (install → onboarding → push result → first alert → fired → opened → Call/Directions → feedback). KPIs themselves are in direction §11.5; instrumentation in HOD-06 | [Flow 1](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-2), [Flow 4](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-71) | Planned for pass 2 / G4 |
| v1 | HOD-03 | System states and engine rules as screens by G2 | **Fixed (wireframe level)** | All 5 row states, 5 system states, engine rules (crossing, re-arm, cooldown, hours, freshness) shown as frames and Flow 6; rules surfaced to users on Alert/04 | [13:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=13-2), [18:23 section](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-23), [16:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-46), [15:91](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) | Yes |
| v1 | HOD-04 | MVP scope | **Fixed** | Screens cover only MVP: I buy/I sell, above/below, My shops ≤ 5, coverage-driven currency list with Few/Empty states, no account, no location, no charts/history | [IA](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=6-2) | Yes |
| v1 | HOD-05 | Push pre-permission, Inbox, identity, no location, privacy notice | **Partially fixed** | Pre-permission (option B) + denied state, Inbox tab, anonymous model, Directions hand-off, plain privacy notice draft (needs legal review). Hi-fi and final copy in pass 2 | [11:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-46), [17:114](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-114), [18:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=18-2) | Yes (onboarding flow); rest at G4 |
| v1 | HOD-06 | Event tracking plan | **Not fixed (planned)** | Out of scope for pass 1 per DM task; pass 2 | – | Planned for pass 2 / G4 |
| v1 | CMO-01 | Positioning, segment, one message per screen, benefit first | **Fixed (wireframe level)** | Welcome leads with "Know the rate before you go."; trip-led empty states (PP3); one primary message per screen | [11:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-5), [17:86](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-86) | Yes |
| v1 | CMO-02 | Claims and disclosure standard | **Fixed (wireframe copy)** | See §11; full copy deck re-checked in hi-fi | §11 | Yes |
| v1 | CMO-03 | Working brand and tone in foundations | **Fixed (proposed)** | Tukar foundations: warm palette, Inter, numbers as hero, calm tone. Pending DM approval; name not cleared | [3:48](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=3-48) | Yes (DM approval) |
| v1 | CMO-04 | Neutrality rule | **Fixed** | Sort by rate only, stated in UI and About; no sponsored slots designed | [12:60](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-60), [17:230](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-230) | Yes |
| v1 | CMO-05 | Trust loop + brand KPIs + share event | **Partially fixed** | "Did you get this rate?" with "rate was different" path and thanks state. KPI/event definitions and share event in HOD-06 (pass 2) | [16:78](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-78), [16:109](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-109) | Loop: Yes · KPIs: pass 2 / G4 |
| v1 | CMO-06 | Competitor check before any differentiation claim | **Not fixed (not a design item)** | No differentiation claims in any UI copy. Check itself is Researcher + user | – | N/A until G5 |
| v1 | S-03 / CS-02 | Feedback prompt; trip end date | **Fixed** | Both in MVP wireframes (end date optional, simple) | [15:91](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) | Yes |
| v1 | CS-01 | BM + English readiness | **Partially fixed** | All text wraps; no fixed-width labels. BM string test in pass 2 | – | Pass 2 |
| v1 | CS-03 / CS-04 | Share a rate; 3 hero frames | **Not fixed (planned)** | Phase 2 / G5 per direction §11.7 and CMO | – | Pass 2 / G5 |
| v2 | DM-01 | One state vocabulary and glyph map | **Fixed** | Table §8.4a; Badge v2 (15 states) and Rate row v2 rebuilt; drawn icon set with ★ only for Best, ◎ target for Hit, bookmark for In My shops; wireframe labels (13:42, 13:66, 13:76, 13:86, 16:30, 16:62, 17:38, 12:246, 18:50) and About legend (17:250–253) rewritten | [22:83](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=22-83), [21:16](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=21-16), [17:230](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=17-230) | Yes |
| v2 | DM-02 | Alert lifecycle aligned | **Fixed** | List item v2 = Watching / Hit / Held / Ended (+Focus). User Pause removed from MVP; Flow 5 now "Stop watching → Ended" (10:14, 10:44) | [24:230](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-230), [10:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-2) | Yes |
| v2 | DM-03 | Focus state | **Fixed** | `color/focus/ring` + Focus variants on Button, toggles, Chip, Selectable row, Text field, Rate row, List item, Tab bar; tab bar / toast rule in §9 | [21:15](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=21-15) | Yes |
| v2 | DM-04 | Push option B everywhere | **Fixed** | IA: push node moved under Alerts after first Save, onboarding "2 screens (no push ask here)", quiet hours removed; Flow 1 edges = "Get started", "Continue", "Save alert", "Turn on notifications"; frames renamed `Permission/01 …` (11:46, 11:69) | [6:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=6-2), [8:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-2), [30:599](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-599) | Yes |
| v2 | DM-05 | Parser failure consistent with X | **Fixed** | Flow 6 node 10:87 = frame wording; "Last read" = last fully valid read; numbers return on the next fully valid read; hi-fi S02 shows the same | [10:61](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-61), [32:1253](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253) | Yes |
| v2 | DM-06 | Customer wording on alert surfaces | **Fixed** | Notification and Alert/05 lead with "You can buy USD for RM 4.1800 at Jalinan Duta · Masjid India"; shop's "We Sell" is the secondary line; 16:5 and 11:46 copy now match | [31:658](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-658), [31:680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=31-680), [16:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-5), [11:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-46) | Yes |
| v2 | DM-07 | Tie rule specified and drawn | **Fixed** | Badge "Best in My shops · tied" (SR "tied with 1 other shop"); equal at 4 dp, fresh rows only; real 17 Dec tie (RM 4.1900) on Rates home; Inbox tie notice "2 of your shops sell USD for RM 4.1900" naming both; wireframe 12:103/12:115 relabelled | [27:231](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=27-231), [32:798](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-798), [12:60](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-60) | Yes |
| v2 | DM-08 | Precision rule | **Fixed** | §8.4b; Text field shows "Saved as RM 4.1800"; preview, detail, list and wireframes use RM 4.1800 | [23:194](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-194), [29:567](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=29-567) | Yes |
| v2 | DM-09 | Non-text contrast and states | **Fixed** | Disabled Secondary distinct; segment tracks outlined with border/strong; accent rule in §8.1 | [22:120](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=22-120), [23:71](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-71) | Yes |
| v2 | DM-10 | Claims hygiene | **Fixed** | Rates/01 caption exactly "Concept · sample rates captured 17 Dec 2026" (12:10); operational copy tagged [ASSUMPTION] in §11; hero frames mask shop names; no phone numbers on hi-fi/hero; wireframe numbers masked | [12:5](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-5), [32:2194](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2194) | Yes |
| v2 | DM-11 | Sample-data hygiene | **Fixed** | v2 components use "Jalinan Duta" / "Taj Muhabath"; Fresh example "1 h ago" against 4:00 PM; every 16 Dec stale date labelled ILLUSTRATIVE; lock-screen weekday corrected to Friday 18 December | [24:174](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-174), [28:255](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=28-255) | Yes |
| v2 | DM-12 | Feedback sheet one-tap | **Fixed** | Hi-fi: three one-tap buttons + Skip; wireframe 16:78 relabelled as one-tap answers | [32:683](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-683), [16:78](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=16-78) | Yes |
| v2 | DM-13 | Text resize and BM | **Fixed (expert check)** | 200% and BM board; rate row made to wrap; side toggle hints wrap; BM strings are an unreviewed draft [ASSUMPTION] | [33:2560](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=33-2560) | Yes (re-check at 200%) |
| v2 | DM-14 | Loading and New variants | **Fixed** | Rate row `State=Loading`; Badge `State=New` | [24:170](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-170), [22:75](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=22-75) | Yes |
| v2 | HOD-05 | Push, identity, privacy notice | **Fixed (design side)** | Option B pre-permission sheet, push-denied state, Inbox, anonymous model, Directions hand-off (no location), hi-fi privacy notice marked draft. Legal review and 90-day rule remain [ASSUMPTION] | [30:599](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=30-599), [32:1431](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1431), [32:1625](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1625) | Yes (G4 for legal) |
| v2 | HOD-06 | Event tracking plan | **Fixed (plan)** | §12: one event per funnel step with properties, guardrails, KPI formulas; A/B stays a ready-to-run plan (Tester) | §12 | Yes |
| v2 | HOD-03 | System states as screens | **Fixed (hi-fi)** | Source unreachable, parser failure, offline, push denied in hi-fi; delayed at wireframe level (16:46) | [32:1145](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1145), [32:1253](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1253), [32:1357](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1357), [32:1431](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-1431) | Yes |
| v2 | CMO-02 | Claims standard in hi-fi | **Fixed** | Source + time on every rate; disclosure on lists, preview, detail; not-affiliated in onboarding and heroes; concept label on Welcome, Rates, heroes | §11 | Yes |
| v2 | CMO-05 | Trust loop, brand KPIs, share event | **Fixed** | One-tap loop in hi-fi and prototype; trust KPI and `rate_shared` event (Phase 2) in §12 | [32:683](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-683), §12 | Yes |
| v2 | CS-04 | 3 hero frames | **Fixed** | Alert notification, My shops comparison, plain-sentence preview; concept label on each | [32:2195](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2195), [32:2228](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2228), [32:2339](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=32-2339) | For CMO at G5 |
| v2 | CS-01 | BM readiness | **Partially fixed** | Layouts wrap at BM length and 200%; real BM copy needs a native reviewer | [33:2560](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=33-2560) | G3 |
| v2 | CS-03 | Share a rate | **Not fixed (Phase 2)** | Event defined; no UI in MVP per direction §11.7 | – | – |
| v3 | UT-01 | No Back between create steps (High) | **Fixed** | Back (chevron + "Back", 44 px tall) top-left on steps 2–4, keeps answers; preview "Change buy or sell" and the Shops row jump to their step; Close asks "Leave without saving?" (Keep editing first) | [42:1397](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1397), [42:1420](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1420), [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1481](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1481), [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598), [42:1621](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1621), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | Yes |
| v3 | UT-02 | Side pre-selected (High) | **Fixed** | No default: both options off, Next disabled with the reason in text. No pre-select from the Rates side either; `entry_side` is logged instead (§12 event 7) so we can see mismatch without steering. DA18 | [42:1359](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1359), [42:1378](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1378), [42:1579](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1579) | Yes |
| v3 | UT-03 | Preview in shop's point of view (High) | **Fixed** (DM decision) | Customer side always: "Tell me when I can buy USD for RM 4.1800 or less at any of my 3 shops." / "Tell me when I can sell USD for RM 4.2000 or more at any of my 2 shops." Shop's "We Sell" / "We Buy" is the secondary line. Same on the pre-permission sheet. Direction §4 example is overridden per DM | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647), [42:1530](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1530) | Yes |
| v3 | UT-04 | Thanks screen misreports the answer (High) | **Fixed** | Three confirmations, one per answer (got it / rate was different with the reported RM 4.1950 / didn't go); hi-fi Feedback/02 rate input added; prototype routes each answer to its own screen | [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960), [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000), [42:2040](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2040), [42:1917](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1917) | Yes |
| v3 | UT-05 | Asked straight after Call (High) | **Fixed** (DM decision) | Never immediately. Asked once on the next app open after a Call/Directions tap, or as an Inbox item after 3 h [ASSUMPTION], only for that alert; rule written in §4 flow 4, §12 event 16, note 44:2703. Prototype uses a stand-in (V11c) between Call and the question. DA17 | [42:1874](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1874), [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864), [44:3888](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3888) | Yes |
| v3 | UT-06 | No I-sell target/preview (High, test readiness) | **Fixed** | Hi-fi I-sell Shops, Target (At or above, "Higher is better when you sell", best now RM 4.1650 tied, real We Buy values) and Preview; wired as flow "Create alert · I sell" | [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598), [42:1621](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1621), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647), [44:4112](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4112) | Yes |
| v3 | UT-07 | Inbox tie notice unexplained (High) | **Fixed** (DM decision) | Inbox holds only target hits, system notices and the one-time feedback question. Tie notice removed. A tie is shown inside the hit alert detail naming both shops (Alert/05 tie) | [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864), [42:1789](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1789) | Yes |
| v3 | UT-08 | Hit list item doesn't name the shop | **Fixed** | "Hit 3:00 PM at Jalinan Duta · Masjid India · …" | [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | Yes |
| v3 | UT-09 | No manage actions on detail | **Partially fixed** | ⋯ Manage alert (44 px) on Hit, tie and Watching details → sheet Edit / Stop watching / Delete / Cancel; Watching detail with Edit + Stop watching; Undo toast after delete. Not drawn: an "Edit alert" header variant of the create steps (Edit reuses the steps and opens on the preview) | [42:1758](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1758), [42:1820](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1820), [43:2660](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=43-2660), [42:1851](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1851) | Yes |
| v3 | UT-10 | Text actions 20 px; nested banner target | **Fixed** | Banner actions are separate 48 px Tertiary buttons under the banner; banners are not interactive; "Change" on end date replaced by an "Add trip date" 48 px button; Back 44 px. DS variant proposed (§8.5 item 4a) | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172), [42:2191](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2191), [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446) | Yes |
| v3 | UT-11 | Optional end date pre-filled | **Fixed** | Default "None set" + "Add trip date"; Alerts list reads "no end date". DA12 updated | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | Yes |
| v3 | UT-12 | Claims drift ("as soon as", "honest for everyone") | **Fixed** | Both replaced (Tester's wording); Inbox "none were missed" also removed. New line "We'll check it…" on Thanks – different is flagged [ASSUMPTION] in §11 (needs an owner) | [42:1530](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1530), [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960), [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000) | Yes |
| v3 | UT-13 | Best rules differ between system states | **Fixed** | One rule: no Best on any value not confirmed fresh. Offline rows now "Out of date · as of 3:55 PM"; recorded in §8.4a | [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) | Yes |
| v3 | UT-14 | Creating an alert while paused undefined | **Fixed** | Chose disable-with-reason: "Set alert" disabled on Source unreachable, Parser failure and Offline; each banner says "you can set new ones when rates are back" / "when you're back online" | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) | Yes |
| v3 | UT-15 | Two times on parser failure | **Fixed** | Rows show "Rate hidden" only; banner "Last correct read 3:30 PM" | [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153) | Yes |
| v3 | UT-16 | Unmasked phone number on wireframe | **Fixed** | "Call to confirm · +603 •••• 6166 (sample)" | [12:242](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-242) | Yes |
| v3 | UT-17 | Save button over home indicator; faded reason | **Fixed** | Bottom padding 50 px; one disabled row less (list scrolls); reason text at text/secondary: "Limit reached: 5 of 5. Untick one to add this shop." | [42:2114](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2114) | Yes |
| v3 | UT-18 | Not all shops shown; "3 of 5" ambiguous | **Partially fixed** | "3 chosen · up to 5"; "Show all 10 shops that list USD" (48 px); a non-My-shops shop that equals your best is marked. Not drawn: the expanded 10-shop list state | [42:1397](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1397), [42:1598](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1598) | Yes |
| v3 | UT-19 | Rates button labelled "Alert" | **Fixed** | "Set alert"; accessible name "Set an alert for US dollar" (layer name + annotation board) | [42:2080](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2080) | Yes |
| v3 | UT-20 | Notification body 4 lines | **Fixed** (device check pending) | Title "You can buy USD for RM 4.1800"; body "Jalinan Duta · Masjid India · listed 11:00 AM. Confirm with the shop before you go." Shop label and source move to the detail. Truncation still to check on a device (T0) | [42:1741](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1741) | Yes |
| v3 | UT-21 | Stale rows at full size | **Fixed** | Divider "Not used for alerts right now · shown below the 6 fresh, open shops"; stale/closed rates in Body/Strong, text/secondary | [42:2099](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2099) | Yes |
| v3 | UT-22 | "How it fires" jargon | **Fixed** | "Once. Again only if the rate goes back above RM 4.1800 and then drops to it again, at least 6 h later." (sell: below / rises) | [42:1446](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1446), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | Yes |
| v3 | UT-23 | Screen-reader text not specified for create flow | **Fixed** (spec; build verification pending) | Annotation board: names, roles, states, focus order for Side, Shops, Target (incl. error), Preview, sheets, system states; arrows hidden; "—" read "Rate hidden"; banner announced first (role=status, parser failure role=alert) | [44:2680](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2680) | Yes (expert re-check; AT test needs a build) |
| v3 | UT-24 | Rate rows don't look tappable; Shop detail wireframe only | **Not fixed** | Needs a change to the Rate row v2 main component (chevron), which is a design-system change awaiting DM approval (§8.5 item 4b); hi-fi Shop detail deferred to iteration 2 because it is off the SC1/SC2 path. Wireframe 12:219 remains | [12:219](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=12-219) | No |
| v3 | UT-25 | No currency step from Alerts "+ New" | **Fixed** | Alert/00 "New alert · which currency?" (reuses Rates/01 list), then step 1. Not wired in the prototype (tab bar not wired) | [42:1708](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1708) | Yes |
| v3 | UT-26 | Invalid-target error only a component | **Fixed** | Alert/03 Error screen ("RM 418 is outside the usual range… Did you mean RM 4.18?"), Next disabled with reason; per-case copy (decimals, empty, not a number) in note 44:2702 | [42:1682](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1682), [44:2702](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2702) | Yes |
| v3 | GAP-01 | I-sell Target + Preview | **Fixed** | See UT-06 | [42:1621](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1621), [42:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1647) | Yes |
| v3 | GAP-02 | Back between create steps | **Fixed** | See UT-01; wired in Main journey and I-sell flows | [44:3570](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3570), [44:3597](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3597), [44:3626](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3626) | Yes |
| v3 | GAP-03 | Tie alert detail | **Fixed** | Alert/05 Hit, tie at 2 shops | [42:1789](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1789) | Yes |
| v3 | GAP-04 | Answer-specific confirmation + hi-fi Feedback/02 | **Fixed** | See UT-04 and UT-05 | [42:1917](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1917), [42:1960](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1960), [42:2000](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2000), [42:2040](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2040) | Yes |
| v3 | GAP-05 | Manage: Watching detail, Edit, Stop, Delete + Undo | **Partially fixed** | See UT-09 (Edit header variant not drawn) | [42:1820](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1820), [43:2660](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=43-2660), [42:1851](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1851) | Yes |
| v3 | GAP-06 | Currency step from Alerts "+ New" | **Fixed** | See UT-25 | [42:1708](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1708) | Yes |
| v3 | GAP-07 | Alert/03 invalid-target error screen | **Fixed** | See UT-26 | [42:1682](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1682) | Yes |
| v3 | GAP-08 | Ended alert → copy for next trip | **Not fixed** (deferred to iteration 2) | Low priority for SC1/SC2; the Ended list item already offers "copy for your next trip". Detail + copy flow to be drawn next | [42:1728](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1728) | No |
| v3 | GAP-09 | Held alert detail | **Not fixed** (deferred to iteration 2) | Held state exists in the list and Inbox with its reason and send time; a detail frame is next. Low risk for SC1 | [42:1864](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1864) | No |
| v3 | GAP (minor) | Return from OS Settings with push on (SC-11) | **Not fixed** (deferred) | Would be the Alerts list without the banner plus a success toast; not drawn this iteration | – | No |
| v3 | Claims scan | Disclosure line missing on S01–S03 and All listed | **Partially fixed** | Added to S01–S03; the scrolled All-listed frame still relies on the list header | [42:2134](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2134), [42:2153](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2153), [42:2172](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-2172) | Yes |
| v4 | UT-05 (iteration 2) | Question could still appear within a minute of calling, on the return from the phone/maps app (residual High) | **Fixed** (DM decision) | Rule now: ask only when the user opens Tukar **at least 2 h** after the Call/Directions tap [ASSUMPTION]; **never** on the return from the phone or maps app; if they don't open the app, the question waits in the Inbox from the 2 h mark; one ask per alert hit. 3 h placeholder removed everywhere. Written in note 44:2703, §4 flow 4, §12 event 16 (`trigger` = app_open_2h / inbox_2h, `min_after_action` ≥ 120), DA17; Inbox copy "We ask once, at least 2 h after you call"; prototype stand-in V11c and flow name updated. Feedback/01 (Call 11:05 → asked 2:15 PM) already fits the rule | [44:2703](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-2703), [47:4260](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4260), [42:1874](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1874), [44:3888](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3888), [44:4102](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4102) | Yes |
| v4 | UT-24 | Rate rows don't look tappable | **Fixed** (DM approved §14 Q1b) | Trailing chevron on Rate row v2 (all states but Loading), in a 40 px right gutter so it never sits on the rate; decorative, hidden from screen readers; row is role=button, hint "Opens shop details". Applies to every instance. Hi-fi Shop detail is still the wireframe 12:219 (off the SC1/SC2 path) | [24:174](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=24-174), [47:4151](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4151) | Yes |
| v4 | UT-27 | Currency chevron under the wider "Set alert" button; overlapping targets (Medium) | **Fixed** | Header is now two rows: "US dollar · USD" + chevron as a full-width 44 px currency trigger; source caption and "Set alert" (48 px) on the row below. No overlap at 390 px; at 200% the title row wraps on its own and cannot collide with the button. Applied to Rates and S01–S03 (hi-fi and prototype) | [47:4151](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4151), [47:4170](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4170), [47:4191](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4191), [47:4212](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4212), [44:3512](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-3512) | Yes (also check BM/200% board 33:2560, not redrawn) |
| v4 | UT-28 | New claim "We'll check it…" on Thanks – rate was different (Medium) | **Fixed** (DM copy) | Title "Your answer is saved"; body "Thanks. This helps us spot rates that may be out of date. You told us you got RM 4.1950; the listed rate was RM 4.1800." No promise of a check. §11 updated; for the CMO claims check at G5 | [47:4472](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4472), [44:4022](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4022) | Yes |
| v4 | UT-29 | Push denied frame not carrying UT-08/UT-11 fixes | **Fixed** | Same list item copy as Alerts/01: "3 shops · watching · no end date"; "Hit 3:00 PM at Jalinan Duta · Masjid India · …" | [47:4233](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4233), [44:4292](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4292) | Yes |
| v4 | UT-30 | I-sell Shops step inconsistent with I-buy | **Fixed** | All 3 My shops ticked by default (KL Remit · Lot 10 added; "3 chosen · up to 5"); Target "Best now in your 3 shops" (best still RM 4.1650, tied) and Preview "…at any of my 3 shops" updated. "Same as your best, not in My shops" now shown on the sell side for **Taj Muhabath · Econsave Balakong** (real We Buy 4.1650). Correction for the record: Jalinan Duta · Bukit Bintang's We Buy is 4.1500 in the 17 Dec capture, so it does not equal the best | [47:4290](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4290), [47:4317](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4317), [47:4346](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4346), [44:4131](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=44-4131) | Yes |
| v4 | UT-31 | Alert/00 back pattern differs | **Fixed** | Reuses the create Flow header: Back (44 px, labelled) + "New alert · choose a currency" (no step count) + Close; title "Which currency?" | [47:4270](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4270) | Yes |
| v4 | UT-32 | "Crossed" jargon on Held items | **Fixed** | "Hit your number at 11:10 PM. We'll tell you at 10:00 AM when shops open, if it still holds." on Alerts list, Push denied list and Inbox | [47:4247](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4247), [47:4233](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4233), [47:4260](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4260) | Yes |
| v4 | UT-33 | One Leave sheet for both branches (test readiness) | **Fixed** | New I-sell sheet over the I-sell preview ("I sell USD · 3 shops · RM 4.2000 or more"). Prototype V07sx: Close on V05s–V07s → V07sx; Keep editing → V07s; Leave and discard → V03 | [47:4388](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4388), [48:6376](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=48-6376) | Yes (SC-02, SC-18) |
| v4 | UT-09 / GAP-05 | No Edit mode; Edit opened "New alert · Step 4 of 4" | **Fixed** (preview level) | Edit alert frame: header "Edit alert · USD" (no step count, progress hidden), title "Edit your alert", "Save changes". Prototype V11m *Edit alert* → V11e; Back/Close → V11; Save changes → V09. Steps 1–3 reached from Edit reuse the create steps with the same header; not drawn separately [EXPERT] | [47:4430](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4430), [48:6432](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=48-6432) | Yes (SC-21) |
| v4 | UT-14 | Creating alerts while paused | **No change** (DM confirmed §14 Q2) | Disable-with-reason kept | [47:4170](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4170) | — |
| v4 | DS · Status banner `Action=None` | §8.5 item 4a | **Approved** (DM §14 Q1a) | Treated as standard; instances already hide the inline action, so no frame changed. Variant to be added in the next component pass | §8.5 | — |
| v4 | UT-18 | Expanded 10-shop list not drawn | **Not fixed** (deferred to iteration 3) | Time-boxed per DM; the "Show all 10 shops" link and copy are in place. Needed before a real SC-01 session that asks participants to tap it | [47:4290](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4290) | No |
| v4 | GAP-08 | Ended → copy for next trip | **Not fixed** (deferred to iteration 3) | P3 scenario (SC-22); list item offers the copy action | [47:4247](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4247) | No |
| v4 | GAP-09 | Held alert detail | **Not fixed** (deferred to iteration 3) | P2 scenario (SC-19); Held copy in list and Inbox is now plain (UT-32). Detail would reuse Alert/05 Watching with the Held badge | [47:4260](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=47-4260) | No |
| v4 | GAP-10 | "Pick a shop" chooser behind Call/Directions on the tie detail | **Not fixed** (deferred to iteration 3) | Low; would be a bottom sheet listing both tied shops with open hours, built from the Manage sheet pattern (43:2660). SC-29 still stops at the detail | [42:1789](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=42-1789) | No |
| v4 | GAP (minor, SC-11) | Return from OS Settings with push on | **Not fixed** (deferred to iteration 3) | P3; Alerts list without the banner + success toast | – | No |

---

## 14. Open questions for the Design Manager

v4 (iteration 2). The v3 questions were answered by the DM in the iteration-2 task: Q1 both DS additions approved (chevron applied), Q2 disable-with-reason confirmed, Q3 copy softened to the DM's wording, Q4 superseded by the 2 h rule.

1. **2 h threshold** stays an [ASSUMPTION] (DA17). It should be a T7 probe in real sessions and a server-side setting, so it can change without a release. OK to note this for the Head of Digital at G4?
2. **Edit mode** is drawn at the preview only; steps 1–3 reuse the create steps under the "Edit alert · USD" header. Enough for G3, or draw them in iteration 3?
3. **Deferred to iteration 3:** UT-18 expanded list, GAP-08, GAP-09, GAP-10, SC-11. Please confirm. UT-18 and GAP-09 matter most for real sessions (SC-01 "Show all", SC-19 Held).
4. **Still open from v2:** showcase shop names on product screens (CMO at G5).
