# Design Specification: Green mobile plans web page

> Owner: UI/UX Designer
> Version: v1 · Date: 2026-12-22 · Status: Design stage 1, concepts ready for a decision
> Figma file: https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF · Version saved: `green-mobile-plans-v1-concepts`
>
> **No real participant data yet.** Design choices below rest on the user's plan facts **[GIVEN]** and professional judgement `[EXPERT]`. Nothing has been tested.

## 1. Design summary
Two concepts for one page that sells Green 139, 169 and 199. Both lead with the number of lines, say sharelines are included, state unlimited data and calls once, and bring in devices second. They differ in how people choose:

- **Concept A, Side by side:** compare three plan cards.
- **Concept B, How many lines?:** answer 1 to 6 and get one plan, with the reason.

**Recommendation: Concept B**, which also keeps all three plans on the page. See section 3.

| Direction objective | How the design answers it |
|---|---|
| 1. Say what separates the plans | Every plan shows line icons, a line count and a device sentence. Shared benefits are kept out of the comparison |
| 2. Lines first, devices second | Lines are the largest text in A and the opening question in B |
| 3. Real cost before committing | Tax, contract, exit cost and upfront payment sit above the main action in A's cards and B's result. All are TBC |
| 4. Why choose Green | Included lines lead the page. Cost per line is shown with its condition, "when all 5 are in use" |

## 2. Research → design traceability
| Item | Design decision | Where in Figma | Status | Evidence |
|---|---|---|---|---|
| R1 | Lines first, then price and devices. Household size on each A card. Unlimited stated once per page | [Plan card](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=4-566), [Same on every plan](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=5-540) | Met | **[GIVEN]**, `[EXPERT]` I3 |
| R2 | Name, line count and price are separate pieces of text | [Plan card](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=4-566), [Plan row](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=4-921) | Met | `[EXPERT]` I6 |
| R3 | Price and tax status always appear together, with the same figure throughout | All price blocks | Partly: tax status and the total with tax are TBC | `[ASSUMPTION]` I7, I8 |
| R4 | Contract, exit cost and upfront payment sit above the action | A cards, B result | Partly: values TBC. B's compact rows rely on the result panel for terms | `[ASSUMPTION]` I9 |
| R5 | Limits sit beside the unlimited claim | [Same on every plan](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=5-540) | Partly: limits TBC | `[EXPERT]` O6 |
| R6 | Included lines lead both concepts. Cost per line supports them | [A desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-761), [B desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1668) | Met for A; in B the cost per line appears only when every line is used | **[GIVEN]**, calculated |
| R7 | No leaves, nature images or eco wording | All frames | Met | `[EXPERT]` I11 |
| R8 | No paid extras on the page, so nothing is pre-selected | All frames | Met. Sign-up must follow the same rule | `[EXPERT]` |
| R9 | Selection uses a tick, words or shape, and an outline as well as colour | [A selected](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1227), [Number button](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=3-39) | Met | `[EXPERT]`, WCAG 2.2 |
| R10 | No "most popular". B gives a checkable reason: "The lowest price that covers 5 lines" | [B desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1668) | Met | **[GIVEN]** plan facts |
| R11 | Phones use stacked summaries, with no table | [A mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1057), [B mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1973) | Met | `[ASSUMPTION]` I10 |
| R12 | Desktop shows all three plans in the same order. Shareline is explained at the top and in Questions | [A desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-761) | Met | `[ASSUMPTION]` I10 |
| R13 | Number transfer, coverage, ID and support follow the plans | [Before you move](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=5-541) | Partly: answers TBC | `[EXPERT]` P4, P6 |
| R14 | Language switch, and privacy notice links in both languages | [Header](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=4-945), [Footer](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=4-1002) | Partly: Bahasa Malaysia copy not written | `[ASSUMPTION]` S32 |
| R15 | "Included in the price" beside each shareline count on A's cards and B's result | A cards, B result | Partly: what each shareline gets is TBC | **[GIVEN]**, included |
| R16 | One phone shown on all three plans. Single-line buyers are told Green 139 is the lowest plan and there is no one-line plan | [Devices](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=5-542), [B, 1 line](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2089) | Partly: device facts TBC | **[GIVEN]**, `[EXPERT]` |

## 3. Concept options
| | A: Side by side | B: How many lines? |
|---|---|---|
| How people choose | Compare three cards, then select one | Answer one question, then check one plan |
| Strengths | Everything visible without interaction. Best for seeing the price steps and devices. Familiar, and simpler to build | Starts from the household, not our plan list. Shows one plan at a time, which suits phones. Handles single-line buyers and unused lines openly |
| Weaknesses | People must match their household to a plan themselves. Three long cards on a phone. More unknown facts repeated | Needs one tap before a specific plan appears. Device-led buyers start with a question that is not theirs. Chooser rules to build and maintain |
| Main risk | People look at price first and miss the lines | People take the match as a sales push, or miss the other plans |
| Best fit | People who already know plans | People organising several lines |

**Recommendation: B** `[EXPERT]`. Research suggests the first question is likely to be "how many lines do I need?" (RQ2, O1), and B asks exactly that. It limits its own main weakness by keeping all three plans on the page and linking to better device offers.

**When to pick A instead:** if device buyers turn out to be the main audience, or build time is tight. With only three plans, A may prove just as clear, so the first test should compare both.

Sections 3 and 5 to 8 of the page are the same in both concepts, on purpose. This keeps the decision about how people choose.

## 4. User flows
| Flow | Steps | Figma | Entry | End |
|---|---|---|---|---|
| Purchase | Arrive → understand the offer → how many lines → check cost → want a device → select → continue | [Purchase flow](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2637) | Ad, search or direct link | "Continue to sign-up", carrying plan, lines and price |

