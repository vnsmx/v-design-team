---
name: price-framing
description: Review how prices, plans and offers are presented — plan comparison tables, anchors, decoys, "was/now" prices, discounts, bundles, instalments, contract terms and total cost — for clarity, honesty and commercial effect. Use when reviewing pricing pages, plan pickers, checkout summaries, upgrade or renewal screens, and promotional offers.
argument-hint: "<pricing screens or offer to review>"
---

# Price Framing Review

Written for this design team. It isn't a copy of a third-party skill. It *reviews* designs and never edits them.

## Step 1: Map the price story

For each pricing screen, write down:
- **What is charged:** the amount, currency, unit (per month, one-off), billing cadence, contract length and what's included.
- **Total cost:** the full amount over the contract, including device instalments, fees, deposits and taxes. Can the customer see it before they commit?
- **Order and emphasis:** which plan is shown first, which is highlighted, and what is pre-selected.

## Step 2: Check the framing

| Check | Question |
|---|---|
| PF1 Clarity | Can a customer tell what they'll pay each month and in total within about 5 seconds? |
| PF2 Like-for-like | Do the plans compare on the same unit and period? (Don't mix monthly and yearly figures.) |
| PF3 Anchors | Is the "was", "worth" or reference price real and recent? Is its source known? |
| PF4 Decoy | Is there a plan that exists only to make another look good? Is that honest, or confusing? |
| PF5 Discounts | Is each discount calculated correctly from two prices on the same period and unit? Does the "save X%" match the numbers? |
| PF6 Conditions | Are the conditions (contract lock-in, minimum term, auto-renewal, fair-use limits, promo end date, the price after the promo) placed next to the price, not only in the terms? |
| PF7 Instalments | Are instalment prices shown with the number of months and the total? |
| PF8 Tax and fees | Are taxes and mandatory fees included, or clearly stated next to the headline price? |
| PF9 Renewal | Is the price after the promo, or on renewal, visible before purchase? |
| PF10 Accessibility | Is a crossed-out price also read correctly by screen readers (not only shown visually)? |

## Rules

- **Never calculate a discount or convert a billing period** until both prices and their periods are confirmed from the spec or a supplied source. If either is missing, say so.
- Don't invent prices, competitor prices or price-elasticity effects. Competitor prices need a dated `[VERIFIED]` source, captured with plan, currency, unit and date.
- If a framing problem could mislead about cost or contract terms, it's a **must-fix** and goes to the user for legal or compliance review.

## Output

1. **Price story summary** for each screen.
2. **Findings table:** ID (`PF-01`…), check, screen or frame, issue, severity, recommended framing, evidence label.
3. **Must-fix list.**
4. **Open questions** for the pricing, product or legal owner.
