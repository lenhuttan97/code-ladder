contacts = {"Lan": "0901234567", "Minh": "0907654321"}
for name in list(contacts):
    if name.startswith("L"):
        del contacts[name]
print(contacts)
