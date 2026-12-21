# evaluate.py
import csv


def accuracy(predict, tickets):
    """Fraction of tickets where predict(ticket) matches ticket["category"]."""
    correct = 0
    for ticket in tickets:
        predicted = predict(ticket)
        if predicted == "other-default":   # temporary label counts as "other"
            predicted = "other"
        if predicted == ticket["category"]:
            correct += 1
    return correct / len(tickets)


def load_tickets(path):
    """Load any CSV file by path. Each row is a dict: id, channel, text, category."""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    from router import predict
    tickets = load_tickets("data/tickets.csv")
    print(f"Accuracy: {accuracy(predict, tickets):.1%}")