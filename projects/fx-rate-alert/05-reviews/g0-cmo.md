# Executive Review: FX Rate Alert App, G0 Executive alignment

> Owner: CMO. Gate: **G0 Executive alignment** · Date: 2026-12-21
> Reviewer: ☐ Head of Digital · ☑ CMO (`cmo` agent)
> Judged as a real consumer product (D1), while respecting that this is a showcase run. No brand, budget, market sizing or customer data was supplied, so my commercial judgements are `[EXPERT]` and every impact or target is `[ASSUMPTION]`.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Project brief incl. Showcase decisions D1–D10 | 2026-12-21 | 00-brief.md |
| Design Direction | v2 | 01-direction.md |
| Research report (handoff, §6 competitors, §7 proto-personas) | v1 | 02-research/research-report.md |
| Research addendum 01 (handoff, F3, F10, §4–§6) | v1 | 02-research/addendum-01-klmoneychanger.md |
| Status | 2026-12-21 | STATUS.md |

Earlier reviews read: Design Manager review-01 (G1, approved with conditions); Head of Digital G0 (approved with conditions, HOD-01…HOD-06, S-01…S-04).

## 2. Decision
**☐ Approved · ☑ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**

Design may start on flows and IA now. CMO-01 to CMO-04 go into direction v3 (with HOD-01…04) before the Designer's first G2 submission. CMO-05 is checked at G4, CMO-06 before G5. **This is approved as a design concept, not as a launch.** As HoD said, no public release, store listing or campaign on this data source until data permission (A8) is resolved.

## 3. Reasoning
1. **The customer problem is real and the insight is sharp.** "The shop is part of the rate": the same USD cash rate moved about 1.4–2% across shops on one day [VERIFIED, addendum F10]. A cash customer who picks the wrong counter loses more than a typical day's market move [EXPERT, researcher's reading of F10]. That gives a concrete, money-in-pocket benefit to build a message on.
2. **Honesty is the brand, and the direction already lives it.** Source, freshness, shop and side on every rate, "listed rate, confirm with the shop", and never alerting on bad data (Objective 4, SC2, SC3) are exactly what an unknown brand needs to earn trust in money. Competitors are reported as unreliable or opaque on alerts [VERIFIED, report §6: Revolut forum reports; Merchantrade 2019 anecdote]. Trust is our wedge; I want it made explicit as positioning, not left as a UX principle.
3. **Positioning and target segment are not defined, and two of the four proto-personas do not fit the product.** D1 + D5 make this a walk-in cash product. PP3 Trip Planner and PP1 Personal Watcher fit. PP2 Remitter and PP4 Importer transact by transfer, which D5 excludes. Without a stated priority segment the Designer will write generic copy for everyone (CMO-01).
4. **Differentiation is narrower and more fragile than it looks.** The defensible gap is "either-direction buy/sell alerts on cash rates across many independent shops" at **Medium** confidence, falling to Low if the source owner's own app has alerts [VERIFIED, addendum §6]. The source owner controls our data and runs a competing app. Our moat cannot be the data; it must be brand trust, clearer UX and, later, more sources. No "first" or "only" claims until checked (CMO-02, CMO-06).
5. **Trust and reputation risk sits in the copy, not the pixels.** The source disclaims accuracy, says it is "not affiliated" with the shops, and tells users to check with the shop first [VERIFIED, addendum §4.1]. It also overstates its coverage (claims 10 banks and 50+ dealers; USD showed 10 outlets from 4 operators, no banks) [VERIFIED, F3]. If we repeat any of that, or imply affiliation with the shops or the site, we invite complaints and takedown risk. Claims guardrails are a must before any screen copy is written (CMO-02).

## 4. Lens check
| Lens | Rating | Comment |
|---|---|---|
| Brand and identity | ⚠️ Concern | No brand given (D9). Risk of looking like a generic fintech template. Proposal below (§9a, CMO-03). |
| Value proposition and messaging | ⚠️ Concern | The principle "speak the customer's language" and the plain-sentence preview are excellent. Missing: a one-line promise the user gets in 5 seconds on first open. CMO-01. |
| Target customer and segment fit | ⚠️ Concern | Proto-personas only [ASSUMPTION]. PP2/PP4 mismatch with D5. English-only would under-serve Bahasa Malaysia speakers in the Klang Valley [EXPERT]. |
| Competitive differentiation | ⚠️ Concern | Real but thin; unverified against `com.klmoneychanger` and CurrenSeek (CurrenSeek listing last updated May 2021 [VERIFIED, addendum §6]). CMO-06. |
| Acquisition and conversion | ⚠️ Concern | No acquisition story yet. Show value (live shop rates) before asking for push; HOD-05 pre-permission screen supports this. Cash-before-travel is a natural trigger moment [ASSUMPTION]. |
| Retention, loyalty and LTV | ⚠️ Concern | Trip-based use is episodic [ASSUMPTION, PP3]. Retention should mean "comes back for the next trip", not daily opens. No streaks, nagging or fake urgency. |
| Customer trust and reputation | ⚠️ Concern → strong once CMO-02 is met | Direction principles are right; needs an explicit claims and disclosure standard and a neutrality rule (CMO-02, CMO-04). |
| Go-to-market and launch readiness | ❌ Blocker for launch, not for design | A8 open (D7). Showcase assets must be clearly labelled concept + sample data (CMO-02). |
| Marketing measurement | ⚠️ Concern | HOD-02 covers funnel KPIs; brand and trust KPIs missing (CMO-05). |
| Return on investment | ⚠️ Concern | No business model, budget or market size. For the showcase, ROI = demonstration value. For a real product, no build investment beyond design until A8 and 5–8 real interviews are done (§11). |

