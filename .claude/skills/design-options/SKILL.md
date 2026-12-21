---
name: design-options
description: Produce at least two genuinely different design options in Figma for a project brief, each with written design-decision reasoning, plus a side-by-side comparison and a recommendation, so the Design Manager and the user can choose a direction. Use when the UI/UX Designer starts design on a new brief, when a direction is re-opened after a Rejected (rethink) decision, or when the Design Manager reviews the options.
argument-hint: "<project slug>"
---

# Design Options

Written for this design team. For **every project brief**, the Designer presents **at least two design options** in Figma, and explains the reasoning behind every major design decision. The Designer recommends an option, but doesn't choose. The Design Manager reviews the options, and **the user picks the direction** whenever the options are fundamentally different (CLAUDE.md §2, rule 6).

## Step 1: Frame the options

Read `00-brief.md`, `01-direction.md` and the approved `02-research/research-report.md`. Then write down, before designing:
- **The design question:** the one decision the options answer. For example: "Should plan selection lead with price or with use case?"
- **Two or more options.** Give each one a short name and a one-sentence **concept statement**.

**The options must be genuinely different.** Each pair must differ in at least one of these:
| Dimension | Example of a real difference |
|---|---|
| Structure and IA | Tabs vs a single scrolling page; a wizard vs one long form |
| Interaction model | Guided step-by-step vs self-serve comparison; inline editing vs a separate edit screen |
| Content priority | Price-led vs benefit-led vs use-case-led |
| Layout and hierarchy | A card grid vs a comparison table; one primary CTA vs a choice of paths |

Colour, typography or copy changes alone are **variations**, not options. They don't count towards the two.

All options must respect the brief's constraints, the design system and WCAG 2.2 AA. An option that breaks a hard constraint doesn't count. If it's worth showing anyway, label it **"Exploratory: breaks <constraint>"**.

## Step 2: Build the options in Figma

Load `figma:figma-use` (and `figma:figma-generate-design` for screens) before any `use_figma` call, and call `create_session` with the project's Figma file key.

- Work on the page **`03 UI Concepts`**. Put each option in its own section, named **`Option A – <name>`**, **`Option B – <name>`** and so on.
- Name frames `<Option>/<Flow>/<Step> – <State>`, for example `A/Checkout/02 Payment – Default`.
- **Build the same key screens in every option**: the same flow steps at the same fidelity, so they can be compared like for like. At a minimum, show the main path in its default state, plus the single most important error or edge state.
- Use the design system's components, variables and styles in every option. Note any gap under *Design-system gaps* in the spec. Don't invent components.
- Next to each option, add a short **rationale note** frame in Figma: its concept statement, its 3–5 key decisions, and its main trade-off. This way a reviewer reading only Figma still sees the reasoning.
- Before the options review, save a Figma version named `<project>-v<N>-options`.

## Step 3: Write the reasoning

In `03-design/design-spec.md`, fill in **§3 Design options** and **§4 Design decision log**.

**For each option (§3):**
- Name, concept statement, and a Figma link to its section
- Who it serves best (segment or scenario) and which Direction objectives it serves
- Strengths, weaknesses, risks, and the assumptions it relies on

**For each major design decision (§4), give it an ID `DD-NN`:**
| Field | What to write |
|---|---|
| Decision | What was decided, and in which option or options |
| Why | The reasoning, tied to a research finding (I/P/O/R ID), a brief goal, a design-system rule or a heuristic |
| Evidence | A label from CLAUDE.md §5. Decisions that rest on `[ASSUMPTION]` or `[EXPERT]` say so |
| Alternatives considered | What else was considered, and why it was rejected |
| Trade-off | What this decision costs (for example "faster for returning users, more to learn for new ones") |
| To validate | How testing would confirm or disprove it, linked to a `DA-NN` assumption |

A major decision is one that shapes structure, navigation, interaction, content priority, or a pattern that breaks from the design system. Reasoning like "it looks cleaner" isn't enough on its own: say what user or business outcome it serves.

## Step 4: Compare and recommend

Fill in the comparison table in §3. Score each option against the same criteria, **in words, not invented numbers**:
- The Design Direction's success criteria and the brief's business goals
- Fit with the user needs and pain points in the research
- Accessibility (WCAG 2.2 AA) risk
- Design-system fit, and how many new components it needs
- Delivery effort and technical risk (an `[EXPERT]` view; engineering confirms it)
- Brand fit and how clearly it shows the value proposition

Then **recommend one option, with reasoning**. You can also propose a hybrid, if you say exactly which parts come from which option. Never present a recommendation as user-validated unless real test data supports it.

## Step 5: Review and choose (Design Manager, then the user)

- The Design Manager reviews the options against this skill's checklist (below) and records the outcome in `05-reviews/review-NN.md`.
- If the options are fundamentally different, the Design Manager **asks the user to choose**, and records the choice and the reasoning in the spec's §3 **Selection record**.
- If the choice should be settled by evidence rather than judgement, the Tester can compare the options with real users (preference testing or an A/B test). That needs real participants or traffic, so it is the user's decision.

## Step 6: After the choice

- Take the chosen option to full fidelity: every state (default, empty, loading, error, success, disabled, edge), then the prototype on `04 Prototype`.
- Move the options that weren't chosen to **`99 Archive`**, labelled `Not selected – <date> – <reason>`. **Never delete them.**
- Keep the decision log current. When a later revision changes a decision, add a new `DD-NN` entry that points to the one it replaces, instead of editing history.

## Design Manager's checklist (options review)

- [ ] At least two options, each genuinely different on at least one dimension in Step 1
- [ ] Each option built on `03 UI Concepts` with the same key screens, at the same fidelity, using the design system
- [ ] A rationale note next to each option in Figma
- [ ] §3 filled in for every option, and the comparison uses the same criteria for all of them
- [ ] Every major decision has a `DD-NN` entry with its reasoning, evidence label, alternatives and trade-off
- [ ] No assumptions or simulated results presented as validation
- [ ] A recommendation with reasoning, and the user asked to choose if the options are fundamentally different
- [ ] A Figma version saved as `<project>-v<N>-options`
