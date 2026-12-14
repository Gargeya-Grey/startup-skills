# Changelog

## 1.2.2 (2026-12-15) — Source corrections

This release brings the public copy up to the maintained version. Versions 1.1.0 to 1.2.1 were not published here.

- **Hormozi, money models:** the CFA levels follow Hormozi's own lesson. Level 1 is the lifetime contribution baseline (lifetime gross profit above CAC, ideally 3x or more). Level 2 is self-funded (30-day gross profit of at least 1x CAC). Level 3 is compounding (at least 2x CAC). `founder_diagnostics.py unit-economics` reports all three levels, reports `CASH_DRAINING` only below Level 1, and reports a zero CAC instead of dividing by it.
- **Stage check:** `--fte` counts the founder as the first head. The output labels this as the council's reading of Hormozi's employee bands.
- **Paul Graham, growth:** 15%/month is a high-growth reference point from Graham's example, not a pass-or-fail line. The council judges momentum against the founder's own goal and baseline.
- **Hormozi, offers:** "Four Offer Types (16 Mechanisms)" replaces the earlier pillar wording, with the course's own names.
- **Hormozi, constraints:** the step names, the one-week time study and the price-test rule follow Hormozi's own words. The employee bands follow Hormozi's published stage table.
- **Sources:** quotes from Paul Graham and April Dunford match their published wording. FOMU is credited to Matthew Dixon and Ted McKenna, and the 40–60% figure to *The JOLT Effect*. A council reading or hypothesis now carries a label, so it does not read as an operator's own claim.
- **SKILL.md:** new guardrail 5, "Source Labels".
- **Evals:** expectations match the new wording.

## 1.0.0 (2026-12-04) — Initial Multi-Operator Solo Founder Council Release
- Renamed and architected as a unified 4-operator strategic council (`solo-founder-council-plugin`) integrating **Paul Graham**, **April Dunford**, **Patrick Campbell**, and **Alex Hormozi (2025–2026)**.
- Built dual manifests (`plugin.json` + `.claude-plugin/plugin.json`), cross-platform installers (`install.ps1`, `install.sh`), and automated test suite (`verify.py`).
- Designed strict progressive disclosure: lean `SKILL.md` (~90 lines), routing matrix in `references/INDEX.md`, and 14 modular cross-linked reference nodes across 4 shared council lenses and 10 operator-specific domain nodes.
- Added `00-council-tensions-and-synthesis.md` to explicitly adjudicate productive disagreements between the four operators by business stage and model.
- Built zero-dependency `scripts/founder_diagnostics.py` with 6 CLI calculators (`unit-economics`, `default-alive`, `value-equation`, `stage-check`, `pricing-audit`, `positioning-audit`).
- Shipped 24 trigger tests (`evals/triggers.json`) and 12 rubric-scored multi-operator evaluations (`evals/evals.json`).
