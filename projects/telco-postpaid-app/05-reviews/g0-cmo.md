# Executive Review: Telco App — Postpaid Feature, G0

> Owner: CMO. Saved as `projects/telco-postpaid-app/05-reviews/g0-cmo.md`
> Gate: **G0 Executive alignment**
> Date: 2026-12-21 · Reviewer: ☐ Head of Digital · ☑ CMO (`cmo` agent)
>
> **Context:** The user asked that only the CMO works for now, so the Head of Digital's G0 review is **deferred**. This review covers brand, customer and commercial lenses only. Where a question would normally go to the Head of Digital, it is marked **[→ HoD, deferred]**. Feasibility has not been checked.
>
> **Evidence status:** No real customer, market, competitor, analytics or brand data has been supplied. Every judgement in this review is `[EXPERT]` (CMO professional judgement) unless marked otherwise. This review contains no market figures, competitor facts or conversion numbers.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Project brief (filled in by the Design Manager from a one-line user brief) | 2026-12-21 | `projects/telco-postpaid-app/00-brief.md` |
| Design Direction | v1 (draft for G0) | `projects/telco-postpaid-app/01-direction.md` |
| Status | 2026-12-21 | `projects/telco-postpaid-app/STATUS.md` |

Earlier reviews read: none exist. No Design Manager review applies at G0. The Head of Digital G0 review is deferred at the user's request. No Figma file exists, so no frames were reviewed.

## 2. Decision
**☐ Approved · ☑ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**

The direction may go forward to a **v2** and then to research, but only once the conditions in §7 marked "before research" are met. In practice, **no research task should be issued against v1 as it stands.** I have not chosen "Revise" because the customer principles are right. The gaps are missing business inputs that the user has to supply, not mistakes in the direction. I have not chosen "Approved" because the direction does not yet have a commercial thesis I could defend in a board meeting.

## 3. Reasoning
1. **The customer principles are right for the brand and for trust.** "No bill shock" and "Price honesty" (§4), together with SC3 (full price, terms and cooling-off shown before confirmation), are the correct foundations for a postpaid product. Bill surprises and opaque contract terms are the classic sources of complaints and churn in this category `[EXPERT]`. I want these kept as non-negotiables all the way through G5.
2. **There is no commercial thesis yet: five objectives, none ranked.** §2 gives five objectives of equal weight: service (bill clarity, usage), sales (right-plan, acquisition) and account control. These pull the design in different directions. A self-care-first app and a sell-first app end up with different home screens. Without a single primary business objective, research and design will spread effort across everything. The brief's business goals (§3) are all `[ASSUMPTION]`.
3. **There is no value proposition, no differentiation and no brand.** The direction says what the app *does*, not why a customer would *prefer it*, whether to a call, a store, the website or a competitor's app. "Brand-led, not generic" (§4) is the right instinct, but with no brand guidelines, brand fit cannot be judged at all. As written, the work would very likely end up as a well-made, generic self-care app `[EXPERT]`. That is exactly what we cannot afford in a category where the apps look alike.
4. **The target customer is not defined.** "Existing postpaid subscribers and prepaid users who might switch" (brief §4) describes everyone. The direction does not name a priority segment (for example family/multi-line account holders, high-spend individuals, prepaid switchers, small business lines) or a segment we must not alienate (for example less digitally confident customers who rely on the store or the call centre today). Each of these needs a different message and a different home screen.
5. **KPIs are pushed too late.** SC5 defers business KPIs to G4/G5. I disagree. If the KPIs and their data owners are not named now, we will reach final approval with nothing to measure against. Targets can stay TBC. The **KPI names, definitions and baseline requests** must be set at direction stage.

## 4. Lens check
✅ Strong · ⚠️ Concern · ❌ Blocker · n/a