## 5. Business and KPI check
No baselines exist (new product). These add to the HOD-02 framework; all targets `[ASSUMPTION]` until set with evidence.

| Goal or KPI | Baseline | Target | Measurable as designed? | Label |
|---|---|---|---|---|
| North star (HoD): alerts acted on (Call / Directions after alert) | None | TBD | Not yet (HOD-06) | [ASSUMPTION] |
| Trust: "Did you get this rate?" = Yes, share of answers | None | TBD | Only if CMO-05 loop is designed | [ASSUMPTION] |
| Brand: store rating and review themes (accuracy, honesty) | None | TBD | After launch only | [ASSUMPTION] |
| Advocacy: NPS or "would recommend" in-app prompt | None | TBD | Not yet | [ASSUMPTION] |
| Acquisition mix: organic / share-a-rate referrals vs paid; CAC | None | TBD | Not yet; needs attribution and share event | [ASSUMPTION] |
| Repeat use: users who set alerts for a 2nd trip/occasion within 6 months | None | TBD | Not yet | [ASSUMPTION] |

## 6. Evidence integrity check
- [x] Every commercial or digital claim is labelled
- [x] No market, analytics or customer data presented without a supplied source
- [x] Assumptions about impact are marked `[ASSUMPTION]`, not presented as fact
Notes: The direction and research are clean. Watch-items for design: (a) the competitor gap must not become a marketing claim (Medium confidence); (b) "38 currencies" is a source listing, not coverage (verified only for USD and SGD), so it must not be a headline; (c) real shop names (e.g. Wawasan Ilham, Jalinan Duta) in showcase screens are fine as sample data, labelled with the 2026-12-17 capture date, but must not be used in promotional assets without permission.

## 7. Required changes
| # | Type | Change | Owner | Due by |
|---|---|---|---|---|
| CMO-01 | Must-fix | **Positioning and priority segment.** Add to direction v3: (a) the positioning statement in §9a; (b) primary segment = Klang Valley residents buying or selling foreign **cash** at a counter, led by PP3 Trip Planner, then PP1 Personal Watcher; PP2 Remitter and PP4 Importer are out of MVP messaging (they transact by transfer, D5); (c) one message per screen; the first-open screen leads with the benefit, not the feature list. | Design Manager | Direction v3, before G2 |
| CMO-02 | Must-fix | **Claims and disclosure standard** in the design spec, applied to all copy. **Never say:** "best rate in KL", "guaranteed", "real-time/live" (update frequency unknown, A9), "all money changers" or "banks", "38 currencies" as a coverage promise, "first" or "only". **Always:** "Listed rate. Confirm with the shop before you go."; source named on every rate ("Rates from klmoneychanger.com"); a plain "Not affiliated with the shops listed or with klmoneychanger.com" in onboarding and About; no shop logos (trademarks belong to their owners). Showcase hero screens and the deck carry "Concept · sample rates captured 17 Dec 2026". | Design Manager → UI/UX Designer | Copy in spec by G2; checked at G5 |
| CMO-03 | Must-fix | **Working brand and tone.** Designer builds foundations (D9) around the CMO working name and tone in §9a. Name must not contain "KL Money Changer", any shop name or a bank-like word. Trademark and app-store name check before any external use. | Design Manager → UI/UX Designer | Foundations at G2 |
| CMO-04 | Must-fix | **Neutrality rule.** "Best in My shops" and any rate ordering are by rate (and freshness rules) only, never paid. If shop partnerships or sponsored placements are ever added, they are labelled as such and never change the order. Record in direction v3 as a brand principle. | Design Manager (record); user (business model) | Direction v3, before G2 |
| CMO-05 | Must-fix | **Trust loop and brand KPIs.** Promote HoD S-03 to must-fix: a one-tap "Did you get this rate?" after Call/Directions, with an easy "rate was different" path. Add the §5 trust, brand and acquisition KPIs to the HOD-02 framework and a share event to HOD-06. | Design Manager → UI/UX Designer | Loop visible at G2; KPIs and events by G4 |
| CMO-06 | Must-fix | **Competitor check before any differentiation claim.** Promote HoD S-01: review the `com.klmoneychanger` app and CurrenSeek's current status. Until done, marketing and deck copy describe *what the app does*, never *that others don't*. | Design Manager → UX Researcher (needs user to allow `play.google.com` or share screenshots) | Before G5 |
| CS-01 | Should-fix | **Bahasa Malaysia + English** readiness: design for string expansion; BM at launch if real research confirms demand [ASSUMPTION]. | Design Manager → Designer | G3 |
| CS-02 | Should-fix | **Trip mode:** an alert end date ("I fly on 14 Feb") fits PP3 and makes retention per-trip and honest; expired alerts invite "Planning another trip?" | Designer | Consider for G2 |
| CS-03 | Suggestion | **Share a rate** (shop, rate, time, source) to WhatsApp: the most likely low-cost organic acquisition path in Malaysia [ASSUMPTION]. Must keep source and timestamp in the shared card. | Designer | G3 |
| CS-04 | Suggestion | Plan 3 marketing-ready hero frames at G5: alert notification, "My shops" comparison, plain-sentence alert preview. These are the deck and store visuals. | Designer | G5 |

