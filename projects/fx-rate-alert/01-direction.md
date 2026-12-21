# Design Direction: FX Rate Alert App

> Owner: Design Manager. **Version: v3** · Date: 2026-12-21 (v3 = v2 plus §11, the G0 must-fixes from the Head of Digital and the CMO)
> v1 (2026-12-17) was written when the data source was still "Google". v2 reflects the user's choice of KL Money Changer, the G1 research and addendum 01, and the showcase defaults D1–D10 in `00-brief.md`. v1 is in git history.

## 1. Brief summary (manager's reading)
People in the Klang Valley who change cash at money changers want to know when a shop's counter rate reaches a level that is good for them, without checking by hand. The app watches **per-outlet buy/sell cash rates** published on klmoneychanger.com and notifies the user when the best rate in their chosen set of shops ("My shops") crosses a target, **above or below**, for the side they care about (**I buy** or **I sell** the foreign currency).

Research showed three things the design must get right:
1. **There is no single rate.** The same currency differed by about 1.4–2% across shops on one day [VERIFIED, addendum 01 F3]. The alert has to say which shop.
2. **Buy/sell labels are shop-side on the source** ("We Buy", "We Sell"). Customers think in their own terms. "Better" flips with the side: lower is better when you buy, higher when you sell [VERIFIED, addendum 01 §2].
3. **The data can lie.** Placeholder rows (0.0000 dated 1970-01-01), different units (1 USD vs 100 EGP), and outlets dropping out [VERIFIED, addendum 01 D2].

## 2. Design objectives
1. Make it fast and hard to get wrong to set a target: side (I buy / I sell), direction (above / below) and shops.
2. Make every rate and alert trustworthy: which shop, which side, when it was last updated, and where it came from.
3. Make the alert actionable: from the notification, the user can see the shop, its hours and how to get there.
4. Never act on bad data: placeholder, stale or unavailable rates are shown as such and never trigger an alert.

## 3. Success criteria
| # | Criterion | How it is measured | Gate |
|---|---|---|---|
| SC1 | A user can create an I-buy or I-sell alert, above or below the current rate, without confusing side or direction | Expert walkthrough at G2/G3; real usability test task success later (target ≥ 80% first-try success, 5–8 participants) | G3 (expert), real test before launch |
| SC2 | Every rate and alert shows shop, side, last-updated time and source | Design spec + Tester expert check | G2 |
| SC3 | Placeholder, stale and unavailable data never trigger an alert and are visibly flagged | Spec rules + scenario prototypes for each data state | G3 |
| SC4 | WCAG 2.2 AA: contrast, 24×24 px targets, no meaning by colour alone, screen reader labels | Tester accessibility check | G3 |
| SC5 | The concept is on-brand, differentiated and has a clear acquisition story | CMO review | G0, G5 |
| SC6 | It is feasible to build and run as an MVP, with KPIs and analytics defined | Head of Digital review | G0, G4 |

## 4. Principles for this project
- Be honest about the data. Never imply a rate is something it isn't. Always show source and freshness.
- Speak the customer's language ("I buy USD"), and show the shop's label only as a secondary reference.
- Prevent mistakes: preview the alert in a plain sentence before saving ("Tell me when any of my 3 shops sells USD for RM 4.40 or less").
- Calm alerts: one alert per crossing, with a cooldown, and quiet outside shop hours.

## 5. Key assumptions to challenge
| # | Assumption | Risk if wrong | How to validate | Owner |
|---|---|---|---|---|
| A6 | Users think of alerts per shop set rather than "best rate anywhere" | Wrong core model | Real interviews and usability test | Tester (plan), user (recruit) |
| A7 | Customer-side wording ("I buy / I sell") removes the buy/sell confusion | SC1 fails | Comprehension task in the usability test | Tester |
| A8 | klmoneychanger.com may be used as a data feed for a product | Launch blocked | Written permission or a data agreement (not contacted, D7) | User / CMO / Head of Digital |
| A9 | The source updates often enough for alerts to be useful | Stale alerts | Measure update frequency (repeated captures not authorised, D10) | Head of Digital |

