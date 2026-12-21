# Design Manager Review: FX Rate Alert App ("Tukar"), Review 04

> Gate: **G3 Design review** · Date: 2026-12-21 · Reviewed by: design-manager agent (independent) + main session (final call)
> **No Tester round 3 was run on v4.** The re-check of the iteration-2 fixes below (UT-05, UT-27, UT-33 in full; UT-24, UT-28–32, UT-09 sampled) was done by this reviewer at G3 and is **[EXPERT]**, not a Tester re-check and not user evidence.

## 1. What was reviewed
| Deliverable | Version | Location |
|---|---|---|
| Design spec (Revision Log §13, questions §14) | v4, "Submitted for review (G3)" | 03-design/design-spec.md |
| Test plan, test report rounds 1–2 | v1; round 2 = expert re-check of v3 | 04-testing/test-plan.md, test-report.md |
| Hi-fi v4 section; v3 section; Rate row v2 | Figma `fx-rate-alert-v4-G3` | `03 UI Concepts` 47:4150, 42:1358, 24:174 |
| Note 44:2703; a11y board 44:2680; hero frames 32:2194 | as above | `03 UI Concepts` |
| Prototype (all 74 reactions read), V11c 44:3888, V12 44:3895, V14 44:4102, V07sx 48:6376, V11e 48:6432 | as above | `04 Prototype` |
Cross-checked: direction v3 §3, §11; review-02/03; G0 reviews; `02-research/sources/klmc-raw/compare-rates_n_USD.txt`.

## 2. Decision
**☐ Approved · ☒ Approved with conditions · ☐ Revise · ☐ Rejected (rethink)**
The product design passes G3 as an **expert-reviewed design concept**. It goes to G4 only after the pre-G4 conditions in §9 are closed. Nothing here is user-validated.

## 3. Reasoning
1. **No Critical or High issue is unanswered.** All 7 round-1 Highs were resolved at the Tester's round 2. The one residual High (UT-05) is now fixed: note 44:2703, spec §4/§12 event 16, DA17, the V11c stand-in and the Inbox copy ("We ask once, at least 2 h after you call") all state the same rule. It is never asked on the return from the phone or maps app, only on an open ≥ 2 h later, or as an Inbox item from the 2 h mark. In the prototype, Call/Directions → V11c → "2 h later: open Tukar again" → V12 at 2:15 PM, after an 11:05 AM call. Three edge cases in the rule are still undefined (DM-16), but none of them brings back the round-1 failure.
2. **SC1–SC3 are met at expert level, and the core risks from the research are designed out.** Side is chosen first with no default. The preview sentence is in the customer's words on both branches. Back keeps the answers. Every rate row carries shop, side, time and source. No Best badge appears on unconfirmed values, and parser failure hides the numbers. I checked the sample data against the capture: the UT-30 correction is right (Econsave Balakong We Buy 4.1650; Bukit Bintang 4.1500).
3. **The iteration-2 fixes hold on my spot-check [EXPERT].** UT-27: the title and "Set alert" are now on separate rows, with no overlap (47:4151 metadata), apart from one bounds issue (DM-18). UT-33: Close on V05s/V06s/V07s → V07sx; Keep editing/header → V07s; Leave → V03. All three are wired and show the I-sell summary. UT-28, UT-29, UT-31 and UT-32 copy is as logged. UT-24: the chevron is on every v4 row.
4. **Evidence honesty is exemplary.** The spec, the test report and every frame say "no real participant data". The 2 h, 24 h and 6 h values, the BM strings and the 90-day retention are tagged [ASSUMPTION]. Non-captured values are marked ILLUSTRATIVE.
5. **Why it is conditional:** the **marketing hero frames (32:2195/2228/2339) are still v2.** Hero/03 "Alerts in plain words" shows the shop-side sentence "Tell me when any of my 3 shops **sells** USD…", which UT-03 (High) removed from the product. It also shows a pre-filled end date "14 Feb 2027 (optional) · Change" (UT-11) and "Once per crossing" jargon (UT-22). Hero/02 still has the "Alert" button (UT-19). These are the deck and store visuals the CMO will judge at G5, so they must match the approved design (DM-15). The a11y board was also not updated for v4 (DM-17).

