import json

log = json.load(open("latency.json", encoding="utf-8"))
print(f"{log['model']}, chạy ngày {log['measured_on']}, CPU")
for name, label in (("static_first", "phần tĩnh đứng đầu"), ("clock_first", "giờ đứng đầu")):
    print(f"{label}:")
    for turn, run in enumerate(log[name], 1):
        print(f"   lượt {turn}: {run['prompt_tokens']} token prompt, xử lý trong {run['seconds']:>5.2f}s")
