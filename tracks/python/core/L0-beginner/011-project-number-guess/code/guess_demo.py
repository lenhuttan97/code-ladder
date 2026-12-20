import random

random.seed(2026)
secret = random.randint(1, 100)
while True:
    guess = int(input("Bạn đoán (1-100): "))
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print("Đúng rồi!")
        break
