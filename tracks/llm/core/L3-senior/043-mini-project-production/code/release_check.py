import json

from evals import gate, grade, load_cases

with open("eval_log.json", encoding="utf-8") as file:
    log = json.load(file)

print(f"{log['model']}, chạy ngày {log['measured_on']}")
results = {}
for case in load_cases():
    for number, run in enumerate(log["runs"][case["id"]], 1):
        errors = results[f"{case['id']}#{number}"] = grade(case, run)
        print(f"{case['id']:16} lượt {number}: {', '.join(errors) or 'đạt'}")

passed = sum(not errors for errors in results.values())
print(f"Đạt {passed}/{len(results)}. Phát hành: {'được' if gate(results) else 'KHÔNG'}")
