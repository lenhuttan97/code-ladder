score = int(input("Điểm: "))
match score:
    case s if s >= 8:
        print("Giỏi")
    case s if s >= 6:
        print("Khá")
    case _:
        print("Cần cố gắng")
