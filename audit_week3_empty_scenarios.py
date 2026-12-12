
import json
from pathlib import Path

scenario_path = Path("data/evaluation/scenarios/multi_company_scenarios.json")
gt_folder = Path("data/raw/ground_truth")

with open(scenario_path) as f:
    scenarios = json.load(f)

print("EMPTY SCENARIO INVESTIGATION")
print("=" * 80)

for s in scenarios:
    sid = s["scenario_id"]
    gt_path = gt_folder / f"{sid}.json"

    with open(gt_path) as f:
        gt = json.load(f)

    kg = gt.get("kg_results", {})
    risk = gt.get("risk_assessment", {})

    total_chains = sum(
        len(kg.get(f"tier_{i}", []))
        for i in range(1, 5)
    )
    profiles = risk.get("tier1_risk_profiles", [])

    if total_chains == 0 and len(profiles) == 0:
        print(f"\nSCENARIO: {sid}")
        print("Label:", s.get("is_true_positive"))
        print("Target tier:", s.get("target_tier"))
        print("Description:", s.get("description"))
        print("Disruption type:", s.get("disruption_type"))
        print("Affected countries:", s.get("affected_countries"))
        print("Affected industries:", s.get("affected_industries"))
        print("Affected companies:", s.get("affected_companies"))
        print("Ground truth label:",
              gt.get("scenario_metadata", {}).get("label"))
        print("Ground truth summary:",
              kg.get("summary"))
