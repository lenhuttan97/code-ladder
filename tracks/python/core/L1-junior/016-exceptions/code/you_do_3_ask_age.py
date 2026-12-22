while True:
    try:
        age = int(input("Tuổi: "))
    except ValueError:
        print("Hãy nhập một số")
    else:
        break
print(f"Bạn {age} tuổi")
