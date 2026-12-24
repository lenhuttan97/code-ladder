from pathlib import Path
path = Path("chua_co.txt")
try:
    print(path.read_text("utf-8"))
except FileNotFoundError:
    print("Chưa có file")
