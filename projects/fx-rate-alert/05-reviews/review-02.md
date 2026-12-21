# Design Manager Review: FX Rate Alert App ("Tukar"), Review 02

> Owner: Design Manager. Gate: **Foundations and wireframe checkpoint** (CLAUDE.md §6: foundations approved before hi-fi). Not G2; G2 follows pass 2.
> Date: 2026-12-21 · Reviewed by: design-manager agent (independent) + main session (final call)

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Design spec | v1, pass 1 draft | 03-design/design-spec.md |
| Foundations + component board | Figma version `fx-rate-alert-v1-foundations` | `03 UI Concepts` 3:48, 4:2 |
| IA and Flows 1, 4, 6 (Flows 2, 3, 5 via spec) | as above | `01 Flows & IA` 6:2, 8:2, 9:71, 10:61 |
| Wireframes: Onboarding, Rates, Create alert, Alert fires, Manage/Inbox/More, System states | as above | `02 Wireframes` 11:2, 12:2, 14:124, 16:2, 17:3, 18:23 |
Cross-checked: direction v3 §11, G0 must-fix tables, `02-research/sources/klmc-raw/compare-rates_n_USD.txt`.

## 2. Decision
**☐ Approved · ☒ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**
Foundations are approved for hi-fi use in pass 2, with the conditions in §9. Wireframes are approved as the base for hi-fi.

## 3. Reasoning
1. **Evidence integrity holds.** The spec says plainly that no participant data exists; decisions trace to [VERIFIED] capture/addendum items or carry [EXPERT]/[ASSUMPTION]. I spot-checked sample rows against the 17 Dec capture (Jalinan Duta Masjid India 4.1650/4.1900 3:00 PM; KL Remit Lot 10 4.1500/4.1950 12:17 PM): they match. Non-captured values are marked ILLUSTRATIVE on the frames.
2. **The core risks from research are designed for.** Side is chosen first in customer words with "lower/higher is better" (Alert/01, side toggle 4:50); direction is ↓/↑ + words with a "getting worse" hint and an "already there today" branch; the plain-sentence preview spells out the engine rules (15:91). This directly serves SC1 and objective 1.
3. **State coverage meets §11.6 at wireframe level.** All five row states, all five system states, empty/loading/few-shops, push denied (Inbox fallback) and alert delayed are drawn, and Flow 6 puts the bad-data decision on the server. SC3 is on track.
4. **Foundations are sound and on the CMO's direction.** I recomputed every token pair with the WCAG formula and all stated ratios are correct (text ≥ 5.55:1; border/strong 3.89:1 on canvas, 3.54:1 on sunken). Kopi/saffron on cream is warm and clearly not bank red/blue or crypto neon; numbers are the hero; tone is calm, with no "!".
5. **Why not unconditional:** the state vocabulary is inconsistent across components, wireframes and the About legend; there is no focus state; the alert-lifecycle variants don't match the IA; and the push-timing decision isn't reflected in the IA. Each is fixable in pass 2 and must be fixed before hi-fi spreads it.

## 4. Success-criteria check
| Criterion | Status | Evidence |
|---|---|---|
| SC1 side/direction | Partially (expert only) | Alert/01–04 strong; the notification and alert detail revert to shop-side wording ("They sell USD", 16:5, 16:17) → DM-06 |
| SC2 shop · side · updated · source on every rate | Met (wireframe) | Rate row 5:62, Rates/02, notification body, alert detail |
| SC3 bad data never fires, visibly flagged | Met (wireframe) | 13:2, 18:23, Flow 6; Flow 6 text conflicts with the parser frame → DM-05 |
| SC4 WCAG 2.2 AA | Partially | Contrast and targets OK; focus state missing (DM-03); glyph reuse weakens 1.4.1 (DM-01) |
| SC5 / SC6 | For CMO (G5) / HoD (G4) | Claims standard applied (spec §11); KPIs/events are pass 2 (HOD-06) |

## 5. Evidence integrity check
- [x] Every finding is labelled · [x] No real-user claims · [x] Simulated/assumed items not used as validation · [x] Sources cited and checkable
Notes: some product copy makes operational promises that are still [ASSUMPTION] and need tagging in the spec (DM-10). Ties are common in the real data: several USD outlets list "We Sell" 4.1900 on 17 Dec [VERIFIED, capture], so the tie rule (Q5) is a real case, not an edge case.

