from pathlib import Path

folder = Path("diary")
folder.mkdir(exist_ok=True)
path = folder / "study.txt"

with open(path, "w", encoding="utf-8") as file:
    file.write("Học hàm\n")

with open(path, "a", encoding="utf-8") as file:
    file.write("Học dict\n")
    file.write("Học đọc file\n")

number = 0
with open(path, encoding="utf-8") as file:
    for line in file:
        number = number + 1
        print(f"{number}. {line.strip()}")

print("Tên file:", path.name)
print("Thư mục:", path.parent)
