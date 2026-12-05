from router import normalize_text # type: ignore

ticket = "URGENT! My account isn't working. Please HELP!"
result = normalize_text(ticket)

print("Original:", ticket)
print("Normalized:", sorted(result))
print("Word count:", len(result))