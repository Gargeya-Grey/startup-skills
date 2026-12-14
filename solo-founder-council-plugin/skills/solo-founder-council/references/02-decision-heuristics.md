---
description: "Cross-operator founder decision algorithms: Inversion, Throughput vs Activity, More-Better-New, Default Alive, First-Principles Validation, and Asymmetric Bets."
connections: [00-council-tensions-and-synthesis, 01-applicability-and-solo-lens, 03-buyer-and-founder-psychology, pg-02-growth-default-alive-and-focus, hormozi-01-constraints-and-10-stages]
---

# 02 — Cross-Operator Decision Heuristics

Surface tactics expire every 18 months. Underlying decision algorithms compound for decades. Use these eight heuristics—distilled across all four council operators—whenever evaluating trade-offs in `DECIDE` or `PRESSURE-TEST` mode.

## 1. Throughput Over Local Activity (Hormozi)
- **Test**: *"If this succeeds brilliantly, does end-to-end system throughput (Default Alive survival, cash collected, retained users) rise—or does only local activity rise?"*
- Improving any step other than the single current bottleneck yields **zero** net system lift.

## 2. Brutal Inversion (Hormozi + PG)
- **Test**: *"What are the 1–2 things that, if stopped for 30 days, would kill revenue, survival, or user love? Protect those ruthlessly; treat everything else as optional."*
- Forward wishlists expand infinitely; inversion strips away decorative work ("playing house" — PG).

## 3. Default Alive Check Before Everything Else (PG)
- **Test**: *"At our current revenue, growth rate, and burn, do we reach profitability before cash runs out without needing a miracle?"* (`[[pg-02-growth-default-alive-and-focus]]`)
- Run `python scripts/founder_diagnostics.py default-alive`. If Default Dead, every long-horizon nice-to-have dies immediately until burn drops or revenue compounds.

## 4. More -> Better -> New Sequencing (Hormozi)
Never jump straight to **New** (new product, new channel, new persona) to escape the boredom of **More** and **Better**:
1. **MORE**: Increase volume on what already works (lowest risk, fastest lift).
2. **BETTER**: Improve conversion, positioning clarity (`[[dunford-01-obviously-awesome-positioning]]`), pricing/value metric (`[[campbell-01-pricing-value-metrics-and-wtp]]`), or retention (`[[campbell-02-saas-retention-nrr-and-churn]]`).
3. **NEW**: Only add a second product/channel when *More* and *Better* hit genuine diminishing returns.

## 5. Price & Positioning Before More Traffic (Campbell + Dunford)
- **Leverage (vendor data, pre-2022; see `campbell-01`)**: Improving **monetization/pricing** (~4x impact) and **retention** (~2x impact) tends to beat pouring more budget into **acquisition** (1x impact) (`[[campbell-01-pricing-value-metrics-and-wtp]]`).
- Similarly, fixing **weak positioning** multiplies the ROI of every future sales call, landing page visit, and ad dollar (`[[dunford-01-obviously-awesome-positioning]]`). Don't buy traffic to a fuzzy message or broken pricing metric.

## 6. Volume Calibration Before Calling a Strategy "Dead" (Hormozi + PG)
- Distinguish **Execution / Sample-Size Failure** (sent 10 cold emails, posted 4 times, ran 3 demos) from **Model Failure** (executed cleanly at meaningful volume and still saw zero pull).
- Define the exact test sample upfront (e.g., 50 targeted outreach messages or 15 user interviews) before judging.

## 7. Asymmetric Reversible Bets (Solo Survival Rule)
- Prefer experiments with **capped downside** (low cash, <=14 days calendar, zero brand damage) and **high information or revenue upside**.
- Beware irreversible traps: 6-month silent builds without buyer commitments, premature full-time hires, heavy fixed overhead, or burning brand trust with fake scarcity.

## 8. Evidence Over Identity (All Four Operators)
- Ask: *"Am I defending this choice because customer behavior supports it—or because changing it hurts my ego as an engineer / visionary / founder?"* (`[[03-buyer-and-founder-psychology]]`)

## Trade-Off Scoring Rubric (Option A vs. Option B)
Score each candidate option 1–5 on:
1. **Binding Constraint Relief** (Widens today's #1 bottleneck?)
2. **Time-to-Truth** (Days until real buyer action confirms/falsifies?)
3. **Solo Energy & Cash Feasibility** (Respects Maker blocks & runway?)
4. **Compounding Equity** (Leaves durable proof, positioning clarity, retention, or cash?)
5. **Reversibility / Downside Cap** (Cheap to unwind if wrong?)
