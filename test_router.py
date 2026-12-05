from router import normalize_text, BILLING_KEYWORDS # type: ignore

ticket = "I was charged for my subscription and want a refund!"

normalized_words = normalize_text(ticket)

matches = normalized_words.intersection(BILLING_KEYWORDS)

print("Normalized words:", sorted(normalized_words))
print("Matching keywords:", sorted(matches))
print("Billing match:", bool(matches))