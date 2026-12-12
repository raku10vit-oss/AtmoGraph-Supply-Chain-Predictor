
import csv
import json
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]

SCENARIO_FILE = ROOT / "data/evaluation/scenarios/multi_company_scenarios.json"
CSV_FILE = ROOT / "data/supply_network/supplychainKG_clean.csv"
ALIAS_FILE = ROOT / "data/processed/company_aliases.json"
GT_DIR = ROOT / "data/raw/ground_truth"


def norm(value):
    return re.sub(r"\s+", " ", str(value or "").strip().lower())


def load_aliases():
    if not ALIAS_FILE.exists():
        return {}
    return json.loads(ALIAS_FILE.read_text()).get("aliases", {})


def canonical(name, aliases):
    value = norm(name)
    return norm(aliases.get(value, value))



def load_graph(aliases):
    graph = defaultdict(dict)

    with CSV_FILE.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            supplier = canonical(row["Supplier"], aliases)
            customer = canonical(row["Customer"], aliases)

            if supplier and customer:
                graph[customer][supplier] = {
                    "country": norm(row["Supplier Country"]),
                    "industry": norm(row["Supplier Industry"]),
                }

    return {
        company: sorted(suppliers.items())
        for company, suppliers in graph.items()
    }






def predict_paths(monitored, target_tier, graph,
                  affected_countries, affected_industries):
    start = canonical(monitored, {})
    paths = set()

    def dfs(current, path, depth):
        if depth == target_tier:
            return

        for supplier, details in graph.get(current, []):
            if supplier in path:
                continue

            new_path = path + [supplier]
            new_depth = depth + 1

            if new_depth == target_tier:
                paths.add(tuple(new_path))
            else:
                dfs(supplier, new_path, new_depth)

    dfs(start, [start], 0)
    return paths





def load_ground_truth(scenario_id, target_tier, aliases):
    path = GT_DIR / f"{scenario_id}.json"

    if not path.exists():
        raise FileNotFoundError(f"Missing ground truth: {path}")

    data = json.loads(path.read_text())
    tier_key = f"tier_{target_tier}"

    raw_paths = data.get("kg_results", {}).get(tier_key, [])

    return {
        tuple(canonical(node["company"], aliases) for node in chain)
        for chain in raw_paths
    }


def main():
    aliases = load_aliases()
    graph = load_graph(aliases)
    scenarios = json.loads(SCENARIO_FILE.read_text())

    total_tp = total_fp = total_fn = 0
    scenario_correct = 0

    print("\nATMOGRAPH - PATH LEVEL EVALUATION")
    print("=" * 75)

    for scenario in scenarios:
        sid = scenario["scenario_id"]
        tier = int(scenario["target_tier"])

        predicted = predict_paths(
            scenario["monitored_company"],
            tier,
            graph,
            scenario.get("affected_countries", []),
             scenario.get("affected_industries", [])
        )
        actual = load_ground_truth(sid, tier, aliases)

        tp = len(predicted & actual)
        fp = len(predicted - actual)
        fn = len(actual - predicted)

        total_tp += tp
        total_fp += fp
        total_fn += fn

        if bool(predicted) == bool(actual):
            scenario_correct += 1

        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0

        print(
            f"{sid:12} Tier {tier} | "
            f"Predicted={len(predicted):6} "
            f"Actual={len(actual):6} "
            f"TP={tp:6} FP={fp:6} FN={fn:6} "
            f"P={precision:.3f} R={recall:.3f}"
        )

    precision = (
        total_tp / (total_tp + total_fp)
        if total_tp + total_fp else 0
    )
    recall = (
        total_tp / (total_tp + total_fn)
        if total_tp + total_fn else 0
    )
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    print("\n" + "=" * 75)
    print("AGGREGATE PATH METRICS")
    print(f"True Positive Paths : {total_tp}")
    print(f"False Positive Paths: {total_fp}")
    print(f"False Negative Paths: {total_fn}")
    print(f"Precision           : {precision:.4f}")
    print(f"Recall              : {recall:.4f}")
    print(f"F1 Score            : {f1:.4f}")
    print(f"Scenario detection agreement: {scenario_correct}/{len(scenarios)}")

    print("\nLIMITATION:")
    print("Predictions and reference paths use the same CSV network.")
    print("These are in-sample graph consistency metrics, not")
    print("independent real-world prediction accuracy.")


if __name__ == "__main__":
    main()
