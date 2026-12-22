# UX Research Report: Green mobile plans web page

> Owner: UX Researcher
> Version: v1 · Date: 2026-12-22 · Status: Submitted for G1

## 0. Evidence summary
| Source type | Used? | Detail |
|---|---|---|
| Real participant data (interviews, surveys) | No | None supplied |
| Analytics / product data | No | None supplied |
| Desk research | Yes, **search results only** | 36 source entries, 0 pages opened |
| Competitor review | Yes, **search results only** | 5 benchmarked, 2 partly |
| Assumptions / expert judgement | Yes | |

> **No real participant data was available; user insights below are [ASSUMPTION]/[EXPERT] and require validation.**

> **No web page could be opened in this environment, so this report contains no `[VERIFIED]` findings.** Facts from search results are labelled `[ASSUMPTION]` with "search-only" and a source number (S1–S36, listed in [sources/source-log.md](sources/source-log.md)). Their confidence is Medium at most. Check competitor prices and rules on the live pages before anyone relies on them.

**Given by the user:** the brand is Green. It sells Green 139, Green 169 and Green 199, which are consumer postpaid plans in Malaysia priced in RM per month. **Not supplied:** what each plan includes.

## 1. Research questions and short answers
| # | Question | Short answer | Answered? |
|---|---|---|---|
| RQ1 | Who buys at this price, and why? | Probably people who need more than a basic single line: families, device buyers, frequent travellers. No data on Green's own audience | Partly |
| RQ2 | What decides the plan, and the step up? | At these prices data is mostly unlimited, so extra lines, roaming, content and devices separate the tiers | Partly |
| RQ3 | What makes people give up online? | Unclear total cost, missing contract terms, unwanted extras and jargon. The evidence is mostly from the US and UK | Partly |
| RQ4 | How do competitors present plans? | Price-based names are common. Maxis sells the same three price points as Green. Page layouts could not be seen | Partly |
| RQ5 | Which comparison patterns work on mobile? | Three plans is a manageable number, but three full columns are unlikely to fit a phone | Yes, search-only |
| RQ6 | Which rules affect the page? | "Unlimited" claims, service tax, consent, bilingual privacy notice. Postpaid registration rules not found | Partly |
| RQ7 | What do the names and "Green" imply? | The names say nothing about value and match Maxis's. "Green" may read as an environmental claim | Partly; no direct research found |

## 2. Methodology
- **Method:** web searches on 2026-12-22 covering competitors, regulation, consumer behaviour and UX research, followed by expert synthesis.
- **Limits:**
  - All six page fetches, to six different sites, failed because this environment could not reach them.
  - Search summaries are machine-written and can contain errors. Conflicts are listed in the source log.
  - The best UX evidence is from the US and UK. The Malaysian switching survey is about ten years old.
  - Green's plan contents are unknown, so its value against competitors cannot be judged.

