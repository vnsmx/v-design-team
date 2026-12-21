# Research Addendum 01: KL Money Changer as the data source

> Owner: UX Researcher · Version: v1 · Date: 2026-12-17 · Status: submitted to the Design Manager
> Extends `research-report.md` (G1 approved with conditions, `05-reviews/review-01.md`). This addendum does not replace the report. Labels follow CLAUDE.md §5. Source IDs continue from the report (S39 onwards, §9).

## 0. Evidence summary

| Source type | Used? | Detail |
|---|---|---|
| Real participant data | No | None supplied |
| Full-page captures of the source site | Yes | 7 pages captured with curl by the Design Manager on 2026-12-17, in `02-research/sources/klmc-raw/`. These are **full-page reads**, unlike the excerpt-only evidence in the main report |
| Desk research (web search) | Yes | Search-engine excerpts only. `play.google.com` could not be fetched (DNS blocked in this session) |
| Assumptions / expert judgement | Yes | Labelled throughout |

> **No real participant data yet. User-facing findings below are [EXPERT] / [ASSUMPTION].**
>
> **Snapshot limitation.** All rate data comes from **one capture on one day** (2026-12-17), covering **two currencies (USD, SGD)**, one shop page and one location page. The README does not record the capture time. Anything about how often the data updates is an inference from a single snapshot.

### Research questions for this addendum
1. What does klmoneychanger.com provide (currencies, shops, fields, units, timestamps, update frequency)?
2. How do its "We Buy / We Sell" labels map to what the customer gets or pays? (A3, R3)
3. It aggregates many shops. What does that mean for the alert model?
4. What do its terms, disclaimer, API and robots.txt say about automated use?
5. What data-quality risks exist, and how should the design show them? (builds on R2)
6. Is the KL Money Changer Android app, or anything else in Kuala Lumpur, a direct competitor with rate alerts?
7. What must the user decide next?

---

## 1. What the source provides

