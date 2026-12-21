# Team skills

These skills live in this project, so every session and every agent in this workspace can load them with the Skill tool. Nothing needs to be installed.

| Skill | Used by | Source | Licence |
|---|---|---|---|
| `brand-review` | CMO | Anthropic, [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) `marketing` | Apache 2.0 |
| `competitive-brief` | CMO, UX Researcher | Anthropic, knowledge-work-plugins `marketing` | Apache 2.0 |
| `campaign-plan` | CMO | Anthropic, knowledge-work-plugins `marketing` | Apache 2.0 |
| `performance-report` | CMO | Anthropic, knowledge-work-plugins `marketing` | Apache 2.0 |
| `brand-voice-enforcement` | CMO | Tribe AI, knowledge-work-plugins `partner-built/brand-voice` | MIT |
| `dark-pattern-check` | CMO | Written for this team | — |
| `persuasion-audit` | CMO | Written for this team | — |
| `price-framing` | CMO | Written for this team | — |
| `roadmap-update` | Head of Digital | Anthropic, knowledge-work-plugins `product-management` | Apache 2.0 |
| `metrics-review` | Head of Digital | Anthropic, knowledge-work-plugins `product-management` | Apache 2.0 |
| `analytics-tracking-plan` | Head of Digital | Written for this team | — |
| `ab-test-analysis` | Head of Digital | EdgeCaser, [shipwright](https://github.com/EdgeCaser/shipwright) `plugins/leeward` | MIT |
| `pre-mortem` | Head of Digital | EdgeCaser, shipwright `plugins/leeward` | MIT |
| `build-vs-buy-analysis` | Head of Digital | EdgeCaser, shipwright `plugins/leeward` | MIT |
| `design-options` | UI/UX Designer, Design Manager | Written for this team | — |
| `exec-deck` | Design Manager, UI/UX Designer, CMO | Written for this team (uses `templates/deck-outline.md`) | — |
| `test-cases` | UI/UX Tester, Design Manager | Written for this team (uses `templates/test-cases.md` and `scripts/test_cases_to_xlsx.py`) | — |

**Changes from upstream**
- The skills copied from upstream are unchanged, except that the three Leeward skills point at `.claude/vendor/leeward/docs/` for their shared rules. Leeward's helper scripts aren't included, and the skills say to skip those steps.
- Each copied skill keeps its upstream `LICENSE` file.
- The seven skills marked "Written for this team" were written for this workspace. They are not copies of the community plugins with similar names.

The agents also use these skills, which come from installed plugins and so aren't in this folder: `design:design-critique` (CMO), and `dataviz`, `design:design-handoff`, `design:design-system` and `design:accessibility-review` (Head of Digital).

**Updating:** to pull a newer upstream version, copy the skill folder again from the source repository and re-check the agent files in `.claude/agents/`.
