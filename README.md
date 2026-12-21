# AI UX/UI Design Team for Claude Code

A six-role Claude Code team for UX/UI design work. The chain of authority is CMO > Head of Digital > Design Manager > UX Researcher > UI/UX Designer > UI/UX Tester. Design work happens in Figma.

## Quick start

1. Open this folder in Claude Code. It loads `CLAUDE.md` and the agents in `.claude/agents/` automatically.
2. Create a project folder from the templates:
   ```bash
   bash scripts/new-project.sh my-project
   ```
3. Fill in `projects/my-project/00-brief.md`, including the Figma file link and your design system.
4. Tell Claude: *"New project: my-project. Read the brief and start research."*

## Structure

```
.
├── CLAUDE.md                    Team structure, hierarchy, workflow, rules
├── .claude/agents/
│   ├── cmo.md                   Chief Marketing Officer: G3 final approval
│   ├── head-of-digital.md       Head of Digital: G2 digital review
│   ├── design-manager.md        Independent reviewer for the design gate (G1)
│   ├── ux-researcher.md
│   ├── ui-ux-designer.md
│   └── ui-ux-tester.md
├── templates/                   Brief, research, design spec,
│                                test plan, test report, design review,
│                                executive review, status
├── scripts/new-project.sh       Creates projects/<slug>/ from the templates
└── projects/                    One folder per design project
```

## Workflow

Brief → UX Researcher → UI/UX Designer → UI/UX Tester → Design Manager Review (G1) → Iteration → Head of Digital Review (G2) → CMO Final Approval (G3)

The hierarchy is unchanged: the Design Manager still assigns all work, but its first review comes after testing.

See `CLAUDE.md` for the full rules, including the evidence-labelling policy: agents never invent user feedback or test results.
