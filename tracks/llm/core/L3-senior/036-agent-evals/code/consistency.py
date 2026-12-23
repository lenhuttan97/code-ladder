from grade import check, load

tasks, log = load("tasks.json"), load("log.json")
for task in tasks:
    results = [not check(task, trial) for trial in log["trials"][task["id"]]]
    rate = sum(results) / len(results)
    print(f"{task['id']:18} mỗi lượt {rate:4.0%}   3 lượt đều đạt (ước lượng p^3) {rate ** 3:4.0%}")
