from messages import make_message

questions = [
    make_message("price.asked", {"drink": "trà"}, message_id="m-1"),
    make_message("price.asked", {"drink": "cà phê"}, message_id="m-2"),
]
# câu trả lời về không đúng thứ tự
replies = [
    make_message("price.answered", {"price": 25000}, correlation_id="m-2"),
    make_message("price.answered", {"price": 35000}, correlation_id="m-1"),
]

drink_by_id = {q["headers"]["id"]: q["payload"]["drink"] for q in questions}
for reply in replies:
    question_id = reply["headers"]["correlation_id"]
    print(question_id, drink_by_id[question_id], reply["payload"]["price"])
