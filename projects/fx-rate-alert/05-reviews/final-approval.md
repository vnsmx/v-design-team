# Executive Review: FX Rate Alert App ("Tukar"), G5 Final approval

> Owner: CMO. Saved as `projects/fx-rate-alert/05-reviews/final-approval.md` · Gate: **G5 Final approval** · Date: 2026-12-21
> Reviewer: ☐ Head of Digital · ☑ CMO (`cmo` agent), judged cold, read-only in Figma.
> No brand guidelines, budget, market data or real customer data were supplied. My judgements are `[EXPERT]`; every impact is `[ASSUMPTION]`. **This decision is not final until the user signs it off (§11).**

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Design spec: §11 claims, §11.1 privacy, §12/12a, §13 Revision Log, §14 questions | v6 | 03-design/design-spec.md |
| Test report rounds 1–3 (§12.7); no real participants (`raw-data/` empty) | r1–r3 | 04-testing/test-report.md |
| Direction v3 §11; STATUS | 2026-12-21 | 01-direction.md, STATUS.md |
| Figma `fx-rate-alert-v6-G5`: Hero/01 49:4335, Hero/02 49:4363, Hero/03 49:4393; v4 screens 47:4150; Privacy v6 53:1906; Foundations 3:48 (screenshots read) | v6 | `03 UI Concepts` |

Earlier reviews read: g0-cmo (CMO-01…06, CS-01…04), g4-head-of-digital-01 (HOD-07…11, S-05/06), review-04 (G3).

## 2. Decision
**☐ Final approval · ☑ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**

| Level | Decision |
|---|---|
| **1. Design concept** | **Approved with conditions.** CMO-07 (one copy line, three places) before the deck is exported. Copy only, so no G3 re-open; the Design Manager confirms by screenshot. |
| **2. Showing it internally in the showcase deck** | **Approved with conditions:** CMO-07 done and CMO-11 deck guardrails met. Masked names with real area names are acceptable **for internal use only**. |
| **3. Launch readiness** | **Not approved. Not launch-ready.** Blocked by A8 data permission, CMO-06 competitor check, name/trademark clearance, legal review (privacy, shop names, claims), A9 data, real SC1 sessions, engineering sizing (§7, §11). |

## 3. Reasoning
1. **The brand holds together and is recognisably "Tukar".** Kopi brown and saffron on cream (3:48) are clearly apart from bank red/blue and crypto neon. Numbers are the hero. The tone is calm and plain ("Confirm with the shop before you go.", "At night it waits."), with no exclamation marks or urgency. Each hero frame has one message, and the promise line leads Hero/01. CMO-01 and CMO-03 are met as a *working* brand [EXPERT].
2. **The claims discipline is strong, with one defensible-claim failure.** Concept label, source line, "Listed rate. Confirm…" and the not-affiliated line are on all three heroes. No word from the Never list appears. But "no shop pays to be listed or ranked" (Hero/02, Onboarding/02 27:189, About 17:230) promises something we cannot know. **Which shops are listed is decided by klmoneychanger.com**, and that site invites "marketing and advertising collaboration" [VERIFIED, addendum §4.1, S41]. We control the *order*, not the *listing*. If a journalist or a shop shows that any shop pays the source, our neutrality line becomes the story (CMO-07).
3. **Neutrality and the trust loop are designed the right way.** Ordering is by rate only, ties show as ties (Hero/02), and feedback "never changes how shops are ordered" (Feedback/02, Privacy 53:1906). The loop asks once, at least 2 h after the last Call/Directions, in the Inbox, silently, with an easy "rate was different" path. Trust is a co-equal KPI with event formulas (spec §12). CMO-05 is met **in design**. Whether people answer, and whether it feels like nagging (DA7, DA16), is unproven: there are no real participants [EXPERT].
4. **The privacy notice now matches what we collect, and it is written in our voice.** "We don't sell your data or share it with shops" and "You can ask for a copy at any time" are good brand promises. They are also commitments that need a business model and an operations process behind them before launch (CMO-12).
5. **Differentiation is still unverified (CMO-06 open).** The design itself makes no "only" or "first" claim. The deck must not add one. This is the main reason level 3 stays closed on the marketing side.

