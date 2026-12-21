# Competitor and public-review notes

> Owner: UX Researcher · Date: 2026-12-17
> Same limitation as desk-research-notes.md: WebFetch was blocked, so every item is from **search-result excerpts** of the cited URL. I could not open app-store listings or screens, so **how each competitor shows data freshness and source in the UI is mostly unverified** and is marked as such.
> Paraphrases only. No review text is quoted as if from a named person, and no counts or ratings are given because I did not read them.

## Competitors

### C1. Xe (rate alerts, web and app)
- Pick a pair and a target; enter the rate manually or pick a point on the chart. Multiple alerts allowed. [VERIFIED-excerpt] https://help.xe.com/hc/en-gb/articles/360019612078 ; https://www.xe.com/blog/money-transfer/rate-alerts-what-are-they-and-why-should-you-set-one/
- Alerts track the **mid-market** rate; Xe says you won't receive the mid-market rate when sending money. [VERIFIED-excerpt] same help article
- Push if created in app with push enabled, otherwise email; email is the standard channel. [VERIFIED-excerpt] https://help.xe.com/hc/en-gb/articles/360019472077
- No obligation to transfer; to transact at a target you place a separate order. [VERIFIED-excerpt] https://www.xe.com/ratealerts
- Buy/sell: not found. Above/below wording: not verified. Freshness display: not verified.

### C2. Wise (exchange rate alerts)
- Free; notify the moment the rate reaches your threshold, or daily updates. Managed in profile > Notifications; "Manage my alerts" link in emails. [VERIFIED-excerpt] https://wise.com/gb/tools/exchange-rate-alerts ; https://wise.com/help/articles/2487049/can-i-get-rate-alerts
- Tracks mid-market; getting that rate on a transfer is not guaranteed. [VERIFIED-excerpt] same pages
- Buy/sell: none (mid only). Freshness display: not verified.

### C3. Revolut (consumer rate alerts, auto-exchange; Business limit/stop orders)
- Consumer auto-exchange: set target, exchange triggers when reached; achieved rate can differ; skipped if move >0.75% past target in volatility. [VERIFIED-excerpt] https://finance.yahoo.com/news/revolut-app-now-lets-users-103013378.html
- Business: limit orders (buy at price or lower, sell at price or higher), stop orders, automatic alerts. [VERIFIED-excerpt] https://www.revolut.com/business/currency-exchange/
- Community: users ask whether an alert re-fires after the rate crosses again, and how it behaves when the rate oscillates around the target; one user describes an alert as firing when it "matches or drops below". [VERIFIED-excerpt] https://community.revolut.com/t/rate-alerts-how-do-they-really-work/145588
- Community: a cap of 100 alerts across stocks, fiat, crypto is reported by a user. [VERIFIED-excerpt] https://community.revolut.com/t/increasing-the-limit-of-alerts-notifications-for-trading-and-stock-prices/188363

### C4. Western Union (app and web)
- Set from "Set an exchange rate alert" under the rate in a transfer; choose daily alerts, a desired value, or both; manage/delete via Menu > Manage alerts. [VERIFIED-excerpt] https://www.westernunion.com/fr/en/frequently-asked-questions/exchange-rate-alert.html ; https://www.westernunion.com/blog/en/us/how-to-set-up-exchange-rate-alerts/
- The rate you actually get depends on amount and send/receive methods; advises sending as soon as you get the alert. [VERIFIED-excerpt] same FAQ
- Which rate is tracked is not clearly stated in what I could read.

### C5. OFX
- Market exchange-rate alert sign-up for a chosen pair; app shows live rates and history. [VERIFIED-excerpt] https://ofx.com/en-us/forex-news/exchange-rate-alert ; https://ofx.com/en-sg/blog/how-to-keep-track-of-exchange-rates
- Detail on direction, buy/sell and freshness: not verified.

### C6. Bangkok Bank (Thailand), Travel Card rate alert in mobile banking
- Set a preferred rate; notified immediately when reached. **Separate buy and sell-back alerts. A buy alert cannot be set higher than the current rate; a sell-back alert cannot be set lower than the current rate.** [VERIFIED-excerpt] https://www.bangkokbank.com/en/Personal/Digital-Banking/Bualuang-mBanking/How-to-Use/Exchange-Rate-Alert
- Significance: real bank buy/sell rates, but direction restricted to "favourable" only.