| Lens | Rating | Comment (section / evidence) |
|---|---|---|
| Brand and identity | ❌ Blocker (for design, not for research) | No brand guidelines, tone of voice or recent campaign references supplied (brief §8, §14). We do not know whether this is an existing telco brand, a sub-brand or a new entrant. High-fidelity design must not start until brand inputs exist or the user accepts that the project is unbranded exploration. |
| Value proposition and messaging | ⚠️ Concern | §1 has a good customer job statement ("how much have I used, what will I pay, is my plan still right for me?"). It is not turned into a customer promise or messaging hypothesis that research can test. See CMO-02. |
| Target customer and segment fit | ⚠️ Concern | No priority segment; see Reason 4. Business/SMB postpaid is not mentioned as in or out. |
| Competitive differentiation | ⚠️ Concern | Research question 3 looks at competitor apps for *where they lose trust*. Good, but there is no question on *what we would do that they don't*. The competitor list is TBC (brief §12). |
| Acquisition and conversion | ⚠️ Concern | Objective 5 (prepaid-to-postpaid / new line) is "scope TBC". Upgrade and add-on journeys are in Objective 3, but there is no view of where the app sits in the funnel compared with store, web and call centre **[→ HoD, deferred: omnichannel]**. |
| Retention, loyalty and lifetime value | ⚠️ Concern | Postpaid value is mostly retention `[EXPERT]`, yet there is no objective for the **contract-end / renewal moment**, loyalty or rewards, referrals, or multi-line growth. Downgrade is mentioned, but cancellation and port-out are not. This is where trust is won or lost. |
| Customer trust and reputation | ✅ Strong (principles) · ⚠️ (coverage) | The principles are strong (§4, SC3). They need extending to promotional pricing (what happens when an introductory price ends), contract-end price changes, and cancellation/port-out. Legal review of pricing display is listed as TBC (§7). It must be booked before G3. |
| Go-to-market and launch readiness | n/a (too early) · ⚠️ | No timeline, launch story or campaign calendar (brief §13). Flagged for v2 so that the design later produces usable marketing assets (hero screens, app store visuals). |
| Marketing measurement | ❌ Blocker (for research start) | Brief §6 is blank. SC5 defers KPIs to G4/G5. See CMO-04. |
| Return on investment | ⚠️ Concern | No budget, cost or expected impact. Assumption A2 ("in-app upgrades are a meaningful revenue lever") is correctly labelled `[ASSUMPTION]`, but nothing yet shows the effort is worth it. This is a question for the user, not for the design team. |

## 5. Business and KPI check
No KPIs, baselines or targets have been supplied. The KPI set below is a **proposed** list for the user to confirm, change or reject. Every line is `[ASSUMPTION]` until the business supplies data.

| Goal or KPI (proposed) | Baseline | Target | Is it measurable as designed? | Evidence label |
|---|---|---|---|---|
| Bill-related contact-centre contacts per 1,000 postpaid subscribers (deflection) | Not supplied | TBC | Unknown, needs contact reason codes **[→ HoD, deferred: data]** | `[ASSUMPTION]` |
| In-app plan upgrade / add-on conversion rate | Not supplied | TBC | Unknown, needs app funnel analytics **[→ HoD, deferred]** | `[ASSUMPTION]` |
| Postpaid churn (monthly) and churn at contract end for app users compared with non-app users | Not supplied | TBC | Unknown | `[ASSUMPTION]` |
| Prepaid-to-postpaid migrations through the app (only if in scope) | Not supplied | TBC | Unknown | `[ASSUMPTION]` |
| Average revenue per account / lines per account (multi-line growth) | Not supplied | TBC | Unknown | `[ASSUMPTION]` |
| NPS or satisfaction for postpaid app users, and billing-related complaints | Not supplied | TBC | Unknown | `[ASSUMPTION]` |

## 6. Evidence integrity check
- [x] Every commercial or digital claim is labelled
- [x] No market, analytics or customer data presented without a supplied source
- [x] Assumptions about impact are marked `[ASSUMPTION]`, not presented as fact

