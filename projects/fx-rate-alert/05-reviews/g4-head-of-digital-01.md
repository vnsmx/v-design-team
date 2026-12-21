# Executive Review: FX Rate Alert App ("Tukar"), G4 Digital review

> Owner: Head of Digital. Saved as `projects/fx-rate-alert/05-reviews/g4-head-of-digital-01.md`
> Gate: **G4 Digital review** · Date: 2026-12-21 · Reviewer: ☑ Head of Digital (`head-of-digital` agent) · ☐ CMO (`cmo` agent)
> Judged cold, as if this were a real product (D1), while respecting that it is a showcase run. No engineering, analytics, legal or traffic input exists, so every feasibility, effort and parameter judgement below is `[EXPERT]` or `[ASSUMPTION]`. No effort estimate is given, because none can be honestly made.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Design spec (§4 flows, §5 IA, §6.4–6.5, §11 claims, §12 events, §13 Revision Log, §14 questions) | v5, "Submitted for G4" | 03-design/design-spec.md |
| Test plan (§8 A/B push timing) · test report (rounds 1–2) | v1 · r1 + r2 | 04-testing/ |
| Direction v3 §11 · brief incl. D1–D10 · STATUS | 2026-12-21 | 01-direction.md, 00-brief.md, STATUS.md |
| Figma `fx-rate-alert-v5-G4`: heroes 49:4334; Preview I sell 47:4346; Parser failure 47:4191; Privacy 32:1625 (screenshots read) | v5 | `03 UI Concepts` |

Earlier reviews read: g0-head-of-digital (HOD-01…06, S-01…04), g0-cmo, review-04 (G3, approved with conditions, plus the pre-G4 update).

## 2. Decision
**☐ Approved · ☑ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**

**The design is approved to go to the CMO at G5 as a design concept.** Before G5, HOD-07 and HOD-08 must be closed. They are small spec and copy changes, not redesigns, so no new G3 is needed. HOD-09 and HOD-10 are due before build starts. **This is not "launch-ready".** Sections 7 and 11 list what still blocks a real launch. Nothing in this approval may be presented as user, traffic or engineering validation.

## 3. Reasoning
1. **Every G0 must-fix was answered, and the answers hold up in the frames.** Provider independence and the launch gate are in direction §11.4. The KPI framework is in §11.5 and has been turned into event formulas (spec §12). All row and system states are drawn: Parser failure 47:4191 hides the numbers, pauses alerts and says why. The MVP cut is respected (4 tabs, no account, no location, no charts). Push pre-permission, the Inbox fallback and the privacy draft are in place. Item-by-item status is in §5a.
2. **It is buildable as an MVP on the front end, but most of the work and risk is on the server.** The app side is small: about 23 hi-fi screens, one component set and standard OS hand-offs for Call and Maps [EXPERT]. The hidden work is behind it: a scraper and parser behind Cloudflare, a rates cache, an alert engine (crossing, re-arm, cooldown, opening hours parsed from free text, ties), a per-hit feedback scheduler (2 h / 48 h), push, the Inbox, and deletion for an anonymous device [EXPERT]. The design does not add complexity beyond what the MVP needs, but engineering must size it (§8).
3. **It is measurable: 23 events, one per funnel step, with KPI formulas and an honest A/B plan.** The A/B plan is labelled as not run, uses `[ASSUMPTION]` baselines and a shown sample-size calculation, and has a "do not run below ~50 installs/day" rule. Two gaps would weaken the numbers we most care about. The north-star attribution window is a single session, and the 0-bad-data guardrail is logged by the same engine it is meant to police (HOD-09, HOD-10).
4. **Privacy has a real gap between what we collect and what we tell people.** Privacy 32:1625 lists alerts, the device ID, the push token and feedback answers "used only to check rate quality". The §12 plan also collects screen views, `install_id`-keyed behaviour, target rates, `entry_side` and A/B assignment. The test plan itself says A/B needs "privacy notice covering experiment assignment". Under PDPA the notice must match the processing [EXPERT, not legal advice] (HOD-07).
5. **The four server settings are acceptable as placeholders, but not in their current form.** The 2 h feedback delay, 48 h expiry, 24 h freshness and 6 h cooldown are reasonable starting values [EXPERT]. However, the UI states three of them as fixed text: Alert/04 47:4346 says "at least 6 h later" and "Fresh rate (under 24 h)", and the Inbox says "at least 2 h after you call". If these become server settings, the copy must come from the same config, or one server change makes the UI wrong (HOD-08). The 24 h value is the weakest of the four for firing alerts (§4, Performance).

