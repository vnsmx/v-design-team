#!/usr/bin/env bash
# Create a new design project folder from the templates.
# Usage: ./scripts/new-project.sh <project-slug>
set -euo pipefail

slug="${1:-}"
if [[ ! "$slug" =~ ^[a-z0-9][a-z0-9-]*$ ]]; then
  echo "Usage: $0 <project-slug>   (lowercase letters, digits, hyphens)" >&2
  exit 1
fi

root="$(cd "$(dirname "$0")/.." && pwd)"
dir="$root/projects/$slug"
if [[ -e "$dir" ]]; then
  echo "Project already exists: projects/$slug" >&2
  exit 1
fi

t="$root/templates"
mkdir -p "$dir"/{02-research/sources,03-design,04-testing/raw-data,05-reviews,06-presentation}
cp "$t/project-brief.md"    "$dir/00-brief.md"
cp "$t/design-direction.md" "$dir/01-direction.md"
cp "$t/research-report.md"  "$dir/02-research/research-report.md"
cp "$t/design-spec.md"      "$dir/03-design/design-spec.md"
cp "$t/test-plan.md"        "$dir/04-testing/test-plan.md"
cp "$t/test-cases.md"       "$dir/04-testing/test-cases.md"
cp "$t/test-report.md"      "$dir/04-testing/test-report.md"
cp "$t/deck-outline.md"     "$dir/06-presentation/deck-outline.md"
cp "$t/status.md"           "$dir/STATUS.md"
touch "$dir/02-research/sources/.gitkeep" "$dir/04-testing/raw-data/.gitkeep" "$dir/05-reviews/.gitkeep"

echo "Created projects/$slug"
echo "Next: fill in projects/$slug/00-brief.md, then tell Claude: \"New project: $slug\""
