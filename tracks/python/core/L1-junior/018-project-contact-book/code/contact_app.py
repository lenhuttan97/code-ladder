from contacts import ContactError, add_contact, find_phone


def run():
    contacts = {}
    while True:
        command = input("Lệnh (thêm/tìm/thoát): ").strip().lower()
        if command == "thoát":
            print("Tạm biệt!")
            break
        try:
            if command == "thêm":
                add_contact(contacts, input("Tên: "), input("Số: "))
                print("Đã lưu")
            elif command == "tìm":
                print("Số:", find_phone(contacts, input("Tên: ")))
            else:
                print("Không có lệnh này")
        except ContactError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    run()
