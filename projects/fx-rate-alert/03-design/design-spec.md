# Design Specification: FX Rate Alert App ("Tukar", working name)

> Owner: UI/UX Designer. Saved as `projects/fx-rate-alert/03-design/design-spec.md`.
> Version: v2 · Date: 2026-12-21 · Status: **Ready for testing (G2)**. Pass 2 of 2 (hi-fi UI + prototype) on top of pass 1 (foundations, IA, flows, wireframes) approved with conditions in `05-reviews/review-02.md`.
> Figma file: https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid · Figma version saved: `fx-rate-alert-v2-G2` (final version id 2435269023688085663; an earlier save of the same name is 2435271673693977879). Earlier: `fx-rate-alert-v1-foundations` (2435244528945653924).

> **Evidence status.** No real participant data yet. Every design decision below is grounded in [VERIFIED] desk research and source captures, [EXPERT] judgement, or an [ASSUMPTION] that is flagged for testing. Nothing in this spec is user-validated. Rates shown in wireframes, hi-fi screens and hero frames are **sample rates captured 17 Dec 2026** from klmoneychanger.com unless the frame says **ILLUSTRATIVE**.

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
| P5, R3 (direction confusion), direction §4 | Plain-sentence preview before save: "Tell me when any of my 3 shops sells USD for RM 4.18 or less." | [Alert/04 Preview](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) | [VERIFIED] P5 forum reports (anecdotal) · [EXPERT] |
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
| 3 Create alert | Side → Shops → Target & direction → already met? → Preview (+ optional end date) → Save → first alert? → pre-permission | [9:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-2) | Alerts tab "+ New", Rates list "Set an alert" | Alerts list + toast; branches: 0 shops ticked, worse-for-you hint, already met |
| 4 Alert fires → act → feedback | Server check → fresh & real? → crossed & armed? → open? → cooldown over? → push + Inbox → notification → Alert detail → Call / Directions → Did you get this rate? | [9:71](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-71) | Push notification, Inbox | Feedback recorded; branches: skip row, held until opening, wait, Inbox only, sent late, rate was different |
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
│   └── Alert detail (Call to confirm · Directions · Stop watching · Delete)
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

### 6.2 Hi-fi UI (pass 2) · page `03 UI Concepts`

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


---

## 7. Prototype

- **Page:** `04 Prototype` ([page](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=1-5)). Frames are clones of the hi-fi frames (instances stay linked to Components v2).
- **Flow "Main journey"** · starting frame **P01 Welcome** [33:1279](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=33-1279). Open it in Figma presentation view and choose the flow "Main journey".
  P01 Welcome → *Get started* → P02 How it works → *Continue* → P03 Rates home → *Alert* → P04 Side → *Next* → P05 Shops → *Next* → P06 Target & direction → *Next* → P07 Preview → *Save alert* → P08 Push pre-permission → *Turn on notifications* → P09 Alerts – Saved → (tap the toast, or wait 3 s) → P10 Lock-screen notification → *tap notification* → P11 Alert detail → *Call to confirm* or *Directions* → P12 "Did you get this rate?" → *any answer* → P13 Thanks → *Done* → P03 Rates home.
  Also wired: Back on P02 and P11, Close (×) on every create step → P03, *Not now* on P08 → S04 Push denied, *Skip* on P12 → P03.
