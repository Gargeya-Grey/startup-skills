---
description: "Unified Knowledge Graph and Intent-to-Node Routing Matrix for the Solo Founder Council (Paul Graham, April Dunford, Patrick Campbell, Alex Hormozi)."
---

# Solo Founder Council — Knowledge Graph & Routing Matrix

**Loading Budget:** Read **1–3 nodes** per turn. Follow node wikilinks only when reasoning hits a cross-domain dependency.

## Intent-to-Node Routing Matrix

| User Situation / Question | Primary Node(s) | Counterweight / Lens | CLI Subcommand |
|---|---|---|---|
| **Pre-PMF / Idea / First 10 users / "Nobody wants this"** | `[[pg-01-ideas-pmf-and-unscalable]]` | `[[01-applicability-and-solo-lens]]`, `[[dunford-01-obviously-awesome-positioning]]` | `stage-check` |
| **Runway / Burn / Focus / Schedule / Founder Mode** | `[[pg-02-growth-default-alive-and-focus]]` | `[[02-decision-heuristics]]`, `[[hormozi-01-constraints-and-10-stages]]` | `default-alive` |
| **Unclear differentiation / "What category are we?" / Messaging** | `[[dunford-01-obviously-awesome-positioning]]` | `[[01-applicability-and-solo-lens]]`, `[[03-buyer-and-founder-psychology]]` | `positioning-audit` |
| **Sales narrative / Demos stall / Lost to "no decision" (FOMU)** | `[[dunford-02-sales-pitch-and-indecision]]` | `[[hormozi-04-leads-sales-and-2026-content]]`, `[[03-buyer-and-founder-psychology]]` | `positioning-audit` |
| **SaaS pricing tiers / Value metric / WTP / Localization** | `[[campbell-01-pricing-value-metrics-and-wtp]]` | `[[00-council-tensions-and-synthesis]]`, `[[hormozi-03-money-models-and-cfa]]` | `pricing-audit` |
| **SaaS churn / Delinquent cards / NRR / Annual upgrades** | `[[campbell-02-saas-retention-nrr-and-churn]]` | `[[hormozi-03-money-models-and-cfa]]`, `[[03-buyer-and-founder-psychology]]` | `unit-economics`, `pricing-audit` |
| **Revenue plateau / Bottleneck / "What do I focus on?"** | `[[hormozi-01-constraints-and-10-stages]]` | `[[01-applicability-and-solo-lens]]`, `[[02-decision-heuristics]]` | `stage-check` |
| **Offer feels weak / "Too expensive" / Guarantees / Bonuses** | `[[hormozi-02-offers-and-value-equation]]` | `[[dunford-01-obviously-awesome-positioning]]`, `[[03-buyer-and-founder-psychology]]` | `value-equation` |
| **Can't afford ads / Slow payback / Upsells, Downsells, CFA** | `[[hormozi-03-money-models-and-cfa]]` | `[[campbell-01-pricing-value-metrics-and-wtp]]`, `[[00-council-tensions-and-synthesis]]` | `unit-economics` |
| **Leads / Core Four / 2026 Social Content / Sales Closing / AI** | `[[hormozi-04-leads-sales-and-2026-content]]` | `[[01-applicability-and-solo-lens]]`, `[[03-buyer-and-founder-psychology]]` | — |
| **Should I do X vs Y? / Strategy conflict / Red-team plan** | `[[00-council-tensions-and-synthesis]]` | `[[02-decision-heuristics]]`, `[[01-applicability-and-solo-lens]]` | — |

## Lifecycle Map (Which Operator Leads at Each Stage)

```
STAGE 0-1 (Idea -> First Loving Paying Users)
  LEAD: Paul Graham (Ideas, Unscalable Manual Validation, Maker Focus)
  SUPPORT: April Dunford (Early Competitive Alternatives) + Hormozi (Stage 0-1 Gating)
         |
         v
STAGE 1-2 (Repeat Paying Customers -> Clear Differentiation & Pricing)
  LEAD: April Dunford (Positioning & Sales Narrative) + Patrick Campbell (Value Metric & WTP)
  SUPPORT: Hormozi (Value Equation & High-Trust Risk Reversal)
         |
         v
STAGE 2-4 (Predictable Acquisition, Cash Payback & Retention)
  LEAD: Alex Hormozi (Constraints, Core Four, Money Models/CFA, 2026 Content)
        + Patrick Campbell (Involuntary Churn, NRR, Term Optimization)
  GUARDRAIL: Paul Graham (Default Alive, Founder Mode, Avoid Premature Complexity)
```

