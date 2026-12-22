scores = []
skipped = 0
for text in ["8", "9,5", "7", ""]:
    try:
        scores.append(float(text))
    except ValueError:
        skipped = skipped + 1
print(scores)
print(skipped)
