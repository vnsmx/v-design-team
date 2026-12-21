# Design Direction: Telco App — Postpaid Feature

> Owner: Design Manager. Saved as `projects/telco-postpaid-app/01-direction.md`.
> Version: v1 (draft for G0) · Date: 2026-12-21
>
> **Note:** the brief is one line. This direction fills the gaps with labelled `[ASSUMPTION]`s and `[EXPERT]` judgement so the CMO has something concrete to align on. No real customer, market or analytics data has been supplied.

## 1. Brief summary (manager's reading)
We are designing the postpaid part of a telco self-care app. For a postpaid customer, the app's job is to answer "how much have I used, what will I pay, and is my plan still right for me?" without a call or a store visit, and to make upgrades, add-ons and new lines easy and honest. For the telco, postpaid is usually the higher-value base, so the feature is a retention and upsell channel as much as a service tool `[EXPERT]`. Which of these jobs matters most to the business is not yet stated.

## 2. Design objectives
1. **Bill clarity:** a postpaid customer can understand their current bill, what drove any change, and the due date, and pay, in under a minute `[EXPERT]` target.
2. **Usage confidence:** live usage against plan allowance (data, calls, roaming) with early warnings, so customers aren't surprised by charges.
3. **Right-plan journeys:** clear, honest plan comparison, upgrade/downgrade, add-ons and (if in scope) device offers, with total monthly cost and contract terms shown up front.
4. **Account control:** manage lines on one account (family/shared plans), payment methods, auto-pay and e-bill.
5. **Acquisition path (scope TBC):** a prepaid-to-postpaid switch or new-line sign-up in the app.

## 3. Success criteria
| # | Criterion | How it is measured | Gate |
|---|---|---|---|
| SC1 | Users find their amount due, due date and main bill driver | Usability test task success and time on task (real participants) | G3 |
| SC2 | Users can compare two plans and correctly state the total monthly cost and contract length | Usability test comprehension check | G3 |
| SC3 | Upgrade/add-on journeys show full price, terms and cancel/cooling-off info before confirmation | Heuristic + CMO trust review | G3 / G5 |
| SC4 | Meets WCAG 2.2 AA | Accessibility audit | G3 |
| SC5 | Business KPIs (e.g. bill-call deflection, in-app upgrade conversion, postpaid churn) are defined with baselines | Agreed with CMO / Head of Digital | G4 / G5 |

## 4. Principles for this project
- **No bill shock:** never let a customer be surprised by a charge we could have warned them about.
- **Price honesty:** total monthly cost, contract length and fees are always visible before commitment; no dark patterns in upsell or cancellation.
- **One job per screen.**
- **Brand-led, not generic:** must feel like our brand, not a white-label self-care app (brand guidelines needed).

## 5. Key assumptions to challenge
| # | Assumption | Risk if wrong | How to validate | Owner |
|---|---|---|---|---|
| A1 | Bill understanding is the top postpaid pain point `[ASSUMPTION]` | We optimise the wrong journey | Contact-centre reason codes, app analytics, interviews | Researcher |
| A2 | In-app upgrades/add-ons are a meaningful revenue lever `[ASSUMPTION]` | Over-investment in sales flows | Sales channel mix data from the business | Researcher / CMO |
| A3 | Family/shared-line management is in scope `[ASSUMPTION]` | Rework of IA | Confirm with user | Design Manager |
| A4 | Prepaid-to-postpaid conversion belongs in this project `[ASSUMPTION]` | Scope creep or missed growth | Confirm with user / CMO | Design Manager |
| A5 | Billing data is available in near real time `[ASSUMPTION]` | Usage alerts can't be trusted | Confirm with Head of Digital (deferred) | Head of Digital |

## 6. Research questions
- What are the top reasons postpaid customers call or visit a store?
- How do customers decide whether their plan still fits, and what makes them switch provider?
- How do competing telco apps present bills, usage and upgrades, and where do they lose trust?
- What would make a prepaid customer move to postpaid?

## 7. Constraints & non-negotiables
- WCAG 2.2 AA.
- Design system: none supplied. If none exists, the Designer proposes foundations for Design Manager approval before high-fidelity work.
- Regulatory and consumer-protection rules on pricing display, contracts, and identity checks for new lines: TBC, legal review needed.
- Billing/BSS integration limits: TBC (Head of Digital).

## 8. Task assignments
*On hold. The user asked that only the CMO works for now. These will be issued after G0.*
| Phase | Agent | Deliverable | Inputs | Acceptance criteria | Out of scope |
|---|---|---|---|---|---|
| Research | ux-researcher | 02-research/research-report.md | 00-brief, 01-direction, G0 reviews | Answers §6 questions; every claim labelled | Real participant recruitment without user approval |
| Design | ui-ux-designer | 03-design/design-spec.md + Figma | research report (approved) | Meets SC1–SC4 design intent; uses DS or approved foundations | — |
| Testing | ui-ux-tester | 04-testing/test-plan.md, Figma scenarios, test-report.md | design spec + Figma | Covers SC1–SC3 tasks | Live A/B without user approval |

## 9. Decisions requiring user approval
- Confirm scope (A3, A4) and which objective is the priority.
- Supply brand guidelines, design system, priority segments, competitors and business KPIs.
- When to bring in the Head of Digital (G0 deferred at the user's request).

## 10. Risks
- The brief is too thin; the direction may change materially once business goals are supplied.
- G0 runs without the Head of Digital, so feasibility (real-time billing data, integrations) is unchecked.
- No brand guidelines, so brand fit can't yet be judged.
