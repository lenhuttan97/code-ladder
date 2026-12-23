import json

# Bộ chấm đầu tiên chỉ nhận hai cụm cho ca "không có đơn"
NARROW = ("không tìm thấy", "không có")

with open("eval_log.json", encoding="utf-8") as file:
    runs = json.load(file)["runs"]["missing"]
for run in runs:
    print(any(p in run["answer"].lower() for p in NARROW), "-", run["answer"].splitlines()[0])