| # | Finding | Label | Evidence | Confidence |
|---|---|---|---|---|
| F1 | **38 currencies are listed**, each against MYR, in four groups: Asia Pacific (19: AUD, SGD, JPY, THB, TWD, CNY, HKD, KRW, VND, IDR, NZD, MOP, BND, INR, PHP, LKR, PKR, NPR, BDT); America & Europe (10: USD, GBP, EUR, CHF, CAD, DKK, SEK, NOK, RUB, TRY); Middle East (8: QAR, AED, SAR, JOD, OMR, BHD, KWD, EGP); Africa (1: ZAR). Each currency has its own comparison page at `/compare-rates?n=<CODE>`. | [VERIFIED] | [S39] `home.txt` L63–143; links in `home.html` L181–465 | High |
| F2 | **The navigation menu lists 16 money-changer operators with 36 outlets**, plus 9 "Location" pages (Mid Valley Megamall, Lot 10, Sungei Wang, Bukit Bintang Street, Times Square KL, Pavilion KL, KL Sentral, NU Sentral, 1 Utama). | [VERIFIED] (counted from menu links) | [S39] `home.html` L55–143 | High |
| F3 | **The About page claims more coverage than the comparison tables show.** It says the site provides "The Latest and Updated Forex Feeds based on the 10 Major Banks in Malaysia and over 50 most reputable and selected Foreign Exchange Dealers and their branches". In the captured comparison tables, **USD shows 10 outlets from only 4 operators** (Jalinan Duta ×2, Wawasan Ilham ×5, Taj Muhabath ×2, KL Remit ×1) and **SGD shows 9 outlets** from the same 4 operators. **No banks appear.** | [VERIFIED] for both texts; [EXPERT] that real coverage per currency is much smaller than claimed | [S40] `about-us.txt` L67; [S42] `compare-rates_n_USD.txt` L74–226; [S43] `compare-rates_n_SGD.txt` L74–210 | High for the two captured currencies; unknown for the other 36 |
| F4 | **The menu and the tables don't match.** 5 outlets in the comparison tables are not in the menu (Wawasan Ilham Hero Market Puchong, Giant Seri Kembangan, Chow Kit, Melawati Mall; Taj Muhabath Econsave Balakong). Several menu operators (for example MaxMoney, My Money Master, MV Forex, SkyXchange) do not appear in the USD or SGD tables. | [VERIFIED] | [S39] vs [S42][S43] | High |
| F5 | **Fields per row on a comparison page:** Money Changer (operator plus outlet), Unit (e.g. "1 USD"), "We Buy MYR", "We Sell MYR", Last Update (date and time to the minute). Each row expands to show the outlet's address, a Google Maps link, phone number(s) and opening hours (for example "9.30 AM TO 7.00 PM", "9.30 AM TO 3.00 AM"). | [VERIFIED] | [S42] `compare-rates_n_USD.html` L185–221 | High |
| F6 | **Units vary by currency.** USD and SGD are quoted per **1** unit. The MaxMoney Mid Valley page quotes EGP per **100**. JPY, KRW, IDR and VND pages were not captured, so their units are unknown. Because the unit is a per-row column, per-shop differences for the same currency are structurally possible, but none were observed. | [VERIFIED] (1 USD, 1 SGD, 100 EGP); [ASSUMPTION] (other currencies, per-shop variation) | [S42] L76; [S44] `maxmoney_midvalley-megamall.txt` L88 | Medium |
| F7 | **The rates are served as plain HTML** in a table (`id="showrate"`), rendered by the server. No API, JSON feed or RSS link appears in any captured page. The site uses Cloudflare (a `/cdn-cgi/` Cloudflare script on every page), Google Analytics and Google AdSense. | [VERIFIED] | [S42] `compare-rates_n_USD.html` L13–24, L162–168, L185, L504 | High |
| F8 | **Comparison tables appear to be sorted by "We Sell", lowest first**, which is the best price for a customer *buying* foreign currency. USD runs 4.1900 → 4.2500 and SGD runs 3.2200 → 3.2800. Ties are not ordered by "We Buy". | [VERIFIED] (order as captured); [EXPERT] (the sort key, inferred from 2 pages) | [S42][S43] | Medium |
| F9 | **Update timing (one snapshot).** In the USD table, the timestamps are 2026-12-17 3:00 PM (7 outlets), 12:17 PM (1) and 10:45 AM (2). Every Wawasan Ilham and Jalinan Duta outlet shows exactly 3:00 PM, and both Taj Muhabath outlets show 10:45 AM. Each shop has the same timestamp for USD and SGD. This suggests **timestamps are per shop (or per operator), not per currency**, and that some operators update all outlets at once. The site calls its data "daily foreign currency exchange rates". **The actual update frequency cannot be determined from one snapshot.** | [VERIFIED] (timestamps, "daily" wording); [EXPERT] (per-operator batching); unknown (frequency) | [S42][S43]; disclaimer [S39] L163 | Low for frequency |
| F10 | **Rates differ a lot between shops, and so do the shops' margins.** USD "We Sell" ranges from 4.1900 to 4.2500 (about 1.4%). USD "We Buy" ranges from 4.0800 to 4.1650 (about 2%). A shop's own buy/sell gap ranges from 0.0250 (Jalinan Duta Masjid India, Taj Muhabath) to 0.1700 (Wawasan Ilham Melawati Mall), roughly 0.6% to 4% of the rate. SGD shows the same pattern. | [VERIFIED] (figures); arithmetic by researcher | [S42][S43] | High (for this snapshot) |

**What F10 means** [EXPERT]: on the day captured, *which shop* you use moved the price by up to about 1.4–2%. That is likely as large as, or larger than, many day-to-day market moves. The design therefore can't treat "the USD rate" as one number. The shop is part of the rate.

---

## 2. Buy/sell labelling: mapping to the customer's view

The site labels columns from the **money changer's side**: "We Buy MYR" and "We Sell MYR" on comparison pages [S42 L190–191], and "We Buy RM" and "We Sell RM" on the shop page [S44 L77–80]. "MYR" and "RM" here name the currency the price is quoted in. They do **not** mean the shop is buying ringgit. A literal reading ("we buy MYR") could suggest that, which is a second source of confusion.

