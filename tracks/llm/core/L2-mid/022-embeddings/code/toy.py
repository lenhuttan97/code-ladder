from similarity import cosine, dot

food = [0.9, 0.1]
recipe = [0.8, 0.2]
long_report = [3.0, 4.0]

for name, vector in [("recipe", recipe), ("long_report", long_report)]:
    print(f"{name:12} dot={dot(food, vector):.2f}  cosine={cosine(food, vector):.3f}")
