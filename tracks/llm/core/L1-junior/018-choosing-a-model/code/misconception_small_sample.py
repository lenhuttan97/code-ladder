import json

data = json.load(open("results.json", encoding="utf-8"))
scores = sorted((result["correct"] for result in data["models"].values()), reverse=True)
print(f"Một câu đáng {1 / data['cases']:.0%} điểm.")
print(f"Hai mô hình chênh {scores[0] - scores[1]} câu, tức {(scores[0] - scores[1]) / data['cases']:.0%}.")
