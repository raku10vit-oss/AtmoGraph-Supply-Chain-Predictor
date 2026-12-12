
import json
import os

scenario_path = "data/evaluation/scenarios/multi_company_scenarios.json"

with open(scenario_path) as f:
    scenarios = json.load(f)

print("SCENARIO LABEL AND GROUND-TRUTH AUDIT")
print("=" * 90)

for s in scenarios:
    sid = s["scenario_id"]
    gt_path = f"data/raw/ground_truth/{sid}.json"

    with open(gt_path) as f:
        gt = json.load(f)

    kg = gt.get("kg_results", {})
    risk = gt.get("risk_assessment", {})

    counts = [
        len(kg.get(f"tier_{i}", []))
        for i in range(1, 5)
    ]

    profiles = len(risk.get("tier1_risk_profiles", []))

    print(
        f"{sid:12} | "
        f"Label: {str(s.get('is_true_positive')):5} | "
        f"Target: {s.get('target_tier')} | "
        f"T1-T4: {counts} | "
        f"Profiles: {profiles}"
    )