Side paths cover single-line buyers, more than 6 lines, switching worries, devices and changing the plan. Ending at sign-up is `[ASSUMPTION]` A7.

**Chooser rules in B:** 1 to 4 lines → Green 139. 5 → Green 169. 6 → Green 199. More than 6 → [TBC].

## 5. Information architecture
[Page structure table](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2704): Header → Hero (A) or Line chooser (B) → Same on every plan → Plans → Before you move → Devices → Questions → Footer.

## 6. Wireframes & UI concepts
| Screen | State | Figma |
|---|---|---|
| Wireframes A | Structure | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2172) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2307) |
| Wireframes B | 5 lines selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2422) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2537) |
| Concept A, full page | Default | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1057) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-761) |
| Concept A, choose | Green 169 selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1361) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1227) |
| Concept B, full page | 5 lines selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1973) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1668) |
| Concept B, choose | Default | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2137) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2021) |
| Concept B, choose | 1 line selected | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2211) · [Desktop](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2089) |
| Concept B, choose | 3 lines, one unused | [Mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2287) |

On phones, a summary bar appears after selection and stays at the bottom of the screen. The frames show it at the end of the section, so that it hides nothing.

Error, loading and long-content states are planned for stage 2.

## 7. Prototype
Not started. It is out of scope for stage 1.

## 8. Design system usage
- **Library used:** none. The brief names none. Maxis libraries are available in this Figma organisation, and I left them out because the page must not resemble Maxis.
- **Status:** all foundations and components are **proposed and need manager approval**.
- **Foundations:** [board](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2030). 18 colour variables (2 for wireframes only), 9 spacing and 3 radius variables, 10 text styles. Fonts are Funnel Display and Figtree, both already in Figma.
- **Components:** [board](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=3-2). SIM line, Button, Line number button, Placeholder, Term row, FAQ item, Plan card, Plan row, Header, Footer, Mobile summary bar, and four page sections.
- **Look:** deep blue-green for actions, and pink for sharelines. One SIM icon stands for one phone line. That it does not resemble Maxis is my judgement `[EXPERT]`; it has not been checked against Maxis's current brand guide.

## 9. Accessibility notes
Contrast ratios are calculated with the WCAG formula. Minimums are 4.5:1 for normal text, and 3:1 for large text and controls.

| Pair | Ratio | Use |
|---|---|---|
| Default text on white / tint / pink | 16.7 / 14.8 / 10.3 | Main text |
| Muted text on white / tint | 7.2 / 6.4 | Supporting text |
| White on brand | 9.8 | Buttons, chooser, footer |
| Muted text on brand | 7.3 | Chooser note, footer links |
| Brand on pink / tint | 6.1 / 8.7 | Selected number, match label |
| Placeholder text on its background | 8.4 | Unknown facts |
| Control outline on white / tint | 4.1 / 3.6 | Card outlines |
| Placeholder outline on white / tint | 4.9 / 4.4 | Unknown facts |
| Focus ring on white / tint | 7.4 / 6.6 | Blue ring. On brand surfaces the ring is white, 9.8 |
| Disabled text | 3.8 | Exempt; not used on these pages |

- **Targets:** main buttons are 54 px tall, number buttons 72 × 80 px on desktop and 53 × 72 px on mobile, header links 46 px, question rows at least 56 px. Footer links are 32 px tall. All exceed 24 px.
- **Selection:** a tick and an outline in every case, plus "Selected" or "Your match" on plans.
- **Text:** 14 px is the smallest size.
- **For build:** the number buttons are one radio group. Announce the matching plan when the number changes, without moving focus. Line icons are decorative because the count is always in text. The summary bar must not cover the focused item.
- **Focus order:** header, question, result, plans, then the remaining sections from top to bottom.
- **Not checked:** screen readers, 200% zoom and reflow, and Bahasa Malaysia text length. These need a prototype or build.

## 10. Assumptions to test
| # | Assumption | Linked screen | Suggested test |
|---|---|---|---|
| DA1 | People start from the number of lines, not price or phone | [B default](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2137) | Compare A and B with the same household tasks |
| DA2 | "Count everyone who needs a number, including you" gives the right total | [B default](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2137) | Give people a household and see which number they pick |
| DA3 | Total lines = 1 main line + sharelines (A6) | All | Confirm with the business, then test understanding |
| DA4 | "Shareline: an extra line for other people" is clear and accurate | [A mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1057) | Ask people to explain it in their own words |
| DA5 | "The lowest price that covers 5 lines" sounds helpful, not pushy | [B mobile](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1973) | Ask why this plan was shown |
| DA6 | Cost per line is not mistaken for a separate charge | [A selected](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-1227) | Ask for the total monthly bill |
| DA7 | Device buyers still find what they need in B | [Devices](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=5-542) | Give a device-first task |
| DA8 | The dashed SIM reads as an unused line | [B, 3 lines](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=6-2287) | Ask what the icons mean |
| DA9 | The look does not suggest an eco promise or Maxis | [Foundations](https://www.figma.com/design/Zxcn8Z2brO9GSNQ7PZ8CPF/?node-id=7-2030) | First-impression survey |

## 11. Revision Log
No review or test issues yet.

| Iteration | Source | Issue | Response | What changed / reason | Figma link | Ready for re-check |
|---|---|---|---|---|---|---|
| v1 | — | First version | — | — | — | — |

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
9. Is there a logo?

**For the manager**

10. Are the proposed foundations and components approved?
11. The research report cites insights I13 to I16, but its insights table stops at I12. I used the recommendations and pain points that refer to them. Should the researcher restore the missing rows?

**Risk:** placeholders are short. Real terms, prices and Bahasa Malaysia text will be longer, and could lengthen the mobile cards.
