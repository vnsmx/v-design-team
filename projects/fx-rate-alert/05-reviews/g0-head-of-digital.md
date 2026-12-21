# Executive Review: FX Rate Alert App, G0 Executive alignment

> Owner: Head of Digital. Gate: **G0 Executive alignment**
> Date: 2026-12-21 · Reviewer: ☑ Head of Digital (`head-of-digital` agent) · ☐ CMO (`cmo` agent)
> Judged as if this were a real product (the showcase framing in 00-brief D1 is respected). No engineering, analytics or legal input was supplied, so every feasibility, effort and cost judgement below is `[EXPERT]` or `[ASSUMPTION]`.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Project brief incl. Showcase decisions D1–D10 | 2026-12-21 | 00-brief.md |
| Design Direction | v2 | 01-direction.md |
| Research report (handoff summary, §6 competitors) | v1 | 02-research/research-report.md |
| Research addendum 01 (handoff, §1–§8) | v1 | 02-research/addendum-01-klmoneychanger.md |
| Status | 2026-12-21 | STATUS.md |

Earlier reviews read: Design Manager review-01 (G1, approved with conditions; C2 closed by showcase defaults).

## 2. Decision
**☐ Approved · ☑ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**

Design may start. HOD-01 to HOD-04 must be in a direction v3 (or an appendix to v2) before the Designer's first G2 submission; HOD-05 and HOD-06 must be met by G4. **Separately: as a real product, this cannot launch while data permission (A8) is open.** That is not a design blocker, but it is a launch blocker, and I will not pass G4 as "launch-ready" without a recorded decision on it.

## 3. Reasoning
1. **The problem framing and the data honesty are strong and directly reduce digital risk.** Direction v2 builds on verified findings: no single rate (addendum F10, ~1.4–2% spread across shops), shop-side labels (§2), and the 0.0000 / 1970-01-01 placeholder trap (D2). Objective 4 ("never act on bad data") and SC3 are the right product requirements for an alert engine. [VERIFIED] inputs, [EXPERT] judgement.
2. **The data supply is the single point of failure, and the direction treats it as a footnote.** The source has no API, no terms, no robots rules, sits behind Cloudflare, disclaims accuracy, and its owner runs a competing Android app (addendum §4.2, §6) [VERIFIED]. D7 (no contact) and D10 (no repeated captures) mean we cannot validate permission (A8) or update frequency (A9), and A9 is assigned to me with no means to measure it. The direction needs an explicit provider-independence requirement and a whole-source-outage state, not just per-row states (HOD-01, HOD-03).
3. **SC6 ("KPIs and analytics defined") has nothing behind it yet.** Brief §6 metrics are *TBC* and the direction defines no funnel, north-star metric or guardrails. An alert product lives or dies on a short funnel (install, push opt-in, first alert, alert fired, alert acted on). This needs defining before design so screens can be instrumented (HOD-02).
4. **MVP scope is not stated, and two defaults add hidden complexity.** D3 (all 38 currencies) is cheap to parse but coverage is verified for only 2 of 38 (USD 10 outlets, SGD 9); many currencies may have 0–1 shops. D4 option C ("best in My shops") needs a shop picker, per-row freshness filtering and best-of computation. Both are reasonable, but the direction must say what is MVP, what is phased, and what the app does when a currency has too few shops (HOD-04).
5. **Push, identity and privacy choices are unmade.** Server-side alerting (R8) implies a device registry and stored alert targets; push opt-in is the funnel's biggest gate; location is not needed for D4 but "directions" and "open now" invite it. These decisions shape onboarding and must be fixed early (HOD-03, HOD-05).

