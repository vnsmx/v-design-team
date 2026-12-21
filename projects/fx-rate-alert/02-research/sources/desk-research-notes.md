# Desk research notes: data source (A1, A2, A5) and alert behaviour

> Owner: UX Researcher · Date: 2026-12-17
> **Method limitation (important):** in this session WebFetch was blocked for every domain tried (support.google.com, policies.google.com, groups.google.com, xe.com, wise.com, apps.apple.com, parallel.ai). All evidence below comes from **WebSearch result excerpts** of the cited URLs, not from full-page reads. Items are tagged `[VERIFIED-excerpt]` in these notes and `[VERIFIED]` in the report with this caveat. Before G1 sign-off on the data-source decision, the key Google pages (ToS, GOOGLEFINANCE help, Finance disclaimer) should be re-read in full once those domains are allowed in the session's network settings.

No real participant data was available. Nothing here is user feedback.

---

## 1. Does Google have a public or official FX API? (A1)

| # | Note | Label | Source |
|---|---|---|---|
| D1 | Google Finance API was deprecated in 2011 and shut down in Oct 2012 (Google Groups announcement "Google Finance APIs and Tools to be shut down in October"). | [VERIFIED-excerpt] | https://groups.google.com/g/google-finance-apis/c/q-DbjbzQDGQ |
| D2 | Several secondary sources state Google offers no public, supported exchange-rate or currency-conversion API today; scraping and unofficial libraries are the usual workaround, and these break (e.g. a Ruby gem documents a `GoogleCurrencyCaptchaError` when Google returns a CAPTCHA instead of a rate). | [VERIFIED-excerpt] (secondary) | https://allratestoday.com/blog/is-there-a-google-currency-api/ ; https://scrapebadger.com/blog/google-finance-api-what-happened-to-it-and-what-to-use-in-2026 ; https://github-redirect.dependabot.com/RubyMoney/google_currency |
| D3 | Note: allratestoday.com is itself an FX API vendor, so it has a commercial interest. Used only for the "no official API" point, which is corroborated by D1. | [EXPERT] | – |

## 2. Google Terms of Service and scraping (A1)

| # | Note | Label | Source |
|---|---|---|---|
| D4 | Google ToS (archived version effective 22 May 2024) prohibit "using automated means to access content from any of our services in violation of the machine-readable instructions on our web pages (for example, robots.txt files…)". | [VERIFIED-excerpt] | https://policies.google.com/terms/archive/20240522?hl=en-IN |
| D5 | A secondary legal article states Google's robots.txt disallows `/search` for all user agents, so automated querying of Search would breach D4. It also says the clause carries into a 2026 ToS version. I could not confirm the current ToS text directly. | [VERIFIED-excerpt] (secondary) | https://parallel.ai/articles/is-scraping-google-legal |
| D6 | Google publicly stated (2016) that automated queries to Google are against its ToS. | [VERIFIED-excerpt] | https://seroundtable.com/google-warns-automated-queries-23135.html ; https://www.searchenginejournal.com/google-warns-automated-queries-mean-third-party-tools/181385/ |
| D7 | Google sued SerpApi in Dec 2025 (N.D. Cal.), alleging DMCA §1201 circumvention of its "SearchGuard" anti-scraping protection (introduced Jan 2025). Case reportedly still active in early 2026. | [VERIFIED-excerpt] | https://blog.google/technology/safety-security/serpapi-lawsuit/ ; https://searchengineland.com/google-sues-serpapi-466541 ; https://www.computerworld.com/article/4136288/serpapi-fights-back-against-google-lawsuit.html |

## 3. GOOGLEFINANCE in Google Sheets (A1)

