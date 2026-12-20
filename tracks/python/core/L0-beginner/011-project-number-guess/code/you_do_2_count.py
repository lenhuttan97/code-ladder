import random

random.seed(7)
secret = random.randint(1, 10)
attempts = 0
while True:
    guess = int(input("Bạn đoán (1-10): "))
    attempts = attempts + 1
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print(f"Đúng rồi! Bạn đoán {attempts} lần.")
        break
