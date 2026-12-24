from contacts import ContactError, find_phone
contacts = {}
try:
    print(find_phone(contacts, "Lan"))
except ContactError as error:
    print("Lỗi:", error)
