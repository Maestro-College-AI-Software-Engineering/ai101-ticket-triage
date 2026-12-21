# router.py
import re

BILLING = {"invoice", "refund", "charge", "charged", "payment", "billing", "subscription", "receipt"}
ACCOUNT = {"password", "login", "username", "account", "signup", "email"}
TECHNICAL = {"crash", "crashes", "crashed", "crashing", "error", "bug", "freeze", "broken"}


def route(text):
    """Router core: route(text) -> category."""
    words = set(re.findall(r"[a-z0-9']+", (text or "").lower()))

    # Order: account is checked before billing because a user who can't log in
    # can't fix a billing problem either, so access issues get handled first.
    if words & ACCOUNT:
        return "account"
    elif "log" in words and "in" in words:                    # AND rule
        return "account"
    elif "cancel" in words and "order" not in words:          # NOT rule
        return "account"
    elif words & BILLING:
        return "billing"
    elif words & TECHNICAL:
        return "technical"
    elif "slow" in words or "lag" in words or "laggy" in words or "stuck" in words:  # OR rule
        return "technical"
    else:
        return "other-default"  # TEMPORARY: marks fall-through cases; change back to "other" later


def predict(ticket):
    """Wrapper: predict(ticket) -> route(ticket["text"])."""
    return route(ticket["text"])

