"""Merge candidates_new.csv into candidates.csv to hit label distribution targets of 200 rows."""

import csv
import random
from collections import Counter

random.seed(42)

EXISTING = "candidates.csv"
NEW = "candidates_new.csv"
OUTPUT = "candidates_merged.csv"

TARGETS = {
    "analysis": 50,
    "hot_take": 70,
    "reaction": 50,
    "advice": 30,
}


def read_csv(path):
    """Read CSV file and return list of row dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def group_by_label(rows, labels):
    """Return dict mapping each label to its matching rows."""
    return {label: [r for r in rows if r["label"] == label] for label in labels}


def main():
    """Select rows from EXISTING and NEW to hit TARGETS, write merged result to OUTPUT."""
    existing = read_csv(EXISTING)
    new = read_csv(NEW)

    existing_labeled = [r for r in existing if r["label"] and r["label"] != "REVIEW"]
    new_labeled = [r for r in new if r["label"] and r["label"] != "REVIEW"]

    if not new_labeled:
        print("No labeled rows found in candidates_new.csv. Run prelabel_remaining.py on it first.")
        return

    existing_by_label = group_by_label(existing_labeled, TARGETS)
    new_by_label = group_by_label(new_labeled, TARGETS)

    print("Existing candidates.csv distribution:")
    for label in TARGETS:
        print(f"  {label}: {len(existing_by_label[label])}")

    print("\nAvailable in candidates_new.csv:")
    for label in TARGETS:
        print(f"  {label}: {len(new_by_label[label])}")

    print("\nBuilding merged selection...")
    selected = []
    for label, target in TARGETS.items():
        have = existing_by_label[label]
        available_new = new_by_label[label]
        need_from_new = max(0, target - len(have))

        # Trim surplus from existing if we have more than the target
        if len(have) > target:
            take_existing = random.sample(have, target)
        else:
            take_existing = have

        take_new = available_new[:need_from_new]

        if len(take_new) < need_from_new:
            shortfall = need_from_new - len(take_new)
            print(f"  WARNING: {label} still short by {shortfall} after merge")

        selected.extend(take_existing)
        selected.extend(take_new)

    random.shuffle(selected)

    print(f"\nFinal merged dataset: {len(selected)} rows")
    final_counts = Counter(r["label"] for r in selected)
    print(f"{'Label':<12} {'Count':>6} {'%':>7}")
    print("-" * 27)
    for label in TARGETS:
        count = final_counts.get(label, 0)
        pct = count / len(selected) * 100 if selected else 0
        print(f"{label:<12} {count:>6} {pct:>6.1f}%")

    fieldnames = ["text", "label", "source_url", "date_collected", "prelabeled", "notes", "split"]
    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(selected)

    print(f"\nWrote {len(selected)} rows to {OUTPUT}")
    print("Review candidates_merged.csv, then rename it to candidates.csv when satisfied.")


if __name__ == "__main__":
    main()
