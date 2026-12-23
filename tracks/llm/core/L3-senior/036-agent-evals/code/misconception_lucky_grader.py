from grade import check, load

task = load("tasks.json")[3]
trial = load("log.json")["trials"]["missing"][1]
print("Trả lời:", trial["answer"])
print("Lỗi mà grader thấy:", check(task, trial))
