#!/usr/bin/env python3
"""
Solo Founder Council Diagnostics CLI (Pure Python Stdlib — Zero Dependencies)
Deterministic calculators across all 4 operators:
  1. unit-economics    (Hormozi + Campbell): LTV, GP, LTV:CAC, Payback, 30d CFA (30-day gross profit vs CAC), Churn Ceiling, NRR
  2. default-alive     (Paul Graham)       : Runway months, profitability crossing, Default Alive/Dead
  3. value-equation    (Alex Hormozi)      : Value Index + marginal sensitivity ranking
  4. stage-check       (Hormozi + PG)      : 10-Stage Roadmap (0-9) + metric overrides; employee bands from Acquisition.com
  5. pricing-audit     (Patrick Campbell)  : SaaS monetization, NRR, delinquent churn & Van Westendorp
  6. positioning-audit (April Dunford)     : 5-Component positioning sequence integrity check
"""

import argparse
import json
import math
import sys
from fractions import Fraction


def _pct_to_dec(val):
    # Every rate is a percent: 80 means 80%, 1 means 1%, 0.5 means 0.5%.
    return val / 100.0


def _exact(value):
    # The decimal the user typed, as an exact fraction, so a threshold test has no float error.
    return Fraction(repr(float(value)))


def cmd_unit_economics(args):
    price = args.price
    gm = _pct_to_dec(args.gross_margin)
    if gm <= 0 or gm > 1:
        raise ValueError("gross margin must be a percent above 0 and at most 100 (80 means 80%).")
    cac = args.cac
    churn = _pct_to_dec(args.monthly_churn)
    if churn < 0 or churn > 1:
        raise ValueError("monthly churn must be a percent from 0 to 100 (5 means 5%).")
    exp = _pct_to_dec(args.monthly_expansion)
    cash_30d = args.cash_30d if args.cash_30d is not None else price
    init_cogs = args.initial_cogs if args.initial_cogs is not None else (cash_30d * (1.0 - gm))
    new_mo = args.new_customers_per_month

    monthly_gp = price * gm
    if churn > 0:
        lifespan = 1.0 / churn
        ltv_rev = price * lifespan
        ltv_gp = monthly_gp * lifespan
        max_cust = (new_mo / churn) if new_mo is not None else None
        max_mrr = (max_cust * price) if max_cust is not None else None
    else:
        lifespan = None
        ltv_rev = price
        ltv_gp = monthly_gp
        max_cust = None
        max_mrr = None

    ltv_cac = (ltv_gp / cac) if cac > 0 else float("inf")
    payback = (cac / monthly_gp) if monthly_gp > 0 else float("inf")
    # CFA levels (Acquisition.com CFA lesson, https://www.acquisition.com/training/money/cfa):
    # Level 1, Contribution baseline: lifetime gross profit > CAC. Level 2, Self-funded (1x CFA): 30-day gross profit > 1x CAC.
    # Level 3, Compounding (2x+ CFA): 30-day gross profit > 2x CAC. An exact tie is not "above".
    # Gross profit is already net of COGS, so COGS is not added to CAC.
    gp_30d = cash_30d - init_cogs
    cfa_ratio = (gp_30d / cac) if cac > 0 else None

    # Monthly & annualized NRR approximation
    monthly_nrr = 1.0 + exp - churn
    annual_nrr_pct = (monthly_nrr ** 12) * 100.0 if churn > 0 or exp > 0 else 100.0

    # The level tests use exact values: an exact tie stays below a level, and any real excess reaches it.
    gm_x = _exact(args.gross_margin) / 100
    cash_30d_x = _exact(cash_30d)
    init_cogs_x = _exact(args.initial_cogs) if args.initial_cogs is not None else cash_30d_x * (1 - gm_x)
    gp_30d_x, cac_x = cash_30d_x - init_cogs_x, _exact(cac)
    monthly_gp_x, churn_x = _exact(price) * gm_x, _exact(args.monthly_churn) / 100
    if cfa_ratio is None:
        cfa_status = ("CASH_DRAINING (no CAC entered, but 30-day gross profit is negative. Council advice: fix price or delivery cost)" if gp_30d < 0
                      else "ZERO_CAC (no acquisition cost entered: the CFA ratio does not apply)")
    elif gp_30d_x > 2 * cac_x:
        cfa_status = "COMPOUNDING_CFA (Level 3, Compounding (2x+ CFA): 30-day gross profit > 2x CAC, so each customer funds the next)"
    elif gp_30d_x > cac_x:
        cfa_status = "SELF_FUNDED_CFA (Level 2, Self-funded (1x CFA): 30-day gross profit > 1x CAC, but not > 2x CAC. Council advice: add annual prepay or an upsell to reach Level 3)"
    else:
        # Level 1, Contribution baseline: lifetime gross profit (monthly gross profit / churn) > CAC.
        # With 0% churn the lifetime is unbounded.
        above_baseline = (monthly_gp_x > 0) if churn_x == 0 else (monthly_gp_x > cac_x * churn_x)
        cfa_status = ("CONTRIBUTION_BASELINE (Level 1, Contribution baseline: lifetime gross profit > CAC, but 30-day gross profit is not > CAC, so each new customer ties up cash until payback. Council advice: improve the money model or test annual prepay before scaling paid ads)" if above_baseline
                      else "CASH_DRAINING (below Level 1: lifetime gross profit is not > CAC. Council advice: improve price, gross margin or retention, or cut CAC, before any paid acquisition)")

    flags = []
    if gm < 0.70:
        flags.append("Gross margin <70% (target >=80% for software/digital) — inspect COGS or pricing.")
    if churn >= 0.08:
        flags.append(f"High monthly churn ({churn*100:.1f}% -> {lifespan:.1f} mo lifespan) — fix First-Win onboarding & involuntary dunning first.")
    if cac > 0 and ltv_cac < 3.0:
        flags.append(f"LTV:CAC ({ltv_cac:.2f}x) below 3:1 floor — fix positioning/pricing/retention before scaling spend.")
    if cac > 0 and gp_30d_x <= cac_x:
        flags.append("Below Level 2, Self-funded (1x CFA): 30-day gross profit is not > CAC. Council advice: add an annual continuity discount (2 months free) or an implementation upsell.")
    if annual_nrr_pct < 90.0 and churn > 0:
        flags.append(f"Projected Annual NRR ({annual_nrr_pct:.1f}%) is leaky (<90%) — align Value Metric + Term Optimization.")
    if not flags:
        flags.append("Unit economics look healthy for scaling volume on your proven channel.")

    return {
        "metrics": {
            "monthly_gross_profit": round(monthly_gp, 2),
            "avg_lifespan_months": round(lifespan, 2) if lifespan is not None else "N/A (0% churn)",
            "ltv_revenue": round(ltv_rev, 2),
            "ltv_gross_profit": round(ltv_gp, 2),
            "ltv_to_cac_ratio": round(ltv_cac, 2) if ltv_cac != float("inf") else "INF",
            "cac_payback_months": round(payback, 2) if payback != float("inf") else "INF",
            "gross_profit_30d": round(gp_30d, 2),
            "cfa_30d_ratio": round(cfa_ratio, 2) if cfa_ratio is not None else None,
            "cfa_status": cfa_status,
            "churn_ceiling_customers": round(max_cust, 1) if max_cust is not None else None,
            "churn_ceiling_mrr": round(max_mrr, 2) if max_mrr is not None else None,
            "projected_annual_nrr_pct": round(annual_nrr_pct, 1),
        },
        "diagnostic_flags": flags,
    }


