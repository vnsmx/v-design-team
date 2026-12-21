---
name: exec-deck
description: Build a clean, minimalist presentation deck for senior management. It uses an Apple-keynote-like style (lots of white space, one idea per slide, few words, big visuals) and is sized for a talk of under 15 minutes that focuses on key points and business impact. Use when a project needs presenting to management, the Head of Digital, the CMO or the board, usually after G4 or for the G5 sign-off meeting. Also use when the Design Manager or CMO reviews a deck before it is presented.
argument-hint: "<project slug>"
---

# Executive Deck

Written for this design team. The deck is for **senior management with less than 15 minutes**. They want to know three things: *what we're asking for, why it matters, and what it will change*. Everything else goes in the appendix or the speaker notes.

**Who does what**
- **Design Manager** writes the storyline (Step 1) and owns the deck, because the Design Manager presents upward.
- **UI/UX Designer** builds the slides and visuals (Steps 2–4).
- **CMO** reviews the deck for brand, message and claims before it goes to management (Step 6). The Design Manager does the first review with the checklist.

## The style: clean, minimal, visual

The deck takes inspiration from Apple's keynote style, but it's in our own brand. **Never use Apple's logos, product names, imagery or the SF Pro font.** Use the brand font from the brief, or Inter if none is named.

| Rule | What it means |
|---|---|
| **One idea per slide** | If a slide needs "and", split it. |
| **Few words** | A headline of **8 words or fewer**. At most **3 supporting lines** of **6 words or fewer** each. No paragraphs. No bullet walls. Most slides have no body text at all. |
| **Visual first** | Every slide's main element is a visual: a hero screen in a device frame, one big number, a before/after, a simple 3-step flow, or a single clean chart. Text supports the visual, not the other way round. |
| **White space** | At least 40% of each slide is empty. Wide margins (≥ 120 px on a 1920 × 1080 slide). Nothing touches the edges, except full-bleed images. |
| **Restrained colour** | A white (or near-black) background, one neutral text colour, and **one accent colour** from the brand, used only for the thing to notice. |
| **Big type, clear hierarchy** | Headline 72–120 pt, bold. Big numbers 160–240 pt. Supporting text 28–36 pt, regular, in a muted colour. One typeface, two weights at most. |
| **Calm layout** | Centre or left-align, consistently. One grid for the whole deck. No drop shadows, bevels, clip art, stock-photo handshakes, 3D charts, gradients for decoration, or busy backgrounds. |
| **Real product** | Show the actual designed screens from Figma (`04 Prototype`), not mock illustrations. Crop to the part that matters. |
| **Quiet chrome** | No logo on every slide. A small slide number and the project name in a muted colour at most. |

## Step 1: Write the storyline (Design Manager)

Read `00-brief.md`, `01-direction.md`, `03-design/design-spec.md`, `04-testing/test-report.md`, the latest `05-reviews/` and `STATUS.md`. Then fill in `templates/deck-outline.md` and save it as `06-presentation/deck-outline.md`.

**Lead with the answer.** Management should know the ask in the first minute. Use this default flow of **8–10 main slides, about 90 seconds each**, leaving 2–3 minutes for questions:

| # | Slide | The one thing it says | Typical visual |
|---|---|---|---|
| 1 | Title | Project name and a one-line promise | Hero screen, or the name alone on white |
| 2 | The ask | The decision we need today, and the headline impact | One sentence, one big number |
| 3 | The problem | What customers struggle with, and what it costs us | One stat, or one customer moment |
| 4 | The insight | What we learned that others missed | A single sentence, large |
| 5 | The solution | What we designed, in one line | Hero screen in a device frame |
| 6 | How it works | The journey in 3 steps | 3 screens side by side |
| 7 | The proof | What testing showed | 2–3 big results, or a before/after |
| 8 | The impact | What it changes for the business | 2–3 KPIs: baseline → target |
| 9 | What it takes | Effort, timeline, risks, what we need | A simple timeline, or 3 items |
| 10 | Decision | Restate the ask and the next steps | The ask, large |
| — | Appendix | Detail for questions: research, options considered, full results, the tracking plan | Allowed to be denser |

