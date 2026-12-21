# Project Brief: FX Rate Alert App

> Filled in by: the Design Manager from the user's request (2026-12-17). Fields marked *TBC* are not yet given by the user.

## 1. Overview
- **Project slug:** fx-rate-alert
- **Product / feature:** A mobile app that alerts the user when a currency exchange rate (buying or selling) reaches a target they set.
- **Platform(s):** Mobile app (*TBC*: iOS, Android or both)
- **Requested by:** User
- **Date:** 2026-12-17

## 2. Problem statement
The user wants to know when an exchange rate reaches a level that's good for them, without checking rates by hand. (No supporting evidence supplied yet.)

## 3. Business goals
- *TBC* (personal tool or a product for other people?)

## 4. Target users
The user themselves, as stated. Wider audience *TBC*.

## 5. Scope
- **In scope (as requested):**
  - Set a target rate for a currency pair.
  - Targets for both **buying** and **selling** rates.
  - Each target can be **above or below** the current rate.
  - Alert the user when the target is reached.
  - Rate data from **KL Money Changer (https://www.klmoneychanger.com/)**. Not from Google (user decision 2026-12-17: Google has no buy/sell rates).
- **Out of scope:** Not stated. Assumed: executing currency trades or transfers inside the app.

## 6. Success metrics
| Metric | Current baseline | Target |
|---|---|---|
| *TBC* | – | – |

## 7. Constraints
- Data source: KL Money Changer website. Its terms of use, data format and update frequency are to be checked by research.

## 8. Design system & guidelines
- **Design system / Figma library:** none given. The Designer will propose foundations later.
- **Accessibility target:** WCAG 2.2 AA (default)

## 9. Figma
- **Figma file URL:** https://www.figma.com/design/H2Ett4Bwly0ZNUhU0Xyrid (file key `H2Ett4Bwly0ZNUhU0Xyrid`; pages 00 Cover, 01 Flows & IA, 02 Wireframes, 03 UI Concepts, 04 Prototype, 05 Test Scenarios, 99 Archive)

## 10. Existing research & data
None supplied.

## 11. Access to real users
*TBC*

## 12. Known competitors / references
None given. The researcher will identify them.

## 13. Timeline & milestones
*TBC*

## 14. Stakeholders & approvals
The user.

## User instruction on phasing
- 2026-12-17: only the UX Researcher works for now.
- **2026-12-21: hold lifted.** The user asked to run the project end to end with the whole team, as a showcase of the v-design-team setup (G0 → G5), with the app built step by step in Figma.

## Showcase decisions (2026-12-21)
The user said this project is a sample use case to demonstrate the v-design-team. The open questions from research addendum 01 §8 were not answered individually, so the Design Manager set these **showcase defaults**. Each is an `[ASSUMPTION]` the user can overturn.

| # | Question | Showcase default |
|---|---|---|
| D1 | Personal tool or product? | Consumer product concept for people in the Klang Valley who change cash at money changers (gives the CMO and Head of Digital a real business lens). |
| D2 | Platform | iOS and Android. Designed mobile-first at 390 × 844. |
| D3 | Currencies | All 38 listed on the source; showcase screens use USD, SGD, GBP, EUR, JPY, THB. |
| D4 | Alert scope | Option **C**: the user picks one or more outlets ("My shops"); the alert fires when the best rate in that set crosses the target. One outlet = option A. |
| D5 | Cash only? | Yes. Walk-in counter rates for banknotes only. No TT/transfer rates. |
| D6 | Buy / sell meaning | Customer side. "I want to buy USD" watches the shop's **We Sell** rate (lower is better). "I want to sell USD" watches **We Buy** (higher is better). |
| D7 | Contact the site owner? | No. Not contacted. Data permission stays an open risk for launch. |
| D8 | Real participants? | None recruited. Testing is **[EXPERT] / [SIMULATED]** only, with a ready-to-run real test plan. |
| D9 | Design system | None given. The Designer proposes minimal foundations; the Design Manager approves them before hi-fi. |
| D10 | Repeated automated captures of the source | Not authorised. Design uses the one-day captures from 2026-12-17. |