Notes:
- The direction is honest about how thin the brief is. Assumptions A1–A5 are labelled correctly. I credit the Design Manager for that.
- §1 "postpaid is usually the higher-value base" is labelled `[EXPERT]`. That is acceptable as a framing, but it must be **confirmed with the business's own data** before it drives prioritisation.
- Objective 1 "in under a minute" is labelled an `[EXPERT]` target. Keep it as a hypothesis to test, not a commitment to stakeholders.
- Research question 3 (competitor apps): any competitor finding must be `[VERIFIED]` with a named, dated, checkable source (app version, screenshot date, URL). No competitor claims from memory.

## 7. Required changes
Note on the chain: these notes would normally go through the Head of Digital to the Design Manager. With the Head of Digital deferred, they go **directly to the Design Manager**, recorded here. The Head of Digital should see them when they join.

| # | Type | Change | Owner | Due by |
|---|---|---|---|---|
| CMO-01 | Must-fix | **Name one primary business objective** and rank the others (for example: retention/churn, service-cost deflection, upsell/ARPU, or postpaid acquisition). Rewrite §2 in that order. The user decides; the Design Manager records it. | Design Manager (user decision) | Before research (direction v2) |
| CMO-02 | Must-fix | **Add a value proposition and messaging hypothesis section**: a draft customer promise for the postpaid app (one sentence), 2–3 supporting proof points, and why a customer would use the app instead of the store, call centre or web. Label it `[ASSUMPTION]` and add a research question to test it. | Design Manager → UX Researcher (test) | Before research (direction v2) |
| CMO-03 | Must-fix | **Define priority segments and protected segments.** Name 1–2 priority segments and any segment we must not alienate (for example less digitally confident customers). State whether business/SMB postpaid is in or out. | Design Manager (user confirms) | Before research (direction v2) |
| CMO-04 | Must-fix | **Bring KPI definition forward from G4/G5 to the direction.** Add a KPI table to v2 (use §5 above as a starting point) with names, definitions, data owner and baseline request. Targets can stay TBC. Change SC5 to "KPIs named at G0; baselines and targets agreed by G3". | Design Manager (data from user) **[→ HoD, deferred: instrumentation]** | Before research (direction v2) |
| CMO-05 | Must-fix | **Brand inputs.** Get brand guidelines, tone of voice and recent campaign references from the user. If none exist, record that in v2 and add a brand-expression step (positioning and tone for this product) before high-fidelity design. Add a research question on how customers perceive the brand today, using real data only. | Design Manager | Request before research; required before G2 (hi-fi) |
| CMO-06 | Must-fix | **Differentiation.** Add a research question: "What would make our postpaid app clearly better than the alternatives a customer has today, and what do competitors fail to offer?" Require the competitor list from the user and `[VERIFIED]`, dated sources for every competitor finding. | Design Manager → UX Researcher | Before research (direction v2) |
| CMO-07 | Must-fix | **Extend the trust principles** to: the end of introductory/promotional pricing, contract-end price changes, renewal, downgrade, cancellation and port-out. These journeys must be as easy to find and as honest as upgrade. Book a **legal review of pricing and contract display** for this market before G3. | Design Manager (legal input via user) | v2 for the principle; legal review before G3 |
| CMO-S1 | Should-fix | Add **retention moments** as candidate scope: contract-end/renewal journey, loyalty or rewards, referrals, and adding a line to an existing account. Rank them under CMO-01. | Design Manager | Direction v2 |
| CMO-S2 | Should-fix | **Decide prepaid-to-postpaid (A4).** My recommendation: keep it in research scope (one question, already §6 Q4) but out of design scope until CMO-01 says acquisition is a priority. The user decides. | Design Manager (user decision) | Direction v2 |
| CMO-S3 | Should-fix | Add a **launch-readiness** line to v2: target launch window, campaign link (if any), and the marketing assets the design will need to provide (hero screens, app store screenshots, key visual). | Design Manager (dates from user) | Direction v2 |
| CMO-S4 | Suggestion | When research tasks are issued, have the Researcher bring any supplied contact-centre reason codes and churn reasons into the research report first. That single input would confirm or kill A1 and A2 cheaply. | Design Manager → UX Researcher | At research kickoff |

