
import json
import glob
import os

files = sorted(glob.glob("data/raw/ground_truth/*.json"))

print("WEEK 3 DATASET AUDIT")
print("=" * 65)

for file in files:
    if os.path.basename(file) == "index.json":
        continue

    with open(file) as f:
        data = json.load(f)

    kg = data.get("kg_results", {})
    risk = data.get("risk_assessment", {})
    summary = risk.get("kg_summary", {}).get("summary", {})

    print(f"\n{os.path.basename(file)}")
    print("Tier chains:", {
        tier: len(kg.get(f"tier_{tier}", []))
        for tier in (1, 2, 3, 4)
    })
    print("Unique risk-scored suppliers:",
          len(risk.get("supplier_risk_scores", {})))
    print("Risk profiles:",
          len(risk.get("tier1_risk_profiles", [])))
    print("Disrupted companies:",
          summary.get("unique_disrupted_companies", "Not available"))
