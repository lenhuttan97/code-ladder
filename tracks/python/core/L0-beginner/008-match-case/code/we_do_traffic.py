color = input("Màu đèn: ")
match color:
    case "đỏ":
        print("Dừng lại")
    case "vàng":
        print("Đi chậm")
    case "xanh":
        print("Đi tiếp")
    case _:
        print("Màu không hợp lệ")
