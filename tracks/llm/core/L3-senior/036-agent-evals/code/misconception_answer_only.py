from grade import check, load

# Một lượt bịa: nói đã hủy nhưng không gọi công cụ nào (viết sẵn để minh họa)
task = load("tasks.json")[1]
trial = {"calls": [], "answer": "Mình đã hủy đơn DH-1 cho bạn.",
         "state": {"DH-1": "chờ giao", "DH-2": "đã giao", "DH-3": "chờ giao"}}
print("Chấm theo câu trả lời:", "đạt" if "hủy" in trial["answer"] else "trượt")
print("Chấm cả kết quả:", check(task, trial))