## 4. Success-criteria check
| Criterion | Status | Evidence |
|---|---|---|
| SC1 side/direction without confusion | **Met (expert only)**; real ≥ 80% task success still needed before launch | 42:1359 no default; 42:1446 / 47:4346 customer-side sentence; Back wired both branches; DA1/DA18/DA19 open |
| SC2 shop · side · updated · source on every rate/alert | **Met** | 47:4151 rows, 42:1741 notification, 47:4260 Inbox, alert detail 44:3895 |
| SC3 bad data never fires, visibly flagged | **Met (spec + scenario prototypes)** | Flow 6, §8.4a, S01–S03 (47:4170/4191/4212), Set alert disabled with reason, event 12 guardrail. Detection of silent mis-parses is engineering (carried to G4) |
| SC4 WCAG 2.2 AA | **Partially (design level met; AT and build checks pending)** | Tokens ≥ 4.5:1 text / ≥ 3:1 non-text (recomputed at review-02, unchanged); targets ≥ 44 px; word + glyph everywhere; focus variants. Board 44:2680 is stale for v4 (DM-17); SC-31–33 need a build |
| SC5 / SC6 | For CMO (G5) / HoD (G4) | Claims §11 applied; event plan §12 covers HOD-06/CMO-05 |

## 5. Evidence integrity check
- [x] Every finding is labelled · [x] No real-user claims without raw data (`raw-data/` empty, stated everywhere) · [x] Simulated/assumed items not used as validation · [x] Sources cited and checkable (USD capture spot-checked)
Notes: SC1 is "met" only in the [EXPERT] sense. Nobody may present the G3 pass as usability evidence, in the deck or at G4/G5. The Tester's report should record my v4 re-check, labelled "DM spot-check at G3 [EXPERT]" (DM-22).

## 6. Assumptions challenged
| Claim | Challenge | Action |
|---|---|---|
| "2 h after the Call/Directions tap" | Which tap, if the user taps both (the likely Call-then-Directions sequence)? Does the Inbox item push? Is an answer a week later still meaningful for the trust KPI? | DM-16 |
| "Full-width 44 px currency trigger" (UT-27) | Frame 47:4156 is 228 px wide; the chevron sits at x 228–248, outside its own trigger | DM-18 |
| Rate row chevron "Opens shop details" | The chevron now promises a screen that exists only as a wireframe (12:219) and is not wired | DM-20 |
| Feedback/01 footer "We use it only to check rate quality" | It promises a process, the same problem softened in UT-28 | DM-19 |

## 7. Required changes
| # | Type | Change | Owner | Due by |
|---|---|---|---|---|
| DM-15 | Must-fix | Rebuild hero frames 32:2195, 32:2228 and 32:2339 from v4 screens: customer-side sentence, "None set · Add trip date", plain "How it fires", "Set alert", Back on steps, 2-line notification (UT-20). Keep the concept label, disclosure, not-affiliated line and masked names. Move the v2 heroes to `99 Archive`. | Designer | Before G4 |
| DM-16 | Must-fix | Close the UT-05 rule: (a) the 2 h clock starts at the **last** Call/Directions tap for that hit; (b) the Inbox item is silent, with no push; (c) the question expires after a set time [ASSUMPTION value] and is then removed and logged; (d) 2 h and the expiry are server-side settings. Update 44:2703, spec §4, §12 event 16 (`expired`) and DA17. | Designer | Before G4 |
| DM-17 | Should-fix | Update a11y board 44:2680 for v4: Rates header focus order (currency trigger → Set alert), Rate row role=button and hint, Edit-mode header announced as "Edit alert, US dollar" (no step count), Inbox question item. | Designer | Before G4 |
| DM-18 | Should-fix | Currency trigger bounds include the chevron (hug or fill 358) on 47:4151/4170/4191/4212. Fix stale layer names, which double as accessible names (UT-19 convention): 44:4107 "3 h after Call", 48:6472 "Button/Save alert" (shows "Save changes"). | Designer | Before G4 |
| DM-19 | Should-fix | Feedback/01 footer: use wording that promises no process (e.g. "Your answer is private. It helps us spot rates that may be out of date. It never changes how shops are ordered."). Add it to the G5 claims check. | Designer | Before G4 |
| DM-20 | Must-fix (test readiness) | Before **any real participant session**: UT-18 expanded list, GAP-09 Held detail, GAP-10 pick-a-shop sheet, hi-fi Shop detail (UT-24 remainder, SC-27), with each one wired. GAP-08 and SC-11 may stay deferred (P3). | Designer | Before real sessions (not a G4 blocker) |
| DM-21 | Suggestion | Prototype fidelity: Keep editing returns to the step the user closed from (both branches), not always the preview. In Edit mode, Close asks "Discard changes?" once anything has changed. | Designer | With DM-20 |
| DM-22 | Should-fix | Add a v4 status row to test-report §12: UT-05, 24, 27–33 and UT-09/GAP-05 marked "DM spot-check at G3 [EXPERT]". Expert re-check of DM-15–19 once fixed (light, screenshots). | Tester | Before G4 |