## 6. Questions for each phase
- **Research (done, G1 approved with conditions):** see `02-research/research-report.md` and `addendum-01-klmoneychanger.md`. Conditions are closed by the showcase defaults (see `05-reviews/review-01.md`).
- **Design:** flows and IA for onboarding, picking shops, creating an alert, viewing rates, the alert notification, managing alerts, and every data state. Minimal foundations (no design system given).
- **Testing:** scenario inventory, real usability test plan, expert review and simulated walkthroughs, an A/B test design for alert creation.

## 7. Constraints & non-negotiables
- Evidence labelling as in CLAUDE.md §5. **No real participant data exists.** Testing output is [EXPERT] / [SIMULATED] and is never presented as validation.
- WCAG 2.2 AA.
- Cash counter rates only (D5). No in-app trading, booking or payments.
- The site owner is not contacted (D7). No repeated automated captures (D10).

## 8. Task assignments
| Phase | Agent | Deliverable | Inputs | Acceptance criteria | Out of scope |
|---|---|---|---|---|---|
| G0 | head-of-digital, then cmo | 05-reviews/g0-head-of-digital.md, g0-cmo.md | 00-brief, 01-direction, research | Decision with reasoning and must-fixes | Rewriting the direction |
| Design | ui-ux-designer | 03-design/design-spec.md + Figma pages 01–04 | brief, direction, research, G0 reviews | Flows, IA, foundations, wireframes, hi-fi UI, prototype; all data states; each decision traced to evidence | Test scenarios page; real data integration |
| Testing | ui-ux-tester | 04-testing/test-plan.md, test-report.md, Figma 05 Test Scenarios | design spec, Figma | Full scenario inventory, real test plan, A/B design, expert + simulated findings with UT-IDs, clearly labelled | Inventing participant data; editing designer frames |
| Iteration | ui-ux-designer | Revision Log in design-spec.md | test report, reviews | Every UT/HOD/CMO ID answered | — |

## 9. Decisions requiring user approval
- Overturning any showcase default D1–D10.
- Contacting the site owner, recruiting real participants, or any real A/B test.
- Final sign-off at G5.

## 10. Risks
- Data permission (A8) is the biggest launch risk; the design can be finished but not launched without it.
- Coverage is thin for some currencies (USD had 10 outlets on the capture day), so "My shops" may often hold 1–3 shops.
- Operating risk (HoD S-02): the parser needs a named owner and a monitoring rule (alert the team when the share of parsable rows drops).

---

## 11. v3 additions from G0 (2026-12-21)
G0 result: Head of Digital **Approved with conditions** (`05-reviews/g0-head-of-digital.md`), CMO **Approved with conditions** (`05-reviews/g0-cmo.md`). Approved as a **design concept, not a launch**. Where the two differ, the CMO's call stands (CLAUDE.md §3).

### 11.1 Positioning, segment, name and tone (CMO-01, CMO-03)
- **Positioning:** For Klang Valley people about to change cash, **Tukar** watches the counter rates at the shops you choose and tells you when one hits your number, with the shop, the time and the source, so you know before you go.
- **Promise line:** "Know the rate before you go."
- **Primary segment:** residents buying or selling foreign **cash** at a counter. Led by PP3 Trip Planner, then PP1 Personal Watcher. PP2 Remitter and PP4 Importer are out of MVP messaging (they use transfers, D5). All [ASSUMPTION] (proto-personas).
- **Working name:** "Tukar" (CMO proposal, not cleared; trademark and store checks before any external use). Backup "RateKaki".
- **Tone:** calm, plain, honest, local. Numbers first, short sentences, no hype, no exclamation marks, no urgency. Admits uncertainty ("Updated 4 h ago. Call to confirm.").
- **Visual direction:** warm and trustworthy, distinct from banks' red/blue and crypto neon. Numbers are the hero. Side and direction are never shown by colour alone.
- One message per screen. The first-open screen leads with the benefit.

