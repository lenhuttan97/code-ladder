import json

from grade import load_cases

run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
cases = load_cases()
for name, answers in run["answers"].items():
    loose = sum(case["expected"] in answers[str(case["id"])] for case in cases)
    print(f"prompt {name}, chấm bằng 'có chứa nhãn': {loose}/{len(cases)}")
