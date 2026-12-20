month = input("Tháng: ")
match month:
    case "3" | "4" | "5":
        print("Xuân")
    case "6" | "7" | "8":
        print("Hạ")
    case "9" | "10" | "11":
        print("Thu")
    case "12" | "1" | "2":
        print("Đông")
    case _:
        print("Tháng không hợp lệ")
