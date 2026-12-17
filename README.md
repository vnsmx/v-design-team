# AI UX/UI Design Team for Claude Code

A team of four Claude Code agents for UX/UI design work: one Design Manager and three specialists (UX Researcher, UI/UX Designer, UI/UX Tester). Design work happens in Figma.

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
│   ├── design-manager.md        Independent reviewer for approval gates
│   ├── ux-researcher.md
│   ├── ui-ux-designer.md
│   └── ui-ux-tester.md
├── templates/                   Brief, direction, research, design spec,
│                                test plan, test report, review, status
├── scripts/new-project.sh       Creates projects/<slug>/ from the templates
└── projects/                    One folder per design project
```

## Workflow

Brief → Manager Direction → UX Research (G1) → UI/UX Design (G2) → Usability / A/B Testing → Manager Review (G3) → Iteration → Final Approval (G4)

See `CLAUDE.md` for the full rules, including the evidence-labelling policy: agents never invent user feedback or test results.
