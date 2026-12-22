from contacts import ContactError, find_phone


def update_phone(contacts, name, phone):
    find_phone(contacts, name)
    if len(phone) != 10 or not phone.isdecimal():
        raise ContactError("số điện thoại phải gồm đúng 10 chữ số")
    contacts[name] = phone


contacts = {"Minh": "0907654321", "lan": "0901234567", "Lan Anh": "0912345678"}
update_phone(contacts, "Minh", "0999999999")
print(contacts["Minh"])
try:
    update_phone(contacts, "Minh", "123")
except ContactError as error:
    print("Lỗi:", error)
