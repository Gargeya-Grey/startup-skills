# Solo Founder Council Plugin (`v1.2.4`)

A production-grade, multi-IDE **Agent Plugin & Traversable Knowledge Graph** that synthesizes four complementary veteran operators into one calibrated decision system for solo founders and lean builders:

| Operator | Core Domain Ownership | Signature Frameworks Included |
|---|---|---|
| **Paul Graham** | Ideas, PMF, Early Execution, Survival & Founder Focus | Organic Ideas & Tarpit Avoidance, Do Things That Don't Scale, Default Alive/Dead, Ramen Profitability, Maker's Schedule, Founder Mode, Schlep Blindness |
| **April Dunford** | Market Positioning, Differentiation & Buying Narrative | *Obviously Awesome* 5+1 Positioning Sequence, Competitive Alternatives (incl. Status Quo), *Sales Pitch* (Setup + Follow-Through), Defeating Buyer Indecision (FOMU) |
| **Patrick Campbell** | SaaS Monetization, Value Metrics, WTP & Retention | Value Metrics, Quantified Buyer Persona Matrix, Feature Value Matrix, Van Westendorp Price Sensitivity, Price Localization (PPP), Voluntary vs. Involuntary Churn, NRR > 100% |
| **Alex Hormozi** | Offers, Money Models (CFA), Constraints, Acquisition, Sales & 2026 Content | Value Equation, Grand Slam Offer, `$100M Money Models` (30-day CFA, four offer types & 16 mechanisms), 2026 Theory of Constraints, 10-Stage Scaling Roadmap, Core Four, C.L.O.S.E.R., `$100M Sales Teams`, 2026–2027 Algorithm & AI-Era Proof |

> **Core Philosophy: Learn & Synthesize, Don't Replicate.**
> The four operators intentionally disagree on key trade-offs (e.g., Hormozi's upfront cash speed vs. Campbell's recurring value-metric expansion; Hormozi's direct-response offer stacking vs. Dunford's crisp category framing; PG's patient manual craft vs. Hormozi's Rule-of-100 outbound intensity). This plugin surfaces those **productive tensions**, runs deterministic math, checks transfer limits, and helps you make **original, high-conviction founder decisions**.

## Multi-IDE Compatibility
- **Claude Code**: `claude --plugin-dir ./solo-founder-council-plugin` or install to `~/.claude/skills/solo-founder-council`
- **Google Antigravity**: `.agent/skills/solo-founder-council` (project) or `~/.gemini/antigravity/skills/solo-founder-council` (global)
- **OpenAI Codex CLI**: Native `plugin.json` (Agent Plugins 1.0.0) or `~/.codex/skills/solo-founder-council` / `.agents/skills/solo-founder-council`
- **Cursor / Generic Agent**: `.cursor/skills/solo-founder-council` or `~/.cursor/skills/solo-founder-council`

## Built-In Quantitative Engine (`founder_diagnostics.py`)
Pure Python standard library (zero external dependencies) with 6 deterministic calculators:
1. `unit-economics` — LTV, Gross Profit, LTV:CAC, Payback Months, 30-day CFA status, Churn Ceiling, NRR & involuntary churn impact
2. `default-alive` — Paul Graham Default Alive / Default Dead runway vs. profitability crossing math
3. `value-equation` — Hormozi Value Equation scoring + marginal sensitivity ranking
4. `stage-check` — 10-Stage Scaling Roadmap placement + Solo Stage 0–2 overrides
5. `pricing-audit` — Patrick Campbell SaaS monetization health, NRR check & Van Westendorp optimal price range
6. `positioning-audit` — April Dunford 5-Component sequence integrity check

## Quick Verify & Install
```bash
python scripts/verify.py
```
- **Windows:** `.\scripts\install.ps1 -Target all -Scope global`
- **macOS/Linux:** `./scripts/install.sh --target all --scope global`

## Disclaimer
Original educational synthesis of publicly shared essays, books, talks, and podcasts from Paul Graham, April Dunford, Patrick Campbell, and Alex Hormozi. Not affiliated with, endorsed by, or reproducing proprietary transcripts/copyrighted text from any of them or their organizations.
