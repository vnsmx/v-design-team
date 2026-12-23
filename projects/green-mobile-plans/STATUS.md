# Status: Green mobile plans web page

**Current phase:** Test flows built; waiting for facts, people and approvals before sessions
**Current design version:** green-mobile-plans-v4-prototype (test copies: green-mobile-plans-v4-test-flows)
**Last updated:** 2026-12-23

## Gates
| Gate | Status | Date | Review file |
|---|---|---|---|
| G0 Executive alignment (HoD, CMO) | Deferred: user asked for research first | 2026-12-22 | |
| G1 Research | Approved with conditions, by the user; no independent review | 2026-12-22 | 05-reviews/review-01.md |
| G2 Ready to test | Proceed, with conditions DM-04 to DM-06 | 2026-12-22 | 05-reviews/review-02.md |
| G3 Design review | Not started | | |
| G4 Digital review (Head of Digital) | Not started | | |
| G5 Final (CMO + user) | Not started | | |

## Active assignments
| Agent | Task | Deliverable | Status |
|---|---|---|---|
| ux-researcher | Research RQ1–RQ7 | 02-research/research-report.md | Done |
| ui-ux-designer | Design, stage 2: Concept B prototype | 03-design/design-spec.md + Figma | v4 delivered |
| ui-ux-tester | Build seven round-one flows on Figma page 05 | Figma + 04-testing/test-plan.md | v1.1 delivered |
| All other roles | On hold by user instruction | | On hold |

## Open issues
| ID | Severity | Owner | Status |
|---|---|---|---|
| RS-01: no source page could be opened, so there are no `[VERIFIED]` findings and the 5-competitor criterion is not met | High | User (network access or page captures), then ux-researcher | Accepted as a known gap at G1; check before launch |
| RS-02: plan contents. Sharelines, data, calls and device offers supplied 2026-12-22; sharelines confirmed as included; limits, contract, tax and device details still missing | High | User | Partly resolved |
| RS-03: research report refers to insights I13–I16 but they are missing from its insights table | Low | ux-researcher | Open; researcher is not active |
| DM-03: headline "One plan. 4 to 6 lines." beside "From RM139" could suggest RM139 covers 6 lines; it covers 4 | Medium | ui-ux-designer | Fixed in v3: "4 lines. RM139 a month." |
| DM-04: prototype played in Figma's viewer | Medium | User | Mobile: passed, reported by the user 2026-12-23. Desktop: not yet played; not used in round one |
| DM-05: how to handle TBC facts in sessions. Tester recommends real tax and contract facts, else show TBC and explain it | Medium | User | Open |
| DM-06: compare Concepts A and B in round one? Tester recommends B only | Medium | User | Closed: user agreed B only |
| G-01 to G-12: design gaps listed in test-plan.md section 4. None blocks round one unless the hands-on check finds G-12 (bottom bar) covering something | Low to medium | ui-ux-designer, not yet assigned | Open |
| G-13: the words explaining "main line" and "sharelines" disappear once a number is chosen | Low | ui-ux-designer, after sessions | Watch in Task 2 |

## Waiting on user
- Play the seven test copies on the test phone (checklist in test-plan.md section 11)
- Service tax and contract facts, or agree to show TBC and explain it (DM-05)
- Who recruits, moderates and takes notes; budget and thank-you payment. Recruiting and spending need separate approval
- Legal or privacy check of consent, storage and deletion, before recruiting
- Try the prototype on mobile and desktop
- Confirm the four suggested greens: #163F46, #4F8068, #8DB596, #F3F8F2
- Remaining plan details: limits on "unlimited", 5G, roaming, contract length, device list and prices
- Do the prices include service tax?
- Is matching Maxis's reported 139 / 169 / 199 price points deliberate, and why should people choose Green?
- Which network Green uses; whether it is a new operator or a sub-brand
- Whether "Green" is an environmental promise; whether a trademark check was done
- Whether the page includes sign-up, ID checks and number transfer
- Whether real participants can be recruited

## Log
| Date | Event |
|---|---|
| 2026-12-22 | Brief received. Project set up. Research assigned; other roles on hold. |
| 2026-12-22 | User confirmed: Malaysia, consumer postpaid, RM per month. |
| 2026-12-22 | Research report v1 submitted. All facts are search-only; no pages could be opened. |
| 2026-12-22 | User supplied plan contents. Researcher asked to update the report to v2. |
| 2026-12-22 | Research report v2 and 10-minute summary submitted. Still search-only. |
| 2026-12-22 | User approved the research and confirmed sharelines are included. Direction v1 written, Figma file created, Designer started. |
| 2026-12-22 | Designer delivered stage 1: flow, wireframes, proposed foundations, concepts A and B. Previews in 03-design/previews/. Not tested. |
| 2026-12-22 | User rejected pink #FFB8D1 and asked for a minimalist, Apple-style approach. Designer restyling both concepts. |
| 2026-12-22 | User asked for design rationale to be shown in Figma, not a repo file. Team instructions updated; Designer adding rationale panels to v2. |
| 2026-12-22 | Designer delivered v2: no pink, minimalist style, rationale panels in Figma. Manager checked the full pages and panels. Not tested with users. |
| 2026-12-22 | User supplied a colour palette with #02457A as the highlight, and asked for more green shades. Designer updating both concepts to v3. |
| 2026-12-22 | Designer delivered v3: user palette, navy highlight, four suggested greens, corrected headline. Manager checked the full pages and foundations. Not tested with users. |
| 2026-12-22 | User chose Concept B for prototyping and asked for Concept A to stay viewable. Manager approved the v3 foundations. Designer assigned stage 2. |
| 2026-12-22 | Designer delivered v4: clickable Concept B prototype, mobile and desktop. Manager confirmed Concept A's full pages are pixel-identical to v3. Manager accepted two behaviours for testing: a new number resets the plan to the lowest price, and a plan with too few lines cannot continue. |
| 2026-12-22 | User asked for test planning to start. G2: proceed to testing with conditions (review-02.md). Planning only: no recruiting, spending or sessions. |
| 2026-12-22 | Tester delivered test plan v1. Manager read it in full and accepted it for the user's decision. Nothing tested; no participants recruited. |
| 2026-12-23 | User agreed the test plan: 8 people, Concept B only, English. No approval yet to recruit, spend or run sessions. Line totals (A6), tax and contract facts still unanswered. |
| 2026-12-23 | User reported the phone check passed. Tester assigned to build the seven round-one flows on page 05. |
| 2026-12-23 | Tester delivered seven test flows on page 05. Manager read the Task 2 flow's links, viewed the page and moderator note, and confirmed Concept A's full pages and the prototype's mobile start screen are pixel-identical to before. Flows not yet played; no sessions run. |
| 2026-12-23 | Manager built test-workbook.xlsx from test plan v1.1 at the user's request: checklist, tasks, blank score sheets, issues, results and scenarios. No scores entered. |
| 2026-12-23 | Manager built a 15-slide project deck for the Head of Digital at the user's request (06-presentation/green-project-deck.pptx). Competitor facts are search-only and marked as unchecked. This is not a G4 review; no results are claimed. |
| 2026-12-23 | User confirmed line totals (A6): Green 139, 169 and 199 give 4, 5 and 6 lines, counting the main line. Deck, workbook checklist and records updated. |
