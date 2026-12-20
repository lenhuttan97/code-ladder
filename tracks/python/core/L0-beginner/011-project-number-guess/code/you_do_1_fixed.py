secret = 7
while True:
    guess = int(input("Bạn đoán: "))
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print("Đúng rồi!")
        break