## 8. Open questions for other teams
- **Legal:** data reuse from a site with no terms (A8); use of shop names in a public app and in marketing; trademark clearance for the working name. Not legal advice; needs a qualified opinion.
- **Brand/creative:** none exists. If this became real, a brand agency or in-house brand owner should validate the name and identity.
- **Partnerships:** whether direct feeds from operators (e.g. MaxMoney, which has its own site [addendum S54]) are a realistic second source; this is also the neutrality question (CMO-04).

## 9. Strengths to keep
Customer-side wording ("I buy USD") with shop labels secondary; the plain-sentence alert preview; "never act on bad data"; Call to confirm and Directions in the alert; calm alerts with cooldown and shop hours; scrupulous evidence labelling. These are the brand, not just good UX.

### 9a. CMO proposal: positioning, name and tone `[EXPERT]`, working only, not cleared
- **Positioning:** *For Klang Valley people about to change cash, [name] watches the counter rates at the shops you choose and tells you when one hits your number, with the shop, the time and the source, so you know before you go.*
- **Promise line (hero):** "Know the rate before you go."
- **Working name: "Tukar"** (Bahasa Malaysia for "change/exchange"): short, local, says the job. Backup: "RateKaki" ("kaki" = buddy in Malaysian English, friendlier personality). Both need trademark and store checks.
- **Tone:** calm, plain, honest, local. A helpful friend at the counter, not a trading app. Short sentences; numbers first; no hype, no exclamation marks, no urgency ("Hurry!"). Admits uncertainty ("Updated 4 h ago. Call to confirm.").
- **Visual direction:** warm, trustworthy and distinct from banks' red/blue and crypto's neon; numbers as the hero; side and direction never by colour alone (SC4).

## 10. Disagreements with lower-level reviews
- **Agree** with the Head of Digital's decision and HOD-01…HOD-06, especially HOD-01(c) launch gate and HOD-04's coverage-driven currency list (it also stops us over-promising 38 currencies).
- **Upgrade S-01 and S-03 to must-fix** (CMO-06, CMO-05). HoD rated them should-fix from a delivery lens. From the brand lens, an unchecked differentiation claim and no feedback loop on rate accuracy are the two biggest reputation risks. CMO decision.
- **North star:** HoD's "alerts acted on" measures intent, not value. I keep it as north star for G4 but require the trust metric (CMO-05) as a co-equal guardrail. Trade-off: one more prompt in the flow vs the only signal that we are telling the truth.

## 11. Escalations to the user
1. **Data permission (A8/D7):** concept only until resolved; no store listing, PR or campaign. Agree with HoD.
2. **Business model:** none stated. If shop partnerships are ever the model, CMO-04 neutrality applies. Decision needed only for a real launch.
3. **Real customer research (D8):** 5–8 interviews with cash exchangers would test the segment priority (CMO-01) and the name; without them, positioning stays `[ASSUMPTION]`.
4. **Name:** "Tukar" is a CMO working proposal; the user may overrule it. No budget, launch date or campaign commitment exists.

## 12. Next step
Design Manager writes direction v3 with HOD-01…04 and CMO-01, CMO-03 (name/tone), CMO-04, then logs CMO-02, CMO-05, CMO-06 as open items in STATUS.md. Design starts on flows and IA. All CMO IDs are answered in the design-spec Revision Log and re-checked at G5.
