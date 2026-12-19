import re

KEYWORDS = {
    "billing": {"invoice", "refund", "charge", "charged", "payment", "billing", "subscription", "receipt"},
    "account": {"password", "login", "username", "account", "signup", "email"},
    "technical": {"crash", "crashes", "crashed", "crashing", "error", "bug", "freeze", "broken"},
}


def route(text):
    """Route text to a category by intersecting its words with each keyword set."""
    words = set(re.findall(r"[a-z0-9']+", (text or "").lower()))

    for category, keywords in KEYWORDS.items():
        if words & keywords:
            return category

    # Account rule (AND): both "log" and "in" must appear
    if "log" in words and "in" in words:
        return "account"

    # Technical rule (OR)
    if "slow" in words or "lag" in words or "laggy" in words or "stuck" in words:
        return "technical"

    # Account rule (NOT)
    if "cancel" in words and "order" not in words:
        return "account"

    return "other"