- **Flow "System states"** · starting frame **S01 Source unreachable** [33:1647](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=33-1647). Tap the status banner to step: S01 → S02 Parser failure → S03 Offline → S04 Push denied → S05 Privacy notice → Back → S01.
- **Transitions:** push left/right for steps, move-in from top for Create alert, dissolve for sheets and system steps.
- **Known gaps:** "Call" and "Directions" are simulated (they go straight to the feedback sheet, standing in for returning from the phone or maps app). The OS permission dialog is not drawn (it is the platform's). Tab bar items are not wired (instances of one component). Branch states listed in §6.2 as wireframe-only are not in the prototype.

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

Rules: ★ is used **only** for Best (DM-01). "Open now" is shown as text with no glyph. Fresh/"Updated", No data/"No current rate", Unavailable/"Not listed now" and "May be out of date"/Stale are unified as above.

### 8.4b Precision and input rule (DM-08)
Rates display at 4 decimals. A target typed as "4.18" is stored as **4.1800** and shown as "RM 4.1800" in the preview, alert detail, notification and list. Input: numeric keypad, up to 4 decimals, plausible range per currency and unit (USD per 1: RM 3.00–6.00 for the showcase [ASSUMPTION], from the source's range in practice), error copy "Enter a rate between RM 3.00 and RM 6.00, up to 4 decimals. Did you mean RM 4.18?" (Text field Error, [23:188](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=23-188)). Ties are judged at the displayed 4 dp.

### 8.5 Design-system gaps
1. Selectable row, text field, bottom sheet and the drawn icon set: **approved** in review-02 §9 and built (§8.4).
2. New for sign-off (small): `color/focus/ring` variable and `Caption/Strong` text style (§8 header). A "few shops" badge was **not** added; "Only N shops list this currency" is plain text in the subtitle so no glyph is reused.
3. Dark mode: out of MVP (review-02).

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
| DA12 | Trip end date is understood and used (PP3) | [15:91](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=15-91) | Usability task with a trip scenario |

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
| Operational promises tagged (DM-10) | "Your alerts still run on our server" (Offline banner) = **[ASSUMPTION]**, pending HoD/engineering confirmation (review-02 §10b). "Our team has been told" removed from hi-fi; parser-failure copy no longer promises it until the S-02 owner exists **[ASSUMPTION]**. "Device data is removed 90 days after you last open Tukar" (Privacy) = **[ASSUMPTION]**, pending HOD-05/legal; the screen is marked "Draft for review" |
| Real shop names and phone numbers in showcase assets (DM-10) | Hero frames mask shop names ("Sample shop A/B/C"); no phone number appears on any hi-fi or hero frame (Call button only); wireframe numbers masked "+603 •••• 6166 (sample)". Real names remain in product screens as labelled sample data, pending the CMO decision (review-02 §10) |
| Hero frames carry the concept label (CS-04) | All three heroes: "Concept · sample rates captured 17 Dec 2026" + disclosure + not-affiliated line |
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
| 7 | First alert (steps) | `alert_create_step_completed` | Next on each step | `step` (side / shops / target / preview), `side` (buy/sell), `direction`, `shop_count`, `target_vs_best` (better / worse / already_met), `error_shown` | SC1 proxy, DA1, DA3 |
| 8 | **First alert created (activation)** | `alert_created` | Save alert | `currency`, `side`, `direction`, `shop_count`, `target_rate` (4 dp), `target_gap_pct`, `has_end_date`, `is_first_alert`, `already_met_choice` | Activation, DA12 |
| 9 | Push permission | `push_preprompt_shown` | Permission/01 shown | `trigger` (first_alert_save) | Opt-in funnel |
| 10 | Push permission | `push_preprompt_answered` | Turn on / Not now | `choice` | Opt-in funnel |
| 11 | **Push permission granted** | `push_permission_result` | OS dialog closes | `os_result` (granted / denied / provisional) | Opt-in; A/B primary metric = first alert created **and** push granted per install (review-02 Q2) |
| 12 | **Alert fired** (server) | `alert_fired` | Engine sends | `alert_ref` (hashed), `currency`, `side`, `direction`, `matched_shops` (≥ 2 = tie), `rate`, `rate_updated_at`, `freshness_state` (must be fresh), `shop_open` (must be true), `channel` (push / inbox_only), `held_min`, `delay_min` | Fired count; **guardrail: 0 fired on non-fresh, placeholder or unavailable rows** |
| 13 | Alert delivered (server) | `alert_delivered` | Push provider receipt | `latency_s`, `channel` | Delay state, reliability |
| 14 | **Alert opened** | `alert_opened` | Notification, Inbox or list tap | `source`, `min_since_fired` | Open rate |
| 15 | **Call / Directions (north star)** | `call_tapped` · `directions_tapped` | Button tap | `alert_ref` (nullable), `shop_id`, `from_screen` (alert_detail / shop_detail), `rate_shown` | North star = alerts acted on |
| 16 | Trust loop | `feedback_prompt_shown` | Sheet shown after Call / Directions | `trigger`, `min_after_action` | Response rate, DA7, DA16 |
| 17 | **Trust (co-equal guardrail)** | `feedback_submitted` | One tap | `answer` (got_it / different / didnt_go / skip), `shop_id`, `listed_rate`, `reported_rate` (only if "different") | Trust = got_it ÷ (got_it + different); "rate was different" reports. Private, never changes ordering (review-02 Q4) |
| 18 | Retention | `alert_edited` · `alert_stopped` · `alert_deleted` · `alert_delete_undone` | Manage actions | `alert_ref`, `field_changed`, `state_before` | Alert hygiene |
| 19 | Retention | `alert_copied_for_new_trip` | Copy on an Ended alert | `currency`, `days_since_end` | Second trip within 6 months |
| 20 | Guardrail | `push_disabled_detected` | App open finds push off after it was on | `days_since_grant` | Notification opt-out rate |
| 21 | Guardrail | `system_state_shown` | Banner shown | `state`, `duration_s` | Source / parser reliability (S-02) |
| 22 | Acquisition (Phase 2, CS-03) | `rate_shared` | Share a rate (not in MVP UI) | `channel` (whatsapp / other), `currency`, `shop_id`, `includes_source_and_time` (must be true) | Share-a-rate KPI |
| 23 | Compliance | `privacy_viewed` · `data_delete_requested` | Privacy screen / Delete my data | — | PDPA requests |

**KPI formulas** (definitions only): activation = installs with `alert_created` in the first session ÷ `app_first_open`; push grant = `push_permission_result:granted` ÷ `push_preprompt_shown`; north star = `alert_opened` followed by `call_tapped` or `directions_tapped` within the same session ÷ `alert_opened`; trust = see row 17; retention = installs with a Watching alert at day 30. Data retention for event data follows the privacy notice (90 days after last open) **[ASSUMPTION, pending HOD-05/legal]**.

---

## 13. Revision Log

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

---

## 14. Open questions for the Design Manager

1. **Create-alert step order.** The pass-2 task lists Side → Target → Shops; I kept the approved order **Side → Shops → Target → Preview**, because the target step shows "Best now in your N shops" and runs the already-met check, both of which need the shops first. Confirm, or I swap steps 2 and 3.
2. **Foundation additions:** approve `color/focus/ring` (alias of brand/primary) and `Caption/Strong` 12/16 Semi Bold.
3. **"Open now"** is text only (no glyph) to keep one glyph per meaning. OK?
4. **Showcase shop names:** product screens keep real names as labelled sample data; hero frames mask them. Needs the CMO decision already escalated in review-02 §10.
5. **Offline promise:** "Your alerts still run on our server" stays on the Offline banner as [ASSUMPTION] until HoD/engineering confirm (review-02 §10b).