## 4. Lens check
| Lens | Rating | Comment |
|---|---|---|
| Brand and identity | ✅ Strong (working) | Distinct palette and calm voice. "Tukar" is a common BM word, so it is likely weak as a trademark [EXPERT]: clearance is needed before external use. |
| Value proposition and messaging | ✅ Strong | "Know the rate before you go." is understood in seconds. Hero/01 body explains the job in one line. |
| Segment fit | ⚠️ Concern | Fits PP3/PP1 (cash, counter). English-only UI; BM strings are an unreviewed draft (CS-01 partial). All `[ASSUMPTION]`. |
| Competitive differentiation | ⚠️ Concern | Not checked (CMO-06). Our advantage is shown as *what it does* (either side, your shops, plain words), which is correct for now. |
| Acquisition and conversion | ✅ Strong (design) | Value before the push ask; Inbox fallback; benefit-first Welcome. No real funnel data. |
| Retention and LTV | ✅ Strong (design) | Trip date and "Planning another trip?" make return honest; no streaks or fake urgency. |
| Trust and reputation | ⚠️ Concern | Excellent disclosures, one indefensible line (CMO-07). The tension between the promise and 24 h-old rates is a launch item (CMO-10). |
| Launch readiness | ❌ Blocker (launch only) | A8, CMO-06, legal, name. Showcase use is fine under CMO-11. |
| Marketing measurement | ✅ Strong (defined) | North star + trust guardrail + share/acquisition events. No baselines (correct for a new product); all `[ASSUMPTION]`. |
| ROI | n/a for showcase | Value is the demonstration. No business model or budget exists for a real product. |

## 5. Business and KPI check
| KPI (direction §11.5, spec §12) | Baseline | Target | Measurable as designed? | Label |
|---|---|---|---|---|
| North star: alerts acted on (24 h window, HOD-10) | None | TBD | Yes | [ASSUMPTION] |
| Trust: got_it ÷ (got_it + different) | None | TBD | Yes (events 16–17) | [ASSUMPTION] |
| Second trip within 6 months; d30 active alert | None | TBD | Yes (12-month event retention) | [ASSUMPTION] |
| Share-a-rate / acquisition mix | None | TBD | Event defined; no UI (Phase 2) | [ASSUMPTION] |
| Brand: store rating themes, NPS | None | TBD | After launch only | [ASSUMPTION] |

## 6. Evidence integrity check
- [x] Every commercial or digital claim is labelled
- [x] No market, analytics or customer data presented without a supplied source
- [x] Assumptions about impact are marked `[ASSUMPTION]`, not presented as fact
Notes: Clean. Test report states n = 0 throughout. Two cautions for the deck: simulated walkthroughs must never be shown as user feedback, and "36 scenarios / 0 real-tested" must be shown as it is.

## 7. CMO item status and required changes
| ID | Item | Status at G5 | Evidence |
|---|---|---|---|
| CMO-01 | Positioning, segment, one message per screen | **Met** | Direction §11.1; Welcome; heroes 49:4334 |
| CMO-02 | Claims and disclosure standard | **Met, except CMO-07**; notification exception approved (CMO-08) | Spec §11; all heroes; 47:4150 |
| CMO-03 | Working brand and tone | **Met as a working brand.** Name not cleared | 3:48 |
| CMO-04 | Neutrality rule | **Met in the product** (order by rate, ties shown). Public wording over-claims → CMO-07 | 49:4363, 27:189, 17:230 |
| CMO-05 | Trust loop + brand KPIs | **Met (design).** Unvalidated | 42:1874, 44:2703, spec §12 |
| CMO-06 | Competitor check | **Open. Needs the user** (allow `play.google.com` or share screenshots of `com.klmoneychanger`) | Addendum §6 |
| CS-01…04 | BM; trip mode; share; heroes | Partial · Done · Phase 2 · Done | Spec §13 |

