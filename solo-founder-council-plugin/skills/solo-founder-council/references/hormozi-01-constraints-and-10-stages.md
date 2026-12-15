---
description: "Alex Hormozi's Theory of Constraints 4 steps (Nov-Dec 2026 episode, reported) paired with Acquisition.com's 10-Stage Scaling Roadmap (Stages 0-9) and strict Solo Founder (Stages 0-2) gating."
connections: [01-applicability-and-solo-lens, 02-decision-heuristics, pg-01-ideas-pmf-and-unscalable, hormozi-02-offers-and-value-equation, hormozi-03-money-models-and-cfa]
---

# Alex Hormozi 01 — Theory of Constraints & 10-Stage Scaling Roadmap

Combines two Acquisition.com diagnostic systems:
1. **Theory of Constraints (TOC)** from the episode "Unfortunately, Business Really Is This Simple" (YouTube Nov 29, 2026; podcast summary Dec 3, 2026). **Reported** through two third-party summaries that agree; I did not read the source. The video date comes from a third-party note. https://brycewatson.com/research/hormozi-constraints/ , https://www.shortform.com/podcast/episode/the-game-w-alex-hormozi-2026-12-03-episode-summary-unfortunately-business-really-is-this-simple . He cites "500 one-on-one consultations over three years" (reported).
2. **The 10-Stage Scaling Roadmap (Stages 0–9)**, which stops founders from copying playbooks built for companies 5 stages ahead. Stage names and constraints: https://www.acquisition.com/training/scalingstart (read 2026-12-14).

## Part A: Theory of Constraints, 4 Steps (episode transcript, Dec 2026: https://podinsights.io/shows/the-game-with-alex-hormozi/unfortunately-business-really-is-this-simple-2026-12-03)
A business is a throughput chain (`Attention -> Leads -> Conversion -> Cash/Unit Economics -> Delivery -> Retention`). Like a 4-lane highway narrowing to a 1-lane bridge, improving any non-bottleneck yields **zero** system growth until the bridge is widened.

1. **Step 1 — De-constraining the Entrepreneur**: Use **Inversion** (`[[02-decision-heuristics]]`). For one week, set a 15-minute timer and write down what you did each time it goes off. Delegate before you hire. Council addition: protect only the 1–3 activities whose removal kills survival/revenue within 30–90 days.
2. **Step 2 — Add Efficiency to the Business**: Before pouring more leads in, educate prospects (video sales letters), qualify them (BANT), raise prices when the close rate is high, and raise fast cash from prepay and reactivation (`[[dunford-01-obviously-awesome-positioning]]`, `[[campbell-01-pricing-value-metrics-and-wtp]]`, `[[campbell-02-saas-retention-nrr-and-churn]]`).
   - Price rule, reported from one source, so treat it as a test: at a close rate of 80% or more, test 2–3x the current price; at 70% or more, test 1.5–2x.
3. **Step 3 — Attack the Constraint With Volume and Violence**: First decide whether you are demand-limited or supply-limited, then ask "what would it take to do 10x?" and push volume at that one constraint. Council note: expect boredom; founders sabotage this step (`[[03-buyer-and-founder-psychology]]`).
4. **Step 4 — Industry-Specific BBs** (his name for the tactics specific to your industry).
   - General TOC principle, not one of the four reported steps: relieving one constraint moves the bottleneck (leads surge -> onboarding breaks). Council cadence: re-diagnose every 30–90 days from fresh metrics.

## Part B: The 10-Stage Scaling Roadmap

Employee bands and the rule "Count employees, not freelancers" come from Acquisition.com's roadmap lesson (https://www.acquisition.com/training/context, read 2026-12-15). Stage names and constraint wording follow https://www.acquisition.com/training/scalingstart; the two pages word Stages 6 and 9 differently. The Graduation Action column is the council's adaptation of the lesson's actions.

| Stage | Name | Employees (Acquisition.com) | Primary Binding Constraint | Graduation Action (council adaptation) |
|---|---|---|---|---|
| **0** | **Improvise** | None | Nothing proven to sell yet. | Ship V1 to beta users; prove real pain relief (`[[pg-01-ideas-pmf-and-unscalable]]`). |
| **1** | **Monetize** | 1 | No consistent paying customers. | Convert early/warm users into repeat paying buyers. |
| **2** | **Advertise** | 1 | Feast-or-famine customer flow. | Pick ONE Core Four channel; run daily unbroken promotion (**Rule of 100**). |
| **3** | **Stabilize** | 1–4 | Delivery/ops exceeds founder hours. | Hire/productize core delivery & support so quality holds. |
| **4** | **Prioritize** | 5–9 | Diluted focus across too many avatars/channels. | Niche to best-fit highest-LTV avatar; max Channel #1 before Channel #2. |
| **5** | **Productize** | 10–19 | Low LTV per customer. | Launch expansion/continuity/second offer to existing buyers (`[[hormozi-03-money-models-and-cfa]]`). |
| **6** | **Optimize** | 20–49 | Time and resources wasted on additional work. | Do everything *better* (conversion, margins, management cadence). |
| **7** | **Categorize** | 50–99 | Disorganized pipelines & systems. | Triage & segment leads, customers, support, hiring. |
| **8** | **Specialize** | 100–249 | Generalists hit complexity limit. | Build dedicated functional teams & leaders. |
| **9** | **Capitalize** | 250–500 | Growth hits a plateau, or the main product line grows more slowly than you want. | M&A, governance, capital allocation. |

## Solo Founder Gating Rules (Stages 0–2; council heuristics, thresholds are not Hormozi's)
- Run `python scripts/founder_diagnostics.py stage-check` to lock your stage and check metric overrides.
- **Zero/few buyer conversations/wk** -> Acquisition constraint (`[[hormozi-04-leads-sales-and-2026-content]]`).
- **Conversations happen, <15% convert** -> Positioning, Offer, or Sales constraint (`[[dunford-01-obviously-awesome-positioning]]`, `[[hormozi-02-offers-and-value-equation]]`).
- **People buy, 30-day gross profit <= CAC** -> Money Model / Pricing constraint (`[[hormozi-03-money-models-and-cfa]]`, `[[campbell-01-pricing-value-metrics-and-wtp]]`).
- **People buy, >8% monthly churn** -> Retention/Onboarding constraint (`[[campbell-02-saas-retention-nrr-and-churn]]`).