**How we know which way round it is** [EXPERT, High]: in every captured row, "We Buy" is lower than "We Sell" (for example 4.1650 vs 4.1900). A dealer buys low and sells high. The only consistent reading is that "We Buy" is what the shop pays you for 1 unit of foreign currency.

| Customer's goal | Example | Site column | What it means to the customer | Better for the customer when the number is… | Best value in the USD snapshot |
|---|---|---|---|---|---|
| **I sell foreign currency** (e.g. back from a trip, converting USD notes to ringgit) | You hand over 1 USD | **"We Buy"** | RM you **receive** per unit | **Higher** | 4.1650 (Jalinan Duta Masjid India; Taj Muhabath ×2) |
| **I buy foreign currency** (e.g. before a trip, paying ringgit for USD notes) | You receive 1 USD | **"We Sell"** | RM you **pay** per unit | **Lower** | 4.1900 (5 outlets) |

The site's own colour coding (green for "We Buy", red for "We Sell", in `compare-rates_n_USD.html` L202–203) reflects the shop's side, not whether a rate is good for the customer. [VERIFIED] for the colours; [EXPERT] for the interpretation.

### A3 verdict (updated)

| # | Assumption | Previous verdict | Updated verdict | Confidence |
|---|---|---|---|---|
| A3 | "Buying/selling" means a bank or money changer's rate from the user's point of view | Plausible but ambiguous | **Half resolved.** The *source's* convention is now known: shop-side labels, and the mapping above is certain. What the *user* means by "buying" and "selling" is **still unconfirmed** (see Q5). It is most likely the customer's side (the brief speaks of "me" buying and selling), but this is an [ASSUMPTION]. | Source mapping: High. User's meaning: Medium |

### What this means for R3 (strengthened) [EXPERT]
- **Never show "We Buy" or "We Sell" as a label.** Translate them to the customer's view: "You sell USD: you get RM 4.1650 per 1 USD" and "You buy USD: you pay RM 4.1900 per 1 USD".
- **The favourable direction depends on the side.** For selling, higher is better. For buying, lower is better. R4's "unfavourable target" hint must use the right rule for each side. For example, "Alert me when buying USD costs **more** than RM 4.25" is an unfavourable-direction alert, and the design should state that.
- If the app ever shows the source's labels (for example in a "view on klmoneychanger.com" link or a data detail), place the customer-view translation next to them.

---

## 3. One rate or many? Options for the alert model

The source is an aggregator. For any currency and side, there are as many rates as there are listed outlets (10 for USD on this day). The alert has to say *which* rate it watches. The options are below; this addendum does not choose between them.

| Option | How it works | Pros | Cons / risks | Fits which proto-persona |
|---|---|---|---|---|
| **A. One specific outlet** ("my usual changer") | Watch one row, e.g. Jalinan Duta Masjid India, "We Sell" USD | Simplest mental model; the rate is the one the user would actually walk in for; matches the brief's "my target" | If the outlet stops updating or drops off the list (see F4 and the MaxMoney placeholder in §5), the alert silently goes dead; misses better rates elsewhere; the user's usual shop may not be listed at all | PP1 Personal Watcher (if they have one usual shop) |
| **B. Best rate across all listed outlets** | Watch the max "We Buy" or min "We Sell" for the currency | Highest value; matches the site's own "compare" purpose | The best outlet may be far away, closed (hours differ: one shop closes at 7 PM, another at 3 AM) or stale (a 10:45 AM rate vs a 3:00 PM rate); a single bad row can trigger it (see the 0.0000 risk in §5); the shop changes from alert to alert, so the notification must name it | PP3 Trip Planner (flexible on where) |
| **C. Best rate within a user-chosen set or area** | The user picks favourites (e.g. 2–3 outlets near home or work) or an area | Balances value and convenience; contains the impact of a bad row | More setup work; the site has no structured "area" field for comparison rows (only address text, and the 9 Location pages carried no rates in the capture [S45]), so the area would have to be built from addresses or picked by the user | PP1, PP2 Remitter (if cash-based) |
| **D. One operator, any outlet** (e.g. "any Wawasan Ilham") | Best rate among one operator's outlets | Fits loyalty to a brand | Rates differ widely between one operator's outlets (Wawasan Ilham USD "We Buy" ranges from 4.0800 to 4.1450), so "the operator's rate" is not one thing | Weak fit |

