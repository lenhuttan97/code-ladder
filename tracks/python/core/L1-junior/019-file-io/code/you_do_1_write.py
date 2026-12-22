with open("names.txt", "w", encoding="utf-8") as file:
    for name in ["Lan", "Minh", "Hoa"]:
        file.write(name + "\n")

with open("names.txt", encoding="utf-8") as file:
    print(len(file.read()))
