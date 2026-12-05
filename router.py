import re

def normalize_text(text):
    """Lowercase text, remove punctuation, and return unique words."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    words = text.split()
    return set(words)


BILLING_KEYWORDS = {
    "charged",
    "charge",
    "refund",
    "payment",
    "pymt",
    "invoice",
    "receipt",
    "subscription",
    "cancel",
    "billing",
    "price",
    "discount",
    "card",
    "money",
    "paid",
    "pay",
    "trial",
    "renew",
    "cost",
}