| # | Type | Change | Owner | Due by |
|---|---|---|---|---|
| CMO-07 | Must-fix | Replace "No shop pays to be listed or ranked" on Hero/02 49:4363, Onboarding/02 27:189 and About 17:230 with: **"Shops are ordered by rate only, never by payment."** Hero/02 body becomes "…Ties show as ties. Shops are ordered by rate only, never by payment." Reason: the listing belongs to the source, which sells advertising (§3.2). | Design Manager → Designer | Before the deck is exported |
| CMO-11 | Must-fix (deck) | Deck guardrails: keep "Concept · sample rates captured 17 Dec 2026" on every product/hero slide; one visible line "No real participant data. Test findings are [EXPERT]/[SIMULATED]"; "Tukar is a working name, not cleared"; no "only / first / unlike other apps" claims (CMO-06); footer "Internal. Not for external distribution." | Design Manager | Before the deck is shown |
| CMO-08 | Should-fix | Spec §11 says the source is in the "notification body"; the v5 2-line notification no longer has it. I **approve the exception** (the source is on Alert detail and Inbox). Correct the §11 row to say so. | Designer | Before build |
| CMO-09 | Should-fix (external only) | Before any external use: remove area names ("Sample shop A/B/C" only), rename the hero layers that still carry real shop names (R3-a), and remove real shop names from product screens unless permission is given. Internal deck: not required. | Designer | Before any external use |
| CMO-10 | Should-fix (launch) | Promise vs freshness: "Know the rate before you go" must be supported by `rate.max_age_to_fire_h` (HOD-11). If A9 data only supports about 24 h, soften the promise and the hero copy. | HoD (value) → CMO (copy) | Before launch |
| CMO-12 | Suggestion (launch) | Legal and ops check on "We don't sell your data or share it with shops" and "copy of your data". Never publish per-shop accuracy from feedback totals without legal review and the abuse limits HoD raised (g4 §8). | User → Legal | Before launch |

## 8. Open questions for other teams
- **Legal:** A8 data reuse; shop names in a public app; trademark for "Tukar" (and backup "RateKaki"); PDPA consent vs notice for analytics; the CMO-12 commitments. Not legal advice.
- **Brand/creative:** none exists; validate name and identity with a brand owner if this goes real.

## 9. Strengths to keep
Promise line and calm voice; source + time + "confirm with the shop" on every rate; parser failure hides numbers instead of guessing; plain-sentence preview; trust loop that never changes the ordering; privacy written as plainly as the product; scrupulous evidence labels.

## 10. Disagreements with lower-level reviews
- **Head of Digital:** no disagreement on the decision. I agree that G4 approved a design, not a launch. I keep CMO-06 as must-fix where HoD had S-01 as should-fix (as at G0). I add CMO-10: HoD treats the 24 h fire age as a data question; for me it is also a brand-promise question.
- **Design Manager:** review-04 and spec §14 left "No shop pays…" for me. I **overrule keeping it** (CMO-07). Area names: OK internally (CMO-09 governs external use).

## 11. User sign-off and decisions
1. **Sign off this G5 decision** at all three levels: concept approved with conditions; internal deck approved with CMO-07 and CMO-11; launch not approved.
2. **CMO-06:** allow `play.google.com` or share screenshots of the KL Money Changer app, or accept that the deck makes no competitive claims.
3. **Name:** keep "Tukar" as a working name, or overrule it.
4. **Launch only (no decision needed for the showcase):** A8 data permission, business model (affects CMO-04 and CMO-12), real participants (5 PP3 + 3 PP1), legal review, budget and dates.

## 12. Next step
The Design Manager assigns CMO-07 (Designer) and checks it by screenshot. The Designer answers CMO-07…CMO-10 in the Revision Log. The Design Manager applies CMO-11 to the deck, records G5 as "Approved with conditions, pending user sign-off" in STATUS.md, and puts §11 to the user.
