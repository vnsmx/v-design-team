---
name: dark-pattern-check
description: Review screens and flows for deceptive or manipulative design patterns (dark patterns) that hurt customer trust or create consumer-protection risk. Use when reviewing sign-up, checkout, pricing, plan-change, subscription, trial, consent, cancellation or retention flows, or any screen with countdowns, scarcity or stock messages, pre-ticked options, confirmshaming or hidden costs.
argument-hint: "<screens, flow or Figma frames to check>"
---

# Dark Pattern Check

Written for this design team. It isn't a copy of a third-party skill. It *reviews* designs and never edits them.

## What to check

Go through every screen in the flow, in order, as a customer would. For each pattern below, record **Found / Not found / Can't tell (needs X)**.

| # | Pattern | What it looks like |
|---|---|---|
| DP1 | **Hidden costs** | Fees, taxes, deposits or add-ons that appear only at the last step, or that are shown smaller than the headline price |
| DP2 | **Drip pricing** | The price grows step by step through the flow |
| DP3 | **Pre-selection** | Add-ons, insurance, marketing consent or a higher plan ticked by default |
| DP4 | **Sneak into basket** | Items added that the customer didn't choose |
| DP5 | **Fake urgency** | Countdown timers that reset, or "offer ends today" when it doesn't |
| DP6 | **Fake scarcity** | "Only 2 left" or "15 people viewing" without a real, live source |
| DP7 | **Confirmshaming** | The decline option guilt-trips: "No thanks, I don't like saving money" |
| DP8 | **Roach motel / obstruction** | Easy to sign up, hard to cancel, downgrade or opt out (more steps, a phone call, a buried link) |
| DP9 | **Forced continuity** | A free trial rolls into a paid plan without a clear reminder before charging |
| DP10 | **Disguised ads or nagging** | Ads styled as content, or repeated pop-ups that interrupt the task |
| DP11 | **Trick questions** | Double negatives or confusing wording in consent or opt-out choices |
| DP12 | **Visual interference** | The option the business prefers is prominent, while the customer's real choice is greyed out or hidden |
| DP13 | **Privacy zuckering** | Collecting more personal data than the task needs, or consent bundled with terms |
| DP14 | **Bait and switch** | The advertised offer isn't the one the customer can actually get |

## Severity

- **Critical:** likely breaks consumer-protection, advertising or data-protection rules, or misleads about price, contract or charges. This is a must-fix and goes to the user for legal review.
- **High:** a clear manipulative pattern that a customer would reasonably complain about.
- **Medium:** pushy but not deceptive. Raise it as a should-fix.
- **Low:** a style concern.

## Rules

- This check doesn't replace legal advice. Name the risk, and say that legal or compliance must confirm it for the markets in the brief. Don't quote a law or regulation unless you have a cited source (`[VERIFIED]`).
- Label findings `[EXPERT]`. If real customer complaints, support tickets or session recordings were supplied, cite them as `[PARTICIPANT]`, `[OBSERVED]` or `[ANALYTICS]`.
- For scarcity, urgency or social-proof messages, ask: **is there a real, live data source behind this message?** If the spec doesn't say, it's "Can't tell (needs data source)", not a pass.
- Give the fair alternative for every finding. For example: "Show the total monthly price, including device instalment and taxes, on the plan card."

## Output

1. **Flow checked:** the screens and frame names, in order.
2. **Findings table:** ID (`DP-01`…), pattern, screen or frame, what you saw, severity, fair alternative, evidence label.
3. **Must-fix list** (Critical and High).
4. **Questions for legal or compliance.**
5. **Verdict:** Clear · Clear with fixes · Not clear.
