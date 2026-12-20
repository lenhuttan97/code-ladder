choice = input("Chọn món (1-3): ")
match choice:
    case "1":
        print("Phở bò")
    case "2":
        print("Bún chả")
    case "3":
        print("Cơm tấm")
    case _:
        print("Món không có trong thực đơn")
