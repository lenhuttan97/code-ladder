x = int(input("x: "))
y = int(input("y: "))
match (x, y):
    case (0, 0):
        print("Gốc tọa độ")
    case (x, 0):
        print("Trên trục x")
    case (0, y):
        print("Trên trục y")
    case _:
        print("Điểm khác")
