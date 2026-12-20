command = input("Lệnh: ")
match command:
    case "start" | "begin":
        print("Bắt đầu")
    case "stop" | "end":
        print("Dừng")
    case "help":
        print("Trợ giúp")
    case _:
        print("Lệnh lạ")
