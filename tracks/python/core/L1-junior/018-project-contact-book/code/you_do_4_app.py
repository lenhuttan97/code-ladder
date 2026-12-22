from contacts import ContactError, add_contact, find_phone
from you_do_1_list import list_contacts


def remove_contact(contacts, name):
    phone = find_phone(contacts, name)
    del contacts[name]
    return phone


def show_all(contacts):
    if len(contacts) == 0:
        print("Danh bạ trống")
    for name, phone in list_contacts(contacts):
        print(f"{name}: {phone}")


def run():
    contacts = {}
    while True:
        command = input("Lệnh (thêm/tìm/xóa/xem/thoát): ").strip().lower()
        if command == "thoát":
            print("Tạm biệt!")
            break
        try:
            if command == "thêm":
                add_contact(contacts, input("Tên: "), input("Số: "))
                print("Đã lưu")
            elif command == "tìm":
                print("Số:", find_phone(contacts, input("Tên: ")))
            elif command == "xóa":
                print("Đã xóa số:", remove_contact(contacts, input("Tên: ")))
            elif command == "xem":
                show_all(contacts)
            else:
                print("Không có lệnh này")
        except ContactError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    run()