## 4. Lens check
| Lens | Rating | Comment |
|---|---|---|
| Digital strategy and roadmap fit | ⚠️ Concern | D1 frames a consumer product but brief §3 business goals are *TBC*. No roadmap to conflict with. Strategy is "acquire Klang Valley cash exchangers", with no monetisation or ownership model stated. Acceptable for G0 showcase; CMO to own the commercial goal. |
| Omnichannel consistency | ⚠️ Concern | Channels are app, push, phone (Call to confirm) and the shop counter. The real break is app → counter: the listed rate may not be honoured (addendum D5). R7 is right; add a post-visit "Did you get this rate?" loop (S-03). No web, contact centre or existing app patterns to match. |
| Digital KPIs and funnel | ❌ Blocker for G2 (not for starting flows) | No metrics, baselines or targets. See §5 and HOD-02. |
| Technical feasibility and integration | ⚠️ Concern | HTML table parsing is feasible but fragile (addendum §4.3) [EXPERT]. Cloudflare blocking behaviour is unknown [ASSUMPTION]. Free-text hours past midnight, variable units (1 vs 100), placeholder rows, outlet churn. All solvable; none should be under-estimated. |
| Delivery effort and MVP | ⚠️ Concern | No MVP cut. No design system (D9), so foundations are custom; keep the component set small. HOD-04. |
| Data, analytics and experimentation | ⚠️ Concern | Direction plans "an A/B test design for alert creation" but there is no traffic (D8). Fine as a ready-to-run plan only; must not be presented as a result. Tracking plan needed by G4 (HOD-06). |
| Personalisation and customer data | ✅ Strong | "My shops", side and direction are explicit, user-set preferences. No inferred profiling. Keep it that way. |
| Performance and reliability | ⚠️ Concern | Per-row stale/placeholder/unavailable states are covered (SC3). Missing: source down, parser broken, app offline, push delayed. The app must read from our own backend cache, never from the site directly (HOD-03). |
| Security, privacy and compliance | ⚠️ Concern | Push opt-in, device tokens, possible account, Malaysian PDPA, app-store notification rules, WCAG 2.2 AA (SC4, good). No location in MVP is my recommendation. HOD-05. Data-use legality is A8 (escalated). |
| Scalability and operating cost | ⚠️ Concern | Single source, single city. Polling ~38 pages at a modest rate is likely low cost [EXPERT], but parser maintenance is an ongoing cost with no owner named. Scaling beyond KL needs new providers, hence the pluggable layer (R1). |

## 5. Business and KPI check
No digital analytics or baselines were supplied. All rows are proposals to be defined in HOD-02; targets are `[ASSUMPTION]` until set with evidence.

| Goal or KPI | Baseline | Target | Measurable as designed? | Evidence label |
|---|---|---|---|---|
| Push opt-in rate (onboarding → permission granted) | None (new product) | TBD | Not yet: no events defined | [ASSUMPTION] |
| Activation: % of installs creating a first alert within first session | None | TBD | Not yet | [ASSUMPTION] |
| Alert creation task success (SC1) | None | ≥ 80% first try, 5–8 participants (direction SC1) | Yes, in a real usability test (not yet recruited, D8) | [ASSUMPTION] target |
| Alert engagement: % of fired alerts opened; % with Call or Directions tap | None | TBD | Not yet | [ASSUMPTION] |
| Guardrail: alerts fired on placeholder/stale/unavailable data | None | 0 (SC3) | Yes, by back-end logging | [EXPERT] |
| Guardrail: "rate not honoured at counter" reports | None | TBD | Only if S-03 feedback loop is designed | [ASSUMPTION] |
| Data freshness: median age of rate at alert time | Unknown (A9; one snapshot shows 10:45 AM vs 3:00 PM) | TBD | Only after update frequency is measured (blocked by D10) | [VERIFIED] snapshot / [ASSUMPTION] |
| Retention: % of users with an active alert at day 30 | None | TBD | Not yet | [ASSUMPTION] |

## 6. Evidence integrity check
- [x] Every commercial or digital claim is labelled
- [x] No market, analytics or customer data presented without a supplied source
- [x] Assumptions about impact are marked `[ASSUMPTION]`, not presented as fact
Notes: Direction v2 and the research label correctly and state "no real participant data". D1–D10 are correctly marked as showcase `[ASSUMPTION]`s. One watch-item: the competitor "gap" (either-direction alerts across aggregated shops) is Medium confidence and drops to Low if the KL Money Changer app has alerts (addendum §6). It must not be used as a differentiation claim without that check.