## 4. Lens check
| Lens | Rating | Comment |
|---|---|---|
| Strategy and roadmap fit | ⚠️ Concern | Fits the G0 framing: a concept for cash exchangers in the Klang Valley. Still no business model, owner or roadmap (brief §3 *TBC*). The CMO owns this at G5. |
| Omnichannel consistency | ✅ Strong | App → push → Inbox → phone/maps → counter is coherent. Call to confirm plus the trust loop covers the counter gap (S-03 done). No web or contact centre to match. |
| Digital KPIs and funnel | ⚠️ Concern | Fully defined (§12 formulas, direction §11.5). No baselines or targets: correct for a new product, all `[ASSUMPTION]`. Brief §6 still reads *TBC* rather than pointing to §11.5. Attribution: HOD-10. |
| Technical feasibility and integration | ⚠️ Concern | Front end is low-risk. Back end has open unknowns: Cloudflare, poll rate, hours parsing, push provider, silent mis-parse detection (carried from G3). Needs engineering. |
| Delivery effort and MVP | ✅ Strong (design) | The MVP cut is held. Deferrals have reasons (DM-20/21, GAP-08…10, SC-11). DM-20 is needed before real sessions, not build. Not estimated. |
| Analytics and experimentation | ⚠️ Concern | Plan is good and honest (test-plan §8). Needs a config/variant property on firing events and an independent guardrail audit (HOD-08, HOD-09). |
| Personalisation and customer data | ✅ Strong | Only user-set preferences (side, shops, target, trip date). No inferred profiling, no location, no PII in events. |
| Performance and reliability | ⚠️ Concern | Offline, source down, parser failure, push denied and Held are drawn. "Alert delayed" is wireframe only (16:46). **24 h freshness for firing** means an alert can fire on a rate listed yesterday: weak for an "act now" product. Split display-stale from max-age-to-fire, and set both from A9 data [EXPERT]. |
| Security, privacy and compliance | ❌ Blocker for G5 (copy), and for launch (legal) | Notice does not cover analytics or experiments (HOD-07). "Draft for review": legal review pending. 90-day retention is `[ASSUMPTION]`. Delete my data must cascade to analytics and push records. WCAG 2.2 AA is met at design level; AT checks need a build. Data-use permission (A8) is open. |
| Scalability and running cost | ⚠️ Concern | One source, one city. Parser owner and monitoring (S-02) are recorded as a risk but no owner is named. Analytics vendor cost is unknown. |

## 5. Business and KPI check
| Goal or KPI (direction §11.5) | Baseline | Target | Measurable as designed? | Label |
|---|---|---|---|---|
| North star: alerts acted on (Call/Directions after alert) | None | TBD | Yes (events 14–15); window too narrow (HOD-10) | [ASSUMPTION] |
| Trust: got_it ÷ (got_it + different) | None | TBD | Yes (16–17); expiry rate also logged | [ASSUMPTION] |
| Activation: first alert in first session | None | TBD | Yes (1, 8) | [ASSUMPTION] |
| Push grant; A/B primary (alert + push within 7 d) | None; planning p₀ 20% | MDE 5 pp | Yes, with real traffic only (D8) | [ASSUMPTION] |
| Guardrail: 0 alerts on non-fresh/placeholder/unavailable | None | 0 | Self-reported by the engine; needs an audit (HOD-09) | [EXPERT] |
| Opt-out; retention d30; second trip in 6 months | None | TBD | Yes (18–20) | [ASSUMPTION] |
| SC1 task success ≥ 80% first try | None | ≥ 80% | Only in real sessions (5–8; none recruited) | [ASSUMPTION] |

### 5a. G0 item status
| ID | Status at G4 | Evidence |
|---|---|---|
| HOD-01 provider independence, launch gate | **Met (design).** The launch gate itself is open (A8) | Direction §11.4; source named on every row; About 17:230 |
| HOD-02 KPI framework | **Met** | Direction §11.5; spec §12 KPI formulas |
| HOD-03 system states, engine rules | **Met.** "Delayed" is wireframe only | 47:4170/4191/4212, 47:4233, Flow 6, 47:4346 rules |
| HOD-04 MVP and phasing | **Met** | Direction §11.7; IA §5 |
| HOD-05 push, identity, privacy | **Partly met.** Pre-permission, Inbox, anonymous and no-location are done. The notice is incomplete (HOD-07); legal review is open | 30:599, 47:4260, 32:1625 |
| HOD-06 event plan, A/B as plan | **Met**, with refinements HOD-08…10 | Spec §12; test-plan §8 |
| S-01 competitor app check | **Open** (needs the user; same as CMO-06) | Carried to G5 |
| S-02 parser owner, monitoring | **Recorded, not resolved** (no owner) | Direction §10; event 21 |
| S-03 trust loop · S-04 digest | Done · backlog | Flow 4; 42:1874 |

## 6. Evidence integrity check
- [x] Every commercial or digital claim is labelled
- [x] No market, analytics or customer data presented without a supplied source
- [x] Assumptions about impact are marked `[ASSUMPTION]`, not presented as fact
Notes: Clean throughout; `raw-data/` is empty and every document says so. One gap in the record: review-04 DM-22 asked for a v4 row in test-report §12 marked "DM spot-check at G3 [EXPERT]". The report still ends at round 2, and DM-16 to DM-19 were accepted on the Revision Log without a visual re-check. That is acceptable, but it must be recorded (S-05).