## 6. Assumptions challenged
| Claim | Challenge | Action |
|---|---|---|
| "Every state is glyph + word" (spec §9) | ★ means three things: Best in My shops, Hit your number (16:17) and In My shops (12:219). Fresh is "● Updated 2 h ago" on the component, "✓ Fresh" on the wireframes and in About | DM-01 |
| "Parser failure hides numbers" (§3 X) | Flow 6 says the banner is "Rates may be wrong", which is option Y's wording | DM-05 |
| "Alerts still run on our server" / "Our team has been told" / "removed after 90 days" | These depend on engineering and S-02 owners who don't exist yet | DM-10 |
| Pass 1 says no new components beyond the 10 | Wireframes already use a selectable row, text field, bottom sheet, skeleton row and a "New" badge | Approve gaps (Q1); add the last two as variants |

## 7. Required changes (Designer, pass 2, before G2)
| # | Type | Change | Owner |
|---|---|---|---|
| DM-01 | Must-fix | **One state vocabulary and glyph map.** Add a table to spec §8.4: state → word → glyph → token → screen-reader text. Apply it to the Badge and Rate row variants, all wireframes and the About legend (17:230). Unify Fresh/"Updated", No data/"No current rate", Unavailable/"Not listed now", and source-unreachable "May be out of date" vs Stale. Give each meaning its own glyph: ★ only for Best; use different glyphs for Hit and My-shops membership. | Designer |
| DM-02 | Must-fix | **Alert lifecycle aligned.** Rename the List item variants from Active/Fired/Paused to Watching/Hit/Held/Ended, to match the IA and 17:6; the current "Paused" variant shows Held copy. If the user-initiated Pause in Flow 5 stays, add a distinct Paused state (word + glyph) and draw it; otherwise remove Pause from Flow 5. | Designer |
| DM-03 | Must-fix | **Focus state.** Add a focus token (≥ 3:1 against adjacent colours, e.g. 2 px brand/primary + 2 px offset) and Focus variants for Button, toggles, Chip, Rate row (if tappable), List item, Tab bar and banner actions. Note in the spec that the sticky tab bar and toasts must not hide focused items (WCAG 2.4.7, 2.4.11). | Designer |
| DM-04 | Must-fix | **Push option B everywhere.** IA 6:2 still shows push pre-permission in the onboarding row: move it under Create alert → Save (first alert). Rename the `Onboarding/03` frames (e.g. `Permission/01 – Default/Denied`). Make Flow 1 edge labels match the buttons ("Get started", "Continue"). Remove "quiet hours" from IA Settings: it is not in MVP §11.7 and not drawn. | Designer |
| DM-05 | Must-fix | **Parser failure consistent with X.** Flow 6 node text = the frame's ("We can't read rates right now", numbers hidden, alerts paused). Define "Last read 9:00 AM" (time of the last successful read) and when numbers come back (on the first fully valid read). | Designer |
| DM-06 | Must-fix | **Customer wording on alert surfaces** (direction §4). Lead the notification (16:5, 11:46 example) and the Alert/05 headline with the customer side, e.g. "You can buy USD for RM 4.1800 at Jalinan Duta · Masjid India", and keep the shop's "We Sell" only as the secondary line. Make the 16:5 and 11:46 notification copy match. | Designer |
| DM-07 | Must-fix | **Tie rule (Q5) specified and drawn.** Both shops get the badge "Best in My shops · tied", with screen-reader text "tied with 1 other shop". Equality is judged at the displayed 4 decimal places, among eligible (fresh) rows only. Notification on a tie: "2 of your shops sell USD for RM 4.1900", with both listed in detail. Update Rates/02 (12:60), which shows two unlabelled Best badges. | Designer |
| DM-08 | Should-fix | **Precision rule.** Rates show 4 decimals; targets are entered as "RM 4.18". State in the spec that the target is stored as 4.1800, show it as "RM 4.1800" in the preview and alert detail, and set input validation (max decimals, plausible range, error copy). | Designer |
| DM-09 | Should-fix | **Non-text contrast and states.** Disabled Secondary looks almost like default Secondary (4:12): make it distinct. Unselected segments rely on a 1.10:1 fill against canvas: add a border/strong track outline (1.4.11). Document that brand/accent #E9A23B (2.03:1 on canvas) is a fill behind ink only, never text, icon or a sole boundary. | Designer |
| DM-10 | Should-fix | **Claims hygiene (§11.2).** Rates/01 (12:5) caption must read exactly "Concept · sample rates captured 17 Dec 2026". Tag operational copy as [ASSUMPTION] in spec §11 (server keeps running offline; "our team has been told" pending the S-02 owner; 90-day deletion pending HOD-05/legal). Real shop phone numbers and names stay out of hero and deck frames (CMO G0 §6c); mask or mark them as sample. | Designer |
| DM-11 | Should-fix | **Sample-data hygiene on components.** "JalinanDuta"/"TajMuhabath" → "Jalinan Duta"/"Taj Muhabath". The Fresh variant says "2 h ago" for 3:00 PM against a 4:00 PM "now" (should be 1 h). Label the 16 Dec stale date ILLUSTRATIVE. | Designer |
| DM-12 | Should-fix | **Feedback sheet (16:78).** Radio rows with no submit are ambiguous. Make each answer a one-tap button (which matches the "one tap" annotation) and keep Skip. | Designer |
| DM-13 | Should-fix | **Text resize and BM.** In pass 2, check the Rate row, side toggle (its subtitle already fills 159 of 163 px) and tab bar at 200% text and with BM-length strings (1.4.4, CS-01). | Designer |
| DM-14 | Suggestion | Add a Loading variant (skeleton) to Rate row and a "New" variant to Badge, rather than one-off drawings. | Designer |

