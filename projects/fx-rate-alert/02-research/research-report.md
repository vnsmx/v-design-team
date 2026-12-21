# UX Research Report: FX Rate Alert App

> Owner: UX Researcher. Saved as `projects/fx-rate-alert/02-research/research-report.md`.
> Version: v1 · Date: 2026-12-17 · Status: Submitted for G1

## 0. Evidence summary
| Source type | Used? | Detail |
|---|---|---|
| Real participant data (interviews, surveys) | No | none supplied |
| Analytics / product data | No | none supplied |
| Desk research (cited) | Yes | ~30 distinct sources, see §12 and `sources/desk-research-notes.md` |
| Competitor review | Yes | 9 competitors (5 consumer/transfer brands, 3 bank apps, 1 money-changer aggregator), see `sources/competitor-notes.md` |
| Assumptions / expert judgement | Yes | labelled throughout |

> **No real participant data was available; user insights below are [ASSUMPTION]/[EXPERT] and require validation.**

> **Method limitation that affects every [VERIFIED] label in this report.** WebFetch was blocked for every domain I tried in this session (Google, Xe, Wise, Apple App Store and others). Every `[VERIFIED]` item is based on **search-engine excerpts of the cited page**, not a full read of it. I only marked an item [VERIFIED] when the excerpt directly supported the claim. Before the data-source decision is final, the three Google pages behind A1 (Terms of Service, GOOGLEFINANCE help, Finance disclaimer) should be re-read in full. That needs `policies.google.com`, `support.google.com` and `www.google.com` allowed in the session's network settings.

---

## 1. Research questions
1. What exchange-rate data can Google provide, and can an app legally and reliably use it? If not, what are credible alternatives? (A1)
2. Does Google show buy/sell rates or only mid-market? Where do real buy/sell rates come from? (A2, A3)
3. What do existing rate-alert apps do (target setting, direction, buy/sell, notifications, freshness)? Where are the gaps? (A4)
4. What pain points do users report with rate-alert apps?
5. Who else besides the requester might want this? (proto-personas only)
6. What should alert behaviour be (one-off vs repeating, cooldowns, market hours)? How fresh must data be? (A5)

## 2. Methodology
- **Desk research:** WebSearch on Google APIs, ToS, GOOGLEFINANCE, Google's data provider, central-bank and commercial FX APIs, FX market hours, and Android background delivery.
- **Competitor review:** official help, product and FAQ pages for Xe, Wise, Revolut, Western Union, OFX, Bangkok Bank, UniCredit, HSBC Malaysia and TTRate.com.
- **Public complaints:** community forums (mostly Revolut), review aggregators and ombudsman decisions. Paraphrased; no quotes invented.
- **Limitations:**
  1. Excerpt-only access (see §0). I could not view app screens, so how competitors **display data freshness and source** is largely unverified.
  2. Pain-point evidence is thin and skewed to one forum (Revolut) plus crypto-alert apps used as analogues. No Reddit or app-store review pages for currency-alert apps were readable.
  3. The user's country and currencies are unknown. The phrase "buying and selling" suggests bank or money-changer counter rates, which are local. Data-source options depend on the country.

---

## 3. Key insights

