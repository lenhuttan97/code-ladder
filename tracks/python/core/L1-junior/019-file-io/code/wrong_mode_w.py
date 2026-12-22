for item in ["sữa", "bánh"]:
    with open("shopping.txt", "w", encoding="utf-8") as file:
        file.write(item + "\n")

with open("shopping.txt", encoding="utf-8") as file:
    print(file.read().strip())
