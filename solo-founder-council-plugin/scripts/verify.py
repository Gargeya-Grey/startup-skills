#!/usr/bin/env python3
"""
Verification suite for solo-founder-council-plugin.
Validates:
  1. Dual manifests (plugin.json + .claude-plugin/plugin.json)
  2. SKILL.md YAML frontmatter + progressive-disclosure line budget (<120 lines)
  3. All internal [[wikilinks]] across references/ resolve to real .md files
  4. All reference filenames mentioned in SKILL.md exist
  5. triggers.json (>=20) and evals.json (>=10) JSON schemas
  6. All 6 subcommands of founder_diagnostics.py return accurate verified math
  7. CFA levels, ties included, CFA wording, and percent inputs
"""

import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(ROOT, "skills", "solo-founder-council")
REFS_DIR = os.path.join(SKILL_DIR, "references")
EVALS_DIR = os.path.join(SKILL_DIR, "evals")
DIAG_SCRIPT = os.path.join(SKILL_DIR, "scripts", "founder_diagnostics.py")

errors = []
checks = 0

def ok(msg):
    global checks
    checks += 1
    print(f"[PASS] {msg}")

def fail(msg):
    errors.append(msg)
    print(f"[FAIL] {msg}")

# 1. Dual manifests
for rel, req_keys in [
    ("plugin.json", ["$schema", "name", "version", "skills"]),
    (os.path.join(".claude-plugin", "plugin.json"), ["name", "version", "description"]),
]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        fail(f"Missing manifest: {rel}")
        continue
    try:
        with open(p, encoding="utf-8") as fh:
            data = json.load(fh)
        missing = [k for k in req_keys if k not in data]
        if missing:
            fail(f"{rel} missing keys: {missing}")
        else:
            ok(f"Manifest valid: {rel}")
    except Exception as e:
        fail(f"{rel} invalid JSON: {e}")

# 2. SKILL.md frontmatter & lean check
skill_md = os.path.join(SKILL_DIR, "SKILL.md")
with open(skill_md, encoding="utf-8") as fh:
    skill_text = fh.read()
lines = skill_text.splitlines()
m = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
if not m or "name:" not in m.group(1) or "description:" not in m.group(1):
    fail("SKILL.md missing valid YAML frontmatter")
else:
    ok(f"SKILL.md YAML frontmatter valid ({len(lines)} lines)")

if len(lines) > 120:
    fail(f"SKILL.md exceeds lean 120-line budget ({len(lines)} lines)")
else:
    ok("SKILL.md meets lean progressive-disclosure budget (<120 lines)")

# 3. Wikilink integrity across references/
ref_files = {os.path.splitext(f)[0] for f in os.listdir(REFS_DIR) if f.endswith(".md")}
link_pattern = re.compile(r"\[\[([a-zA-Z0-9_\-]+)\]\]")
broken = []
total_links = 0

for fname in sorted(os.listdir(REFS_DIR)):
    if not fname.endswith(".md"):
        continue
    with open(os.path.join(REFS_DIR, fname), encoding="utf-8") as fh:
        content = fh.read()
    for target in link_pattern.findall(content):
        total_links += 1
        if target not in ref_files:
            broken.append((fname, target))

if broken:
    fail(f"Broken wikilinks: {broken}")
else:
    ok(f"All {total_links} wikilinks across {len(ref_files)} reference files resolve cleanly")

# Check .md files named in SKILL.md exist in references/
for md_name in re.findall(r"`([a-z0-9\-]+\.md)`", skill_text):
    if md_name == "SKILL.md":
        continue
    if not os.path.exists(os.path.join(REFS_DIR, md_name)):
        fail(f"SKILL.md references missing node: {md_name}")
ok("All reference nodes named in SKILL.md exist")

# 4. Evals validation
for ef, min_cases in [("triggers.json", 20), ("evals.json", 10)]:
    ep = os.path.join(EVALS_DIR, ef)
    with open(ep, encoding="utf-8") as fh:
        edata = json.load(fh)
    cases = edata.get("test_cases", [])
    if len(cases) < min_cases:
        fail(f"{ef} has {len(cases)} cases (< {min_cases})")
    else:
        ok(f"{ef} valid with {len(cases)} test cases")