def cmd_default_alive(args):
    cash = args.cash
    rev = args.monthly_revenue
    exp = args.monthly_expenses
    g = _pct_to_dec(args.monthly_growth_rate)

    if exp <= 0:
        raise ValueError("monthly_expenses must be > 0.")

    if rev >= exp:
        return {
            "status": "DEFAULT_ALIVE (Already Profitable / Ramen Profitable)",
            "current_net_monthly_cashflow": round(rev - exp, 2),
            "months_to_profitability": 0,
            "zero_growth_runway_months": "INFINITE",
            "guidance": "Profitable today. Protect focus, compound product & distribution without panic.",
        }

    net_burn_now = exp - rev
    zero_growth_runway = cash / net_burn_now

    # Month-by-month simulation up to 120 months
    sim_cash = cash
    sim_rev = rev
    months_to_prof = None
    months_until_zero = None

    for m in range(1, 121):
        sim_rev = sim_rev * (1.0 + g)
        sim_cash = sim_cash + (sim_rev - exp)
        if sim_cash <= 0 and months_until_zero is None:
            months_until_zero = m
            break
        if sim_rev >= exp and months_to_prof is None:
            months_to_prof = m
            break

    if months_to_prof is not None:
        status = "DEFAULT_ALIVE"
        verdict = f"Reaches profitability in month {months_to_prof} with ${sim_cash:,.2f} cash remaining."
    else:
        status = "DEFAULT_DEAD"
        if months_until_zero is not None:
            verdict = f"Runs out of cash in month {months_until_zero} before reaching ${exp:,.2f}/mo revenue."
        else:
            verdict = "Does not reach profitability within 10 years at current growth."

    # Binary search required monthly growth rate to become Default Alive
    req_g = None
    if rev > 0 and cash > 0:
        lo, hi = 0.0, 2.0
        for _ in range(40):
            mid = (lo + hi) / 2.0
            c_test, r_test = cash, rev
            alive = False
            for _m in range(1, 121):
                r_test *= (1.0 + mid)
                c_test += (r_test - exp)
                if c_test <= 0:
                    alive = False
                    break
                if r_test >= exp:
                    alive = True
                    break
            if alive:
                hi = mid
            else:
                lo = mid
        req_g = round(hi * 100.0, 2)

    return {
        "status": status,
        "verdict": verdict,
        "inputs": {
            "cash": round(cash, 2),
            "monthly_revenue": round(rev, 2),
            "monthly_expenses": round(exp, 2),
            "monthly_growth_rate_pct": round(g * 100.0, 2),
        },
        "current_monthly_net_burn": round(net_burn_now, 2),
        "zero_growth_runway_months": round(zero_growth_runway, 1),
        "months_to_profitability": months_to_prof,
        "months_until_cash_zero": months_until_zero,
        "min_monthly_growth_pct_needed_for_default_alive": req_g,
        "levers": [
            "Cut non-essential burn immediately to extend runway / hit Ramen Profitability.",
            "Attack highest-leverage revenue constraint (Pricing/Value Metric or Core Channel volume).",
        ] if status == "DEFAULT_DEAD" else [
            "Maintain growth cadence and avoid premature fixed overhead that flips you back to Default Dead."
        ],
    }


