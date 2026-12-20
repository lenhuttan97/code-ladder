import random

random.seed(2026)
secret = random.randint(1, 100)
guesses = []
while True:
    guess = int(input("Bạn đoán (1-100): "))
    guesses.append(guess)
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print(f"Đúng rồi! Bạn đoán đúng sau {len(guesses)} lần.")
        break
print("Các lần đã đoán:", guesses)