## 8. Open questions for other teams
These are not design changes.

- **[→ HoD, deferred] Feasibility:** Is billing and usage data available in near real time (A5)? Without it, "No bill shock" alerts cannot be trusted, and a usage alert that is wrong is worse for the brand than no alert.
- **[→ HoD, deferred] Integrations:** BSS/billing, payments, plan catalogue and e-KYC for new lines. What can the app actually do compared with what still needs a store or the call centre?
- **[→ HoD, deferred] Omnichannel:** How do prices, plans and offers stay the same across app, web, store and call centre? Inconsistent prices across channels are a reputation risk.
- **[→ HoD, deferred] Analytics:** Can the KPIs in §5 be instrumented, and who owns the baseline data?
- **Legal / regulatory:** Rules on pricing display, contract summaries, cooling-off periods, auto-renewal and identity checks in the target market (market not yet named).
- **Brand team:** Do brand guidelines and tone of voice exist, and who signs off brand expression?
- **Commercial / product:** Current plan catalogue, offers and device financing. Are device offers in scope?

## 9. Strengths to keep
- The customer job statement in §1 is crisp and customer-led. Build the value proposition from it.
- "No bill shock" and "Price honesty" (§4) and SC3: keep them as non-negotiables to G5.
- SC2 (customer can state total monthly cost and contract length) is the right kind of comprehension test for an honest offer.
- The assumptions table (§5) is disciplined and honestly labelled. Research is aimed at checking assumptions rather than confirming them.
- "One job per screen" supports the clear single-message principle I will judge at G5.

## 10. Disagreements with lower-level reviews
- **SC5 timing (Design Manager's direction):** The direction defers KPIs to G4/G5. I disagree for the reasons in Reason 5 and CMO-04. Trade-off accepted: targets stay TBC until baselines exist, but KPI names and data owners are required now.
- **No Head of Digital review to compare against.** When the Head of Digital joins, if they judge that real-time usage data or any integration is not feasible, CMO-07 and the "No bill shock" principle must be re-checked with me rather than quietly weakened.

## 11. Escalations to the user
1. **Market and brand:** Which country/market, and which brand (an existing telco, a sub-brand or a new brand)? Please supply brand guidelines if they exist.
2. **Primary business goal (CMO-01):** retention/churn, service-cost reduction, upsell/ARPU, or postpaid acquisition? Pick one as primary.
3. **Segments (CMO-03):** Who is the priority customer? Is business/SMB postpaid in or out?
4. **Scope:** Family/shared lines (A3)? Prepaid-to-postpaid (A4)? Device offers or financing? Cancellation/port-out?
5. **KPIs and data (CMO-04):** Which of the §5 KPIs matter to you, and can you supply baselines (contact reasons, churn, app funnel)?
6. **Competitors (CMO-06):** Which 3–5 competitors or reference apps should we benchmark?
7. **Timeline and launch:** Target launch window and any campaign it must support.
8. **Budget and research:** Is there budget and access for real customer research (interviews, usability tests)? Without it, findings stay `[EXPERT]`/`[SIMULATED]` and I cannot give final approval on customer evidence at G5.
9. **Legal review (CMO-07):** Who can review pricing and contract display before G3?
10. **Head of Digital:** My recommendation is that the Head of Digital joins **before research tasks are issued, and no later than before design starts (G2)**, because feasibility of real-time usage data directly affects the core brand promise. This is your call.

## 12. Next step
1. The user answers the questions in §11 (at minimum 1–5).
2. The Design Manager produces **direction v2** covering CMO-01 to CMO-07 and the should-fix items, and logs the CMO IDs in `STATUS.md`.
3. The Head of Digital G0 review runs when the user allows it (recommended before research).
4. A light CMO re-check of v2 against the must-fix list (no full re-review needed), then research tasks may be issued.