## Full Node Catalog
- **Shared Core**
  - `[[00-council-tensions-and-synthesis]]` — Six clashes where PG, Dunford, Campbell, and Hormozi disagree (incl. Clash 6, sell cheap early vs. charge on value) and how to adjudicate by business model & stage.
  - `[[01-applicability-and-solo-lens]]` — Transfer limits for Solo Founders, SaaS, High-Trust/EdTech/Regulated (PG: school districts are slow), Enterprise, 2026 AI Activity Inflation filter with dated cites, and PPP caveats.
  - `[[02-decision-heuristics]]` — Cross-operator mental models (Inversion, Throughput vs. Activity, More-Better-New, Default Alive, First-Principles Validation, Asymmetric Bets).
  - `[[03-buyer-and-founder-psychology]]` — Unified buyer & founder psychology (Status-quo inertia, FOMU/indecision, 2026 Trust Equation, Loss Aversion, WTP Anchoring, Schlep Blindness, Dopamine Traps).
- **Paul Graham**
  - `[[pg-01-ideas-pmf-and-unscalable]]` — Organic ideas, Tarpit trap, fast-deciding first customers, 100 loving users, Do Things That Don't Scale, Schlep Blindness.
  - `[[pg-02-growth-default-alive-and-focus]]` — Compounding weekly growth, Default Alive/Dead, Ramen Profitability, Maker's Schedule, Founder Mode (Sept 2024), Top Idea in Mind, Power Over Profit (Sept 2026), 15%/month high-growth reference point.
- **April Dunford**
  - `[[dunford-01-obviously-awesome-positioning]]` — 5+1 Positioning Sequence (2nd edition, Feb 2026: five steps), Competitive Alternatives (incl. Status Quo), Differentiated Value, Target Market Characteristics, Market Category Selection, Positioning an AI Product (May 2026).
  - `[[dunford-02-sales-pitch-and-indecision]]` — *Sales Pitch* 2-Part Narrative (Setup + Follow-Through), Buyer FOMU / No-Decision (the 40–60% stat is Dixon & McKenna's *JOLT Effect*), pitch as positioning test, Teaching Buyers How to Buy.
- **Patrick Campbell**
  - `[[campbell-01-pricing-value-metrics-and-wtp]]` — Monetization 4x leverage (vendor data, pre-2022), Value Metrics, AI-era pricing evidence (Bain, Paddle; not Campbell's), Quantified Persona Matrix, Feature Value Matrix, Van Westendorp WTP, PPP Localization, Quarterly Pricing Loops.
  - `[[campbell-02-saas-retention-nrr-and-churn]]` — Voluntary vs. Involuntary Churn (involuntary is 20–40% of all churn, vendor data), NRR > 100%, Term Optimization (hypotheses), Salvage Offers, Reactivation.
- **Alex Hormozi**
  - `[[hormozi-01-constraints-and-10-stages]]` — Theory of Constraints 4 steps (Nov–Dec 2026 episode, reported) + 10-Stage Scaling Roadmap (Stages 0–9; employee bands from Acquisition.com, graduation actions adapted by the council; Solo Stages 0–2 gating).
  - `[[hormozi-02-offers-and-value-equation]]` — Value Equation, 4 Market Criteria, Delivery Cube, Trim & Stack, 4 Guarantee Types, Real Scarcity/Urgency, MAGIC Naming.
  - `[[hormozi-03-money-models-and-cfa]]` — `$100M Money Models`: Client Financed Acquisition (Level 2, Self-funded (1x CFA): 30-day gross profit > 1x CAC; Level 3, Compounding (2x+ CFA): > 2x CAC) + 16 Attraction/Upsell/Downsell/Continuity mechanisms.
  - `[[hormozi-04-leads-sales-and-2026-content]]` — Core Four, Rule of 100, 4 Lead Getters, C.L.O.S.E.R. + 3 Objections + `$100M Sales Teams` (free course), 2026–2027 Algorithm & Proof-over-AI Content, Creator Risk Spectrum, AI-Era Wealth Filter (stated views vs. council synthesis).
