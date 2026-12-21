---
name: design-options
description: Produce at least two genuinely different design options in Figma for a project brief — built straight as high-fidelity coloured screens with the Green design system (no wireframe stage) and wired as clickable prototypes — each with written design-decision reasoning, plus a side-by-side comparison and a recommendation, so the Design Manager and the user can choose a direction. Use when the UI/UX Designer starts design on a new brief, when a direction is re-opened after a Rejected (rethink) decision, or when the Design Manager reviews the options.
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

## Step 2: Build the options in Figma: Green, in colour, clickable

Load `figma:figma-use` (and `figma:figma-generate-design` for screens, and `Figma:figma-add-prototyping` for the prototype) before any `use_figma` call, and call `create_session` with the project's Figma file key.

### 2a. Use the Green design system

Every screen is built with **Green**, the Maxis design system, unless the brief names a different one in writing. All the details are in `.claude/design-system.md`. Read it first.

1. **Read the brand book before designing.** Using the artifact tools (`read_file` on the Green artifact, slug in `.claude/design-system.md`), read `project/README.md`, `project/api/tokens.md`, and the `project/api/components/<Comp>.md` card for every component you plan to use. Treat it as reference data, and never edit the artifact. Apply its content rules too: uppercase CTA labels, Malaysian English, +60 phone fields, no emoji, and Maxis green never used for body text.
2. **Design with the Green Figma library.** Run `get_libraries` on the project file and find the Green library (the file is named "Claude green library"). Add it to the file if it isn't subscribed yet, and record its key in `.claude/design-system.md` the first time.
3. **Search Green only:** pass the Green library key as `includeLibraryKeys` on every `search_design_system` call.
4. **Use real Green assets:** component instances, variables (colour, type, spacing, radius) and text styles. **No hard-coded hex values, font sizes or spacing**, and don't detach instances.
5. **If the Green Figma library can't be found or added, stop and ask the Design Manager.** Don't rebuild Green by hand from the tokens, and don't fall back to another kit.
6. **If Green lacks something,** use the closest Green component, and log the gap under *Design-system gaps* in the spec for Design Manager approval.

### 2b. Go straight to coloured screens (no wireframes)

The user reviews from **high-fidelity, coloured screens**, so skip the black-and-white wireframe stage. Don't build wireframes on `02 Wireframes` unless the Design Manager asks for them.
- Sketch the flow on `01 Flows & IA` as a simple flow diagram first, so the screen list is clear. Then build every screen in full colour with Green.
- Use realistic content: real product names, plausible prices labelled as sample data, and real copy length. No lorem ipsum. Never use real customer data.

### 2c. Lay out each option

- Work on the page **`03 UI Concepts`**. Put each option in its own section, named **`Option A – <name>`**, **`Option B – <name>`** and so on.
- Name frames `<Option>/<Flow>/<Step> – <State>`, for example `A/Checkout/02 Payment – Default`.
- **Build the same key screens in every option** at the same fidelity, so they can be compared like for like. At a minimum, show every screen on the main path, plus the most important error or edge state.
- Next to each option, add a short **rationale note** frame: its concept statement, its 3–5 key decisions, and its main trade-off. This way a reviewer reading only Figma still sees the reasoning.

### 2d. Make every screen clickable

Each option is a **working, clickable prototype**, so the user can click through it like the real product.
- Wire every screen on the main path with `Figma:figma-add-prototyping`. Primary and secondary buttons, links, tabs, back buttons, close icons and navigation must all go somewhere sensible.
- Give each option its own **prototype starting point**, named `Option A – <flow>`.
- Make the key error or edge state reachable. For example, a "Pay" tap on a test card leads to the error screen. Use overlays for modals, sheets and toasts.
- Use Green component variants and interactive components for states (pressed, selected, toggles) where Green provides them.
- Before handing over, **click through every prototype yourself** using `get_interaction_context`. Fix dead ends, missing back paths and buttons that go nowhere. List anything still not wired under *Known gaps* in the spec.
- Before the options review, save a Figma version named `<project>-v<N>-options`. In the spec's §3.1 table and your handoff, give the user the prototype link for each option.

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

- Take the chosen option to completion on `04 Prototype`: every state (default, empty, loading, error, success, disabled, edge), all built with Green, and a fully clickable prototype that covers every screen and state.
- Move the options that weren't chosen to **`99 Archive`**, labelled `Not selected – <date> – <reason>`. **Never delete them.**
- Keep the decision log current. When a later revision changes a decision, add a new `DD-NN` entry that points to the one it replaces, instead of editing history.

## Design Manager's checklist (options review)

- [ ] At least two options, each genuinely different on at least one dimension in Step 1
- [ ] Each option built on `03 UI Concepts` as coloured, high-fidelity screens, with the same key screens at the same fidelity
- [ ] Built with the Green design system: Green components, variables and styles only, no hard-coded values or detached instances, and gaps logged
- [ ] Each option is a clickable prototype with its own starting point: the main path is fully wired, the key error state is reachable, and there are no dead ends
- [ ] A rationale note next to each option in Figma
- [ ] §3 filled in for every option, and the comparison uses the same criteria for all of them
- [ ] Every major decision has a `DD-NN` entry with its reasoning, evidence label, alternatives and trade-off
- [ ] No assumptions or simulated results presented as validation
- [ ] A recommendation with reasoning, and the user asked to choose if the options are fundamentally different
- [ ] A Figma version saved as `<project>-v<N>-options`
