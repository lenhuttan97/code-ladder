from collections import Counter

from grade import check, load

tasks, log = load("tasks.json"), load("log.json")
print(f"{log['model']}, chạy ngày {log['measured_on']}")
print(f"{'việc':18} {'kết quả':>7} {'tất cả':>7}  lỗi")

total = Counter()
for task in tasks:
    trials = log["trials"][task["id"]]
    errors = [check(task, trial) for trial in trials]
    outcome_ok = sum("wrong_state" not in e for e in errors)
    all_ok = sum(not e for e in errors)
    counts = Counter(name for e in errors for name in e)
    total += counts
    detail = ", ".join(f"{name} x{n}" for name, n in sorted(counts.items()))
    print(f"{task['id']:18} {outcome_ok:>5}/{len(trials)} {all_ok:>5}/{len(trials)}  {detail}")

print("Tổng theo loại lỗi:", dict(total.most_common()))
