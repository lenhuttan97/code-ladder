import json

data = json.load(open("results.json", encoding="utf-8"))
print(f"Đo ngày {data['measured_on']}, {data['machine']}, {data['cases']} câu")
for model, result in data["models"].items():
    print(f"\n{model}: đúng {result['correct']}/{data['cases']}, trung vị {result['median_seconds']} giây")
    for row in result["rows"]:
        if row["answer"] != row["expected"]:
            print(f"  sai: {row['text']!r} -> {row['answer']!r} (đúng: {row['expected']})")
