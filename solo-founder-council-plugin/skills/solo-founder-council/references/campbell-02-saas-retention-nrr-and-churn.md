---
description: "Patrick Campbell's SaaS retention engine: Voluntary vs Involuntary (Delinquent) Churn recovery (20-40% of churn), Net Revenue Retention (NRR > 100%), Term Optimization, and Salvage Flows."
connections: [campbell-01-pricing-value-metrics-and-wtp, hormozi-03-money-models-and-cfa, 03-buyer-and-founder-psychology, 01-applicability-and-solo-lens]
---

# Patrick Campbell 02 — SaaS Retention, Delinquent Churn & NRR

While **Hormozi** frames retention through the **Churn Ceiling** (`Max Customers = New/mo / Churn`) and **First-Win Onboarding**, **Patrick Campbell** adds the critical **mechanical & subscription-billing layer** that solo SaaS founders routinely overlook—often leaving 20–40% of lost MRR sitting on the table.

## 1. Split Churn Into Two Totally Different Problems
Never lump all churn into one number. Always separate:

### A. Involuntary (Delinquent) Churn — 20% to 40% of Total SaaS Churn!
- **Cause**: Expired cards, bank fraud blocks, insufficient limits, or silent payment retries failing—customers who *wanted* to stay and didn't even realize they cancelled!
- **Why Solo Founders Love Fixing This First**: Zero product rebuild required; pure high-margin MRR recovery.
- **Tactical Recovery Stack**:
  1. **Pre-Dunning Alerts**: Notify cards expiring in 14 days *before* failure.
  2. **Smart Payment Retries**: Retry failed charges at optimal billing days/times (e.g., Stripe Smart Retries) instead of static 24-hour bursts.
  3. **Plain-Text Human Recovery Emails**: Short, zero-jargon emails with a **1-click update link (no login wall!)** outperform slick HTML billing templates.
  4. **In-App Graceful Banners**: Soft, helpful in-app banner prompting card update before hard lockout.

### B. Voluntary (Active) Churn — 60% to 80% of Total Churn
Driven by poor customer fit, failed First-Win onboarding, missing habit loops, or price-to-value mismatch. Fix with:
1. **First-Win Activation (First 7–14 Days)**: Collapse time to the single aha-moment correlated with 6-month survival.
2. **Usage Drop Intervention**: Alert when core weekly activity drops to zero; trigger a personal Loom or short check-in before they emotionally check out.
3. **Value Metric Alignment**: Ensure light users aren't overpaying and heavy users see proportional ROI (`[[campbell-01-pricing-value-metrics-and-wtp]]`).

## 2. Term Optimization (The Highest-ROI Mechanical Retention Lever)
- **Empirical Finding**: Annual/multi-month subscribers churn at **one-third to one-fifth the rate** of monthly subscribers—because monthly billing forces 12 cancel decisions/year vs. 1.
- **Campbell's Timing Secret**: Do NOT rely only on an annual toggle on the checkout page (cold buyers hesitate to commit upfront). Trigger a **targeted annual upgrade offer at Day 30–90**, right *after* the user has experienced real value ("Love seeing you complete 12 sessions—lock in 2 months free by switching to annual with 1 click").
- **Bonus Synergy**: Simultaneously accelerates **Hormozi's CFA cash collection** (`[[hormozi-03-money-models-and-cfa]]`).

## 3. Cancellation Flows & Salvage Offers (Not Dark Patterns!)
Make cancelling clean and honest (never trap users—that triggers chargebacks and public backlash), but insert a 2-step **diagnostic + tailored salvage**:
1. Ask 1 quick reason (*"Too expensive / Missing feature / Pausing for season / Switched tool / Not using enough"*).
2. Present a **matched alternative** (never blast generic discounts to everyone):
   - *Seasonal / temporary break* (huge in Education/EdTech during summer breaks!) -> **Pause Plan (1–3 months)** preserving their data.
   - *Budget squeeze* -> **Feature Downsell / Lite Tier** or brief 30-day relief.
   - *Not getting value* -> **Free 15-min Setup / Concierge Rescue Call**.

## 4. Net Revenue Retention (NRR) & The Churn Ceiling
$$\text{NRR} = \frac{\text{Starting MRR} + \text{Expansion MRR} - \text{Contraction MRR} - \text{Churned MRR}}{\text{Starting MRR}}$$
- **NRR < 90%**: Leaky bucket—fix onboarding, involuntary churn, and fit before scaling acquisition.
- **NRR 95–100%**: Healthy solo SaaS foundation.
- **NRR > 100% (Negative Net Churn)**: Expansion from value metrics + add-ons exceeds churn—your business grows *even if you acquire zero new customers*.

Run `python scripts/founder_diagnostics.py unit-economics` and `pricing-audit` to quantify your Churn Ceiling, Involuntary Churn recovery upside, and NRR.
