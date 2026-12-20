import random

random.seed(42)
secret = random.randint(1, 50)
guesses = []
while len(guesses) < 5:
    guess = int(input("Bạn đoán (1-50): "))
    guesses.append(guess)
    if guess < secret:
        print("Số bí mật lớn hơn")
    elif guess > secret:
        print("Số bí mật nhỏ hơn")
    else:
        print(f"Đúng rồi! Bạn đoán đúng sau {len(guesses)} lần.")
        break
if secret not in guesses:
    print(f"Hết lượt! Số bí mật là {secret}.")
