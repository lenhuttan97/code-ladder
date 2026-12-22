from pathlib import Path

Path("log.txt").write_text("OK a\nLỖI b\nLỖI c\n", encoding="utf-8")

with open("log.txt", encoding="utf-8") as source:
    with open("errors.txt", "w", encoding="utf-8") as target:
        for line in source:
            if line.startswith("LỖI"):
                target.write(line)

print(Path("errors.txt").read_text(encoding="utf-8").strip())
