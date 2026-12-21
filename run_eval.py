# run_eval.py
"""Load the AI101 support tickets and score the router on both splits."""
import csv
from collections import Counter
from pathlib import Path

from evaluate import accuracy
from router import predict

DATA_DIR = Path(__file__).resolve().parent / "data"
FILES = {"train": "tickets.csv", "test": "test_tickets.csv"}


def load_tickets(split="train"):
    """Return a list of tickets. Each ticket is a dict with the keys id, channel, text, category.

    split="train" -> the 240 tickets you build and tune with (data/tickets.csv)
    split="test"  -> the 60 held-out tickets you only measure with (data/test_tickets.csv)
    """
    if split not in FILES:
        raise ValueError(f'split must be "train" or "test", not {split!r}')
    with open(DATA_DIR / FILES[split], newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    build_tickets = load_tickets("train")
    test_tickets = load_tickets("test")
    print(f"train: {len(build_tickets)} tickets, test: {len(test_tickets)} tickets\n")

    print("Build accuracy:   ", accuracy(predict, build_tickets))
    print("Held-out accuracy:", accuracy(predict, test_tickets))

    print("\nPredicted category counts (train):")
    counts = Counter(predict(t) for t in build_tickets)
    for label, n in counts.most_common():
        print(f"  {label:15} {n:4}")

    print("\nSample of train tickets that fell through (true label shown):")
    misses = [t for t in build_tickets if predict(t) == "other-default" and t["category"] != "other"]
    for t in misses[:10]:
        print(f"  [{t['category']}] {t['text']}")
