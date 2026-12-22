from pathlib import Path


def backup(path):
    text = path.read_text(encoding="utf-8")
    target = path.parent / (path.name + ".bak")
    target.write_text(text, encoding="utf-8")
    return target


Path("note.txt").write_text("xin chào", encoding="utf-8")
for name in ["note.txt", "none.txt"]:
    try:
        print("Đã chép sang", backup(Path(name)))
    except FileNotFoundError:
        print("Không có file", name)