# 5. Live CLI tests for all 6 subcommands
def run_cli(cli_args):
    res = subprocess.run([sys.executable, DIAG_SCRIPT] + cli_args, capture_output=True, text=True)
    if res.returncode != 0:
        fail(f"CLI error for {cli_args}: {res.stderr}")
        return None
    return json.loads(res.stdout)

ue = run_cli(["unit-economics", "--price", "100", "--gross-margin", "80", "--cac", "300", "--monthly-churn", "10", "--new-customers-per-month", "20"])
assert ue and ue["metrics"]["churn_ceiling_customers"] == 200.0 and ue["metrics"]["ltv_gross_profit"] == 800.0
ok("CLI 1/6 unit-economics verified")

# CFA levels as Hormozi's CFA lesson states them (https://www.acquisition.com/training/money/cfa):
# each level needs a strictly greater value, so an exact tie stays below it.
cfa_cases = [
    (["--price", "100", "--gross-margin", "80", "--cac", "39.99", "--monthly-churn", "10"], "COMPOUNDING_CFA"),
    (["--price", "100", "--gross-margin", "80", "--cac", "40", "--monthly-churn", "10"], "SELF_FUNDED_CFA"),        # 2x tie
    (["--price", "100", "--gross-margin", "80", "--cac", "79.99", "--monthly-churn", "10"], "SELF_FUNDED_CFA"),
    (["--price", "100.01", "--gross-margin", "50", "--cac", "50", "--monthly-churn", "10"], "SELF_FUNDED_CFA"),     # half a cent above 1x
    (["--price", "100", "--gross-margin", "80", "--cac", "80", "--monthly-churn", "10"], "CONTRIBUTION_BASELINE"),  # 1x tie
    (["--price", "100", "--gross-margin", "80", "--cac", "300", "--monthly-churn", "0"], "CONTRIBUTION_BASELINE"),
    (["--price", "11", "--gross-margin", "100", "--cac", "100", "--monthly-churn", "11"], "CASH_DRAINING"),         # lifetime tie
    (["--price", "100", "--gross-margin", "80", "--cac", "900", "--monthly-churn", "10"], "CASH_DRAINING"),
    (["--price", "50", "--gross-margin", "80", "--cac", "0", "--initial-cogs", "80"], "CASH_DRAINING"),
    (["--price", "50", "--gross-margin", "80", "--cac", "0"], "ZERO_CAC"),
]
wrong = []
for cli_args, want in cfa_cases:
    res = run_cli(["unit-economics"] + cli_args)
    got = res["metrics"]["cfa_status"].split(" ")[0] if res else None
    if got != want:
        wrong.append((cli_args, want, got))
if wrong:
    fail(f"CFA levels wrong (want, got): {wrong}")
else:
    ok(f"CFA levels verified on {len(cfa_cases)} cases, ties included")

# CFA wording: the lesson's level names ("Contribution baseline", "Self-funded (1x CFA)",
# "Compounding (2x+ CFA)") with a strict ">". These patterns are earlier wrong wordings.
old_wording = re.compile(r"Lifetime Contribution Baseline|Self-Funded CFA|Compounding CFA \(|LIFETIME_BASELINE"
                         r"|30-day gross profit (>=|≥)|(>=|≥) ?[12]x CAC|\\ge \\text\{CAC\}")
hits = []
for dirpath, _, files in os.walk(SKILL_DIR):
    for fname in files:
        if fname.endswith((".md", ".py", ".json")):
            path = os.path.join(dirpath, fname)
            with open(path, encoding="utf-8") as fh:
                for n, line in enumerate(fh, 1):
                    if old_wording.search(line):
                        hits.append(f"{os.path.relpath(path, ROOT)}:{n}")
with open(os.path.join(REFS_DIR, "hormozi-03-money-models-and-cfa.md"), encoding="utf-8") as fh:
    cfa_text = fh.read()
