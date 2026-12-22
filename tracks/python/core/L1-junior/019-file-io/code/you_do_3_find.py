from pathlib import Path

folder = Path("docs")
folder.mkdir(exist_ok=True)
for name in ["a.txt", "b.md", "c.txt"]:
    (folder / name).write_text("", encoding="utf-8")

for path in sorted(folder.glob("*.txt")):
    print(path.name)
