# Design Manager Review: FX Rate Alert App, Review 03

> Gate: **G2 Ready to test** · Date: 2026-12-21 · Reviewed by: main session (Design Manager). G2 is a light manager gate; the independent design-manager agent reviewed the foundations at review-02 and will review the full design at G3.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Design spec | v2, "Ready for testing (G2)" | 03-design/design-spec.md |
| Hi-fi screens (23), hero frames (3) | Figma `fx-rate-alert-v2-G2` | `03 UI Concepts` nodes 27-149, 32-2194 |
| Prototype: "Main journey", "System states" | Figma `fx-rate-alert-v2-G2` | `04 Prototype` (start 33-1279, 33-1647) |

## 2. Decision
**☑ Proceed to testing**

## 3. Reasoning
1. Every review-02 must-fix (DM-01 to DM-07) is answered as Fixed in the Revision Log. A visual check of section 27-149 shows one state vocabulary, customer-side wording first ("You can buy USD for RM 4.1800"), the tie badge "Best in My shops · tied", and source plus time on each rate.
2. The main journey and the §11.6 system states exist in hi-fi and as clickable flows, which is what the Tester needs.
3. Claims standard (§11.2) is visible: "Listed rate. Confirm with the shop before you go.", the not-affiliated line, and "Concept · sample rates captured 17 Dec 2026" on hero frames. Non-captured values are labelled ILLUSTRATIVE.
4. Known gaps are disclosed, not hidden: shop detail, target warnings, delayed alert, "rate was different" input, empty/loading, Settings and About remain wireframe-only. The Tester should treat these as wireframe-level in scenarios.

## 4. Answers to the Designer's questions
1. Create-alert order **Side → Shops → Target** is confirmed. The target step needs the shops to show the current best and warn when the number is already met. The direction listed the fields, not an order.
2. The focus-ring colour and the 12 px Semi Bold badge style are approved as foundation additions.
3. "Open now" as text only is fine; it carries no colour-only meaning.
4. Real shop names: the Designer already uses "Sample shop A/B/C" on hero frames. Product screens keep real names as labelled sample data, as the CMO allowed at G0. Final call at G5.

## 5. Next step
Tester: test plan, full scenario inventory, scenario prototypes on `05 Test Scenarios`, expert review and simulated walkthroughs, A/B design (push timing A vs B), test report with UT-IDs.
