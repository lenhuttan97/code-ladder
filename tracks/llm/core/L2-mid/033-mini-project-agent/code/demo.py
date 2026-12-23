from fake_claude import message, tool_use
from session import session

replies = [
    message(tool_use("list_loans", {}, id="t1")),
    message(tool_use("late_fine", {"days_late": 4}, id="t2")),
    "Cuốn Học SQL trễ 4 ngày, tiền phạt 8.000 đồng.",
]
run, requests = session(replies, "Tôi đang bị phạt bao nhiêu?")

for name, tool_input, result, failed in run.calls:
    print(f"{name}({tool_input}) -> {result[:70]}...")
print("trạng thái:", run.status)
print("đáp:", run.text)
schema = next(t for t in requests[0]["body"]["tools"] if t["name"] == "renew_loan")["input_schema"]
print("mô hình thấy tham số của renew_loan:", list(schema["properties"]))
