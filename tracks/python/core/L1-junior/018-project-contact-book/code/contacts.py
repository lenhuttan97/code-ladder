class ContactError(Exception):
    pass


def add_contact(contacts, name, phone):
    name = name.strip()
    if name == "":
        raise ContactError("tên không được để trống")
    if len(phone) != 10 or not phone.isdecimal():
        raise ContactError("số điện thoại phải gồm đúng 10 chữ số")
    if name in contacts:
        raise ContactError(f"{name} đã có trong danh bạ")
    contacts[name] = phone


def find_phone(contacts, name):
    if name not in contacts:
        raise ContactError(f"không tìm thấy {name}")
    return contacts[name]
