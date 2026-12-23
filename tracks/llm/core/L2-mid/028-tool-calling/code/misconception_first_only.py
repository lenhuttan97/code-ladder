from fake_claude import tool_use

reply = [
    tool_use("get_order", {"order_id": "A100"}, id="toolu_1"),
    tool_use("get_order", {"order_id": "A101"}, id="toolu_2"),
]

answered = next(block for block in reply if block["type"] == "tool_use")
missing = [b["id"] for b in reply if b["type"] == "tool_use" and b["id"] != answered["id"]]
print("đã trả kết quả:", answered["id"])
print("thiếu kết quả: ", missing)
