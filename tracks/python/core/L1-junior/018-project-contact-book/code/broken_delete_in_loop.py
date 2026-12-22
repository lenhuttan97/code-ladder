contacts = {"Lan": "0901234567", "Minh": "0907654321"}
for name in contacts:
    if name.startswith("L"):
        del contacts[name]
