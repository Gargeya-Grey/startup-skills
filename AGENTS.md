# Maintaining this repository

This file is for the repository owner and the owner's agents. To install the skills, follow [README.md](README.md) and skip this file.

## Where the skills live

- This repository holds published copies of two skill packs for other people.
- The live source of each pack is the owner's local plugin:
  - Solo Founder Council: `~/.claude/local-marketplace/solo-founder-council` (plugin name `solo-founder-council`).
  - Bartlett Laws: `~/.claude/local-marketplace/bartlett`.
- The owner's sync script installs the live source in Claude Code, Codex and Antigravity on every machine. Edit skill content in the live source only.
- `solo-founder-council-plugin/scripts/install.ps1`, `install.sh` and the install prompt in README.md are for other people. The owner's machines get the skills from the sync script, so a loose copy from these installers would only duplicate them.

## Publish an update

1. Copy `skills/solo-founder-council` from the live source over `solo-founder-council-plugin/skills/solo-founder-council`. Copy the live `bartlett/skills` over `bartlett/skills` the same way.
2. Set the live source's version in `solo-founder-council-plugin/plugin.json`, `solo-founder-council-plugin/.claude-plugin/plugin.json` and the title of `solo-founder-council-plugin/README.md`.
3. Add an entry to `solo-founder-council-plugin/CHANGELOG.md`.
4. Run `python solo-founder-council-plugin/scripts/verify.py`. Done when every check passes.
5. Open a pull request to `main`.
