# analysis.py
"""Majority-class baseline + miss report / error analysis for the router."""
import csv
from collections import Counter

from evaluate import accuracy
from router import predict
from tickets import load_tickets


def normalize(label):
    """Treat the temporary fall-through label as "other"."""
    return "other" if label == "other-default" else label


# ---------- 1. Majority-class baseline ----------

def majority_baseline(train_tickets):
    """Return (majority_label, share_of_train) for the most common true category."""
    counts = Counter(t["category"] for t in train_tickets)
    label, n = counts.most_common(1)[0]
    return label, n / len(train_tickets)


# ---------- 2. Miss report + error analysis ----------

def find_misses(tickets):
    """Return a list of misses. Each is the ticket plus 'predicted' and 'kind'.

    kind = "fell through"  -> true category is billing/account/technical, router said other
           "false alarm"   -> true category is other, router picked a category
           "misrouted"     -> true and predicted are different real categories
    """
    misses = []
    for t in tickets:
        predicted = normalize(predict(t))
        if predicted == t["category"]:
            continue
        if predicted == "other":
            kind = "fell through"
        elif t["category"] == "other":
            kind = "false alarm"
        else:
            kind = "misrouted"
        misses.append({**t, "predicted": predicted, "kind": kind})
    return misses


def save_misses(misses, path="misses.csv"):
    fields = ["id", "channel", "text", "category", "predicted", "kind"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(misses)


def save_errors_md(tickets, misses, label="train", path="ERRORS.md"):
    """Write the full error analysis to a Markdown file."""
    def cell(text):
        return str(text).replace("|", "\\|").replace("\n", " ")

    lines = [f"# Router errors ({label})", ""]
    lines += [f"- Tickets: {len(tickets)}",
              f"- Misses: {len(misses)} ({len(misses) / len(tickets):.1%})",
              f"- Accuracy: {1 - len(misses) / len(tickets):.1%}", ""]

    lines += ["## Misses by kind", "", "| Kind | Count |", "|---|---|"]
    for kind, n in Counter(m["kind"] for m in misses).most_common():
        lines.append(f"| {kind} | {n} |")

    lines += ["", "## Recall per true category", "", "| Category | Caught | Total | Recall |", "|---|---|---|---|"]
    totals = Counter(t["category"] for t in tickets)
    missed = Counter(m["category"] for m in misses)
    for cat, total in totals.most_common():
        caught = total - missed[cat]
        lines.append(f"| {cat} | {caught} | {total} | {caught / total:.0%} |")

    lines += ["", "## Confusion (true -> predicted), misses only", "", "| True | Predicted | Count |", "|---|---|---|"]
    for (true, pred), n in Counter((m["category"], m["predicted"]) for m in misses).most_common():
        lines.append(f"| {true} | {pred} | {n} |")

    descriptions = {
        "fell through": "True category is billing/account/technical but the router said other (missing keywords).",
        "misrouted": "Two real categories were confused (often rule order).",
        "false alarm": "True category is other but a rule fired (rule too broad).",
    }
    for kind in ("fell through", "misrouted", "false alarm"):
        group = [m for m in misses if m["kind"] == kind]
        lines += ["", f"## {kind.title()} ({len(group)})", "", descriptions[kind], ""]
        if not group:
            lines.append("None.")
            continue
        lines += ["| ID | Channel | True | Predicted | Text |", "|---|---|---|---|---|"]
        for m in group:
            lines.append(f"| {m['id']} | {m['channel']} | {m['category']} | {m['predicted']} | {cell(m['text'])} |")

    lines += ["", "## Patterns and fixes", "", "_Fill in: what do the misses have in common, and which rule or keyword would fix them?_", ""]

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def report(tickets, label="train", show=15):
    misses = find_misses(tickets)

    print(f"=== Error analysis on {label} ({len(tickets)} tickets) ===")
    print(f"Misses: {len(misses)}  ({len(misses) / len(tickets):.1%})\n")

    print("Misses by kind:")
    for kind, n in Counter(m["kind"] for m in misses).most_common():
        print(f"  {kind:14} {n:4}")

    print("\nRecall per true category (how many the router caught):")
    totals = Counter(t["category"] for t in tickets)
    missed = Counter(m["category"] for m in misses)
    for cat, total in totals.most_common():
        print(f"  {cat:10} {total - missed[cat]:4}/{total:<4} ({(total - missed[cat]) / total:.0%})")

    print("\nConfusion (true -> predicted), misses only:")
    for (true, pred), n in Counter((m["category"], m["predicted"]) for m in misses).most_common():
        print(f"  {true:10} -> {pred:10} {n:4}")

    print("\nMisses by channel:")
    for ch, n in Counter(m["channel"] for m in misses).most_common():
        print(f"  {ch:10} {n:4}")

    for kind in ("fell through", "misrouted", "false alarm"):
        group = [m for m in misses if m["kind"] == kind]
        if not group:
            continue
        print(f"\n--- {kind} (showing {min(show, len(group))} of {len(group)}) ---")
        for m in group[:show]:
            print(f"  {m['id']} [{m['category']} -> {m['predicted']}] {m['text']}")

    save_misses(misses)
    save_errors_md(tickets, misses, label=label)
    print("\nFull list written to ERRORS.md and misses.csv")


if __name__ == "__main__":
    build_tickets = load_tickets("train")
    test_tickets = load_tickets("test")

    # 1. Baseline: always guess the most common category in the TRAIN set
    label, share = majority_baseline(build_tickets)
    always_majority = lambda ticket: label
    print(f'Majority class: "{label}" ({share:.1%} of train)')
    print(f"Baseline accuracy (train): {accuracy(always_majority, build_tickets):.1%}")
    print(f"Baseline accuracy (test):  {accuracy(always_majority, test_tickets):.1%}")
    print(f"Router accuracy (train):   {accuracy(predict, build_tickets):.1%}")
    print(f"Router accuracy (test):    {accuracy(predict, test_tickets):.1%}\n")

    # 2. Miss report on training tickets
    report(build_tickets, label="train")
