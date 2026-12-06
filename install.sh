#!/usr/bin/env bash
# Install skills from human-3d-web-game-skills into an AI coding agent.
# Usage:
#   ./install.sh                      # current project, Claude Code (.claude/skills)
#   ./install.sh --global             # all projects for the user (~/.claude/skills)
#   ./install.sh --agent codex        # target another agent (cursor, codex, gemini, copilot, cline, windsurf)
#   ./install.sh --target ./skills    # explicit destination
#   ./install.sh --only game-router,human-game-craft,game-humanizer
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/skills"
SCOPE="project"
AGENT="claude-code"
TARGET=""
ONLY=""

while [ $# -gt 0 ]; do
  case "$1" in
    --global) SCOPE="global"; shift ;;
    --project) SCOPE="project"; shift ;;
    --agent) AGENT="$2"; shift 2 ;;
    --target) TARGET="$2"; shift 2 ;;
    --only) ONLY="$2"; shift 2 ;;
    -h|--help) grep '^#' "$0" | head -8; exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

if [ -z "$TARGET" ]; then
  case "$AGENT" in
    claude-code|claude) rel=".claude/skills"; homedir=".claude/skills" ;;
    cursor)             rel=".cursor/skills"; homedir=".cursor/skills" ;;
    codex|openai)       rel=".codex/skills";  homedir=".codex/skills" ;;
    gemini|gemini-cli)  rel=".gemini/skills"; homedir=".gemini/skills" ;;
    copilot)            rel=".github/skills"; homedir=".github/skills" ;;
    cline)              rel=".cline/skills";  homedir=".cline/skills" ;;
    windsurf)           rel=".windsurf/skills"; homedir=".windsurf/skills" ;;
    *) echo "Unknown agent: $AGENT (use --target)"; exit 1 ;;
  esac
  if [ "$SCOPE" = "global" ]; then TARGET="$HOME/$homedir"; else TARGET="$(pwd)/$rel"; fi
fi

mkdir -p "$TARGET"
count=0
for skill_dir in "$SRC"/*/; do
  name="$(basename "$skill_dir")"
  if [ -n "$ONLY" ] && ! echo ",$ONLY," | grep -q ",$name,"; then continue; fi
  [ -f "$skill_dir/SKILL.md" ] || continue
  rm -rf "${TARGET:?}/$name"
  cp -r "$skill_dir" "$TARGET/$name"
  count=$((count + 1))
done

echo "Installed $count skills into $TARGET"
echo "Tip: prefer 'npx skills add <owner>/human-3d-web-game-skills' if the skills CLI supports your agent."
