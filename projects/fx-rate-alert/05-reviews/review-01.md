# Design Manager Review: FX Rate Alert App, Review 01

> Gate: **G1 Research** · Date: 2026-12-17 · Reviewed by: main session (Design Manager). G1 is a manager gate; the independent design-manager agent review is reserved for G3/G4.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Research report | v1 | 02-research/research-report.md |
| Source notes | v1 | 02-research/sources/ |

## 2. Decision
**☑ Approved with conditions**

## 3. Reasoning
1. It gives a clear, cited verdict on the riskiest assumptions. A1 (Google as a feed) and A2 (Google buy/sell rates) are both false. That changes the project's core and saves the team from designing around a data source that won't work.
2. It finds that "buying" and "selling" are labelled from the bank's side in some places and the customer's side in others (A3). That is a concrete design risk and leads directly to R3.
3. The competitor scan covers 9 apps and finds a real gap: alerts on buy/sell rates, in either direction.
4. Evidence is handled properly. There's an explicit "no real participant data" statement, personas are titled as proto-personas, and the report itself discloses that fetching was limited.
5. Why it's conditional: all [VERIFIED] items rest on search excerpts, not full page reads, and competitor UI details (how they show data freshness and source) are unconfirmed.

## 4. Success-criteria check
| Criterion | Status | Evidence |
|---|---|---|
| SC3 Data source legally usable and feasible | Partially met: the question is answered, but no source is chosen yet | §3 verdict A1/A2, §11 options |
| SC1, SC2 | Not applicable at G1 | – |

## 5. Evidence integrity check
- [x] Every finding is labelled
- [x] No real-user claims without supplied raw data
- [x] Simulated / assumed items are not used as validation
- [~] Sources are cited, but checked only through search excerpts (disclosed)

## 6. Assumptions challenged
| Claim | Challenge | Required action |
|---|---|---|
| The legal and Terms of Service conclusions about Google | Based on excerpts only | Re-read the full ToS, the GOOGLEFINANCE help page and the Finance disclaimer before the data-source decision is final (C1) |
| Pain-point evidence | Thin, and partly uses crypto-alert apps as stand-ins | Keep at Low/Medium confidence; validate in interviews |

## 7. Required changes
| # | Type | Change | Owner |
|---|---|---|---|
| C1 | Condition | Full read of the 3 Google pages once network access allows | Researcher |
| C2 | Condition | The user chooses a data source and defines buy/sell before design starts | User |

## 8. Strengths to keep
Honest labelling, the A3 terminology finding, and recommendations R1–R8 the designer can act on.

## 9. Conditions
Design may not start until C2 is resolved. The user has also put design on hold.

## 10. Escalations to the user
Data source (options a–d), what buy/sell means and which provider, currencies and country, personal tool vs product, platform, recruiting real participants, and allowing the Google domains.

## 11. Next step
Wait for the user's decisions. The Designer and Tester stay on hold.

## Update 2026-12-17
The user chose KL Money Changer (https://www.klmoneychanger.com/) as the data source, not Google. **C1 is withdrawn**: Google is no longer used. **C2 is partly met**: the source is chosen, but the meaning of buy/sell and the currencies are still open. A research addendum on the new source is required before G2.

## Addendum 01 review, 2026-12-17 (Design Manager)
**Reviewed:** 02-research/addendum-01-klmoneychanger.md
**Decision:** Accepted.
**Spot-checked against the captures:** 10 USD rows and 9 SGD rows; the EGP 0.0000 row dated "1970-01-01" on the MaxMoney Mid Valley page; the About page's "10 Major Banks … over 50 … Dealers" claim. All match.
**Strengths:** the buy/sell mapping is settled with evidence (We Buy < We Sell in every row). It found the placeholder trap (D2, critical). It gave alert-scope options without choosing one.
**Required before G2:** the user answers Q1–Q5 in addendum §8. Contacting the site owner and allowing play.google.com both need the user's go-ahead. Repeated automated captures are **not** authorised.
**Correction to the manager's earlier chat message:** the site lists 38 currencies (not 39) and the menu lists 16 operators with 36 outlets (not "about 20 operators and 40+ outlets").

## Update 2026-12-21 (Design Manager)
The user lifted the hold and asked for an end-to-end showcase run. The open questions (addendum 01 §8, Q1–Q5) are closed by the showcase defaults D1–D10 in `00-brief.md`. **C2 is met** for the showcase: buy/sell = customer side (D6), currencies (D3), scope C (D4), cash only (D5). The defaults are [ASSUMPTION]s and A6–A9 in direction v2 carry them into testing. Design may start once G0 passes.
