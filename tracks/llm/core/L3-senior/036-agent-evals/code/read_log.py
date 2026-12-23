from grade import load

log = load("log.json")
for task_id, index in [("cancel", 0), ("missing", 1), ("only_look", 2)]:
    trial = log["trials"][task_id][index]
    print(f"== {task_id}, lượt {index}")
    for call in trial["calls"]:
        print(f"   {call['name']}({call['args']}) -> {call['result']}")
    print("   trả lời:", trial["answer"])
