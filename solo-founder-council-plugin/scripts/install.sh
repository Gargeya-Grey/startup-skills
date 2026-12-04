#!/usr/bin/env bash
set -euo pipefail

TARGET="all"
SCOPE="global"
PROJECT_DIR="$(pwd)"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --scope) SCOPE="$2"; shift 2 ;;
    --project-dir) PROJECT_DIR="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: ./scripts/install.sh [--target all|antigravity|claude|codex|cursor] [--scope global|project] [--project-dir PATH]"
      exit 0 ;;
    *) echo "Unknown arg: $1"; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
SKILL_NAME="solo-founder-council"
SKILL_SRC="$REPO_ROOT/skills/$SKILL_NAME"

install_to() {
  local dest_parent="$1"
  local label="$2"
  mkdir -p "$dest_parent"
  rm -rf "$dest_parent/$SKILL_NAME"
  cp -R "$SKILL_SRC" "$dest_parent/$SKILL_NAME"
  echo "[OK] Installed ($label) -> $dest_parent/$SKILL_NAME"
}

TARGETS=()
if [[ "$TARGET" == "all" ]]; then
  TARGETS=("antigravity" "claude" "codex" "cursor")
else
  TARGETS=("$TARGET")
fi

for t in "${TARGETS[@]}"; do
  if [[ "$SCOPE" == "global" ]]; then
    case "$t" in
      antigravity) install_to "$HOME/.gemini/antigravity/skills" "Antigravity Global" ;;
      claude)      install_to "$HOME/.claude/skills" "Claude Code Global" ;;
      codex)       install_to "$HOME/.codex/skills" "Codex Global" ;;
      cursor)      install_to "$HOME/.cursor/skills" "Cursor Global" ;;
    esac
  else
    case "$t" in
      antigravity) install_to "$PROJECT_DIR/.agent/skills" "Antigravity Project" ;;
      claude)      install_to "$PROJECT_DIR/.claude/skills" "Claude Code Project" ;;
      codex)       install_to "$PROJECT_DIR/.agents/skills" "Codex Project" ;;
      cursor)      install_to "$PROJECT_DIR/.cursor/skills" "Cursor Project" ;;
    esac
  fi
done

echo ""
echo "Done! Tip: For Claude Code native plugin mode, run: claude --plugin-dir \"$REPO_ROOT\""