def cmd_value_equation(args):
    d, l, t, e = args.dream_outcome, args.likelihood, args.time_delay, args.effort
    for name, val in [("dream_outcome", d), ("likelihood", l), ("time_delay", t), ("effort", e)]:
        if not (1 <= val <= 10):
            raise ValueError(f"{name} must be on a 1-10 scale.")

    score = (d * l) / (t * e)
    lifts = {}
    if d < 10:
        lifts["dream_outcome (+1 clarity/weight)"] = ((d + 1) * l) / (t * e) - score
    if l < 10:
        lifts["perceived_likelihood (+1 proof/de-risking)"] = (d * (l + 1)) / (t * e) - score
    if t > 1:
        lifts["time_delay (-1 faster first win)"] = (d * l) / ((t - 1) * e) - score
    if e > 1:
        lifts["effort_and_sacrifice (-1 lower friction)"] = (d * l) / (t * (e - 1)) - score

    ranked = sorted(lifts.items(), key=lambda x: x[1], reverse=True)
    tier = "GRAND_SLAM" if score >= 4.0 else ("COMPETITIVE" if score >= 1.5 else "WEAK_OFFER")
    return {
        "value_index": round(score, 3),
        "offer_tier": tier,
        "highest_leverage_next_fix": ranked[0][0] if ranked else "Maxed",
        "marginal_lift_by_lever": {k: round(v, 3) for k, v in ranked},
    }


