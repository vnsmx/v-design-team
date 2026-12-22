# Design Direction: Green mobile plans web page

> Owner: Design Manager. Version: **v1.3** · Date: 2026-12-22 (v1.3 records the concept choice, v1.1 added the user's visual style direction, v1.2 their colour palette)
> G0 executive alignment is deferred: the user has kept the executives on hold.

## 1. Brief summary (manager's reading)
Green sells three consumer postpaid plans in Malaysia. All three have unlimited data and calls, so only sharelines (3 / 4 / 5, **included in the price**) and device offers separate them. The page should help a household find its size, see one honest price and start. Maxis appears to have a near-identical range `[ASSUMPTION]`, so the included lines are Green's main argument.

## 2. Design objectives
1. Visitors can say what separates the three plans within seconds.
2. Visitors pick a plan by number of lines first, devices second.
3. Visitors see the real monthly cost and terms before they commit.
4. Visitors understand why to choose Green: several lines for one price.

## 3. Success criteria
Targets are starting points `[EXPERT]`, to be confirmed with the user before testing.
| # | Criterion | How it is measured | Gate |
|---|---|---|---|
| SC1 | People can state both plan differences unaided | Usability test: at least 4 of 5 | G3 |
| SC2 | People know sharelines are included and how many lines they get in total | Usability test: at least 4 of 5 | G3 |
| SC3 | People state the correct monthly cost and tax status | Usability test: at least 4 of 5 | G3 |
| SC4 | Given a household, people pick the plan that fits | Usability test: at least 4 of 5 | G3 |
| SC5 | WCAG 2.2 AA, with no information carried by colour alone | Accessibility check | G2, G3 |
| SC6 | Every "Must" recommendation (R1–R10, R15) is answered in the design | Traceability table | G2 |

## 4. Principles for this project
- **Lines first.** Household size is the way in.
- **One honest price.** Same figure at every step, terms beside it.
- **Say shared things once.** Unlimited data and calls do not belong in the comparison.
- **Green is a name, not an eco claim.**
- **Minimalist, Apple-style approach (user direction).** Generous white space, large clear type, one idea per section, neutral surfaces, a restrained palette, few borders and boxes. This means the approach only: no Apple logos, product images, fonts, icons or copied layouts.
- **Colour palette.** From the user: teal green #266975, sage #CDE0C9, mist #E0ECDE, and navy **#02457A as the highlight for things that need more visibility**. Suggested by the manager, for the user to confirm: deep green #163F46, fern #4F8068, leaf #8DB596, dew #F3F8F2. Navy is used sparingly so it keeps its effect.
- **No pink.** The user rejected #FFB8D1; its paler tints go too.

## 5. Key assumptions to challenge
| # | Assumption | Status |
|---|---|---|
| A1, A2 | Malaysia, RM per month, consumer postpaid | Confirmed by the user |
| A3 | Price-based names help people choose | Doubtful; add descriptions |
| A4 | Three side by side is the right comparison | Wide screens only; stack on phones |
| A5 | People will complete the purchase online | Unknown; test |
| A6 | Total lines = 1 main + sharelines (4 / 5 / 6) | Follows the example the user accepted; confirm wording before launch |
| A7 | The page ends by handing over to sign-up; sign-up itself is out of scope | `[ASSUMPTION]`, user to confirm |

## 6. Research
Research is approved: see `05-reviews/review-01.md`.

## 7. Constraints & non-negotiables
- WCAG 2.2 AA. Mobile-first, plus desktop.
- No design system supplied: the Designer proposes minimal foundations. The manager approves them before the final high-fidelity design.
- **Never invent facts.** Unknowns appear as visible placeholders in square brackets, e.g. `[Contract length: TBC]`: tax status, contract, exit cost, unlimited limits, 5G, roaming, network, coverage, device models and prices, shareline allowances.
- No fake testimonials, ratings, statistics, awards or "most popular" labels.
- No competitor names, comparisons or savings claims on the page. The research facts are unchecked.
- No leaves or eco cues. The look must not resemble Maxis's branding.

## 8. Task assignments
| Phase | Agent | Deliverable | Status |
|---|---|---|---|
| Research | ux-researcher | 02-research/ | Approved |
| Design, stage 1 | ui-ux-designer | Flow and IA, wireframes, proposed foundations, two page concepts on mobile and desktop, design-spec | Delivered (v3) |
| Design, stage 2 | ui-ux-designer | Concept B in full, all states, clickable prototype on mobile and desktop | Assigned |
| Testing | ui-ux-tester | — | On hold by user instruction |

## 9. Decisions requiring user approval
- **Decided by the user, 2026-12-22: Concept B ("How many lines?") goes forward to prototype.** Concept A stays viewable: keep its full pages, states and rationale panel on `03 UI Concepts`, labelled as the alternative. Do not archive, delete or overwrite it.
- **Decided by the Design Manager, 2026-12-22:** the v3 foundations and components are approved for the prototype. Reasons: they use the user's palette, text pairs meet 4.5:1, and no design system was supplied. The four suggested greens stay open to change by the user.
- A7 page scope; tax status; contract and device facts

## 10. Risks
- Much of the required content is unknown, so placeholders could hide layout problems.
- If "included" turns out to have conditions, the main message changes.