## 3. Key insights
| # | Insight | Evidence label | Source | Confidence |
|---|---|---|---|---|
| I1 | **Maxis already sells Postpaid 139, 169 and 199.** Green's three plans use the same prices and the same naming style, so a direct comparison is likely | `[ASSUMPTION]` search-only | S1 | Medium |
| I2 | **Unlimited data starts well below RM139.** CelcomDigi offers unlimited 5G/4G from RM120, Yes from RM58 with a contract. U Mobile offers 1000GB at RM68 | `[ASSUMPTION]` search-only | S7, S8, S13 | Medium |
| I3 | So data alone probably cannot justify Green's prices or the steps between them | `[EXPERT]` | From I2 | Medium |
| I4 | At RM120–199, competitors separate tiers by **extra lines, roaming, streaming content and device deals** | `[ASSUMPTION]` search-only | S1, S5, S7, S9, S11 | Medium |
| I5 | Green's prices are about two to three times average postpaid revenue per user (RM60 at CelcomDigi, RM70.50 at Maxis, Q2 2026). These are premium plans, or plans for several lines | `[ASSUMPTION]` search-only | S16 | Medium |
| I6 | Price-based names give no reason to pay more, and stop being true when the price changes. Maxis's "Postpaid 139" is also shown at a promotional RM129 | `[EXPERT]`, example search-only | S1, S3 | Medium |
| I7 | **Service tax probably makes the bill higher than the name.** At 6%, Green 139 would cost RM147.34, Green 169 RM179.14 and Green 199 RM210.94, if Green's prices exclude tax. CelcomDigi's published prices do | `[ASSUMPTION]` search-only, plus calculation | S6, S31 | Medium |
| I8 | Billing and charges were the largest group of non-network telecom complaints in Malaysia in 2024: 5,640 of 16,704 (33.8%) | `[ASSUMPTION]` search-only | S17 | Medium |
| I9 | Telco shoppers abandon plans that seem too expensive or carry unwanted extras. Contract length is often missing from plan listings | `[ASSUMPTION]` search-only, US/UK | S21, S22 | Medium |
| I10 | Three plans suit a static comparison, but text-heavy tables may fit only two columns on a phone | `[ASSUMPTION]` search-only | S24, S25 | Medium |
| I11 | "Green" may be read as an eco promise. Advertising rules reportedly require environmental claims to be explained and qualified | `[ASSUMPTION]` search-only for the rule; `[EXPERT]` for the reading | S35 | Low |
| I12 | Maxis's identity has also used green, which adds to the confusion risk in I1 | `[ASSUMPTION]` search-only, 2014–2020 sources | S36 | Low |

## 4. User pain points
Ranked by severity, then confidence. None has been confirmed with real users.

| # | Pain point | Affected users | Evidence | Severity | Confidence |
|---|---|---|---|---|---|
| P1 | It is unclear what the extra RM30 a month buys. Each step costs RM360 more a year | Everyone | `[EXPERT]`, I3, I6 | High | Medium |
| P2 | The bill is higher than the advertised price because of tax, advance payment or add-ons | Everyone | `[ASSUMPTION]` search-only, S6, S17, S31 | High | Medium |
| P3 | Contract length and exit costs are unclear before signing up | Switchers, device buyers | `[ASSUMPTION]` search-only, S22 | High | Medium |
| P4 | A new brand gives no proof of coverage, network or support | Switchers | `[EXPERT]` | High | Low |
| P5 | "Unlimited" hides limits on speed, hotspot or fair usage | Heavy users | `[ASSUMPTION]` search-only, S7, S8, S29 | Medium | Medium |
| P6 | Switching looks risky: ID must match, an SMS may need confirming, and it can take days | Switchers | `[ASSUMPTION]` search-only, S34 | Medium | Medium |
| P7 | Plans are hard to compare on a phone | Mobile visitors | `[ASSUMPTION]` search-only, S23, S25 | Medium | Medium |
| P8 | Paying for bundled extras they do not want | Single-line buyers | `[ASSUMPTION]` search-only, S21 | Medium | Medium |
| P9 | People pay for more than they use. In the UK, 55% of pay-monthly customers use 20% or less of their data | Light users, single-line buyers | `[ASSUMPTION]` search-only, S19 | Medium | Low for Malaysia |

## 5. Opportunities
Ranked by expected impact.

| # | Opportunity | Linked pain points | Expected impact `[EXPERT]` | Confidence |
|---|---|---|---|---|
| O1 | State who each plan is for and what each step up adds | P1, P8, P9 | High | Medium |
| O2 | Be clear about real monthly cost, first bill and contract | P2, P3 | High | Medium |
| O3 | Answer "why Green, not the Maxis plan at the same price?" on the page | P1, P4 | High | Medium |
| O4 | Reassure switchers with coverage, number transfer steps and timing | P4, P6 | High | Low |
| O5 | Make the comparison easy on a phone | P7 | Medium | Medium |
| O6 | State the limits of "unlimited" in plain words beside the claim | P5 | Medium | Medium |

