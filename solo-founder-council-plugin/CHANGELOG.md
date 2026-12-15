# Changelog

## 1.2.5 (2026-12-15) — Review fixes

- **`founder_diagnostics.py unit-economics`:** the CFA level tests use exact values of the typed inputs, not whole cents. An exact tie still stays below a level, and any real excess, even half a cent, now reaches it. The flag for 30-day gross profit not above CAC now starts its advice with "Council advice".
- **`verify.py`:** checks that `hormozi-03` states the three levels with the lesson's names and a strict ">", and that gross margin, churn, expansion and growth rate are all read as percents.

## 1.2.4 (2026-12-15) — Percent inputs

- **`founder_diagnostics.py unit-economics`:** every rate is a percent. `--monthly-churn 1` now means 1%, not 100%, and `--gross-margin 0.8` means 0.8%, not 80%. Before this release, a value of 1 or less was read as a decimal. A monthly churn above 100% now gives an error.
- **`verify.py`:** new checks for the CFA levels on 9 cases (exact ties included), for the CFA wording, and for percent inputs.

## 1.2.3 (2026-12-15) — CFA levels as Hormozi's lesson states them

- **Hormozi, money models:** the CFA levels use the names and thresholds of Hormozi's [CFA lesson](https://www.acquisition.com/training/money/cfa): "Level 1: Contribution baseline" (lifetime gross profit > CAC, ideally >= 3x), "Level 2: Self-funded (1x CFA)" (30-day gross profit > 1x CAC) and "Level 3: Compounding (2x+ CFA)" (30-day gross profit > 2x CAC). The 1.2.2 entry said "at least" for Levels 2 and 3. That was wrong: the lesson uses a strict ">".
- **`founder_diagnostics.py unit-economics`:** an exact tie does not reach a level. Money is compared in whole cents, so a float error cannot lift a tie above a threshold. The Level 1 status is now `CONTRIBUTION_BASELINE` (it was `LIFETIME_BASELINE_CFA`). `CASH_DRAINING` means that lifetime gross profit is not above CAC, or, with no CAC, that 30-day gross profit is negative. Advice in a status starts with "Council advice".
- **Text:** the same names and thresholds in `hormozi-03`, `hormozi-01`, `00-council-tensions-and-synthesis`, `INDEX` and the evals.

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
