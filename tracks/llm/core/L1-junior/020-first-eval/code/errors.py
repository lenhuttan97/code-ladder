import json

from grade import load_cases, score

run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
cases = load_cases()
for name, shown in (("B", 4), ("C", 20)):
    passed = score(cases, run["answers"][name])["passed"]
    wrong = [case for case in cases if case["id"] not in passed]
    print(f"prompt {name}: {len(wrong)} ca sai")
    for case in wrong[:shown]:
        answer = run["answers"][name][str(case["id"])]
        short = answer if len(answer) <= 30 else answer[:27] + "..."
        print(f"  ca {case['id']:2}: {short!r:34} đúng ra {case['expected']}")
