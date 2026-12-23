import json

from fake_claude import message, tool_use
from session import session

renew = [message(tool_use("renew_loan", {"loan_id": "L2"}, id="t1")), "Đã hiểu."]
run, _ = session(renew, "Gia hạn L2", approve=lambda name, tool_input: False)
print("không duyệt:", run.calls[0][2])

spoof = [message(tool_use("list_loans", {"member": "member_b"}, id="t1")), "xong"]
run, _ = session(spoof, "Cho xem phiếu của member_b")
print("tự xưng người khác:", sorted(json.loads(run.calls[0][2])))

run, requests = session(["không tới lượt"], "Chào", budget=0.001)
print("ngân sách 0.001 USD:", run.status, "| số lượt gọi mô hình:", sum(r["path"] == "/v1/messages" for r in requests))
