---
description: "Paul Graham's survival and execution principles: Compounding Weekly Growth, Default Alive vs Default Dead, Ramen Profitability, Maker's Schedule, Founder Mode, Top Idea in Your Mind, and Power Over Profit."
connections: [pg-01-ideas-pmf-and-unscalable, 01-applicability-and-solo-lens, 02-decision-heuristics, hormozi-01-constraints-and-10-stages]
---

# Paul Graham 02 — Survival, Focus & Founder Mode

Once an early product shows real pull, solo founders rarely fail from lack of intelligence—they fail from **running out of cash, losing focus to low-leverage distractions, or fragmenting their schedule**.

## 1. Default Alive vs. Default Dead (Survival Physics)
- **Definition**: Assuming current monthly revenue, monthly expenses, and your current revenue growth rate remain constant—**will you reach profitability before your cash hits $0?**
  - **Default Alive**: You cross profitability with runway to spare. You control your destiny and never make desperate choices.
  - **Default Dead**: Cash runs out before revenue covers expenses. You are on a ticking clock and must immediately cut burn, accelerate revenue, or pivot.
- **Why Founders Miss It**: Founders conflate "having 9 months of savings" with "being safe," ignoring that flat or slow growth guarantees death at Month 9.
- **Run the Math**: Always check with `python scripts/founder_diagnostics.py default-alive` rather than guessing.

## 2. Ramen Profitability (The Solo Founder Superpower)
- **Definition**: The business generates just enough net cash flow to cover the solo founder's lean personal living expenses.
- **Why It Changes Everything**: The moment a solo founder hits Ramen Profitability, **runway becomes infinite**. You can no longer be killed by market downturns, investor ghosts, or slow enterprise cycles—you gain unlimited time to compound product and distribution.
- **Solo Calibration**: For a founder living in a lower cost-of-living city while selling globally (Tier-1 USD/GBP/EUR pricing), Ramen Profitability can often be reached with just **5–25 paying customers**. That geographic arbitrage is an enormous strategic weapon (`[[01-applicability-and-solo-lens]]`).

## 3. Startup = Compounding Growth (Weekly Cadence)
- **Core Metric**: Pick ONE north-star growth metric (typically **revenue**; active usage only if pre-monetization) and measure it **weekly**, not quarterly.
- **Why Weekly Matters**: Compounding 5–7% per week feels tiny in Week 1, yet `1.05^52 = 12.6x/year`. Weekly measurement turns "grow the startup" into Friday accountability ("3 new paying users by Sunday—how?").
- **Solo Calibration (monthly reference point)**: A calm bootstrapped SaaS does not need 7%/week forever. PG's worked example (*How to Earn a Billion Dollars*, June 2026, https://paulgraham.com/earn.html): success rests on growth rate (users so happy they tell friends) and duration (market size); 15%/month is about 3.3%/week and about 4,384x in 5 years. Council reading: treat 15%/month as a high-growth reference point, not a pass-or-fail line. Judge momentum against the founder's own goal and baseline: 5%/month is about 1.8x a year, which can be healthy for a profitable bootstrapped business.

## 4. Maker's Schedule vs. Manager's Schedule
- **Manager's Schedule**: Days split into 1-hour meeting slots. Adding one 30-minute call costs 30 minutes.
- **Maker's Schedule**: Building software, writing deep strategy, or creating high-signal content requires **uninterrupted 3–4 hour blocks**. A single 2:00 PM call shatters the entire afternoon because of anticipation and context-switching overhead.
- **Solo Founder Solution**: Never scatter sales calls, demos, and admin across every day. Batch meetings/outreach into designated windows (e.g., Tue/Thu afternoons, or 3:30–5:30 PM daily) so morning Maker blocks stay sacred (`[[00-council-tensions-and-synthesis]]`).

## 5. "The Top Idea in Your Mind" (Protecting Attention)
- Whatever sits at the top of your mind in the shower is what actually improves. If fundraising, bureaucratic admin, side-project shiny objects, or Twitter drama occupy the top slot, your product and customers starve.
- **Rule**: Deliberately engineer your environment so **product utility + paying customer acquisition** stay in the top mental slot. Avoid unnecessary legal/corporate complexity, premature co-founder drama, and low-yield side gigs.

## 6. Founder Mode & Relentlessly Resourceful
- **Founder Mode** (Sept 2024 essay; month from its position on https://paulgraham.com/articles.html, reported; no 2026 update found): As you eventually add contractors or employees (Stage 3+), don't blindly delegate critical craft into black boxes (the conventional advice is to "hire good people and give them room to do their jobs"). Stay directly connected to customer reality, skip-level quality, and core product truth without micromanaging trivia.
- **Relentlessly Resourceful**: When Plan A hits a wall, don't freeze passively waiting for permission—adapt fast, test Plan B within 48 hours, and keep forward velocity alive.

## 7. Power Over Profit (Making Startups Powerful, Sept 2026)
- Source: https://paulgraham.com/powerful.html. In office hours PG asks: "what would make this company more powerful?" Raising profit only gives increments.
- Powerful moves he names: own the customer relationship, make money flow through you, build an ecosystem, add network effects, go full stack.
- On price: "I generally advise startups to sell as cheaply as they need to at first; get all the users, then worry about your margins." This clashes with Campbell and Hormozi: see Clash 6 in `[[00-council-tensions-and-synthesis]]`.