Write each headline as a **takeaway**, not a topic: "Checkout drop-off halves" rather than "Checkout results". If the whole story can't be told by reading only the headlines in order, rewrite them.

## Step 2: Set up the deck (Designer)

- **Format:** build it in **Figma Slides** by default, as a Slides file linked from `00-brief.md` and `06-presentation/deck-outline.md`. Load `figma:figma-use` and `Figma:figma-use-slides` first, and `figma:figma-create-new-file` if a new file is needed. If the user asks for PowerPoint, build a `.pptx` with the `anthropic-skills:pptx` skill and save it as `06-presentation/<slug>-deck.pptx`.
- **Size:** 16:9, 1920 × 1080.
- **Master layouts:** set up 5 layouts only: Title, Statement (headline only), Big number, Hero screen, and Three-up (3 screens or 3 KPIs). Every main slide uses one of them.
- **Colours and type:** take them from the project's design system or brand guide.

## Step 3: Build the slides (Designer)

- Follow `deck-outline.md` slide by slide. Don't add slides; propose them to the Design Manager instead.
- Pull real screens from the project's Figma file (`04 Prototype`) and place them in clean device frames.
- One chart at most per slide. Follow the `dataviz` rules: no gridline clutter, the key line or bar in the accent colour, everything else grey, and the takeaway in the headline. Never chart data that doesn't exist.
- Put the detail in the **speaker notes**: the talking points, the evidence and its label, and the time for the slide (for example "≈ 90 s").

## Step 4: Keep the evidence honest

Short slides make it easy to overstate. These rules from CLAUDE.md §5 still apply:
- Every number on a slide has its **evidence label in the speaker notes** and a **small, muted source line** on the slide (for example "Usability test, 6 participants" or "Projection, not yet measured").
- **Targets and projections are labelled as such** on the slide itself: "Target", "Projected" or "Estimate". Never show them as results.
- **`[SIMULATED]` or `[EXPERT]` findings are never shown as proof** on "The proof" slide. If no real testing has happened, the slide says so: "Expert review. User testing next."
- No invented quotes, customer counts, success rates, revenue or savings. If a number is missing, leave a marked placeholder ("[need baseline]") and list it in the outline's open items.

## Step 5: Check the timing

- Count the main slides: 10 or fewer for a 15-minute slot. If it runs over, cut or move slides to the appendix. Don't shrink the text.
- Add up the speaker-note times. They should total **12 minutes or less**, which leaves time for questions.
- Read the headlines aloud in order. That should take under a minute and tell the whole story.

## Step 6: Review checklist (Design Manager, then CMO)

The Design Manager reviews with this checklist before the deck goes up. The CMO then reviews it for brand, message and claims, using `brand-review` and `price-framing` where offers or prices appear. Record the decision in `05-reviews/deck-review-NN.md`.

- [ ] The ask is clear by slide 2.
- [ ] 10 or fewer main slides; speaker-note times total 12 minutes or less.
- [ ] Every headline is a takeaway of 8 words or fewer, and the headlines alone tell the story.
- [ ] Each slide has one idea and one main visual; no slide has more than 3 short supporting lines.
- [ ] White space, one accent colour, one typeface and consistent layouts throughout.
- [ ] Real product screens, not placeholders, in the solution and how-it-works slides.
- [ ] The impact is shown as business KPIs (baseline → target), and targets are labelled as targets.
- [ ] Every number has a source line and an evidence label; nothing `[SIMULATED]` is shown as proof.
- [ ] Risks and what's needed are stated honestly on one slide.
- [ ] No Apple logos, product names, imagery or SF Pro; the brand matches the brief.
- [ ] Text meets WCAG 2.2 AA contrast, including the muted source lines.

## Output

- `06-presentation/deck-outline.md`: the storyline, headlines, visuals, timing and open items.
- The deck: a Figma Slides link (default), or `06-presentation/<slug>-deck.pptx`.
- A PDF export, `06-presentation/<slug>-deck.pdf`, if the user wants a file to send ahead.
- `05-reviews/deck-review-NN.md`: the Design Manager's and CMO's checks.