required = ["**Level 1, Contribution baseline**: lifetime gross profit exceeds CAC",
            "**Level 2, Self-funded (1x CFA)**: 30-day gross profit > 1x CAC",
            "**Level 3, Compounding (2x+ CFA)**: 30-day gross profit > 2x CAC"]
absent = [r for r in required if r not in cfa_text]
if hits or absent:
    fail(f"CFA wording must use the lesson's level names and a strict '>'. Old wording: {hits}. Missing in hormozi-03: {absent}")
else:
    ok("CFA wording uses the lesson's level names and strict thresholds")

# Every rate is a percent: 1 means 1%, not 100%.
rate_cases = [
    (["unit-economics", "--price", "100", "--gross-margin", "80", "--cac", "300", "--monthly-churn", "1"],
     lambda r: r["metrics"]["avg_lifespan_months"] == 100.0, "--monthly-churn 1 gives a 100-month lifespan"),
    (["unit-economics", "--price", "100", "--gross-margin", "1", "--cac", "10"],
     lambda r: r["metrics"]["monthly_gross_profit"] == 1.0, "--gross-margin 1 gives $1 gross profit on $100"),
    (["unit-economics", "--price", "100", "--gross-margin", "80", "--cac", "10", "--monthly-expansion", "1"],
     lambda r: r["metrics"]["projected_annual_nrr_pct"] == 112.7, "--monthly-expansion 1 gives 112.7% annual NRR"),
    (["default-alive", "--cash", "10000", "--monthly-revenue", "1000", "--monthly-expenses", "4000", "--monthly-growth-rate", "1"],
     lambda r: r["status"] == "DEFAULT_DEAD" and r["months_until_cash_zero"] == 4, "--monthly-growth-rate 1 is 1% a month"),
]
bad_rates = [label for cli_args, test, label in rate_cases if not ((res := run_cli(cli_args)) and test(res))]
if bad_rates:
    fail(f"Rates must read as percents: {bad_rates}")
else:
    ok(f"Rates read as percents ({len(rate_cases)} inputs)")

da_alive = run_cli(["default-alive", "--cash", "30000", "--monthly-revenue", "2000", "--monthly-expenses", "4000", "--monthly-growth-rate", "15"])
da_dead = run_cli(["default-alive", "--cash", "10000", "--monthly-revenue", "1000", "--monthly-expenses", "4000", "--monthly-growth-rate", "5"])
assert da_alive and da_alive["status"] == "DEFAULT_ALIVE"
assert da_dead and da_dead["status"] == "DEFAULT_DEAD"
ok("CLI 2/6 default-alive verified (both Alive & Dead cases)")

ve = run_cli(["value-equation", "--dream-outcome", "8", "--likelihood", "6", "--time-delay", "8", "--effort", "7"])
assert ve and ve["value_index"] == round((8 * 6) / (8 * 7), 3)
ok("CLI 3/6 value-equation verified")

sc = run_cli(["stage-check", "--fte", "1", "--has-paying-customers", "--monthly-churn", "12"])
assert sc and sc["stage_number"] == 2 and any("churn" in x.lower() for x in sc["active_metric_overrides"])
ok("CLI 4/6 stage-check verified")

pa = run_cli(["pricing-audit", "--annual-share-pct", "10", "--involuntary-churn-share-pct", "30", "--annual-nrr-pct", "85", "--vw-too-cheap", "15", "--vw-bargain", "39", "--vw-expensive", "79", "--vw-too-expensive", "120"])
assert pa and pa["van_westendorp_summary"]["estimated_optimal_anchor_midpoint"] == 59.0
ok("CLI 5/6 pricing-audit (incl. Van Westendorp) verified")

pos = run_cli(["positioning-audit", "--alternatives", "2", "--attributes", "4", "--value-proof", "4", "--target-market", "4", "--market-category", "5"])
assert pos and "1_COMPETITIVE_ALTERNATIVES" in pos["verdict"]
ok("CLI 6/6 positioning-audit sequence break verified")

print("-" * 60)
if errors:
    print(f"VERIFICATION FAILED: {len(errors)} error(s).")
    sys.exit(1)
else:
    print(f"ALL {checks} CHECKS PASSED! solo-founder-council-plugin is ready.")