## 6. Competitor analysis & benchmarking
All facts are `[ASSUMPTION]` search-only, seen 2026-12-22. Target users, strengths and weaknesses are `[EXPERT]` judgements about the offers. **I could not see any competitor's page design, layout or purchase flow.**

### Offers
| Competitor | Plans nearest to RM139–199 | What is included | Contract | Date / reliability | Source |
|---|---|---|---|---|---|
| **Maxis** | Postpaid 139, 169, 199. Promotional prices of 129, 159, 189 also shown | Unlimited 5G/4G. Up to 3 / 4 / 5 extra lines from RM50 each; another Maxis page says 2 / 3 / 4. Better device deals on higher tiers (2024) | Not found | Undated pages; line counts conflict | S1, S3, S4, S5 |
| **CelcomDigi** | Postpaid 5G 140, 160, 190 | Unlimited 5G/4G, subject to fair usage. 140: Viu Premium. 160: Prime Video. 190: both, plus roaming in selected countries | Device and add-on contracts exist; base plan terms not found | Feb–Oct 2026 | S6, S7 |
| **U Mobile** | ULTRA Family 128 (four lines). Individual plans stop at RM98 | Family: 1000GB shared, 15GB global roaming shared | Not found | Launched Apr 2026 | S8, S9, S10 |
| **Unifi Mobile** | UNI5G Family 129, 159, 189 | Unlimited 5G/4G with 1 / 2 / 3 family lines. Netflix versions at 130 / 160 / 190 | None; 24 months with a device | Undated | S11, S12 |
| **Yes** | Infinite Ultra: RM98 with contract, RM178 without | Uncapped data, 110GB hotspot, roaming in Singapore, Thailand and Indonesia | 12 months for the lower price | Appears current; older pages differ | S13 |
| **Hotlink** (partial) | None. Postpaid 50, RM40 if bought online | 500GB, uncapped speed | Not found | Jun 2026 | S14 |
| **redONE** (partial) | None. Postpaid18 and redplanROAM48 | RM48 plan: 260GB plus roaming | None on Postpaid18 | 2026 / undated | S15 |

### Positioning
| Competitor | Likely target users | Strengths | Weaknesses | Notable pattern |
|---|---|---|---|---|
| Maxis | Households, device buyers | Tiers scale with number of lines | With data unlimited on every tier, a single-line buyer has little reason to step up | Price-based names |
| CelcomDigi | Individuals wanting content | Each tier has a named extra | RM140 and RM160 appear to differ mainly by streaming service | Price-based names |
| U Mobile | Value seekers, families | Four lines for less than Green 139 | Speed drops to 512kbps after the quota on individual plans | "Family" and "Global" in the plan name say who it is for |
| Unifi Mobile | Families | A clear step: one more line per tier | Separate Netflix versions add more choices | "Family" plus price |
| Yes | Heavy data users | Low price with a contract | Large price gap depending on contract | Words as tier names: Standard, Premium, Ultra |

**Benchmark summary** `[EXPERT]`
- **Strong:** unlimited or very large data allowances, and bundles for several lines.
- **Gap:** most names I found show price, family size or a general rank, and few say what a tier is for. I cannot say how clearly competitors show total cost, because I could not see their pages.
- **Reuse:** a tier step people can state in one sentence, as Unifi does with family lines. Names that say who the plan is for, as U Mobile does.
- **Avoid:** tiers that differ only by a bundled subscription. Names that no longer match the price during a promotion.

## 7. Proto-personas
These are hypotheses, not real users. Everything in this section is `[ASSUMPTION]`.

### Proto-persona A: The household organiser
- **Basis:** proto-persona `[ASSUMPTION]`, drawn from competitors' family plans (S1, S9, S11)
- **Goals:** cover several lines on one predictable bill
- **Frustrations:** per-line costs that are hard to add up
- **Context and behaviours:** compares on a phone, checks with family before deciding
- **Accessibility needs:** readable text sizes; may be choosing for older relatives