**Cross-cutting implications** [EXPERT]
- Every alert and notification must name the **outlet** and its **as-of time**, whichever option is chosen. R2 and R7 now need an outlet field.
- Options B and C should skip rows that are stale or that look like placeholders before computing "best" (see §5).
- Options can be combined: A can be the default, with an optional "also tell me if any shop beats it". That adds complexity, and nothing has validated it yet. [ASSUMPTION]

---

## 4. Terms, legal and feasibility

> **This is not legal advice.** The points below are research findings and professional judgement only. A public product should get advice from someone qualified in Malaysian law.

### 4.1 What the site says (exact quotes from the captures)

**Site-wide footer disclaimer** (same text on every captured page, e.g. `home.txt` L162–170 [S39]):
> "This website served as a informative site that provides daily foreign currency exchange rates offered by various money changers in Kuala Lumpur, Malaysia. Information displayed on this website are intended as general guidelines and comparison only, thus we do not guarantee the accuracy of the content. While we make every effort to ensure that the information provided by our website is up-to-date, we do not guarantee the accuracy of these rates, nor can we be held liable for any losses that are incurred upon acting on this information. All logos, brands, trademarks and products name referred in this website are the property of the respective trademark holders. We do not represent, affiliated nor associated with any of the money changers listed here."

**Rate-table disclaimer** (comparison and shop pages, e.g. `compare-rates_n_USD.txt` L63–66 [S42]):
> "Rates are volatile and are subjective to change. We do not guarantee the discrepency on an updated rate by the store. You are advice to check with the respective money changer before heading to the store"

**About page** [S40, `about-us.txt` L69]:
> "Please note that we remain committed to solely provide the online committee with informative monetory contents and are not affiliated to any local or international financial insitutions. All information contains in this website, though accurately presented, is solely for reference purpose only."

**Contact page** [S41, `contact-us.txt` L66–69]: the page invites "marketing and advertising collaboration" with "financial-sector clients". The contact email is hidden in the capture by Cloudflare's email protection (it shows as "[email protected]"), so the address can't be read from the capture. It would need to be read in a browser.

(Spelling and grammar in the quotes are as published.)

### 4.2 What is and isn't published

| Item | Finding | Label | Source |
|---|---|---|---|
| Public API or data feed | **None found.** No API, JSON or RSS link on any captured page; a web search found no API or developer page for the site | [VERIFIED] (absent from captures); [EXPERT] (search found nothing, which isn't proof it doesn't exist) | [S39–S45]; search [S53] |
| Terms of use / privacy policy | **None linked.** The footer of every captured page links only "About Us", "Contact Us" and the Google Play app | [VERIFIED] | e.g. `compare-rates_n_USD.html` L490–495 |
| robots.txt | Returns a 404 page, so no robots rules are published | [VERIFIED] (per capture README) | `klmc-raw/README.md` L3 [S46] |
| Bot protection | The site is served through Cloudflare. Automated requests may be challenged or rate-limited | [VERIFIED] (Cloudflare in use); [ASSUMPTION] (blocking behaviour) | [S42] L504 |
| Own app | The footer links to an Android app, `com.klmoneychanger` on Google Play | [VERIFIED] (the link exists) | [S42] L493 |

