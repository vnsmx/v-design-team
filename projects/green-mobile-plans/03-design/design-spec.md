# Design Specification: Green mobile plans web page

> Owner: UI/UX Designer
> Version: v2 · Date: 2026-12-22 · Status: Design stage 1, concepts ready for a decision
> Figma file: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF · Version saved: `green-mobile-plans-v2-restyle`

> **The design rationale is in Figma, not here.** Read the `Rationale/…` panel beside each design. This file is the record of links, checks and revisions.
>
> **No real participant data yet.** Nothing has been tested with users.

## 1. Rationale panels in Figma
| Design | Design frame | Rationale panel | Updated in |
|---|---|---|---|
| Concept A, all states | [desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-602) · [mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-828) | [Concept A](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1752) | v2 |
| Concept B, all states | [desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1338) · [mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1596) | [Concept B](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1804) | v2 |
| Foundations and components | [foundations](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1661) · [components](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-2) | [Foundations](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1705) | v2 |
| Wireframes A | [desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1645) · [mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1754) | [Wireframes A](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1536) | v2 |
| Wireframes B | [desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1880) · [mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1979) | [Wireframes B](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1781) | v2 |
| Purchase flow | [flow](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2079) | [Purchase flow](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2153) | v2 |
| Page structure | [structure](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2123) | [Page structure](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2180) | v2 |

Concept comparison and recommendation: [Start here: Concept A or B](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1843)

## 2. Research → design index
"Partly" means that facts are missing unless the row says otherwise.

| Item | Where in Figma | Status |
|---|---|---|
| R1 Lines first, unlimited once | [Plan card](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-490), [Unlimited](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-1051) | Met |
| R2 Name never the only description | [Plan card](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-490), [Plan row](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-881) | Met |
| R3 Price and tax together | All price blocks | Partly: tax status and total with tax |
| R4 Contract, exit cost, upfront payment before the action | Plan cards, B's match, above B's plan list | Partly: values |
| R5 Limits beside "unlimited" | [Unlimited](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-1051) | Partly: limits |
| R6 Reason to choose Green | Top of both concepts, cost per line lower down | Met |
| R7 No eco cues | All | Met |
| R8 No pre-selected extras | [Purchase flow](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2079) | Met on this page |
| R9 Not by colour alone | [A selected](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-948), [Number button](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-45) | Met |
| R10 No "most popular" | [Concept B](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1338) | Met |
| R11 Stacked on phones | A [mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-828), B [mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1596) | Met |
| R12 Three plans in the same order | A [desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-602), B [desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1338) | Met |
| R13 Switching help near the action | Link beside the plans, [Questions](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-1053) | Partly: answers |
| R14 Two languages | [Header](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-927), [Footer](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-928) | Partly: Bahasa Malaysia copy not written |
| R15 Sharelines "included", and what each gets | Plan cards, B's match | Partly: what each shareline gets |
| R16 Same phone on each plan, honest single-line message | [Devices](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-1052), [A selected](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-948), [B, 1 line](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1697) | Partly: device facts |

## 3. Decision status
| Decision | Chosen by | Date |
|---|---|---|
| Concept A or B | Not decided | |
| Foundations and components | Not approved yet | |
| Page ends at "Continue to sign-up" (A7) | Not confirmed | |

## 4. User flows
| Flow | Steps | Figma link | Entry points | Exit / success state |
|---|---|---|---|---|
| Purchase | Arrive → understand → lines → cost → device → select | [Flow](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2079) | Ad, search, direct link | "Continue to sign-up" |

## 5. Information architecture
Header → Main offer → Unlimited → Plans → Devices → Questions → Footer. In Concept B, the line question and match sit directly under the main offer. Details: [Page structure](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-2123).

## 6. Wireframes & UI concepts
| Screen | State | Figma link |
|---|---|---|
| Wireframes A | Before a choice | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1754) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1645) |
| Wireframes B | 5 lines selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1979) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=16-1880) |
| Concept A, full page | Before a choice | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-828) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-602) |
| Concept A, plans | Green 169 selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1077) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-948) |
| Concept B, full page | 5 lines selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1596) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1338) |
| Concept B, top of page | Before a choice | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1735) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1637) |
| Concept B, chooser | 1 line selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1804) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1697) |
| Concept B, chooser | 3 lines selected, one unused | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1875) |

The mobile summary bar stays at the bottom of the screen after a choice. The frames show it at the end of the section so that it covers nothing. Loading, error and long-content states are planned for stage 2.

**Earlier versions:** page `99 Archive`, frames starting `v1/`. They are standalone copies and keep their original look.

## 7. Prototype
Not started. Out of scope for stage 1.

## 8. Design system usage
- **Library used:** none. The brief names none, and the available Maxis libraries were left out so the page does not resemble Maxis.
- **Foundations** ([board](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1661)): 15 colour variables (2 for wireframes only), 12 spacing, 4 radius, 10 text styles in Figtree. A further 6 annotation styles are only for rationale panels.
- **Components** ([board](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-2)): SIM line, Button, Quiet link, Placeholder, Line number button, FAQ item, Plan card, Plan row, Header, Footer, Mobile summary bar and three page sections.
- **Status:** all proposed. They need manager approval.

