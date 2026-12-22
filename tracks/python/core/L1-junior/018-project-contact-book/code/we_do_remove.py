from contacts import ContactError, find_phone


def remove_contact(contacts, name):
    phone = find_phone(contacts, name)
    del contacts[name]
    return phone


contacts = {"Lan": "0901234567", "Minh": "0907654321"}
print("Đã xóa số:", remove_contact(contacts, "Lan"))
print(contacts)
try:
    remove_contact(contacts, "Lan")
except ContactError as error:
    print("Lỗi:", error)
