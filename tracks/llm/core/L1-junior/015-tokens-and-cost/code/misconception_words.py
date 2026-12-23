import json

rows = json.load(open("token_counts.json", encoding="utf-8"))["models"]["llama3.1:8b"]
words = sum(len(row["vi"].split()) for row in rows)
tokens = sum(row["vi_tokens"] for row in rows)
print(f"Coi mỗi từ là một token: {words}")
print(f"Đếm bằng tokenizer llama3.1: {tokens} (nhiều hơn {tokens / words - 1:.0%})")
