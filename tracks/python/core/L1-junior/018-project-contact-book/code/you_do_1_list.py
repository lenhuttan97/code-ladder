def list_contacts(contacts):
    return sorted(contacts.items(), key=lambda item: item[0].lower())


if __name__ == "__main__":
    contacts = {"Minh": "0907654321", "lan": "0901234567", "Lan Anh": "0912345678"}
    for name, phone in list_contacts(contacts):
        print(f"{name}: {phone}")