## 7. Required changes
| # | Type | Change | Owner | Due by |
|---|---|---|---|---|
| HOD-01 | Must-fix | **Provider independence and launch gate.** Add to the direction: (a) the app talks only to our own rates service, never to klmoneychanger.com from the device; (b) the provider layer is pluggable and the UI names the source per rate, so a second source (e.g. direct operator feeds) can be added without redesign; (c) a stated launch gate: no public release on this source without written permission or a data agreement (A8). | Design Manager (direction); user / CMO (permission decision) | Direction v3, before G2 |
| HOD-02 | Must-fix | **Digital KPI framework.** Define a north-star metric (proposal: alerts acted on, i.e. Call or Directions tap after an alert), the funnel steps in §5, guardrails (0 bad-data alerts; notification opt-out rate), with "baseline: none, new product" and targets marked `[ASSUMPTION]`. Replace the *TBC* in brief §6 by reference. | Design Manager | Direction v3, before G2 |
| HOD-03 | Must-fix | **System-level states and alert-engine rules.** Extend SC3 beyond per-row states to: source unreachable / blocked, parser failure (all rates suspect), app offline, push permission denied, alert delayed. State the engine rules the design must surface: one alert per crossing, cooldown, re-arm, quiet outside shop hours, freshness threshold (value TBD from A9). Designer covers each as a screen or state by G2. | Design Manager → UI/UX Designer | Direction v3; screens by G2 |
| HOD-04 | Must-fix | **MVP definition and phasing.** State what is in MVP and what is later. My proposal [EXPERT]: MVP = I buy / I sell alerts, above or below, on "My shops" (option C, cap the set, one shop = option A), currency list driven by live coverage with a clear "only N shops list this currency" state; no charts, history, accounts or location in MVP. Showcase screens may still use the six currencies in D3. | Design Manager | Direction v3, before G2 |
| HOD-05 | Must-fix | **Push, identity and privacy design.** Pre-permission screen before the OS push prompt (iOS; Android 13+ runtime permission); in-app alert inbox as fallback when push is off; identity model stated (proposal: anonymous device-bound, no account in MVP) [ASSUMPTION, needs engineering]; **no location permission in MVP** (Directions hands off to the maps app); a plain privacy notice for stored alert targets and device token (PDPA). | Design Manager → UI/UX Designer | By G4 (onboarding flow visible at G2) |
| HOD-06 | Must-fix | **Event tracking plan** in the design spec: one event per funnel step in §5 (screen view, alert created with side/direction/shop count, push permission result, alert delivered, alert opened, Call / Directions tapped, alert edited / deleted), plus properties. The A/B design for alert creation stays a ready-to-run plan, labelled as such. | Design Manager → UI/UX Designer (spec), UI/UX Tester (A/B plan) | By G4 |
| S-01 | Should-fix | Competitor check of the `com.klmoneychanger` app before G4. It is the source owner's own product and decides both the differentiation story and the likelihood of a data agreement. | Design Manager → UX Researcher (needs user to allow access or share screenshots) | Before G4 |
| S-02 | Should-fix | Name a post-launch owner for the parser and rates service, and a monitoring rule (e.g. alert the team when the share of parsable rows drops). Direction §10 should list it as an operating risk. | Design Manager (record); engineering (answer) | Before G4 |
| S-03 | Suggestion | Add a lightweight "Did you get this rate?" prompt after a Directions/Call action. It closes the app-to-counter gap (D5), feeds a trust KPI, and is the only post-launch feedback loop on data accuracy. | UI/UX Designer | Consider for G2 |
| S-04 | Suggestion | Consider a daily digest as a low-noise alternative to thresholds (research §6, Wise/WU pattern). Post-MVP. | Design Manager | Backlog |

## 8. Open questions for other teams
- **Engineering / architecture:** Does Cloudflare challenge server-side requests at a modest poll rate? What poll interval is defensible? Push provider (APNs/FCM directly or a service)? Anonymous device identity vs account? How are free-text opening hours and unit changes parsed and validated?
- **Data:** Real update frequency per operator, weekdays and weekends (A9). Blocked by D10 until the user authorises low-frequency captures or a manual log.
- **Legal / compliance:** Is reusing aggregated rates from a site with no terms permissible for a public app in Malaysia (A8)? PDPA notice requirements for device tokens and stored alert targets. Not legal advice; needs a qualified opinion.
- **Security:** Storage and retention of push tokens; abuse limits on alert creation.

## 9. Strengths to keep
Customer-side language with a plain-sentence alert preview; "never act on bad data" as an objective; source, shop, unit and as-of time on every rate (R2, SC2); Call to confirm and Directions in the alert (R7); calm-alert principle with cooldown and shop hours; honest evidence labelling throughout.

## 10. Disagreements with lower-level reviews
None with review-01's decision. One note: review-01 closes C2 "for the showcase" via D1–D10. I accept that for design, but D7 and D10 leave A8 and A9 permanently unvalidatable within this run, so they must be carried to G4/G5 as open launch risks, not treated as closed.

## 11. Escalations to the user
1. **Data permission (A8 / D7):** launch blocker for a real product. Decide whether to contact the site owner, or accept that this stays a design concept only.
2. **Update-frequency measurement (A9 / D10):** authorise low-frequency captures or a manual log, or accept that the freshness threshold stays an `[ASSUMPTION]`.
3. **Real participants (D8):** SC1's ≥ 80% target can only be checked with 5–8 real people.
4. No budget, release date or engineering capacity has been given; effort is not estimated here.

## 12. Next step
Design Manager writes direction v3 (or an appendix) covering HOD-01 to HOD-04, then sends to the CMO for G0. Design may start in parallel on flows and IA. HOD-05 and HOD-06 are answered in the design-spec Revision Log and checked at G4.
