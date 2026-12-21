---
name: persuasion-audit
description: Audit the persuasion levers a design uses (social proof, urgency, scarcity, anchoring, defaults, loss framing, authority, reciprocity, commitment) and judge whether each one is honest, supported and on-brand. Use when reviewing landing pages, offer and plan pages, onboarding, upsell, cross-sell or retention screens, or any marketing claim inside the product.
argument-hint: "<screens or copy to audit>"
---

# Persuasion Audit

Written for this design team. It isn't a copy of a third-party skill. It *reviews* designs and never edits them. Run it with `dark-pattern-check` when a lever might tip into manipulation.

## Step 1: Find every lever

Go through each screen and quote the exact element: the headline, badge, CTA, banner or default. Name the lever it uses.

| Lever | Typical form |
|---|---|
| Social proof | "Most popular", "1M customers", ratings, reviews, testimonials |
| Authority | Awards, certifications, "No.1 network", expert endorsement |
| Scarcity | "Limited stock", "only X left" |
| Urgency | Countdowns, "ends Sunday" |
| Anchoring | A crossed-out "was" price, a high-tier plan shown first, "worth RM X" |
| Defaults | A pre-selected plan, add-on or contract length |
| Loss framing | "Don't lose your…", "You'll miss out" |
| Reciprocity | A free gift or free trial in exchange for sign-up |
| Commitment | Small first steps, progress bars, "you're almost done" |
| Bundling | Value stacked across several products |

## Step 2: Judge each lever

For each one, answer four questions:

1. **True?** Is the claim factually correct today? Is there a source behind it (data, an award certificate, live stock)?
2. **Supported?** Does the project folder contain evidence for it? If not, mark the claim `[ASSUMPTION]` and require a source before launch.
3. **Fair?** Would a reasonable customer feel misled after buying? If yes, run it through `dark-pattern-check`.
4. **On-brand?** Does the lever fit the brand's tone? For example, heavy urgency on a premium or trust-led brand.

## Rules

- Never invent conversion lifts for a lever ("social proof adds 15%"). General behavioural-science claims need a cited source (`[VERIFIED]`), or they are `[EXPERT]` judgements.
- Comparative and superlative claims ("fastest", "No.1", "best value") always need a named, dated, checkable source. Without one they are must-fix items for legal or claims review.
- Persuasion is allowed. The test is whether it is honest, supported and fair.

## Output

1. **Lever inventory table:** ID (`PA-01`…), screen or frame, quoted element, lever, true / supported / fair / on-brand (✓ / ✗ / ?), evidence label.
2. **Claims needing substantiation**, with the source each one needs.
3. **Must-fix and should-fix lists.**
4. **What works well:** the levers that are honest and effective.