## 7. Required changes
| # | Type | Change | Owner | Due by |
|---|---|---|---|---|
| HOD-07 | Must-fix | **Privacy notice matches processing.** Add to Privacy 32:1625 and spec §11: product analytics (usage events keyed to a random ID, no name/phone/location), experiment assignment, the retention for each, and that Delete my data also removes event, push and feedback records. Replace "used only to check rate quality" with purpose statements that are true for each data type. Mark the analytics consent/opt-out model as an open legal question. Keep "Draft for review". | Design Manager → Designer | Before G5 |
| HOD-08 | Must-fix | **One config table for engine and feedback settings.** In spec §12 (or a new §12a), list each setting with value, unit, owner and `[ASSUMPTION]` tag: freshness 24 h, cooldown 6 h, feedback delay 2 h, expiry 48 h, My-shops cap 5, retention 90 d. State that the copy on 47:4346, the Inbox question item and row badges is rendered from this config. Add the active values (`config_version`) to `alert_fired` and `feedback_prompt_shown`. | Design Manager → Designer | Before G5 |
| HOD-09 | Should-fix | **Auditable data guardrail.** Add `provider_id`, `source_snapshot_id` and `rate_age_min` to `alert_fired`, and define a daily reconciliation of fired alerts against stored raw snapshots. This makes "0 bad-data alerts" checkable independently of the engine, and supports HOD-01(b). | Designer (spec) · engineering (build) | Before build |
| HOD-10 | Should-fix | **North-star attribution.** Count Call/Directions per `alert_ref` within a set window after `alert_fired` (e.g. 24 h [ASSUMPTION]), across sessions, not only in the same session. Report it both per alert fired and per alert opened. | Design Manager → Designer | Before build |
| HOD-11 | Should-fix | **Split freshness.** Separate "stale for display" from "max age to fire an alert" in the config. Treat 24 h as the display placeholder only, and set the fire age from A9 data before launch. | Design Manager (spec) · engineering/data (value) | Spec before build; value before launch |
| S-05 | Should-fix | Add the DM-22 record to test-report §12: v4/v5 items marked "DM spot-check [EXPERT]", with DM-16 to DM-19 marked "accepted on Revision Log, not re-checked". | Tester | Before G5 |
| S-06 | Suggestion | Draw "Alert delayed" in hi-fi, and the Inbox-only delivery note, with DM-20. | Designer | Before real sessions |

**Server settings verdict:** all four are **accepted as `[ASSUMPTION]` placeholders for G5 and for build**, provided HOD-08 is done. For launch: 2 h and 48 h are tuned from `feedback_prompt_expired` and response rates. 6 h is a sensible start. 24 h must be replaced by values measured from A9 (HOD-11).

## 8. Open questions for other teams
- **Engineering:** Does Cloudflare challenge server polling, and what poll rate is defensible? Which push provider (APNs/FCM direct or a service)? How are free-text opening hours and unit changes parsed? How are silent mis-parses detected? How is a per-hit feedback timer stored? How is deletion done for an anonymous `install_id`? Is remote config used for copy values? Effort and team size: not estimated here.
- **Data/analytics:** Which analytics vendor, and at what cost and data residency? Real update frequency per operator (A9; blocked by D10).
- **Legal:** Is reusing the source's rates permitted (A8)? PDPA: does analytics on a random device ID need consent or only notice? Retention periods. Not legal advice.
- **Security:** Push token storage; abuse limits on alert creation and on feedback submissions (a "rate was different" flood could be used to discredit shops).

## 9. Strengths to keep
Server-only reads with the source named on every row. Parser failure hides numbers instead of guessing. Firing rules stated in plain words before saving. An Inbox fallback, so push-off users still get value. No PII and no location in events. An A/B plan that knows when not to run. Disciplined MVP cut, with every deferral reasoned.

## 10. Disagreements with lower-level reviews
None with review-04's decision. One addition: G3 checked the privacy screen for usability and claims, not against the event plan. That mismatch is a digital-delivery issue and is raised here (HOD-07).

## 11. Escalations to the user
1. **A8 data permission:** still the launch blocker. "Approved at G4" means approved as a design, not cleared to launch.
2. **A9 measurement (D10):** without it, freshness and fire age stay `[ASSUMPTION]`.
3. **Real participants (D8):** SC1 ≥ 80% is unproven. DM-20 is needed first.
4. No budget, release date, engineering capacity or analytics-vendor spend has been given. All are needed before build.
5. A named post-launch owner for the parser and rates service (S-02).

## 12. Next step
The Design Manager assigns HOD-07 and HOD-08 (Designer) and S-05 (Tester). The Designer answers them in the Revision Log. The main session checks closure (copy and spec only, no new G3), saves Figma `fx-rate-alert-v6-G5`, then sends to the CMO for G5. HOD-09 to HOD-11 and §8 go to build planning. Launch needs A8 + A9 + real SC1 sessions + legal review + engineering sizing.
