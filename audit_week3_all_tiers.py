
import json
import pandas as pd
from pathlib import Path

CSV_PATH = "data/supply_network/supplychainKG_clean.csv"
GT_DIR = Path("data/raw/ground_truth")

df = pd.read_csv(CSV_PATH)

# CSV direction: Supplier -> Customer
edges = set(
    zip(
        df["Supplier"].astype(str).str.strip().str.lower(),
        df["Customer"].astype(str).str.strip().str.lower()
    )
)

def extract_chains(entries):
    """Extract company sequences from tier entries."""
    chains = []

    for entry in entries:
        if isinstance(entry, list):
            chain = entry
        else:
            chain = [entry]

        names = [
            item["company"].strip().lower()
            for item in chain
            if isinstance(item, dict) and item.get("company")
        ]

        if len(names) >= 2:
            chains.append(names)

    return chains


total_links = 0
found_links = 0
missing_links = 0

print("ALL FOUR TIERS EDGE VALIDATION")
print("=" * 75)

for path in sorted(GT_DIR.glob("*.json")):
    if path.stem == "index":
        continue

    with open(path) as f:
        gt = json.load(f)

    kg = gt.get("kg_results", {})

    for tier in range(1, 5):
        chains = extract_chains(kg.get(f"tier_{tier}", []))

        for chain in chains:
            for i in range(len(chain) - 1):
                # Ground truth: monitored company -> supplier
                # CSV: supplier -> customer
                edge = (chain[i + 1], chain[i])

                total_links += 1

                if edge in edges:
                    found_links += 1
                else:
                    missing_links += 1

print("Total chain links checked:", total_links)
print("Links found in CSV:", found_links)
print("Links missing from CSV:", missing_links)

if total_links:
    print(
        "Match percentage:",
        round(found_links / total_links * 100, 2),
        "%"
    )

print("=" * 75)
