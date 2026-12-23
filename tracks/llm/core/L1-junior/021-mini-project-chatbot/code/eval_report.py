import json

from evaluate import evaluate, load_cases

run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
cases = load_cases()
failed = evaluate(cases, run["answers"].__getitem__)
print(f"{run['model']}, {run['measured_on']}: đạt {len(cases) - len(failed)}/{len(cases)}")
for item in failed:
    print(f"ca {item['id']}: {item['question']}\n  -> {item['reply']}")
