# Installation Guide (Claude Code, Google Antigravity, OpenAI Codex, Cursor)

## Fast Automated Install
Unzip `solo-founder-council-plugin.zip`, open a terminal inside `solo-founder-council-plugin/`, and run:
- **Verify integrity first:** `python scripts/verify.py`
- **Windows (PowerShell):** `.\scripts\install.ps1 -Target all -Scope global` *(or `-Scope project`)*
- **macOS / Linux (Bash):** `./scripts/install.sh --target all --scope global` *(or `--scope project`)*

## Manual / Per-IDE Locations

### 1. Claude Code
- **Plugin Mode (zero copy):** `claude --plugin-dir /path/to/solo-founder-council-plugin`
- **Global Skill:** Copy `skills/solo-founder-council` -> `~/.claude/skills/solo-founder-council` (Windows: `%USERPROFILE%\.claude\skills\solo-founder-council`)
- **Project Skill:** Copy `skills/solo-founder-council` -> `<repo>/.claude/skills/solo-founder-council`

### 2. Google Antigravity
- **Global Skill:** Copy `skills/solo-founder-council` -> `~/.gemini/antigravity/skills/solo-founder-council` (Windows: `%USERPROFILE%\.gemini\antigravity\skills\solo-founder-council`)
- **Project Skill:** Copy `skills/solo-founder-council` -> `<repo>/.agent/skills/solo-founder-council`

### 3. OpenAI Codex CLI
- **Global Skill:** Copy `skills/solo-founder-council` -> `~/.codex/skills/solo-founder-council` (or `~/.agents/skills/solo-founder-council`)
- **Project Skill:** Copy `skills/solo-founder-council` -> `<repo>/.agents/skills/solo-founder-council`
- **Plugin Manifest:** Root `plugin.json` follows Agent Plugins 1.0.0 schema.

### 4. Cursor / Other Agent-Skills Tools
- Copy `skills/solo-founder-council` -> `<repo>/.cursor/skills/solo-founder-council` or `~/.cursor/skills/solo-founder-council`.
