# Design Direction: FX Rate Alert App

> Owner: Design Manager. **Version: v2** · Date: 2026-12-21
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
