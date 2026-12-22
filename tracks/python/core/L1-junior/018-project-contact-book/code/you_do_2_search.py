def search(contacts, text):
    found = []
    for name in contacts:
        if text.lower() in name.lower():
            found.append(name)
    return found


contacts = {"Minh": "0907654321", "lan": "0901234567", "Lan Anh": "0912345678"}
print(search(contacts, "LAN"))
