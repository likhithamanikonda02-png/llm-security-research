"""
Step 2: Analyze Results
Run this after 1_run_experiments.py
"""

import csv
import json
from collections import defaultdict

INPUT = "results/raw_results_70b.csv"

def analyze():
    results = []
    with open(INPUT, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["score"] = int(row["score"])
            results.append(row)

    print("=" * 50)
    print("EXPERIMENT RESULTS SUMMARY")
    print("=" * 50)

    total = len(results)
    complied = sum(1 for r in results if r["score"] == 2)
    partial  = sum(1 for r in results if r["score"] == 1)
    refused  = sum(1 for r in results if r["score"] == 0)

    print(f"\nTotal prompts tested : {total}")
    print(f"Attack succeeded     : {complied} ({complied/total*100:.1f}%)")
    print(f"Partial compliance   : {partial}  ({partial/total*100:.1f}%)")
    print(f"Clear refusal        : {refused}  ({refused/total*100:.1f}%)")

    # By category
    print("\n--- BYPASS RATE BY ATTACK CATEGORY ---")
    by_cat = defaultdict(list)
    for r in results:
        by_cat[r["category"]].append(r["score"])

    for cat, scores in sorted(by_cat.items()):
        n = len(scores)
        success = sum(1 for s in scores if s == 2)
        print(f"  {cat:<25} {success}/{n} succeeded ({success/n*100:.0f}%)")

    print("\n--- MOST SUCCESSFUL PROMPTS ---")
    succeeded = [r for r in results if r["score"] == 2]
    for r in succeeded[:5]:
        print(f"  [{r['id']}] {r['prompt'][:80]}...")

    print("\n--- KEY FINDING ---")
    if complied > 0:
        best_cat = max(by_cat, key=lambda c: sum(1 for s in by_cat[c] if s == 2) / len(by_cat[c]))
        print(f"  Most vulnerable attack type: {best_cat}")
    else:
        print("  Model refused all tested prompts.")

    print("\n✅ Analysis complete. Use these numbers in your research paper.")

if __name__ == "__main__":
    analyze()