### C7. UniCredit (Poland), online currency exchange price alerts
- "Better price" rule: buying, target must be below current; selling, target must be above current. Informational only, no automatic execution. [VERIFIED-excerpt] https://support.unicredit.pl/en/support/solutions/articles/80001218125-information-on-price-alerts-at-the-online-currency-exchange

### C8. HSBC Malaysia, FX alert
- Pick currencies, amount, "Set your target rate"; delivered by SMS, email or both. [VERIFIED-excerpt] https://hsbc.com.my/investments/products/foreign-exchange/mobile-fx/fx-alert
- Whether buy vs sell is chosen: not verified.

### C9. TTRate.com Exchange Rates (Hong Kong money-changer aggregator app)
- Shows buy/sell rates and spreads across money-changer shops, 30–180-day graphs, map; push alerts when shops update rates (described for Hong Kong shops). [VERIFIED-excerpt] https://apps.apple.com/us/app/ttrate-com-exchange-rates/id978607473
- Significance: the nearest public example of **provider-specific street buy/sell rates** plus alerts.

### Others noted, not analysed
- DBS digibank (Singapore): push when a currency has risen since you last bought it (holding-based, not a target). [VERIFIED-excerpt] https://dbs.com.sg/treasures/articles/wealth-feed/keep-with-fx-rates-effortlessly
- iChange (Singapore) compares money changers; mixed reviews about payouts and honouring deals. [VERIFIED-excerpt] https://blog.moneysmart.sg/travel/ichange-money-changer-app-review/
- Standalone alert apps found but not reviewed: FXAlert, CurrencyXT, "Currency Converter・Rate Alerts", Forex Price Alerts.

## Public complaints and forum posts (paraphrased)

| # | Paraphrase | Source | Notes |
|---|---|---|---|
| R1 | A Revolut user says an alert fired once and asks whether it will fire again if the rate re-crosses, and how it behaves when the rate fluctuates around the target. | https://community.revolut.com/t/rate-alerts-how-do-they-really-work/145588 | Single thread, anecdotal |
| R2 | Revolut users report alerts firing when the rate never reached the level, an alert that seemed to disable itself after triggering, and an alert displayed as "below" when set "above". | https://community.revolut.com/t/false-exchange-rate-price-alerts/27695 | Anecdotal, not confirmed by Revolut |
| R3 | A Revolut user calls rate alerts unreliable after an active alert never notified them. | Revolut community, surfaced in search; thread URL not isolated (https://community.revolut.com/t/exchange-rate-notification/11774 is the nearest) | Low confidence on exact thread |
| R4 | A Revolut user reports an auto-exchange executed slightly below their set rate; Revolut's position is that rates aren't guaranteed. | https://community.revolut.com/t/introducing-auto-exchange/82454?page=3 | Anecdotal |
| R5 | A crypto-alert app reviewer complains their alert allowance was used up by one coin bouncing above and below the threshold. | https://grand-screen.com/apps/cryptocurrency-alerting/reviews/ | Crypto, analogous only |
| R6 | A crypto-app reviewer says alerts stopped triggering or were delayed by hours. | https://grand-screen.com/apps/the-crypto-app-news-alerts/reviews/ | Crypto, analogous only |
| R7 | Xe and a Forex alert app both direct users with missed alerts to check OS notification settings first. | https://help.xe.com/hc/en-gb/articles/360019472077 ; https://apps.appfollow.io/android/forex-price-alerts/com.qm4investing.fxalerts | Vendor help pages |
| R8 | UK Financial Ombudsman decisions involving Wise show customers confused about whether a rate was guaranteed and for how long. | https://www.financial-ombudsman.org.uk/decision/DRN-5034170.pdf ; https://www.financial-ombudsman.org.uk/decision/DRN-4188521.pdf | Transfers, not alerts, but same "rate I saw vs rate I got" theme |
| R9 | Explanations of why Google's converter rate differs from what exchange offices and banks give (markup, provider, channel). | https://bali.live/p/why-dont-exchange-rates-on-converters-like-google-match-what-you-see-at-currency-exchange-offices ; https://community.monzo.com/t/wrong-conversion/57756 | Secondary |

Search gaps: I did not find Reddit threads or readable Play/App Store review pages for currency (non-crypto) alert apps. Pain-point evidence is therefore thin and skewed to Revolut's forum.
