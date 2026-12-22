from contacts import ContactError, find_phone

contacts = {}
phone = find_phone(contacts, "Lan")
try:
    print(phone)
except ContactError as error:
    print("Lỗi:", error)