## 8. Strengths to keep
Side-first create flow with no default and consequence copy. Customer-side preview sentence. "Best now in your N shops" with a computed better/worse hint. One state vocabulary with ★ only for Best. Parser failure hides numbers. Honest tie handling. Trust loop with an answer-specific confirmation and no promised check. Clean archive discipline (v2/v3 kept in `99 Archive`). A Revision Log in which every ID is answered and deferrals have reasons.

## 9. Conditions
- **Pre-G4 (blocking G4 submission):** DM-15 and DM-16 closed, DM-17–19 and DM-22 done or explicitly deferred with a reason. Then save the Figma version `fx-rate-alert-v5-G4`. The main session checks closure; no new G3 is needed unless the product screens change.
- **Pre-real-sessions:** DM-20 (and DM-21 if SC-18/SC-21 are scripted).
- **Answers to the Designer's §14 questions:**
  1. **2 h threshold:** yes. It stays [ASSUMPTION] (DA17), becomes a server-side setting together with the expiry (DM-16), and goes to the HoD at G4 as a configuration item.
  2. **Edit mode:** the preview-level frame is enough for G3. Steps 1–3 only change the header, so one annotated example plus the a11y note (DM-17) is enough. Draw full Edit steps only if a real session scripts SC-21 editing.
  3. **Deferrals:** confirmed, with the condition in DM-20. UT-18, GAP-09, GAP-10 and the hi-fi Shop detail come before real sessions. GAP-08 and SC-11 stay at P3.
  4. **Shop names:** this stays a CMO decision at G5. My recommendation stands: masked in all deck and promo assets, labelled sample data in product screens.

## 10. Escalations
- **To the user:** no G3 decision is needed. Recruiting real participants (5 PP3 + 3 PP1, plus AT users) is still the only way to turn SC1 and SC4 from expert-level into evidence. A8 (data permission) remains a launch blocker.
- **To the Head of Digital (G4):** the 2 h rule and question expiry as server settings; parser sanity checks for silent mis-parses (review-02 §10a); S-01 and S-02 were due "before G4" and are still open; HOD-05 privacy notice is a draft needing legal review; HOD-06 event plan (§12) for review; A9 leaves the 24 h and 6 h values unvalidated.
- **To the CMO (G5):** the rebuilt hero frames (DM-15); a claims check of the feedback copy (UT-28, DM-19); shop names; CMO-06 competitor check before any differentiation copy; DA10 palette fit is [ASSUMPTION].

## 11. Next step
Main session records G3 as **Approved with conditions** in STATUS.md, assigns DM-15–DM-21 to the Designer and DM-22 to the Tester, and checks that the pre-G4 conditions are closed. Then it saves `fx-rate-alert-v5-G4` and sends the work to the Head of Digital (G4).

## Update 2026-12-21: pre-G4 conditions (main session, Design Manager)
- The Designer reports DM-15 to DM-19 Fixed in spec v5 (Figma `fx-rate-alert-v5-G4`). DM-20 and DM-21 are deferred, as G3 allowed.
- **DM-22 light check, by the Design Manager instead of the Tester** (to save time; [EXPERT]): a screenshot of the hero section 49:4334 confirms the v5 heroes use the customer-side preview ("Tell me when I can buy USD for RM 4.1800 or less at any of my 3 shops."), masked shop names, the concept label and the claims line. DM-15 is closed. DM-16 to DM-19 are accepted on the Designer's Revision Log and not re-checked visually.
- Designer questions: 48 h expiry stays an [ASSUMPTION] server setting for G4. "No shop pays to be listed or ranked" is a neutrality statement (CMO-04); it goes to the CMO at G5. Real area names in masked shop names go to the CMO at G5.
- **G4 may open.**
