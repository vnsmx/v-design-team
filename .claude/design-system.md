# Design system

The team's default design system is **Green**. Every Figma design uses it unless a project brief names a different one in writing.

| Field | Value |
|---|---|
| Name | Green |
| Figma library key | *Not recorded yet.* The Designer finds it with `get_libraries` on the first project file and records it here. |
| Figma library link | *Not recorded yet.* |
| Owner / contact | *Not recorded yet.* |

**Rules** (enforced by the `design-options` skill and checked by the Design Manager):
- Use Green components, variables (colour, type, spacing, radius) and styles only. No hard-coded values, and don't detach instances.
- Pass the Green library key as `includeLibraryKeys` on every `search_design_system` call.
- If Green lacks something, use the closest Green component and log the gap in the design spec for Design Manager approval.
- If Green can't be found in a project file, stop and ask. Don't fall back to another kit.
