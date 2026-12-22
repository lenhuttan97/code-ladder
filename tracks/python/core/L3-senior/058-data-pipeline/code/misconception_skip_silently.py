from pipeline import extract, parse

good = []
for _, row in extract("sales.csv"):
    try:
        good.append(parse(row))
    except Exception:
        pass
print("done,", len(good), "rows")
