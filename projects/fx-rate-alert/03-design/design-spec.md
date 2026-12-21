# Design Specification: FX Rate Alert App ("Tukar", working name)

> Owner: UI/UX Designer. Saved as `projects/fx-rate-alert/03-design/design-spec.md`.
> Version: v1 · Date: 2026-12-21 · Status: **Draft – pass 1 (foundations + wireframes)**. Not yet submitted for G2.
> Figma file: https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid · Figma version saved: `fx-rate-alert-v1-foundations` (version id 2435244528945653924)

> **Evidence status.** No real participant data yet. Every design decision below is grounded in [VERIFIED] desk research and source captures, [EXPERT] judgement, or an [ASSUMPTION] that is flagged for testing. Nothing in this spec is user-validated. Rates shown in wireframes are **sample rates captured 17 Dec 2026** from klmoneychanger.com unless the frame says **ILLUSTRATIVE**.

Pass 1 scope: foundations proposal, IA, user flows, low-fi wireframes of every MVP screen and state. Out of scope for pass 1 (pass 2): hi-fi UI, interactive prototype, `05 Test Scenarios` (Tester), event tracking plan (HOD-06).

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

---

## 4. User flows

All on page `01 Flows & IA`. Greyscale diagrams: white = screen, grey rounded = decision, dashed = system/server step, grey = OS/external, dark = end state, yellow = note/alternative.

