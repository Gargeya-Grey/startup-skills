# Changelog

## 1.0.0 (2026-12-04) — Initial Multi-Operator Solo Founder Council Release
- Renamed and architected as a unified 4-operator strategic council (`solo-founder-council-plugin`) integrating **Paul Graham**, **April Dunford**, **Patrick Campbell**, and **Alex Hormozi (2025–2026)**.
- Built dual manifests (`plugin.json` + `.claude-plugin/plugin.json`), cross-platform installers (`install.ps1`, `install.sh`), and automated test suite (`verify.py`).
- Designed strict progressive disclosure: lean `SKILL.md` (~90 lines), routing matrix in `references/INDEX.md`, and 14 modular cross-linked reference nodes across 4 shared council lenses and 10 operator-specific domain nodes.
- Added `00-council-tensions-and-synthesis.md` to explicitly adjudicate productive disagreements between the four operators by business stage and model.
- Built zero-dependency `scripts/founder_diagnostics.py` with 6 CLI calculators (`unit-economics`, `default-alive`, `value-equation`, `stage-check`, `pricing-audit`, `positioning-audit`).
- Shipped 24 trigger tests (`evals/triggers.json`) and 12 rubric-scored multi-operator evaluations (`evals/evals.json`).