### Proto-persona B: The cautious switcher
- **Basis:** proto-persona `[ASSUMPTION]`, drawn from switching steps and complaint data (S17, S34)
- **Goals:** a better deal without losing their number or signal
- **Frustrations:** surprise charges, unclear contracts, unfamiliar brands
- **Context and behaviours:** already has a similar plan and compares like for like
- **Accessibility needs:** plain language, terms that do not rely on fine print

### Proto-persona C: The heavy solo user
- **Basis:** proto-persona `[ASSUMPTION]`, drawn from competitors' hotspot and roaming offers (S10, S13)
- **Goals:** fast data, hotspot and roaming without thinking about limits
- **Frustrations:** hidden caps
- **Context and behaviours:** knows the market and will notice cheaper unlimited plans
- **Accessibility needs:** none specific identified

## 8. Journey map
Hypothetical. All thoughts and feelings are `[ASSUMPTION]`.

| Stage | User goal | Actions | Touchpoints | Thoughts / feelings | Pain points | Opportunities |
|---|---|---|---|---|---|---|
| Arrive | Work out what Green is | Scan the top of the page | Ad, search, page top | Curious, wary of a new brand | P4 | O3 |
| Compare | See the differences | Check price, lines, data | Plan comparison | Unsure why 169 costs more than 139 | P1, P7, P8 | O1, O5 |
| Check | Rule out surprises | Look for tax, contract, limits, coverage | Plan details, FAQ | Suspicious of small print | P2, P3, P5 | O2, O6 |
| Commit | Choose and start | Select a plan, keep number or get a new one | Main action, sign-up | Worried about losing service | P6 | O4 |
| After | Get connected | Verify ID, activate, first bill | Outside confirmed scope | Checks the bill against the page | P2 | O2 |

## 9. Recommendations for design
| # | Recommendation | Based on | Priority |
|---|---|---|---|
| R1 | Give every plan a short "best for" line, and state what each step up adds. **This needs the real plan contents** | I3, I6, P1, O1 | Must |
| R2 | Keep the given names, but never let the name be the only description. Show the price separately from the name | I6, P1 | Must |
| R3 | Show the monthly price and whether it includes tax together. If it excludes tax, show the total with tax too. Keep the figure the same through every step | I7, I8, P2, O2 | Must |
| R4 | Show contract length, exit cost and any upfront payment on each plan, before the main action | I9, P3, O2 | Must |
| R5 | If a plan is called "unlimited", put its speed, hotspot and fair usage limits beside the claim | P5, O6 | Must |
| R6 | Give a clear reason to choose Green over the same-priced Maxis plan, near the top. **The content must come from the business** | I1, P4, O3 | Must |
| R7 | Avoid leaves, "eco" wording or environmental claims unless Green can prove them | I11 | Must |
| R8 | Do not pre-select paid extras. Ask for clear consent to each one | I9, P8 | Must |
| R9 | Do not rely on green alone to show selection, recommendation or success, and check its contrast. Keep touch targets at least 24 by 24 CSS pixels | WCAG 2.2 AA baseline, S28, `[EXPERT]` | Must |
| R10 | Do not label a plan "most popular" until sales data supports it | `[EXPERT]` | Must |
| R11 | On phones, lead with stacked plan summaries. For detail, compare two plans at a time or keep plan names fixed while scrolling. Highlight the differences | I10, P7, O5 | Should |
| R12 | On wide screens, show all three plans side by side with attributes in the same order and terms explained | I10, P7, O5 | Should |
| R13 | Place coverage, number transfer steps and expected timing close to the main action | P4, P6, O4 | Should |
| R14 | Plan for Bahasa Malaysia and English. The privacy notice reportedly must be in both | S32 | Should |