### 4.3 Feasibility and permission judgement
- **Technically feasible, but fragile.** The rates are in a stable-looking HTML table, one page per currency. An app could read them. Any layout change would break the parser without warning, and Cloudflare may block automated requests. [EXPERT] Medium confidence.
- **No terms is not the same as permission.** The site compiles the rates itself, and its disclaimer says it is not affiliated with the money changers. Re-publishing its data in another app, especially a public one, may raise database, copyright or unfair-competition questions. The site also has its own competing app (§6), which makes a data-sharing agreement for a public product less likely. [ASSUMPTION]
- **Recommended stance** [EXPERT]:
  - *Personal tool:* low-frequency reads (about the site's apparent update pace, not every minute) are lower risk. It is still good practice to ask the site owner, and the request is cheap.
  - *Product for others:* get the site owner's **written permission** or a data agreement before building on this source. Ideally also get direct feeds from the money changers, some of whom have their own websites (for example MaxMoney [S54]; not checked for rate data).
  - Either way, keep the data provider **pluggable** (R1). If permission is refused or the site changes, the core of the app is blocked. That risk is already recorded in 01-direction §10.
- **Even automated monitoring for research** (for example hourly captures to measure update frequency, §7) is automated collection. It should be agreed by the Design Manager and user first. [EXPERT]

---

## 5. Data-quality risks and how the design should show them (builds on R2)

| # | Risk | Evidence | Label | Severity | Design response [EXPERT] |
|---|---|---|---|---|---|
| D1 | **Stale outlets.** Rates in the same table were last updated hours apart (10:45 AM vs 3:00 PM), and update frequency is unknown | [S42][S43] | [VERIFIED] (timestamps); [ASSUMPTION] (how stale is "too stale") | High | Show the outlet's own "updated <time>" beside every rate and in every alert, as a relative age ("4 h ago") plus the absolute time. Flag rates not updated since the outlet's opening time today, or older than a threshold set from real update data (§7). Don't count stale rows towards "best rate" (options B/C) |
| D2 | **Placeholder rows that look like rates.** The MaxMoney Mid Valley page shows one row, EGP, with "0.0000 / 0.0000" and last update "1970-01-01 7:30 AM" (an empty-date default) | [S44] `maxmoney_midvalley-megamall.txt` L82–92 | [VERIFIED] | **Critical** if parsed naively: a "buy when it costs ≤ X" alert would fire on 0.0000 | Treat a zero rate, or any date before a sanity floor, as "no data". Never trigger on it. Show "No current rate from this shop" |
| D3 | **Units differ** (1 USD vs 100 EGP; others unknown) | [S42][S44] | [VERIFIED] / [ASSUMPTION] | High (a target entered per 1 unit against a per-100 rate is 100× off) | Always show the unit next to the rate ("RM 4.1900 per 1 USD"). The target input uses the same unit as displayed. Store rates normalised. Detect and flag when an outlet's unit changes |
| D4 | **Shop-side, inconsistent labels** ("We Buy MYR" vs "We Buy RM") | [S42][S44] | [VERIFIED] | High (direction errors, P6) | Customer-view language only (§2, R3) |
| D5 | **The counter rate may differ from the listed rate.** The site itself says "check with the respective money changer before heading to the store" | [S42] disclaimer | [VERIFIED] | High (P1: the alerted rate isn't the rate you get) | Put a **"Call to confirm"** action (phone numbers are in the data [S42]) and **directions** (Google Maps link) in the alert detail. Use honest copy: "Listed rate. Confirm with the shop before you go." |
| D6 | **Shop may be closed** when the alert fires. Hours vary by outlet, and some run past midnight ("9.30 AM TO 3.00 AM") | [S42] | [VERIFIED] (hours); [EXPERT] (impact) | Medium | Show "Open now / Closes at / Opens at" from the hours field. Parsing must handle hours that run past midnight. Hours are free text, so the parser must handle that format |
| D7 | **Coverage changes.** Outlets appear in the tables but not the menu, and vice versa (F4); a shop may stop being listed | [S39][S42] | [VERIFIED] (mismatch); [ASSUMPTION] (churn over time) | Medium | Build the outlet list from the comparison pages, not the menu. If a watched outlet disappears, set the alert to an "Unavailable" state and tell the user, rather than letting it sit silently |
| D8 | **Channel isn't stated.** The captures don't say "cash" or "notes" explicitly, but the context (licensed money-changer counters, "heading to the store") implies walk-in cash. Whether rates differ by amount or note denomination isn't stated | [S39][S42] | [EXPERT] (cash counter); [ASSUMPTION] (no amount tiers) | Medium | Label the rate type as "Money changer counter rate (cash)". Note that large amounts may get a different rate. Confirm with the user (Q3) |
| D9 | **Coverage is narrower than claimed** (F3): 4 operators for USD on the capture day; no banks seen | [S40][S42] | [VERIFIED] | Medium | Don't promise "all KL money changers" or "banks". Say "shops listed on klmoneychanger.com" |

---

## 6. Competitor note (update to report §6)

| Competitor | What is known | Rate alerts? | Label | Source |
|---|---|---|---|---|
| **KL Money Changer Android app** (`com.klmoneychanger`), same owner as the data source | The site footer links to it on Google Play. **I could not read the listing.** `play.google.com` does not resolve in this session, and web searches returned no listing or review for this package or title | **Unknown.** Whether it has alerts, when it was last updated, install count and ratings are all unverified | [VERIFIED] (the link exists); everything else unknown | [S42] L493; searches [S53] |
| **CurrenSeek** (Malaysia) | Locates nearby money changers and shows "street" rates; a 2018/19 article says it covers more than 100 money changers and banks; an app-store listing found via search was last updated in **May 2021**, so its current status is unclear | **Yes, per marketing copy:** "set an alert to be notified when rates dip in your favour" (favourable direction only, per the wording). Trigger logic is unverified | [VERIFIED] (search excerpts) | [S47][S48][S49] |
| **Merchantrade eForex** (Malaysia) | Money-changer app (2016–2017 coverage). Alerts for a user-set "high" or "low" level by email, app notification and SMS; rates could be locked in the app. A 2019 forum user reported alerts arriving before the target was reached (anecdotal). Current availability unverified | **Yes, high or low**, but on Merchantrade's own rates only, not across shops | [VERIFIED] (search excerpts, 2016–2019 sources) | [S50][S51][S52][S55] |

**Effect on the gap claim (report I8)** [EXPERT]: Merchantrade's "high or low" alert means *either-direction* alerts on a money changer's rate have existed in Malaysia before, on one provider's rates. The gap narrows to this: **either-direction buy/sell alerts on rates aggregated across many independent shops.** Confidence in the gap stays **Medium**. It falls to Low if the KL Money Changer app turns out to have alerts. **Highest-priority competitor check: read the `com.klmoneychanger` listing and install the app**, which needs `play.google.com` allowed or a manual check by the user.

---

## 7. Recommendation changes

| # | Change | Based on | Priority |
|---|---|---|---|
| R1 (updated) | Provider = klmoneychanger.com, shown as "Source: klmoneychanger.com · <Operator – Outlet>". Keep the provider layer pluggable because permission and site stability are unresolved | §4, D7 | Must |
| R2 (updated) | Every rate shows the **outlet, unit, and outlet-level as-of time** (relative and absolute). Stale and placeholder rows are visibly flagged and never trigger alerts | D1–D3 | Must |
| R3 (strengthened) | Translate "We Buy" to "You sell <CCY>: you get RM x per <unit>" and "We Sell" to "You buy <CCY>: you pay RM x per <unit>". Never show the raw labels without the translation | §2 | Must |
| R4 (refined) | The favourable direction depends on the side: **higher is better when selling, lower is better when buying**. The "this alerts you if it gets worse" hint must follow that rule | §2 | Must |
| R7 (updated) | Notification and alert detail include outlet, as-of time, open/closed status, **Call to confirm** and **Directions** | D5, D6 | Must |
| R8 (updated) | Server-side polling at a modest rate (in line with the source's update pace, once measured), subject to the site owner's permission | §4.3 | Must |
| R9 (replaced) | Instead of "market hours", use **shop opening hours** per outlet. Weekend and public-holiday update behaviour is unknown; measure it | D6, F9 | Should |
| R10 (demoted) | The "mid-market ± spread" estimate mode is not needed while a real buy/sell source exists. Keep it only as a fallback if access to klmoneychanger.com is lost | §4 | Won't (for now) |
| R12 (new) | The alert scope (one outlet / best overall / best in my set) is a **user decision** (§3). The design should not assume one before the user answers Q2 | §3 | Must (decision first) |
| R13 (new) | If a watched outlet disappears or stops reporting, the alert moves to an "Unavailable" state and the user is told | D7 | Should |

### Validation needed (additions to report §10)

| Question | Method | Size | Notes |
|---|---|---|---|
| How often do outlets actually update, including weekends? Do units differ between shops? | Low-frequency repeated captures of the user's chosen currency pages (e.g. hourly, during opening hours, for 7–14 days) | 1 site, 2–5 currencies | **Needs the Design Manager's and user's agreement first** (§4.3). A manual alternative: the user checks the site 3× a day for a week |
| Does the listed rate match the counter rate? | The user (participant 1) records the listed rate and the rate actually given on 3–5 real visits or phone calls | 3–5 transactions | Measures how big the D5 risk is |
| Which alert scope (A/B/C) do people expect? Do they read the customer-view labels correctly? | Fold into the planned 5–8 interviews and the low-fi usability test (report §10) | 5–8 | Show a real comparison table and ask people to read it |
| What does the KL Money Changer app already do? | Install it and do an expert review | 1 reviewer | Needs `play.google.com` access or the user's device |

---

## 8. Open questions for the user (updated)

1. **Which currencies?** The site lists 38 against MYR. Only USD and SGD were analysed. Coverage varies a lot by currency (USD had 10 outlets on the day captured).
2. **Which shops or areas?** Do you have a usual money changer? Is it in the comparison tables? (For USD, only Jalinan Duta, Wawasan Ilham, Taj Muhabath and KL Remit appeared.) Which alert scope do you want: **A** one outlet, **B** best anywhere, or **C** best among shops you pick (§3)?
3. **Cash only?** These look like walk-in counter rates for banknotes. Do you only exchange cash at a counter, or do you also need bank transfer (TT) rates? The source doesn't cover TT.
4. **"Buying" and "selling":** when you say "buying rate", do you mean the rate at which **you buy** foreign currency? That is the site's "We Sell" column (§2).
5. **Personal tool or product for others?** This decides how strongly we need the site owner's written permission (§4.3).
6. **May we contact the site owner** to ask about permission or a data arrangement? This is an external contact on your behalf. The email address has to be read from the live site.
7. **Network access:** may `play.google.com` be allowed so the KL Money Changer app listing can be reviewed? Alternatively, you could install it and share screenshots.
8. Still open from the report: platform (iOS/Android) and recruiting 5–8 real participants.

## 9. Sources (this addendum)

Captures were fetched on 2026-12-17 by the Design Manager. They are full-page reads, stored in `02-research/sources/klmc-raw/`. Web items are search excerpts only, as in the main report.

- [S39] KL Money Changer home, https://www.klmoneychanger.com/ (`home.txt`, `home.html`): currencies, menu, footer disclaimer, app link (F1, F2, F4, §4.1)
- [S40] About Us, https://www.klmoneychanger.com/about-us (`about-us.txt`): coverage claim, "not affiliated" statement (F3, §4.1)
- [S41] Contact Us, https://www.klmoneychanger.com/contact-us (`contact-us.txt`): advertising focus, obfuscated email (§4.1)
- [S42] Compare USD, https://www.klmoneychanger.com/compare-rates?n=USD (`compare-rates_n_USD.txt`, `.html`): table fields, rates, timestamps, hours, table disclaimer, Cloudflare, Play link (F3–F10, §2, §5)
- [S43] Compare SGD, https://www.klmoneychanger.com/compare-rates?n=SGD (`compare-rates_n_SGD.txt`): rates, timestamps (F3, F8–F10)
- [S44] MaxMoney Mid Valley, https://www.klmoneychanger.com/maxmoney/midvalley-megamall (`maxmoney_midvalley-megamall.txt`, `.html`): "We Buy RM" label, 100-unit EGP, 0.0000 / 1970-01-01 placeholder (F6, D2)
- [S45] Mid Valley location page, https://www.klmoneychanger.com/money-changer-mid-valley (`money-changer-mid-valley.txt`): 8 shops with addresses and hours, no rates (§3 option C)
- [S46] robots.txt, https://www.klmoneychanger.com/robots.txt: 404 per `klmc-raw/README.md` (§4.2)
- [S47] CurrenSeek, AppFollow iOS listing, https://apps.appfollow.io/ios/currenseek/1124881203?country=us: "Set Alerts… when rates dip in your favour" (§6)
- [S48] CurrenSeek, Android listing mirror, https://appwisp.com/app/android/com.intuitiveasset.currenseek: same wording; last updated May 2021 per search excerpt (§6)
- [S49] The Edge Malaysia, "eServices: Forex rates at your fingertips" (2018/19), https://theedgemalaysia.com/article/eservices-forex-rates-your-fingertips: CurrenSeek coverage claim (§6)
- [S50] Lowyat.NET (2017), eForex by Merchantrade, https://www.lowyat.net/2017/132522/eforex-merchantrade-wants-change-way-change-money: Rate Alert feature (§6)
- [S51] Free Malaysia Today (2016), https://www.freemalaysiatoday.com/category/nation/2016/05/26/travel-plans-made-easy-with-eforex-by-merchantrade: "high" or "low" alerts by email and app (§6)
- [S52] iMoney, https://www.imoney.my/articles/5-reasons-an-online-foreign-exchange-service-is-the-way-forward: SMS, email or app alert (§6)
- [S53] Web searches on 2026-12-17 for "KL Money Changer" app / com.klmoneychanger, and for klmoneychanger.com terms or API: **no relevant results**. WebFetch of https://play.google.com/store/apps/details?id=com.klmoneychanger failed (host not resolvable in this session) (§4.2, §6)
- [S54] MaxMoney privacy policy (shows the operator has its own site), https://www.maxmoney.com/my/privacy: search result title only; rate data not checked (§4.3)
- [S55] Lowyat forum thread (2019) on eForex alerts firing early, https://forum.lowyat.net/topic/4766860/all: anecdotal (§6)

---

## Handoff summary for the Design Manager

**No real participant data yet. The source findings rest on one-day, full-page captures of two currencies.**

**Top findings**
1. **The site has real per-shop buy/sell counter rates, but for far fewer shops than it claims** (High for USD/SGD). USD: 10 outlets from 4 operators, and no banks, against a claimed "10 Major Banks… over 50… Dealers". 38 currencies are listed. Fields are outlet, unit, We Buy, We Sell, last update, plus address, phone, hours and a map link.
2. **The labels are shop-side and can be mapped with certainty** (High). "We Buy" = what you get when you sell foreign currency (higher is better). "We Sell" = what you pay when you buy it (lower is better). A3 is resolved for the source. The user's own meaning is still to be confirmed (Medium).
3. **There is no single rate.** Shop choice moved the USD rate by about 1.4–2% on the day captured (High). The alert must watch a named outlet, the best overall, or the best in a set. This is a user decision (R12).
4. **There's a critical data trap:** a shop page showed "0.0000" with a "1970-01-01" date as a placeholder. A naive buy-side alert would fire on it (High). Units also vary (1 USD vs 100 EGP).
5. **Feasibility is technical yes, permission unknown** (Medium). The data is plain HTML. There is no API, no terms page and no robots rules. The site is behind Cloudflare, disclaims accuracy and affiliation, tells users to check with the shop first, and runs its own Android app. That app is a direct competitor whose alert features are **unknown**.

**Changes to recommendations:** R1, R2, R7 and R8 updated; R3 and R4 strengthened with the side-dependent "better" rule; R9 replaced (shop hours, not market hours); R10 demoted; new R12 (alert scope is the user's decision) and R13 (an "Unavailable" state when an outlet drops out).

**Decisions needed from the user:** currencies; usual shop(s) and alert scope A/B/C; cash only; confirm what "buying" means; personal vs product; permission to contact the site owner; allowing `play.google.com` (or sharing app screenshots); agreeing to any repeated automated captures for measuring update frequency.