def cmd_stage_check(args):
    fte = args.fte
    has_sales = args.has_paying_customers
    consistent_leads = args.consistent_leads
    churn = args.monthly_churn
    close_rate = args.close_rate

    if fte <= 1:
        if not has_sales:
            stage = (0, "Improvise / Monetize (Solo)", "No repeat paying demand proven yet.", "PG + Hormozi: Do unscalable manual onboarding, build V1 for painful need, and close first paying buyers.")
        elif not consistent_leads:
            stage = (2, "Advertise (Solo)", "Inconsistent weekly lead flow (feast or famine).", "Pick ONE Core Four channel and execute unbroken daily promotion (Rule of 100 / daily outreach block).")
        else:
            stage = (2, "Advertise -> Stabilize Boundary (Solo)", "Lead flow exists; solo founder focus/efficiency is next limit.", "Protect Maker blocks + Inversion; improve positioning/pricing/retention or productize delivery before hiring.")
    elif fte <= 4:
        stage = (3, "Stabilize", "Operational load exceeds founder bandwidth.", "Standardize core delivery & onboarding; hire/automate repetitive ops.")
    elif fte <= 9:
        stage = (4, "Prioritize", "Diluted focus across avatars/channels.", "Niche down to highest-LTV avatar (Dunford/Hormozi); max Channel #1 first.")
    elif fte <= 19:
        stage = (5, "Productize", "Low LTV per customer.", "Introduce expansion/continuity/value-metric upsells (Hormozi/Campbell).")
    elif fte <= 49:
        stage = (6, "Optimize", "Time and resources wasted on additional work.", "Improve conversion, margins, pricing, and management cadence.")
    elif fte <= 99:
        stage = (7, "Categorize", "Disorganized pipelines & routing.", "Segment leads, customers, support, and hiring pipelines.")
    elif fte <= 249:
        stage = (8, "Specialize", "Generalists hit complexity wall.", "Build specialized functional teams and leaders.")
    else:
        stage = (9, "Capitalize", "Growth plateaus, or the main product line grows slower than wanted.", "Optimize balance sheet, M&A, governance.")

    overrides = []
    if close_rate is not None and close_rate < 15.0 and has_sales:
        overrides.append(f"Low close rate ({close_rate:.1f}%) -> Fix Positioning (Dunford) or Offer/Sales (Hormozi) before scaling traffic.")
    if churn is not None and churn >= 8.0 and has_sales:
        overrides.append(f"High monthly churn ({churn:.1f}%) -> Fix First-Win Activation & Involuntary Dunning (Campbell) before ads.")

    return {
        "fte_excluding_freelancers": fte,
        "fte_band_note": "Employee bands and 'count employees, not freelancers' follow acquisition.com/training/context. Council reading: --fte counts the founder as the first head, so Hormozi's '1' at Stages 1-2 is the solo founder; near a band edge, a count without the founder can land one stage lower. Stage names and constraints follow acquisition.com/training/scalingstart; graduation actions are council adaptations.",
        "stage_number": stage[0],
        "stage_name": stage[1],
        "primary_constraint": stage[2],
        "graduation_action": stage[3],
        "active_metric_overrides": overrides if overrides else ["No metric overrides triggered."],
    }


