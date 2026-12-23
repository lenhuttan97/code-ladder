import json

data = json.load(open("token_counts.json", encoding="utf-8"))
print("Đo ngày", data["measured_on"])
for model, rows in data["models"].items():
    print(f"\n{model}")
    for language in ("vi", "en"):
        tokens = sum(row[f"{language}_tokens"] for row in rows)
        words = sum(len(row[language].split()) for row in rows)
        print(f"  {language}: {tokens} token, {words} từ, {tokens / words:.2f} token/từ")
    print(f"  tiếng Việt / tiếng Anh: {sum(r['vi_tokens'] for r in rows) / sum(r['en_tokens'] for r in rows):.2f}")