| # | Note | Label | Source |
|---|---|---|---|
| D8 | GOOGLEFINANCE supports currency pairs, e.g. `=GOOGLEFINANCE("CURRENCY:USDEUR")`. | [VERIFIED-excerpt] | https://support.google.com/docs/answer/3093281 |
| D9 | Help page: "Quotes are not sourced from all markets and may be delayed up to 20 minutes. Information is provided 'as is' and is solely for informational purposes, not for trading purposes or advice." | [VERIFIED-excerpt] | https://support.google.com/docs/answer/3093281 |
| D10 | Help page: currencies have no trading windows, so open/low/high/volume don't return for currency pairs. A `datadelay` attribute reports the actual delay. | [VERIFIED-excerpt] | https://support.google.com/docs/answer/3093281 |
| D11 | Help page: historical data cannot be downloaded or accessed via the Sheets API or Apps Script (returns #N/A). | [VERIFIED-excerpt] | https://support.google.com/docs/answer/3093281 |
| D12 | Google Workspace Updates blog (Sept 2016): when historical access was removed, *current* data "will still be" downloadable and accessible via Apps Script or an API. | [VERIFIED-excerpt] | https://workspaceupdates.googleblog.com/2016/09/historical-googlefinance-data-no-longer.html |
| D13 | Developer reports conflict over whether Apps Script reads GOOGLEFINANCE values reliably (2018 Stack Overflow #REF!/#N/A, "Won't Fix (Intended behavior)"; 2022 blog says values could be read). Behaviour in 2026 not verified. | [VERIFIED-excerpt] (mixed, unofficial) | https://tanaikech.github.io/2022/05/18/report-obtaining-values-from-googlefinance-using-google-apps-script ; https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/50477309/getvalues-sometimes-returns-ref |

## 4. What Google shows and where it comes from (A2)

| # | Note | Label | Source |
|---|---|---|---|
| D14 | Google Finance disclaimer page (regional variants): "Currency and cryptocurrency prices provided by Morningstar"; global currencies listed with a 3-minute delay. | [VERIFIED-excerpt] | https://www.google.ca/googlefinance/disclaimer ; https://www.google.com/intl/en/googlefinance/disclaimer/ |
| D15 | ICAEW library guide: currency prices on Google Finance are provided by Morningstar. | [VERIFIED-excerpt] | https://www.icaew.com/library/research-guides/current-and-historical-exchange-rates |
| D16 | Secondary sources describe Google's figure as the interbank / mid-market benchmark: the midpoint between buy and sell, and the rate consumers get usually includes a markup. | [VERIFIED-excerpt] (secondary) | https://bali.live/p/why-dont-exchange-rates-on-converters-like-google-match-what-you-see-at-currency-exchange-offices ; https://joingerald.com/learn/banking--payments/google-currency-converter ; https://monzo.com/currency-converter/gbp-to-aud |
| D17 | No source found that shows Google publishing separate buy and sell (bid/ask or bank counter) rates. Absence of evidence, so stated as a finding with Medium-High confidence, not as proof. | [EXPERT] | – |

## 5. Alternative data sources

| # | Note | Label | Source |
|---|---|---|---|
| D18 | ECB euro reference rates: updated around 16:00 CET each working day; "published for information purposes only. Using the rates for transaction purposes is strongly discouraged." | [VERIFIED-excerpt] | https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html ; https://www.ecb.europa.eu/stats/exchange_rates/html/index.en.html |
| D19 | Frankfurter: free, open-source, no API key; ECB and (per official site) many other central-bank sources; public instance rate-limited to curb abuse; daily data; self-hostable. | [VERIFIED-excerpt] | https://frankfurter.dev/llms.txt ; https://github.com/lineofflight/frankfurter |
| D20 | Open Exchange Rates FAQ: plans update hourly (higher tier faster; sources conflict between 5 and 10 min); "does not currently provide bid/offer (buy/sell) spread values"; bid-ask only on custom VIP levels. Free plan USD base only (third-party). | [VERIFIED-excerpt] | https://openexchangerates.org/faq/ ; https://openexchangerates.org/signup |
| D21 | Bank of Mauritius republishes *indicative* buy/sell rates submitted by local banks and forex dealers, split by channel (TT, DD, notes, TC), with an RSS variant. Shows that real buy/sell rates differ by channel and provider. | [VERIFIED-excerpt] | https://www.bom.mu/markets/foreign-exchange/indicative-exchange-rate |
| D22 | Bloomberg site rates use a composite best bid/ask from many providers (contrast to mid-only). | [VERIFIED-excerpt] | https://www.bloomberg.com/help/question/source-exchange-rates-site/ |

## 6. Update frequency, market hours, delivery (A5, RQ6)

| # | Note | Label | Source |
|---|---|---|---|
| D23 | Spot FX trades 24h a day, 5 days a week: roughly Sunday 22:00 UTC to Friday 22:00 UTC (shifts with daylight saving), with a weekend break. | [VERIFIED-excerpt] | https://www.forex.com/en/news-and-analysis/forex-market-hours/ ; https://uk.tradingview.com/education/tradingsession/ |
| D24 | Android Doze/App Standby defer background CPU and network work; for notifications users must see immediately, docs recommend FCM high-priority messages. So device-side polling is unreliable; server-side checking plus push is the documented route. | [VERIFIED-excerpt] | https://developer.android.com/training/monitoring-device-state/doze-standby |
| D25 | iOS background execution is similarly not guaranteed for periodic polling. Not verified this session. | [EXPERT] | – |
| D26 | Revolut auto-exchange (consumer) skips the fiat exchange if the rate moves more than 0.75% past the target during high volatility. Indicates providers treat fast moves near a target as a real risk. | [VERIFIED-excerpt] | https://finance.yahoo.com/news/revolut-app-now-lets-users-103013378.html |
