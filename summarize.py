# summarize.py
import csv
from collections import Counter
from router import route

with open("data/tickets.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

preds = [route(r["text"]) for r in rows]
counts = Counter(preds)

print(f"Total tickets: {len(rows)}\n")
print("Predicted category counts:")
for label, n in counts.most_common():
    print(f"  {label:15} {n:4}  ({n / len(rows):.1%})")

# Compare with true labels (other-default counts as "other" here)
pairs = Counter(
    (r["category"], "other" if p == "other-default" else p)
    for r, p in zip(rows, preds)
)
correct = sum(n for (true, pred), n in pairs.items() if true == pred)
print(f"\nAccuracy: {correct}/{len(rows)} ({correct / len(rows):.1%})")

print("\nTrue -> Predicted:")
for (true, pred), n in sorted(pairs.items(), key=lambda kv: -kv[1]):
    print(f"  {true:10} -> {pred:10} {n:4}")

print("\nMissed billing/account/technical tickets that fell through:")
for r, p in zip(rows, preds):
    if p == "other-default" and r["category"] != "other":
        print(f"  [{r['category']}] {r['text']}")