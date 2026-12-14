---
description: "Alex Hormozi's 2025-2026 $100M Money Models: Client Financed Acquisition (CFA 30-day payback math) and the four Offer Types (Attraction, Upsell, Downsell, Continuity — 16 mechanisms)."
connections: [hormozi-02-offers-and-value-equation, campbell-01-pricing-value-metrics-and-wtp, campbell-02-saas-retention-nrr-and-churn, 00-council-tensions-and-synthesis]
---

# Alex Hormozi 03 — $100M Money Models & Client Financed Acquisition (2025–2026)

A great single offer gets sales; a **Money Model** (an intentional offer sequence) makes customer acquisition **self-funding** so growth never starves for cash.

## 1. Client Financed Acquisition (CFA) Math
Bootstrapped solo founders stall on paid acquisition when CAC takes 6–12 months to recover.

$$\text{30-Day Gross Profit per Customer} \ge \text{CAC}$$

- **Level 1, Lifetime Contribution Baseline**: lifetime gross profit exceeds CAC, ideally by at least 3x (https://www.acquisition.com/training/money/cfa, read 2026-12-15).
- **Level 2, Self-Funded CFA (>=1x CAC)**: Acquisition.com's Money Models lesson states the rule as first-30-day gross profit greater than the cost of acquiring that customer (https://www.acquisition.com/training/money/context, read 2026-12-14). Gross profit is already net of COGS, so never add COGS to CAC: that double counts.
- **Level 3, Compounding CFA (>=2x CAC)**: 30-day gross profit of at least 2x CAC funds the *next* customer inside the same 30-day cycle. The CFA lesson calls two times "the minimum threshold" for this level (https://www.acquisition.com/training/money/cfa).
- **Gross Margin Floor**: Target **>=80% gross margins** on software/digital/high-leverage services so revenue translates into usable cash.
- **Always Verify**: Run `python scripts/founder_diagnostics.py unit-economics` before scaling paid spend.

## 2. The Four Offer Types (16 Mechanisms)
Counts (6 attraction, 4 upsell, 3 downsell, 3 continuity) follow the course's offer-types page (https://www.acquisition.com/training/money/offer-types). Some names below are expanded for clarity; the course writes Win Money Back and Discounts. The book's own count is unconfirmed.

### Offer Type 1: Attraction Offers (Convert Strangers Profitably)
1. **Win Your Money Back**: Pay upfront for a sprint; hit objective milestones to earn money back/credit (uses loss aversion to drive huge compliance & testimonials).
2. **Free Giveaway + Fast-Track Promo**: High-value scholarship/giveaway captures leads; offer immediate structured upgrade to non-winners.
3. **Decoy Offer**: Bare-bones option beside a clearly superior paid option highlighting value contrast.
4. **Buy X, Get Y Free**: Bundles upfront volume (e.g., prepay 2 months/seats, get 3rd free) to pull forward 30-day cash without cutting unit price.
5. **Pay Less Now**: Small upfront deposit rolling into full price after fast initial trust proof.
6. **Free With Consumption**: Give setup/software/audit free upon recurring usage/retainer commitment.

### Offer Type 2: Upsell Offers (Solve the Next Problem at Peak Momentum)
1. **Classic Upsell**: Immediate logical next step right after checkout/onboarding.
2. **Menu Upsell**: Consultative 2–3 option add-on menu (prescribe what fits, explicitly *unsell* what they don't need—massive trust builder).
3. **Anchor Upsell**: Show premium comprehensive/DFY tier first so standard tier feels accessible (10–20% happily choose the anchor).
4. **Rollover Upsell**: Credit 100% of entry/pilot payment toward the core annual/full package.

### Offer Type 3: Downsell Offers (Monetize Qualified "No's" Without Discounting Core Value)
1. **Payment Plans**: Preserve full price (or slight financing spread) while lowering upfront cash friction.
2. **Free / Low-Friction Trial**: Pair with guided 7-day First-Win activation so risk-averse buyers feel certainty fast.
3. **Feature Downsell**: Strip high-touch/high-cost elements (1:1 calls, extra seats) into a genuinely lower-priced Lite tier (`[[campbell-01-pricing-value-metrics-and-wtp]]`).

### Offer Type 4: Continuity Offers (Compounding Recurring Cash Flow & Valuation)
1. **Continuity Bonus**: Valuable asset/setup included free *only* with ongoing subscription.
2. **Continuity Discount (Annual Prepay)**: 2 months free for annual prepay -> boosts 30-day CFA cash and may cut churn (hypothesis, `[[campbell-02-saas-retention-nrr-and-churn]]`).
3. **Waived Fee Offer**: Real setup/onboarding fee on monthly plans, waived on 6–12 month commitment.

## 3. Solo SaaS & High-Trust Translation
- **Stage 0–1 Rule**: Ship ONE clean core offer first; add Money Model layers only after real buyer objections appear.
- **SaaS/EdTech Translation**: Replace pushy click-funnel upsell popups with clean consultative tiers: *Free Diagnostic (Attraction) -> Self-Serve Value-Metric Plan (Core/Continuity) -> Annual 2-Months-Free or Guided Implementation Sprint (CFA Upsell) -> Lite/Pause Plan (Downsell)*.