def cmd_pricing_audit(args):
    flags = []
    annual_share = args.annual_share_pct
    invol_share = args.involuntary_churn_share_pct
    nrr = args.annual_nrr_pct
    has_vm = args.uses_value_metric
    localized = args.localized_pricing

    if not has_vm:
        flags.append("Flat/seat-only pricing detected -> Design a Value Metric aligned with customer outcomes/usage to unlock NRR > 100%.")
    if annual_share is not None and annual_share < 25.0:
        flags.append(f"Low annual plan share ({annual_share:.1f}%) -> Test Day 30-90 Term Optimization (2 months free): hypothesis that annual plans cut churn and lift CFA cash (council heuristic; no sourced multiple).")
    if invol_share is not None and invol_share >= 20.0:
        flags.append(f"High involuntary churn share ({invol_share:.1f}% of churn) -> Implement pre-dunning, smart retries & 1-click no-login card recovery immediately.")
    if nrr is not None and nrr < 100.0:
        flags.append(f"Annual NRR ({nrr:.1f}%) < 100% -> Pair Value Metric expansion + Add-on tiers + Churn recovery before scaling top-of-funnel.")
    if not localized:
        flags.append("No currency/PPP localization -> Localizing currency + Tier-1 vs emerging-market pricing lifts global conversion.")
    if not flags:
        flags.append("SaaS monetization architecture looks strong; maintain quarterly pricing iteration cadence.")

    vw = None
    if all(x is not None for x in [args.vw_too_cheap, args.vw_bargain, args.vw_expensive, args.vw_too_expensive]):
        tc, bg, ex, te = args.vw_too_cheap, args.vw_bargain, args.vw_expensive, args.vw_too_expensive
        if not (tc <= bg <= ex <= te):
            raise ValueError("Van Westendorp medians must satisfy: too_cheap <= bargain <= expensive <= too_expensive.")
        vw = {
            "acceptable_price_range": [round(tc, 2), round(te, 2)],
            "sweet_spot_range_bargain_to_expensive": [round(bg, 2), round(ex, 2)],
            "estimated_optimal_anchor_midpoint": round((bg + ex) / 2.0, 2),
        }

    return {
        "uses_value_metric": has_vm,
        "annual_share_pct": annual_share,
        "involuntary_churn_share_pct": invol_share,
        "annual_nrr_pct": nrr,
        "van_westendorp_summary": vw,
        "priority_actions": flags,
    }


def cmd_positioning_audit(args):
    scores = {
        "1_competitive_alternatives": args.alternatives,
        "2_unique_attributes": args.attributes,
        "3_differentiated_value_and_proof": args.value_proof,
        "4_best_fit_target_market": args.target_market,
        "5_market_category_fit": args.market_category,
    }
    for k, v in scores.items():
        if not (1 <= v <= 5):
            raise ValueError(f"{k} must be scored 1-5.")

    # Because Dunford's 5 components are sequential, the FIRST score <= 3 is the upstream break!
    upstream_break = None
    for k, v in scores.items():
        if v <= 3:
            upstream_break = (k, v)
            break

    total = sum(scores.values())
    if upstream_break:
        verdict = f"SEQUENCE_BREAK_AT_{upstream_break[0].upper()} (score {upstream_break[1]}/5)"
        advice = f"Do NOT tweak downstream messaging/category yet. Fix '{upstream_break[0]}' first—every later step depends on it."
    else:
        verdict = "STRONG_POSITIONING_FOUNDATION"
        advice = "All 5 components score >=4/5. Translate directly into April Dunford's 2-part Sales Pitch (Setup + Follow-Through)."

    return {
        "component_scores_1_to_5": scores,
        "total_score_out_of_25": total,
        "verdict": verdict,
        "next_action": advice,
    }