| Flow | Steps | Figma link | Entry points | Exit / success state |
|---|---|---|---|---|
| 1 Onboarding & push | Welcome → How it works (+ not affiliated) → Pick currency → Rates list → first alert Save → Pre-permission → OS prompt (Allowed / Don't allow) · Not now | [8:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-2) | First launch | Alert saved with push on, or Inbox-only with "Notifications are off" banner |
| 2 Pick currency → My shops | Rates tab → Pick currency → any shop lists it? → All listed → Add to My shops → already 5? | [8:60](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=8-60) | Rates tab | My shops updated (toast); Empty; Few shops; Limit reached |
| 3 Create alert | Side → Shops → Target & direction → already met? → Preview (+ optional end date) → Save → first alert? → pre-permission | [9:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-2) | Alerts tab "+ New", Rates list "Set an alert" | Alerts list + toast; branches: 0 shops ticked, worse-for-you hint, already met |
| 4 Alert fires → act → feedback | Server check → fresh & real? → crossed & armed? → open? → cooldown over? → push + Inbox → notification → Alert detail → Call / Directions → Did you get this rate? | [9:71](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=9-71) | Push notification, Inbox | Feedback recorded; branches: skip row, held until opening, wait, Inbox only, sent late, rate was different |
| 5 Manage alerts & Inbox | Alerts list → detail → Edit / Pause / Delete (Undo); Ended → copy for next trip; Inbox → detail | [10:2](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-2) | Alerts tab, Inbox tab | Alert edited, paused, deleted (undoable), copied |
| 6 Data & system states | Source reachable? → rows parse? → placeholder? → still listed? → within 24 h? → open now? → Fresh; device row: offline, push denied, delayed | [10:61](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=10-61) | Every server check | Each row/system state, see §6 |

---

## 5. Information architecture

Sitemap: [IA / Sitemap](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=6-2).

```
Tukar (anonymous, device-bound; no account, no location)
├── Onboarding (first launch): Welcome → How it works (+ not affiliated) → [Push pre-permission at first alert save]
├── Tab 1 Rates (default)
│   ├── Pick currency (coverage-driven)
│   └── Rates for <CCY>: I buy / I sell · My shops / All listed
│       ├── Shop detail (both sides, hours, Call, Directions, source)
│       └── My shops editor (max 5 per currency)
├── Tab 2 Alerts: list (Watching · Hit · Held · Ended) → Create / edit (4 steps) → Alert detail
├── Tab 3 Inbox: every alert and system notice, push or not → Alert detail
├── Tab 4 More: Settings (notifications) · About & sources · Privacy notice · Help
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
| Onboarding/03 Push pre-permission | Default · Denied (Inbox only) | [11:46](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-46) · [11:69](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=11-69) |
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

---

## 7. Prototype
- Prototype link and starting point: not in pass 1 (pass 2, page `04 Prototype`).
- Interactions planned: Flow 1 (option B), Flow 3 all branches, Flow 4 from notification to feedback.
- Known gaps: none built yet.

---

## 8. Design system usage

- **Library used:** none existed (D9). I propose **Tukar Foundations (proposed)** on page `03 UI Concepts`, section [Foundations (proposed, needs DM approval)](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=3-48). **Not to be treated as standard until the Design Manager approves.** Wireframes are greyscale and do not yet use the tokens.

### 8.1 Colour tokens (Figma variables, collection "Tukar Foundations (proposed)", mode Light)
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
| color/brand/accent | #E9A23B | Highlights ("Best in My shops"), always with text/primary | 7.26:1 with ink |
| color/status/fresh fg/bg | #1F6B45 / #E3F1E8 | Fresh, hit | 5.55:1 |
| color/status/stale fg/bg | #7A4F00 / #FCEFD3 | Stale, warnings | 6.25:1 |
| color/status/error fg/bg | #A3321F / #FBE4DF | Errors, push off | 5.69:1 |
| color/status/neutral fg/bg | #3D4A57 / #E8ECF0 | Closed, unavailable, placeholder, info | 7.64:1 |
| color/inverse bg/text | #2B211A / #F6EBDD | Toast | 13.37:1 (accent "Undo" 7.26:1) |

### 8.2 Type (Inter, 9 text styles)
Rate/Hero 40/48 Bold · Rate/Row 20/28 Semi Bold · Heading/H1 28/34 Semi Bold · Heading/H2 22/28 Semi Bold · Heading/H3 18/24 Semi Bold · Body/Default 16/24 Regular · Body/Strong 16/24 Semi Bold · Label/Default 14/20 Medium · Caption/Default 12/16 Regular (minimum size). Rates use tabular figures in build (Inter `tnum`; not settable on the Figma style via the API, noted for handoff).

### 8.3 Spacing and radius
Spacing (4-pt): 0, 4, 8, 12, 16, 20, 24, 32, 40, 48 (`space/*`). Radius: sm 4, md 8, lg 12, xl 16, pill 999 (`radius/*`).

### 8.4 Core components (10 sets, deliberately small for HoD delivery concern)
| Component | Variants | Link |
|---|---|---|
| Button | Primary / Secondary × Default / Disabled (48 px tall) | [4:12](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-12) |
| Badge | Fresh · Stale · No data · Unavailable · Closed · Best (glyph + words) | [4:33](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-33) |
| Side toggle | Selected = I buy / I sell (with "lower/higher is better") | [4:50](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-50) |
| Direction toggle | Selected = At or below / At or above (↓/↑ + words) | [4:63](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-63) |
| Chip | Default / Selected (✓ + fill) | [4:70](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=4-70) |
| Rate row | Fresh · Best · Stale · Placeholder · Unavailable · Closed | [5:62](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=5-62) |
| List item | Active (Watching) · Fired (Hit) · Paused | [5:86](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=5-86) |
| Bottom tab bar | Active = Rates / Alerts / Inbox / More | [5:141](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=5-141) |
| Status banner | Info (concept/disclosure) · Warning · Error | [5:163](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=5-163) |
| Toast | Success · Undo | [5:171](https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid?node-id=5-171) |

### 8.5 Design-system gaps / proposed additions (need Manager approval)
1. **Selectable row** (checkbox / radio row with title + subtitle). Used in My shops, Alert/01, Alert/02 and Feedback/01 wireframes. Proposal: add as one component with `Type=Checkbox|Radio`, `State=Off|On|Disabled`.
2. **Text field** (label, value, helper, error). Used for target, end date, feedback rate, search.
3. **Bottom sheet** container (Feedback/01).
4. **Icon set.** Badges currently use Unicode glyphs (✓ ▲ — ✕ ◐ ★ ◷ ■) as placeholders. Hi-fi needs a small drawn icon set with accessible names.
5. **Dark mode** not proposed for MVP.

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
- **Motion:** none required; skeleton loading has no shimmer requirement.
- **Known risk:** Unicode glyph rendering varies by platform; replace with drawn icons in hi-fi (gap 4).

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
| Tone: calm, no exclamation marks, no urgency | Checked: no "!" in UI copy; notification "Confirm before you go" rather than "Hurry" |

---

## 12. Revision Log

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

---

## 13. Open questions for the Design Manager

1. **Approve the proposed foundations** (§8) so pass 2 hi-fi can use them, or ask for changes (palette direction especially, DA10).
2. **Approve the design-system gaps** (§8.5): selectable row, text field, bottom sheet, icon set.
3. **Push ask timing:** confirm option B (at first alert save) as the default and A as the test variant (§3, DA4). This moves the pre-permission out of the strict onboarding sequence in the task brief.
4. **Parser failure:** confirm "hide numbers" (X) over "show with warning" (Y) (§3, DA11).
5. **Feedback storage:** the "rate was different" answer is stored for quality checks only and not shown to other users. Confirm we don't want a public "reported different" marker (it would raise neutrality and shop-reputation questions for the CMO).
6. Pass 2 needs a decision on whether "Best in My shops" ties (two shops at RM 4.1900) show both badges (current) or one.