| Colour | Hex | Use |
|---|---|---|
| Deep brand green | #004D43 | Buttons, main line, selection, focus |
| Light brand tint | #D5E8E4 | Sharelines, second-level buttons, matched row |
| White | #FFFFFF | Pages, cards |
| Quiet grey | #F5F5F5 | Soft panels, quiet sections, footer |
| Near-black | #171918 | Main text |
| Muted grey | #5B6260 | Supporting text |
| Control grey | #78807D | Outlines on number buttons and unused lines |
| Hairline | #DFE2E1 | Decorative dividers |
| Placeholder amber | #7A5200 | Unknown facts only; not part of the final page |

The two disabled-state greys are #E8EAEA and #6A716F.

## 9. Accessibility notes
Ratios are calculated with the WCAG formula. Minimums: 4.5:1 for normal text, 3:1 for large text and control outlines.

| Pair | Ratio |
|---|---|
| Near-black on white / quiet grey / tint | 17.7 / 16.2 / 13.9 |
| Muted text on white / quiet grey / tint | 6.2 / 5.7 / 4.9 |
| Brand green on white / quiet grey / tint | 9.8 / 9.0 / 7.7 |
| White on brand green | 9.8 |
| Placeholder amber on white / quiet grey / tint | 6.9 / 6.3 / 5.4 |
| Control outline on white | 4.1 |
| Disabled text on disabled surface | 4.1 (exempt; not used on these pages) |

- **Light tint:** only 1.3 against white, so it never carries meaning by itself. Sharelines have a green outline. Second-level buttons have a dark green label.
- **Lines without colour:** solid, outlined, or dashed and empty, always with the count in text.
- **Selection:** a tick every time. Plans also say "Selected" or "Your match".
- **Targets:** buttons 50 px tall, number buttons 64 px (52 px on mobile), quiet links 46 px, header links 44 px, footer links 36 px.
- **Focus:** a green ring separated from the control by a white gap.
- **Smallest text:** 14 px.
- **For build:** the number buttons are one radio group. Announce the match without moving focus. Line icons are decorative. The summary bar must not cover the focused item.
- **Focus order:** header, main offer, plan choice or line question, match, then the remaining sections from top to bottom.
- **Not checked:** screen readers, 200% zoom and reflow, Bahasa Malaysia text length.

## 10. Assumptions to test
| # | Assumption | Linked screen | Suggested test |
|---|---|---|---|
| DA1 | People start from the number of lines, not price or phone | [B, before a choice](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1735) | Compare A and B with the same household tasks |
| DA2 | People count themselves when asked how many lines they need | [B, before a choice](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1735) | Give a household and see which number they pick |
| DA3 | Total lines = 1 main line + sharelines (A6) | All | Confirm with the business, then test understanding |
| DA4 | "Shareline" is explained clearly and accurately | [A mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-828) | Ask people to explain it in their own words |
| DA5 | "The lowest price that covers 5 lines" feels helpful, not pushy | [B mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1596) | Ask why this plan was shown |
| DA6 | Cost per line is not mistaken for an extra charge | [A selected](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-948) | Ask for the total monthly bill |
| DA7 | Device buyers find what they need in B | [Devices](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-1052) | Give a device-first task |
| DA8 | A dashed outline reads as an unused line | [B, 3 lines](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1875) | Ask what the icons mean |
| DA9 | The look does not suggest an eco promise or Maxis | [Foundations](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1661) | First-impression survey |
| DA10 | "One plan. 4 to 6 lines." is understood as three plans of different sizes | [A mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-828) | Ask what RM139 buys |
| DA11 | People moving provider notice the link to Questions | [A selected](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-948) | Ask them to find how to keep their number |

## 11. Revision Log
| Iteration | Source | Issue | Response | What changed / reason | Figma link | Ready for re-check |
|---|---|---|---|---|---|---|
| v2 | USR-01 | Remove #FFB8D1 and its tints | Fixed | Pink removed from the variables, components, boards and every current page and state. Replaced by white, light grey and brand green. Contrast recalculated. It remains only in the v1 archive | [Foundations](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1661) | Yes |
| v2 | USR-02 | Minimalist, Apple-style approach | Fixed | One large headline per section, one typeface, white space in place of boxes, soft panels, white hero instead of the solid green block, shorter cards, quiet links. "Before you move" merged into Questions, so wireframes, flow and structure were updated too | [A](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-602) · [B](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1338) | Yes |
| v2 | USR-03 | Show the rationale in Figma | Fixed | Seven rationale panels and one comparison panel. Rationale removed from this file | [Comparison](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=15-1843) | Yes |
| v2 | DM-01 | B lacks the main offer before a choice | Fixed | B opens with the same headline, size and price as A | [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1637) · [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=14-1735) | Yes |
| v2 | DM-02 | Placeholders dominate | Fixed | Yellow boxes replaced by small amber text in brackets with TBC. Related facts grouped, none removed. Tax stays beside the price; contract, exit cost and upfront payment stay before the main action | [Placeholder](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=13-36) | Yes |

## 12. Open questions for the Design Manager
**For the user to decide**
1. Which concept goes forward, A or B?
2. Does the page end at "Continue to sign-up"?

**Facts the business must supply**

3. Do prices include service tax?
4. What are the contract length, exit cost and upfront payment?
5. What does each shareline get, and what are the limits on speed, hotspot and fair usage?
6. Which devices are offered, at what price on each plan, and with what contract?
7. What should a household with more than 6 lines be offered?
8. What are the network, coverage, number transfer, ID and support details?
9. What is the first bill made of, and can people change plan later?
10. What are the logo and the company, licence and registration details?

**For the manager**

11. Are the proposed foundations and components approved?
12. The research report cites insights I13 to I16, but its insights table stops at I12. Should the researcher restore the missing rows?
