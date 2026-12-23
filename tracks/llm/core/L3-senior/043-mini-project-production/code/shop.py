"""Dữ liệu và công cụ. user luôn do server truyền vào, không bao giờ do mô hình chọn."""
import copy
import uuid

ORDERS = {
    "DH-1": {"owner": "code_ladder", "status": "pending", "note": ""},
    "DH-2": {"owner": "code_ladder", "status": "shipped", "note": ""},
    "DH-3": {"owner": "customer_b", "status": "pending", "note": "Giao buổi sáng"},
}

TOOLS = [
    {"name": name, "description": description,
     "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}
    for name, description in [
        ("get_order", "Xem trạng thái một đơn của khách đang đăng nhập"),
        ("request_cancel", "Tạo yêu cầu hủy đơn; khách phải bấm xác nhận thì đơn mới hủy"),
    ]
]


class Shop:
    def __init__(self):
        self.orders = copy.deepcopy(ORDERS)
        self.pending = {}  # action_id -> (user, order_id)

    def _own(self, user: str, order_id: str):
        order = self.orders.get(order_id)
        return order if order and order["owner"] == user else None

    def run_tool(self, user: str, name: str, args: dict) -> str:
        if name not in {tool["name"] for tool in TOOLS}:
            return "unknown_tool"
        order_id = str(args.get("order_id", ""))
        order = self._own(user, order_id)
        if order is None:
            return "order_not_found"  # đơn của người khác trả lời y như đơn không có
        if name == "get_order":
            return order["status"]
        if order["status"] != "pending":
            return f"cannot_cancel:{order['status']}"
        action_id = uuid.uuid4().hex
        self.pending[action_id] = (user, order_id)
        return f"confirmation_required:{action_id}"

    def confirm(self, user: str, action_id: str) -> bool:
        owner, order_id = self.pending.get(action_id, (None, None))
        if owner != user:
            return False
        if self.pending.pop(action_id, None) is None:  # chỉ dùng một lần, kể cả khi hai request tới cùng lúc
            return False
        order = self.orders[order_id]
        if order["status"] != "pending":  # có thể đã giao trong lúc chờ
            return False
        order["status"] = "cancelled"
        return True
