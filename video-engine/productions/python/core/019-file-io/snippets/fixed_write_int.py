with open("age.txt", "w") as file:
    file.write(f"{20}\n")
print(open("age.txt").read())
