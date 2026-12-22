from contacts import ContactError, add_contact, find_phone

contacts = {}
add_contact(contacts, " Lan ", "0901234567")
print(find_phone(contacts, "Lan"))

for name, phone in [("", "0901234567"), ("Minh", "12ab"), ("Lan", "0909999999")]:
    try:
        add_contact(contacts, name, phone)
    except ContactError as error:
        print("Từ chối:", error)

print("Số người:", len(contacts))