### 11.2 Claims and disclosure standard (CMO-02)
Applies to all copy, screens and the showcase deck.
- **Never:** "best rate in KL", "guaranteed", "real-time" or "live", "all money changers", "banks", "38 currencies" as a coverage promise, "first", "only".
- **Always:** "Listed rate. Confirm with the shop before you go." · source on every rate ("Rates from klmoneychanger.com") · "Not affiliated with the shops listed or with klmoneychanger.com" in onboarding and About · no shop logos · hero screens and the deck carry **"Concept · sample rates captured 17 Dec 2026"**.
- "Best in My shops" is allowed because it is scoped to the user's own set.

### 11.3 Neutrality rule (CMO-04)
Rates are ordered by rate (after freshness rules) only, never by payment. Any future partnership or sponsored placement is labelled and never changes the order.

### 11.4 Provider independence and launch gate (HOD-01)
- The app reads only from our own rates service. The device never contacts klmoneychanger.com.
- The provider layer is pluggable and the UI names the source per rate, so another source can be added without a redesign.
- **Launch gate:** no public release, store listing or campaign on this source without written permission or a data agreement (A8).

### 11.5 Digital KPI framework (HOD-02, CMO-05)
No baselines exist (new product). All targets are [ASSUMPTION] until set with evidence.
| Type | Metric |
|---|---|
| North star | Alerts acted on: Call or Directions tapped after an alert |
| Co-equal guardrail (CMO) | Trust: share of "Did you get this rate?" answers that are Yes |
| Funnel | Install → onboarding done → push permission granted → first alert created (activation, first session) → alert fired → alert opened → Call / Directions |
| Guardrails | 0 alerts fired on placeholder, stale or unavailable data · notification opt-out rate · "rate was different" reports |
| Retention | Users with an active alert at day 30 · users who set an alert for a second trip within 6 months |
| Acquisition | Share-a-rate events · organic vs paid mix (after launch) |
| Quality | SC1 task success ≥ 80% first try in a real test (5–8 participants, not yet recruited) |

### 11.6 System states and alert-engine rules (HOD-03)
The design must show each of these as a screen or state by G2.
- **Row states:** fresh · stale (older than the freshness threshold) · placeholder (0.0000 or 1970-01-01, treated as no data) · unavailable (outlet dropped out) · closed now (outside shop hours).
- **System states:** source unreachable or blocked · parser failure (all rates suspect) · app offline · push permission denied · alert delayed.
- **Engine rules:** one alert per crossing; then the alert pauses until the rate moves back across the target (re-arm); a cooldown between alerts for the same target; no alerts outside the chosen shops' opening hours (held until opening); never fire on stale, placeholder or unavailable rows. Freshness threshold and cooldown values are TBD from A9. Showcase screens use **24 h** freshness and **6 h** cooldown as [ASSUMPTION] placeholders.

### 11.7 MVP and phasing (HOD-04)
- **MVP:** I buy / I sell alerts, above or below, on "My shops" (option C, up to **5 shops** per alert; one shop = option A). Currency list driven by live coverage, with an "Only N shops list this currency" state. Anonymous, device-bound, no account. No location permission (Directions hands off to the maps app). Pre-permission screen before the OS push prompt, plus an in-app alert inbox (HOD-05). "Did you get this rate?" after Call or Directions (CMO-05).
- **Phase 2 (not designed now):** charts and history, accounts and sync, daily digest, Bahasa Malaysia (design for string expansion now, CS-01), share a rate to WhatsApp (CS-03), trip end date (CS-02, the Designer may include it in MVP if it stays simple).
- Showcase screens may use the six currencies in D3.

### 11.8 Due later
- HOD-05 (push, identity, privacy notice) and HOD-06 (event tracking plan, A/B plan as a ready-to-run plan only): by G4.
- CMO-06 (check the com.klmoneychanger app and CurrenSeek): before G5. It needs the user to allow `play.google.com` or share screenshots. Until then, copy says what the app does, never that others don't.
- S-02 (parser owner and monitoring rule): operating risk, recorded in §10; needs engineering.
