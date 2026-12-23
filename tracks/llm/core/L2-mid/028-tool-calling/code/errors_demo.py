from types import SimpleNamespace as Call

from tools import run_tool

calls = [
    Call(id="1", name="get_order", input={"order_id": "A101"}),
    Call(id="2", name="get_order", input={"order_id": "B200"}),
    Call(id="3", name="get_order", input={"order": "A100"}),
    Call(id="4", name="shipping_fee", input={"area": "moon", "total": 1}),
    Call(id="5", name="delete_order", input={"order_id": "A100"}),
]
for call in calls:
    result = run_tool(call, user="code_ladder")
    print(call.id, "LỖI" if result.get("is_error") else "ok ", result["content"])