| # | Insight | Evidence label | Source / reference | Confidence |
|---|---|---|---|---|
| I1 | **Google has no public or official exchange-rate API.** The Google Finance API was shut down in 2012, and nothing has replaced it. | [VERIFIED] | Google Groups shutdown notice [S1]; secondary confirmation [S2][S3] | High |
| I2 | **Automatically pulling rates from Google Search or Google Finance pages breaks Google's Terms of Service, and Google enforces this.** The ToS ban automated access that ignores machine-readable instructions such as robots.txt. Google has publicly called automated queries a ToS violation. In Dec 2025 Google sued SerpApi over scraping Search. | [VERIFIED] | ToS (archived 2024 version) [S4]; Google statement [S5]; Google's own blog on the lawsuit [S6][S7] | High (current ToS wording not re-read in full: see §0) |
| I3 | **GOOGLEFINANCE in Google Sheets is the only official Google route to an FX rate, and it suits a personal tool, not a product.** Google states the data is "for informational purposes, not for trading", delayed up to 20 min (its Finance disclaimer lists 3 min for currencies), and blocks historical data from the Sheets API and Apps Script. Reading *current* values from a script was said to remain possible in 2016, but developer reports since then conflict. | [VERIFIED] + [EXPERT] on suitability | GOOGLEFINANCE help [S8]; Workspace blog [S9]; dev reports [S10]; disclaimer [S11] | High on the facts; Medium on the "personal-tool workaround" being reliable in 2026 |
| I4 | **Google shows one mid-market rate, not separate buy and sell rates. Its currency data is licensed from Morningstar.** A buy/sell alert cannot be powered by Google data. | [VERIFIED] (provider, mid-market nature) + [EXPERT] (no buy/sell found anywhere) | Google Finance disclaimer [S11]; ICAEW [S12]; mid-market explanations [S13][S14] | High |
| I5 | **Real buy and sell rates are provider-specific and channel-specific.** The same bank quotes different rates for electronic transfer (TT), drafts and cash notes. Every bank and money changer sets its own spread. No single feed covers "the" buy/sell rate. | [VERIFIED] | Bank of Mauritius indicative-rate tables [S15]; Western Union FAQ (rate depends on amount and method) [S16]; markup explanations [S13] | High |
| I6 | **"Buying" and "selling" are ambiguous.** Banks label rates from *their* side (the bank's "buying rate" is what you get when you sell to them). Consumer apps label from the *customer's* side (Bangkok Bank's "buy alert" and "sell-back alert"; UniCredit's "for buying currency…"). A3 is therefore a real risk. | [VERIFIED] for the two conventions; [EXPERT] for the risk | BoM column labels [S15]; Bangkok Bank [S17]; UniCredit [S18] | Medium-High |
| I7 | **Mainstream alerts (Xe, Wise, likely OFX) watch the mid-market rate and warn that you won't get it.** Bank alerts (Bangkok Bank, UniCredit) watch real buy/sell rates but **only allow the favourable direction**: buy target below current, sell target above current. | [VERIFIED] | Xe help [S19]; Wise [S20]; Bangkok Bank [S17]; UniCredit [S18] | High |
| I8 | **None of the products reviewed lets you set a buy or sell target in either direction (above or below).** That is the user's core request, and it is a genuine gap (A4 partly false: the need is partly met, the exact combination is not). Use cases for an "unfavourable" target exist (for example "warn me if it gets worse than X so I lock in now"), but whether users want them is unvalidated. | [EXPERT] (gap inferred from 9 competitors, with unverified UI detail) + [ASSUMPTION] (demand) | §6 table | Medium |
| I9 | **The rate moves on after the alert fires.** Wise and Xe say the alert rate isn't guaranteed. Western Union advises sending as soon as you're alerted. Revolut's auto-exchange skips if the rate moves more than 0.75% past target. The gap between "alerted" and "acted" is a real design concern. | [VERIFIED] | [S16][S19][S20][S21] | High |
| I10 | **Seconds-level real-time data is probably unnecessary (A5).** Free and official sources update daily (ECB, Frankfurter) or hourly (Open Exchange Rates free plan). Google's own figure is delayed 3–20 min. Bank counter rates are set by the bank, and how often they change is not verified. Spot FX pauses at the weekend. Delivery reliability (the server checks, then sends a high-priority push) matters more than feed speed. | [VERIFIED] for update rates, market hours and Android delivery; [EXPERT] for the conclusion | ECB [S22]; Frankfurter [S23]; OXR [S24]; FX hours [S25]; Android Doze [S26] | Medium |

### Verdict on assumptions A1–A5

| # | Assumption | Verdict | Confidence |
|---|---|---|---|
| A1 | Google offers a usable feed or API | **False for an app.** There is no API, and scraping breaks the ToS. Only GOOGLEFINANCE-in-Sheets exists: an official but unsupported-for-apps route that is just about viable for a personal, single-user tool, labelled "not for trading". | High |
| A2 | Google provides separate buy and sell rates | **False.** Google gives a single mid-market rate (Morningstar). | High |
| A3 | "Buying/selling" means a bank or money changer's rate from the user's view | **Plausible but ambiguous.** Both bank-side and customer-side labelling are common. Must confirm with the user. | Medium |
| A4 | Existing apps don't meet this need | **Partly true.** Mid-market alerts are a commodity (Xe, Wise, WU, OFX, Revolut). Bank buy/sell alerts exist but are direction-restricted and tied to one bank. The gap is provider buy/sell plus any direction, independent of one provider. | Medium |
| A5 | Near-real-time push is needed | **Partly true.** Timely, reliable delivery is needed (server-side check plus high-priority push). Sub-minute data freshness probably isn't, given the sources available and the user's likely action (a bank or money-changer transaction). | Medium-Low (no user data) |

---

## 4. User pain points
| # | Pain point | Affected users | Evidence label & source | Severity | Confidence |
|---|---|---|---|---|---|
| P1 | The alerted rate is not the rate you get (mid-market vs provider rate, guarantee windows) | All, most acute for remitters and travellers | [VERIFIED] Xe, Wise, WU disclaimers [S16][S19][S20]; Ombudsman decisions on Wise rate confusion [S27]; converter vs exchange-office explanations [S13] | High | High |
| P2 | Alerts that don't arrive or arrive late (OS settings, background limits) | All | [VERIFIED] Revolut user calls alerts unreliable [S28]; crypto-alert app delays [S29]; Xe and a forex-alert FAQ both point to OS notification settings [S30]; Android Doze [S26] | High | Medium |
| P3 | Unclear whether an alert fires once or re-arms after re-crossing | Repeat watchers | [VERIFIED] Revolut community question [S31]; alert seeming to disable itself [S32] | Medium | Medium |
| P4 | Noise when the rate oscillates around the target (repeated firing, used-up alert quota) | Repeat watchers | [VERIFIED] crypto-alert review (analogue) [S29]; Revolut user asking about fluctuation [S31] | Medium | Low-Medium (analogue evidence) |
| P5 | Direction confusion: alert shown or behaving as "below" when set "above"; uncertainty about whether alerts work in both directions | All | [VERIFIED] Revolut forum reports [S31][S32] (anecdotal) | High (wrong-direction alert is a trust failure) | Medium-Low |
| P6 | Buy/sell terminology flips depending on who is speaking (bank vs customer) | Anyone using counter rates | [VERIFIED] differing conventions [S15][S17][S18]; [EXPERT] that users will confuse them | High | Medium |
| P7 | False alerts from bad data (a provider's feed was wrong for hours) | All | [VERIFIED] single Revolut forum report [S32] | High when it happens | Low |
| P8 | The opportunity passes before acting (rate moves after the alert) | Travellers, remitters, importers | [VERIFIED] WU advice, Revolut 0.75% skip rule [S16][S21] | Medium | Medium-High |

## 5. Opportunities
| # | Opportunity | Linked pain points | Expected impact | Confidence |
|---|---|---|---|---|
| O1 | Make the rate type explicit everywhere: "mid-market reference" vs "<Provider> buy/sell (TT/cash)", with source and timestamp on every rate and every alert | P1, P6, P7 | High: builds trust and is the core differentiator vs Xe/Wise | High |
| O2 | Let users set buy or sell targets in **either** direction, phrased as an outcome ("Tell me when 1 USD buys **at least** 4.50 MYR") rather than bare "above/below" | P5, P6 | High: it is the user's core ask and a market gap | Medium |
| O3 | Clear, visible alert lifecycle: one-off by default, optional re-arm with a reset buffer and cooldown, status shown as Active / Triggered / Paused | P3, P4 | Medium | Medium |
| O4 | Reliable delivery: server-side checking, high-priority push, email or second-channel fallback, and an in-app warning when notifications are blocked | P2 | High | Medium-High |
| O5 | An actionable alert: show the rate at trigger time, the current rate and the time since trigger, and link to where the user transacts (out of scope to execute) | P1, P8 | Medium | Medium |
| O6 | Optional "estimated buy/sell" mode: mid-market ± a spread the user enters for their bank, clearly labelled as an estimate. A bridge until a real provider feed exists | P1, P6 | Medium (cheap and honest, but an estimate) | Low-Medium |

---

## 6. Competitor analysis & benchmarking
All rows are [VERIFIED] (search excerpts of the cited page) unless marked. "n/v" = not verified (UI not viewable this session). Strength and weakness columns are [EXPERT].

| Competitor | Target users | Key flows / features | Rate watched | Buy/sell? | Direction | Notifications | Freshness/source shown | Strengths | Weaknesses | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| **Xe** | Travellers, senders, business | Pair + target; type it or tap the chart; multiple alerts | Mid-market | No | n/v | Push (if enabled in app), else email | n/v; says mid is "for information only" | Chart-based target picking; email fallback | Mid-only; alert rate ≠ send rate | [S19][S30][S33] |
| **Wise** | Senders | Threshold alert or daily update; manage in profile | Mid-market | No | n/v | Instant or daily; email link to manage | n/v | Free; daily digest option | Mid-only; not guaranteed | [S20] |
| **Revolut** | Account holders, business | Rate alerts; consumer auto-exchange at target; Business limit/stop orders | Revolut rate | Business: buy/sell orders | Limit orders: favourable side only; alert direction unclear in forum | Push | n/v | Alert can become an action (auto-exchange) | Forum reports of unreliable, false or wrong-direction alerts; re-arm unclear | [S21][S28][S31][S32][S34] |
| **Western Union** | Remitters | Set alert from the transfer screen; daily and/or target | Not clearly stated | No | n/v | Daily and/or at target | n/v | Alert set in context of a transfer | Rate depends on amount and method | [S16][S35] |
| **OFX** | Senders, business | Sign up for market rate alerts per pair; app has live rates and history | "Market" rate | n/v | n/v | n/v | n/v | – | Little detail public | [S36] |
| **Bangkok Bank** (Travel Card) | Bank customers, travellers | Separate buy and sell-back alerts | Bank's own rates | **Yes** | **Restricted**: buy ≤ current, sell-back ≥ current | Immediate | n/v | Real transactable buy/sell rates | Favourable direction only; one bank | [S17] |
| **UniCredit PL** | Bank customers | Price alerts on the online exchange | Bank's exchange rate | **Yes** | **Restricted**: "better price" only | Notification; informational, no execution | n/v | Clear rule, no surprises | Favourable direction only | [S18] |
| **HSBC Malaysia** | Bank customers | Pair, amount, "Set your target rate" | Bank rate (n/v) | n/v | n/v | SMS, email or both | n/v | Multi-channel delivery | Bank-specific | [S37] |
| **TTRate.com** (HK) | Travellers, cash exchangers | Compare money-changer buy/sell and spread, map, history | Shop counter rates | **Yes** | n/v | Push when shops update rates | n/v | Real street rates across many providers | City-specific; alert is "shop updated", not necessarily a target | [S38] |

**Benchmark summary** [EXPERT]
- **Strong:** creating a mid-market alert is a solved, commodity pattern (pair, target, push/email, optional daily digest). Reuse it.
- **Gap 1, the core one:** no product combines *provider buy/sell rates* with *targets in either direction*. Banks offer buy/sell but only the favourable direction and only their own rates. Xe and Wise offer mid-market only.
- **Gap 2:** alert lifecycle (fires once? re-arms? oscillation?) is poorly explained. Users ask about it in forums.
- **Gap 3, unverified:** I could not confirm whether any competitor shows source and timestamp on the alert itself. Treat it as a likely differentiator, to check when app screens can be viewed.
- **Worth reusing:** chart-tap target setting (Xe); daily digest as an alternative to thresholds (Wise, WU); channel fallback (Xe email, HSBC SMS); explicit buy vs sell-back alerts (Bangkok Bank).
- **Worth avoiding:** silently restricting direction without explanation; implying the alerted rate is transactable.

---

## 7. Personas: **proto-personas** (not based on user data)
All content in this section is **[ASSUMPTION]**. These are hypotheses for recruiting and testing, not findings.

### PP1. "The Personal Watcher": the requester
- **Basis:** proto-persona [ASSUMPTION], from the brief only
- **Goals:** know when a buy or sell rate at *their* bank or money changer hits a level, in either direction, without checking by hand.
- **Frustrations:** Google shows one rate that doesn't match the counter; checking repeatedly.
- **Context:** a few fixed currency pairs; transacts at a known provider.
- **Behaviours:** already uses Google to check rates; probably acts within hours of an alert.
- **Accessibility needs:** unknown. Design to WCAG 2.2 AA; numbers must be readable and announced unambiguously by screen readers (direction and side included).

### PP2. "The Remitter": sends money home regularly
- **Basis:** proto-persona [ASSUMPTION]; supported indirectly by WU and Wise building alerts into transfer flows [S16][S20]
- **Goals:** send monthly at a good rate; avoid sending at a bad one.
- **Frustrations:** rate changes between alert and transfer (P1, P8).
- **Behaviours:** one pair, recurring; may want a "worse than X" alert to send before it drops further (supports the either-direction request).

### PP3. "The Trip Planner": buys cash before travel
- **Basis:** proto-persona [ASSUMPTION]; supported indirectly by Bangkok Bank Travel Card alerts and the money-changer apps [S17][S38]
- **Goals:** buy foreign cash at a money changer before a fixed date.
- **Frustrations:** cash (notes) rates differ from transfer rates and from Google (I5).
- **Behaviours:** time-boxed watching (weeks); needs an alert expiry or deadline.

### PP4. "The Small Importer / Freelancer": invoices or pays in foreign currency
- **Basis:** proto-persona [ASSUMPTION]; supported indirectly by Revolut Business limit/stop orders and Xe business alerts [S33][S34]
- **Goals:** protect margins by acting on both upside and downside levels.
- **Behaviours:** multiple pairs; would value above *and* below alerts on the same pair (a "band").

## 8. Journey map: set alert → get notified → act
All thoughts and feelings are **[ASSUMPTION]**. Pain points reference §4.

| Stage | User goal | Actions | Touchpoints | Thoughts / feelings (label) | Pain points | Opportunities |
|---|---|---|---|---|---|---|
| 1. Check rate | See where the rate is now | Open the app, pick a pair, see current buy/sell | Rate screen | "Is this my bank's rate or Google's?" [ASSUMPTION] | P1, P6 | O1 (source, type, timestamp) |
| 2. Set target | Express "tell me when…" | Choose side (buy/sell), enter target, app infers above/below from the current rate | Create-alert flow | "Did I set it the right way round?" [ASSUMPTION] | P5, P6 | O2 (outcome phrasing, live preview of direction) |
| 3. Wait | Not think about it | None; maybe glance at the alert list | Alert list, OS notification settings | "Is it still watching?" [ASSUMPTION] | P2, P3 | O3 (status), O4 (blocked-notification warning) |
| 4. Notified | Know it hit, and trust it | Receive push (or fallback) | Push, lock screen, email | "Is this real and still valid?" [ASSUMPTION] | P2, P7 | O1, O5 (rate at trigger, time, source in the notification) |
| 5. Verify | Check before acting | Open the alert, compare current vs trigger rate | Alert detail | "It's moved since; is it still worth it?" [ASSUMPTION] | P1, P8 | O5 |
| 6. Act (outside app) | Transact | Go to bank, money changer or transfer app | External | "Will they give me this rate?" [ASSUMPTION] | P1 | O5 (link out), O6 |
| 7. After | Decide next | Re-arm, edit, delete or let it expire | Alert detail | "I'd like to know if it gets even better" [ASSUMPTION] | P3, P4 | O3 (re-arm with buffer) |

---

## 9. Recommendations for design
| # | Recommendation | Based on | Priority |
|---|---|---|---|
| R1 | **Do not design around "pulling from Google directly."** Treat the data source as a pluggable "rate provider" and show the provider's name on every rate. The user must choose the source (see §11 Q1). | I1–I4, A1, A2 | Must |
| R2 | Every rate and alert shows **rate type** (mid-market reference or provider buy/sell, plus channel if relevant), **source** and **as-of time**. Stale data gets a visible flag. | I4, I5, P1, P7, SC2 | Must |
| R3 | Set direction from the target compared with the current rate, and **restate it in plain outcome language** before saving. Use customer-perspective verbs ("you buy USD", "you sell USD"), never bank-perspective column names without explanation. | I6, P5, P6 | Must |
| R4 | Allow **both directions for both sides** (the user's request and the market gap), but make an "unfavourable direction" target visibly intentional (for example a hint like "this alerts you if the rate gets worse"). | I7, I8 | Must |
| R5 | Fire when the rate **crosses** the target, not merely when it sits beyond it. If the target is already met at creation, warn before saving. | P3, P4, P5 [EXPERT] | Must |
| R6 | Alert lifecycle: one-off by default; optional "keep watching" that re-arms only after the rate moves back past the target by a buffer, with a minimum cooldown. Always show the state (Active / Triggered / Paused / Expired). Optional expiry date (PP3). | P3, P4 | Should |
| R7 | Notification content: pair, side, rate at trigger, target, source and time. Tapping shows the current rate and how far it has moved since. | P1, P8, O5 | Must |
| R8 | Reliability: check on the server and push with high priority. Detect and warn about disabled notifications. Offer a fallback channel (email, or for a personal tool, a Sheets/Apps Script email). | P2, I10, [S26] | Must |
| R9 | Market hours: don't treat weekend flat-lines as stale errors for mid-market sources. Label "market closed, last rate from <time>". Quiet hours are a user preference, not a default. Note: bank counter rates may follow the bank's own hours (unverified). | I10, [S25] | Should |
| R10 | Optional "estimated buy/sell = mid ± my bank's spread %" mode, always labelled as an estimate. Use it only if no real provider feed is chosen. | O6, I5 | Could |
| R11 | Support a "band" (above *and* below on the same pair) for PP4-type users, if validated. | PP4 [ASSUMPTION] | Could |

## 10. Validation needed
| Assumption / question | Method | Sample size | Notes |
|---|---|---|---|
| What "buying" and "selling" mean to the user and similar users (A3); which rate they actually transact at | Short semi-structured interviews, plus showing a real bank rate board and asking them to read it | 5–8 participants (incl. the requester); more if multiple segments | Highest priority. Cheap. Determines the data model |
| Do people want "unfavourable direction" alerts, and do they set direction correctly? (R4, SC1) | Moderated usability test of a low-fi create-alert flow with mixed tasks (buy-above, sell-below, etc.) | 5–8 per round, 2 rounds | Measure direction errors; do not count [SIMULATED] walkthroughs as evidence |
| How fresh must data be (A5)? How quickly do people act after an alert? | Diary study over 2–3 weeks with a working prototype or a Sheets-based alert | 8–12 participants | Log alert-to-action time |
| One-off vs re-arm preference; tolerance for repeat alerts | Include in interviews and diary study | as above | – |
| Segment demand (PP2–PP4), if this becomes a product | Screener survey | 100+ responses for directional reads | Only if the user wants a product, not a personal tool |

## 11. Open questions & risks

**Questions for the user (decisions needed)**
1. **Data source.** "From Google directly" is not viable for an app (ToS, no API, no buy/sell). Options:
   - (a) **Personal tool only:** GOOGLEFINANCE in the user's own Google Sheet with an Apps Script check and email/notification. Google-sourced and within Google's own tools, but mid-market only, "not for trading", delayed, unsupported for app use, and its reliability for scripted reads in 2026 is unverified.
   - (b) **Mid-market API** (ECB/Frankfurter free and daily; commercial APIs hourly or faster, paid). Legal and stable, but no buy/sell.
   - (c) **Your specific bank or money changer's published buy/sell rates.** Real buy/sell, but per provider, the terms of use need checking, and it may require their permission or a partnership.
   - (d) **Mid-market plus your own spread** as an estimate (R10).
2. **What does "buying/selling" mean to you?** Your buying of foreign currency, or the bank's "buying rate"? Which bank or money changer, and which channel (transfer or cash)?
3. **Which currencies and which country?** This decides which providers and central banks are relevant.
4. **Personal tool or product for others?** This changes data licensing (redistributing Morningstar/Google-derived data is very likely not allowed [ASSUMPTION]), scale and research needs.
5. **Platform:** iOS, Android or both? This affects notification reliability work.
6. **Recruiting:** may we recruit 5–8 real participants (or start with you as participant 1) to validate A3 and direction setting?

**Risks of acting on low-confidence findings**
- Pain points P4, P5 and P7 rest on a handful of forum posts and crypto-app analogues. Designing heavy safeguards for them before validation could add complexity. Keep them light until tested.
- The gap claim (I8) rests partly on competitor UI I could not view. A competitor may already offer either-direction buy/sell alerts in an app or market I didn't find.
- If the user proceeds with option (a), any app built on it may stop working without notice (unsupported use, script quotas not verified here).
- Legal: this report is not legal advice. ToS and data-licensing questions for a public product should go to someone qualified.
- All [VERIFIED] items come from search excerpts (§0). A full-page re-read could change nuances, especially the current Google ToS wording.

## 12. Sources
All accessed 2026-12-17 via WebSearch excerpts (full-page fetch was blocked).
1. [S1] Google Finance APIs and Tools to be shut down in October, https://groups.google.com/g/google-finance-apis/c/q-DbjbzQDGQ, supports I1
2. [S2] Is there a Google currency API (AllRatesToday, a vendor), https://allratestoday.com/blog/is-there-a-google-currency-api/, supports I1 (secondary)
3. [S3] RubyMoney google_currency (CAPTCHA error), https://github-redirect.dependabot.com/RubyMoney/google_currency, supports I1 (scraping fragility)
4. [S4] Google Terms of Service, archive 22 May 2024, https://policies.google.com/terms/archive/20240522?hl=en-IN, supports I2
5. [S5] Google warns automated queries are against ToS, https://seroundtable.com/google-warns-automated-queries-23135.html, supports I2
6. [S6] Google blog: Why we're taking legal action against SerpApi, https://blog.google/technology/safety-security/serpapi-lawsuit/, supports I2
7. [S7] Search Engine Land: Google sues SerpApi, https://searchengineland.com/google-sues-serpapi-466541, supports I2
8. [S8] GOOGLEFINANCE help, https://support.google.com/docs/answer/3093281, supports I3
9. [S9] Workspace Updates: historical GOOGLEFINANCE data no longer accessible via API, https://workspaceupdates.googleblog.com/2016/09/historical-googlefinance-data-no-longer.html, supports I3
10. [S10] Tanaike: obtaining values from GOOGLEFINANCE with Apps Script, https://tanaikech.github.io/2022/05/18/report-obtaining-values-from-googlefinance-using-google-apps-script, supports I3 (unofficial)
11. [S11] Google Finance data listing and disclaimers, https://www.google.ca/googlefinance/disclaimer (also https://www.google.com/intl/en/googlefinance/disclaimer/), supports I3, I4
12. [S12] ICAEW: current and historical exchange rates, https://www.icaew.com/library/research-guides/current-and-historical-exchange-rates, supports I4
13. [S13] Why converter rates like Google's don't match exchange offices, https://bali.live/p/why-dont-exchange-rates-on-converters-like-google-match-what-you-see-at-currency-exchange-offices, supports I4, I5, P1
14. [S14] Monzo currency converter (mid-market definition), https://monzo.com/currency-converter/gbp-to-aud, supports I4
15. [S15] Bank of Mauritius indicative exchange rates, https://www.bom.mu/markets/foreign-exchange/indicative-exchange-rate, supports I5, I6
16. [S16] Western Union exchange rate alert FAQ, https://www.westernunion.com/fr/en/frequently-asked-questions/exchange-rate-alert.html, supports I5, I9, §6
17. [S17] Bangkok Bank exchange rate alert, https://www.bangkokbank.com/en/Personal/Digital-Banking/Bualuang-mBanking/How-to-Use/Exchange-Rate-Alert, supports I6, I7, §6
18. [S18] UniCredit price alerts, https://support.unicredit.pl/en/support/solutions/articles/80001218125-information-on-price-alerts-at-the-online-currency-exchange, supports I6, I7, §6
19. [S19] Xe help: rate alerts and mid-market rate, https://help.xe.com/hc/en-gb/articles/360019612078, supports I7, I9, §6
20. [S20] Wise exchange rate alerts, https://wise.com/gb/tools/exchange-rate-alerts and https://wise.com/help/articles/2487049/can-i-get-rate-alerts, supports I7, I9, §6
21. [S21] Yahoo Finance: Revolut auto-exchange, https://finance.yahoo.com/news/revolut-app-now-lets-users-103013378.html, supports I9
22. [S22] ECB euro reference rates, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html, supports I10
23. [S23] Frankfurter, https://frankfurter.dev/llms.txt and https://github.com/lineofflight/frankfurter, supports I10
24. [S24] Open Exchange Rates FAQ, https://openexchangerates.org/faq/, supports I10
25. [S25] Forex.com: forex market hours, https://www.forex.com/en/news-and-analysis/forex-market-hours/, supports I10, R9
26. [S26] Android developers: Doze and App Standby, https://developer.android.com/training/monitoring-device-state/doze-standby, supports I10, P2, R8
27. [S27] Financial Ombudsman decisions DRN-5034170 and DRN-4188521, https://www.financial-ombudsman.org.uk/decision/DRN-5034170.pdf, https://www.financial-ombudsman.org.uk/decision/DRN-4188521.pdf, supports P1
28. [S28] Revolut community: exchange rate notification, https://community.revolut.com/t/exchange-rate-notification/11774, supports P2 (thread attribution low confidence)
29. [S29] Cryptocurrency Alerting and The Crypto App reviews (analogue), https://grand-screen.com/apps/cryptocurrency-alerting/reviews/, https://grand-screen.com/apps/the-crypto-app-news-alerts/reviews/, supports P2, P4
30. [S30] Xe help: push notifications, https://help.xe.com/hc/en-gb/articles/360019472077; Forex Price Alerts listing, https://apps.appfollow.io/android/forex-price-alerts/com.qm4investing.fxalerts, supports P2
31. [S31] Revolut community: Rate Alerts, how do they really work?, https://community.revolut.com/t/rate-alerts-how-do-they-really-work/145588, supports P3, P4, P5
32. [S32] Revolut community: false exchange rate price alerts, https://community.revolut.com/t/false-exchange-rate-price-alerts/27695, supports P3, P5, P7
33. [S33] Xe rate alerts page and blog, https://www.xe.com/ratealerts, https://www.xe.com/blog/money-transfer/rate-alerts-what-are-they-and-why-should-you-set-one/, supports §6
34. [S34] Revolut Business currency exchange, https://www.revolut.com/business/currency-exchange/, supports §6
35. [S35] Western Union blog: set up exchange rate alerts, https://www.westernunion.com/blog/en/us/how-to-set-up-exchange-rate-alerts/, supports §6
36. [S36] OFX exchange rate alert, https://ofx.com/en-us/forex-news/exchange-rate-alert, supports §6
37. [S37] HSBC Malaysia FX alert, https://hsbc.com.my/investments/products/foreign-exchange/mobile-fx/fx-alert, supports §6
38. [S38] TTRate.com Exchange Rates (App Store), https://apps.apple.com/us/app/ttrate-com-exchange-rates/id978607473, supports §6

---

## Handoff summary for the Design Manager
**No real participant data exists yet.** All user-facing insights are [ASSUMPTION]/[EXPERT]. All [VERIFIED] items rest on search excerpts because page fetching was blocked in this session.

**Top insights**
1. **"Pull from Google directly" is not viable for an app** (High). There is no official API, scraping breaks the ToS, and Google is suing a scraper. The only official route, GOOGLEFINANCE in Sheets, is "not for trading", delayed, and fit at most for a personal tool.
2. **Google has no buy/sell rates** (High). It shows one mid-market rate licensed from Morningstar. The buy/sell feature needs a different source.
3. **Real buy/sell rates are per provider and per channel, and "buy/sell" labelling flips between bank and customer perspective** (Medium-High). This is the biggest mis-set risk (A3).
4. **The exact combination the user wants (buy/sell targets in either direction) was not found among 9 competitors** (Medium). Xe and Wise are mid-market only; banks restrict alerts to the favourable direction.
5. **Users distrust alerts mainly because the alerted rate isn't what they get, and alerts are unreliable or opaque about re-firing** (P1 High; others Medium to Low).

**Key recommendations:** treat the data source as a named, pluggable provider (R1); show rate type, source and time everywhere (R2); state direction as an outcome in customer-perspective language (R3); allow both directions with clear intent (R4); trigger on crossing and give a visible one-off/re-arm lifecycle (R5, R6); use server-side checks and high-priority push with a fallback channel (R8).

**User decisions needed before design starts:** (1) data source: option a, b, c or d in §11; (2) the meaning of buy/sell plus which bank or money changer and channel; (3) currencies and country; (4) personal tool or product; (5) platform; (6) permission to recruit 5–8 real participants (the user can be participant 1). Also: allow `policies.google.com`, `support.google.com` and `www.google.com` in network settings so the Google pages can be re-read in full before G1 is finalised.