## 8. Strengths to keep
Side-first create flow with consequence copy; the plain-sentence preview with engine rules in view; the "already there today" choice; real-data sample rows with ILLUSTRATIVE marking; the honest empty and few-shops states; the Inbox as the push fallback; calm, specific system banners; the About "No shop pays to be listed or ranked"; a component set kept deliberately small.

## 9. Conditions
- DM-01 to DM-07 are closed in Figma and the spec **before any hi-fi screen is built on the affected components** (Badge, Rate row, List item, toggles), and in all cases before G2. The Tester checks them at G2.
- Gaps approved for hi-fi: **selectable row** (`Type=Checkbox|Radio`, `State=Off|On|Disabled|Focus`), **text field** (with error and helper states), **bottom sheet**, and a **drawn icon set** (one glyph per meaning from DM-01, each with an accessible name or marked decorative). Dark mode stays out of MVP.
- Answers to the Designer's questions:
  1. **Foundations and gaps:** approved with the conditions above.
  2. **Push timing:** option B is the default; option A is the variant in the Tester's ready-to-run A/B plan only (real traffic is a user decision, D8). The plan's primary metric should be **first alert created and push granted per install**, not opt-in rate alone, because asking earlier can also affect activation.
  3. **Parser failure:** **X (hide numbers)** is confirmed. A possibly wrong number is the trust failure we design against; Y is rejected. Source unreachable keeps showing last good values as out of date, because those values were read correctly. Fix the wording per DM-05.
  4. **"Rate was different":** stays private and is used for data-quality checks only. No public marker, and reports never change ordering (neutrality, §11.3). Any future public use is a CMO decision.
  5. **Ties:** both shops get the badge with a "tied" label, under the rules in DM-07.

## 10. Escalations
- **To the user:** none now. Running the push A/B for real needs real traffic (D8).
- **To the Head of Digital (G4):** (a) option X only protects users if failures are *detected*: a silent mis-parse (columns swapped, unit change) would pass "most rows parse?". Ask engineering for sanity checks (We Buy < We Sell, change against the previous read within a bound, unit unchanged) feeding the parser-failure state, linked to S-02. (b) Confirm that "alerts still run on the server while offline" is the intended architecture.
- **To the CMO (G5):** (a) whether real shop names and phone numbers may appear in the showcase deck; I recommend masked or sample. (b) The palette's brand fit (DA10) is [ASSUMPTION] until the preference test.

## 11. Next step
The main session records this decision in STATUS.md and assigns DM-01 to DM-14 to the Designer for pass 2 (hi-fi, prototype, HOD-06 events), together with the open CMO-02/05 and HOD-03 items. Then G2 (light), with a Figma version saved as `fx-rate-alert-v2-G2`.
