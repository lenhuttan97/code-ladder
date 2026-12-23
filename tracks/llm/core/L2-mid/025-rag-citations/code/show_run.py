import json
from pathlib import Path

run = json.loads(Path(__file__).with_name("ollama_run.json").read_text(encoding="utf-8"))["answers"]

for question in ["Bảo hành màn hình bị điểm chết thế nào?", "Thùng hàng bị bẹp thì làm gì?"]:
    print("Hỏi:", question)
    for name in ["plain", "grounded"]:
        print(f"  {name:8}: {run[name][question]}")
