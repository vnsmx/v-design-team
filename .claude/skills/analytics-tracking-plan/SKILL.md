---
name: analytics-tracking-plan
description: Check, or draft as a proposal, the analytics tracking plan for a design — the events, properties and naming convention needed to measure its digital KPIs and funnel after launch. Use at the Head of Digital review (G4), when a design spec has KPIs but no defined events, or when checking that every funnel step, error state and A/B variant can be measured.
argument-hint: "<design spec or flow to check>"
---

# Analytics Tracking Plan

Written for this design team. It isn't a copy of a third-party skill. Its main job is to *check* that a design can be measured. It can also draft a tracking plan, but only as a **proposal** for the analytics owner to approve.

## Step 1: Start from the KPIs

Read the KPIs in `01-direction.md` and `03-design/design-spec.md`. For each KPI, write down:
- **Definition:** numerator, denominator, unit and time window
- **Baseline and target:** with their source (`[ANALYTICS]`), or marked missing
- **Funnel steps it depends on**

If a KPI can't be defined, record a finding. Don't make up a definition and present it as agreed.

## Step 2: Map the events to the flow

For each screen and step in the flow, check that these events are defined:

| Category | Examples |
|---|---|
| Funnel steps | `plan_viewed`, `plan_selected`, `checkout_started`, `payment_submitted`, `order_completed` |
| Key interactions | CTA clicks, filters, tab or plan switches, "compare" opened |
| Errors and failures | Validation errors, payment failure, back-end timeout, out-of-stock |
| Exits | Abandoning a step, closing a modal, a "back" from a key step |
| Experiments | Variant exposure (`experiment_viewed` with `experiment_id` and `variant`) |
| Outcomes | Success confirmation shown, follow-up action taken |

## Step 3: Check each event's quality

- **Naming:** one convention throughout (for example `object_action`, lower snake case).
- **Properties:** each has a name, a type, allowed values and whether it's required. Common ones are `screen_name`, `plan_id`, `price_shown`, `channel` (app, web) and `error_code`.
- **Identity:** whether the event works logged out and logged in, and how sessions join across app and web for omnichannel journeys.
- **Privacy:** no personal data in event names or free-text properties. Note which events need consent before firing.
- **Ownership:** who implements each event and who checks it before launch. Use `[TBD, requires: …]` if unknown.

## Rules

- Never invent baselines, traffic volumes or expected lifts. Measured values are `[ANALYTICS]` and must come from data the user supplied.
- An event list you drafted is a **proposal** until the analytics or engineering owner agrees it. Label it that way.
- Respect the tracking tool or naming standard named in the brief. If none is named, say so and propose one as `[ASSUMPTION]`.

## Output

1. **KPI → event coverage table:** each KPI, the events that measure it, and the gaps.
2. **Findings table:** ID (`AT-01`…), screen or step, issue (missing event, bad name, missing property, privacy risk), severity, recommendation.
3. **Proposed event list** (if asked or if none exists), marked "Proposal: not agreed".
4. **Open questions** for analytics, engineering or privacy owners.
