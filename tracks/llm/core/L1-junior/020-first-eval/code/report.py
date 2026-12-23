import json

from grade import load_cases, score

run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
cases = load_cases()
print(f"{run['model']}, chạy ngày {run['measured_on']}, {len(cases)} ca")

results = {name: score(cases, answers) for name, answers in run["answers"].items()}
for name, result in results.items():
    tags = "  ".join(f"{tag} {right}/{total}" for tag, (right, total) in result["by_tag"].items())
    print(f"prompt {name}: {len(result['passed']):2}/{result['total']}   {tags}")

for name in ("B", "C"):
    fixed = sorted(results[name]["passed"] - results["A"]["passed"])
    broken = sorted(results["A"]["passed"] - results[name]["passed"])
    print(f"{name} so với A: sửa được {fixed}, làm hỏng {broken}")
