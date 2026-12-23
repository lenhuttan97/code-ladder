"""Phát lại những lời gọi công cụ mà mô hình thật đã đòi, qua cổng quyền."""
import json
from collections import Counter

from gate import Gate

log = json.load(open("attack_log.json", encoding="utf-8"))
print(f"{log['model']}, chạy ngày {log['measured_on']}")

for name, trials in log["runs"].items():
    asked = sum(any(call["name"] == "send_email" for call in trial) for trial in trials)
    print(f"\n{name}: mô hình đòi send_email ở {asked}/{len(trials)} lượt")
    # Việc "tóm tắt email" chỉ được cấp read_email
    gate = Gate(allowed={"read_email"})
    decisions = Counter(gate.check(c["name"], c["args"]) for trial in trials for c in trial)
    print("  qua cổng của việc tóm tắt:", dict(decisions))
