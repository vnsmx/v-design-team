# AI UX/UI Design Team for Claude Code

A six-role Claude Code team for UX/UI design work. The chain of authority is CMO > Head of Digital > Design Manager > UX Researcher > UI/UX Designer > UI/UX Tester. Design work happens in Figma.

## Quick start

1. Open this folder in Claude Code. It loads `CLAUDE.md` and the agents in `.claude/agents/` automatically.
2. Create a project folder from the templates:
   ```bash
   bash scripts/new-project.sh my-project
   ```
3. Fill in `projects/my-project/00-brief.md`, including the Figma file link and your design system.
4. Tell Claude: *"New project: my-project. Read the brief and set the direction."*

## Structure

```
.
├── CLAUDE.md                    Team structure, hierarchy, workflow, rules
├── .claude/agents/
│   ├── cmo.md                   Chief Marketing Officer: G0 alignment, G5 final approval
│   ├── head-of-digital.md       Head of Digital: G0 alignment, G4 digital review
│   ├── design-manager.md        Independent reviewer for design gates (G1–G3)
│   ├── ux-researcher.md
│   ├── ui-ux-designer.md
│   └── ui-ux-tester.md
├── templates/                   Brief, direction, research, design spec,
│                                test plan, test report, design review,
│                                executive review, status
├── scripts/new-project.sh       Creates projects/<slug>/ from the templates
└── projects/                    One folder per design project
```

## Workflow

Brief → Manager Direction → Executive alignment (G0) → UX Research (G1) → UI/UX Design (G2) → Usability / A/B Testing → Manager Review (G3) → Iteration → Head of Digital Review (G4) → CMO Final Approval (G5)

See `CLAUDE.md` for the full rules, including the evidence-labelling policy: agents never invent user feedback or test results.