def main():
    parser = argparse.ArgumentParser(description="Solo Founder Council Quantitative Diagnostics CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    # 1. unit-economics
    p1 = sub.add_parser("unit-economics", help="LTV, LTV:CAC, Payback, 30d CFA, Churn Ceiling, NRR")
    p1.add_argument("--price", type=float, required=True)
    p1.add_argument("--gross-margin", type=float, required=True, help="Gross margin %% (e.g., 80 for 80%%)")
    p1.add_argument("--cac", type=float, required=True)
    p1.add_argument("--monthly-churn", type=float, default=0.0, help="Monthly churn %% (e.g., 5 for 5%%, 1 for 1%%)")
    p1.add_argument("--monthly-expansion", type=float, default=0.0, help="Monthly expansion %% (e.g., 2 for 2%%)")
    p1.add_argument("--cash-30d", type=float, default=None)
    p1.add_argument("--initial-cogs", type=float, default=None)
    p1.add_argument("--new-customers-per-month", type=float, default=None)

    # 2. default-alive
    p2 = sub.add_parser("default-alive", help="Paul Graham Default Alive vs Default Dead calculator")
    p2.add_argument("--cash", type=float, required=True, help="Total available cash runway ($)")
    p2.add_argument("--monthly-revenue", type=float, required=True, help="Current monthly revenue ($)")
    p2.add_argument("--monthly-expenses", type=float, required=True, help="Current monthly total expenses/burn ($)")
    p2.add_argument("--monthly-growth-rate", type=float, required=True, help="Monthly revenue growth %% (e.g., 10 for 10%%)")

    # 3. value-equation
    p3 = sub.add_parser("value-equation", help="Hormozi Value Equation lever sensitivity (1-10)")
    p3.add_argument("--dream-outcome", type=float, required=True)
    p3.add_argument("--likelihood", type=float, required=True)
    p3.add_argument("--time-delay", type=float, required=True)
    p3.add_argument("--effort", type=float, required=True)

    # 4. stage-check
    p4 = sub.add_parser("stage-check", help="10-Stage Scaling Roadmap placement (0-9)")
    p4.add_argument("--fte", type=int, required=True, help="Full-time headcount incl. founder, excluding freelancers (council reading of Hormozi's employee bands: the founder is the first head)")
    p4.add_argument("--has-paying-customers", action="store_true")
    p4.add_argument("--consistent-leads", action="store_true")
    p4.add_argument("--monthly-churn", type=float, default=None)
    p4.add_argument("--close-rate", type=float, default=None)

    # 5. pricing-audit
    p5 = sub.add_parser("pricing-audit", help="Patrick Campbell SaaS monetization & Van Westendorp audit")
    p5.add_argument("--uses-value-metric", action="store_true")
    p5.add_argument("--localized-pricing", action="store_true")
    p5.add_argument("--annual-share-pct", type=float, default=None)
    p5.add_argument("--involuntary-churn-share-pct", type=float, default=None)
    p5.add_argument("--annual-nrr-pct", type=float, default=None)
    p5.add_argument("--vw-too-cheap", type=float, default=None)
    p5.add_argument("--vw-bargain", type=float, default=None)
    p5.add_argument("--vw-expensive", type=float, default=None)
    p5.add_argument("--vw-too-expensive", type=float, default=None)

    # 6. positioning-audit
    p6 = sub.add_parser("positioning-audit", help="April Dunford 5-Component positioning sequence check (1-5)")
    p6.add_argument("--alternatives", type=int, required=True)
    p6.add_argument("--attributes", type=int, required=True)
    p6.add_argument("--value-proof", type=int, required=True)
    p6.add_argument("--target-market", type=int, required=True)
    p6.add_argument("--market-category", type=int, required=True)

    args = parser.parse_args()
    dispatch = {
        "unit-economics": cmd_unit_economics,
        "default-alive": cmd_default_alive,
        "value-equation": cmd_value_equation,
        "stage-check": cmd_stage_check,
        "pricing-audit": cmd_pricing_audit,
        "positioning-audit": cmd_positioning_audit,
    }
    try:
        out = dispatch[args.command](args)
    except ValueError as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(2)

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