### Rules to check with legal (RQ6)
All `[ASSUMPTION]` search-only. This is not legal advice.

| Topic | What it may mean for the page | Source |
|---|---|---|
| General Consumer Code | Explain limits on "unlimited", support savings claims, disclose charges on "free" offers | S29 |
| Opt-in sub-code, from 25 May 2026 | Informed consent before subscribing people to services | S30 |
| Service tax | 6% on telecom services, 8% on digital services. No rule found on tax-inclusive display | S31 |
| Personal data | Privacy notice in Bahasa Malaysia and English | S32 |
| Registration | The 2026 rules found cover prepaid only. **Postpaid rules not found** | S33 |
| Environmental claims | Explain and qualify them, and avoid misleading use | S35 |

## 10. Validation needed
Sample sizes are `[EXPERT]` starting points. Recruiting participants needs the user's approval.

| Assumption to test | Method | Suggested sample |
|---|---|---|
| Who considers plans at RM139–199, what triggers a change, whether they would buy online (A5, P4, P6) | Interviews | 8–12 people who pay RM100 or more a month, mixing household and single-line buyers |
| Which factors matter most when choosing (I4) | Ranking survey, such as MaxDiff | About 200 postpaid users |
| What the names and "Green" suggest, including eco meaning and confusion with Maxis (A3, I1, I11) | Unmoderated impression survey | About 100 |
| Whether people can explain the plan differences and state the real monthly cost (A4, P1, P2, P7) | Moderated usability test on phones | 5–8 per round, two rounds |
| Current competitor pages and purchase flows | Desk review with full web access | 5 competitors |

**Suggested order:** desk review and plan contents first, then interviews, then the name survey. Run usability tests once a prototype exists.

## 11. Open questions & risks

**Questions for the user**
1. What does each plan include: data, speed, hotspot, extra lines, roaming, content, devices and contract?
2. Do the prices include service tax?
3. Is the overlap with Maxis's three price points deliberate?
4. Which network does Green run on, and is it a new operator or a sub-brand of an existing one?
5. Does "Green" carry an environmental promise, or is it only a name? Has a trademark check been done?
6. Does the page end at "choose a plan", or include sign-up, ID checks and number transfer?

**Direction assumptions**
| # | Assumption | Research view |
|---|---|---|
| A1, A2 | Malaysia, RM per month, consumer postpaid | Confirmed by the user on 2026-12-22 |
| A3 | Price-based names help people choose | Doubtful. They help recall of price, not understanding of value `[EXPERT]` |
| A4 | Three side by side is right | Reasonable on wide screens, doubtful on phones (I10) |
| A5 | People will complete the purchase online | Unknown. No data found on plans. For phones, a 2023 survey showed 57% bought offline and 21% online (`[ASSUMPTION]` search-only, S20) |

**Risks**
- **Prices move.** U Mobile's port-in promotion reportedly ends on 31 December 2026, and Maxis shows promotional prices with no end date seen (S3, S10). Recheck before launch.
- **Acting on search-only facts.** Do not publish any competitor comparison from this report.
- **Weak value at the top tier.** If Green 199 offers only more data, design alone is unlikely to make it persuasive `[EXPERT]`.
- **Foreign evidence.** The UX findings may not transfer fully to Malaysian buyers.

## 12. Sources
Full list with URLs, dates, conflicts and unreachable pages: [sources/source-log.md](sources/source-log.md). All were seen in search results on 2026-12-22, and none was opened.

| Group | Source IDs | Supports |
|---|---|---|
| Competitors | S1–S15 | I1, I2, I4, I6, I7 |
| Market and users | S16–S20 | I5, I8, P9. S18 is background only, because of its age |
| UX and pricing | S21–S28 | I9, I10, P7, P8, R9. S26 is background for R3; S27 not used |
| Rules and brand | S29–S36 | I7, I11, I12, P5, P6, R14 |
