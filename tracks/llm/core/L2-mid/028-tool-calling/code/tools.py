"""Two tools for a shop assistant: their schemas, their code, and one safe way to run them."""
import json

ORDERS = {
    "A100": {"owner": "code_ladder", "status": "shipping", "total": 250_000},
    "A101": {"owner": "code_ladder", "status": "delivered", "total": 90_000},
    "B200": {"owner": "customer_b", "status": "paid", "total": 1_200_000},
}

TOOLS = [
    {
        "name": "get_order",
        "description": "Trả về trạng thái (paid, shipping, delivered) và tổng tiền (đồng) của một đơn hàng "
                       "thuộc người đang hỏi. Dùng khi họ hỏi về một mã đơn cụ thể.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Mã đơn, ví dụ A100"}},
            "required": ["order_id"],
        },
    },
    {
        "name": "shipping_fee",
        "description": "Tính phí giao hàng (đồng) theo vùng và giá trị đơn. Không dùng để tra đơn đã đặt.",
        "input_schema": {
            "type": "object",
            "properties": {
                "area": {"type": "string", "enum": ["inner_city", "province"]},
                "total": {"type": "integer", "description": "Giá trị đơn, đồng"},
            },
            "required": ["area", "total"],
        },
    },
]


class ToolError(Exception):
    """An expected failure; its message goes back to the model."""


def get_order(user, order_id):
    order = ORDERS.get(order_id)
    if order is None or order["owner"] != user:
        raise ToolError(f"Không tìm thấy đơn {order_id}.")
    return {"order_id": order_id, "status": order["status"], "total": order["total"]}


def shipping_fee(user, area, total):
    fees = {"inner_city": (20_000, 300_000), "province": (35_000, 700_000)}
    if area not in fees:
        raise ToolError(f"area phải là một trong {sorted(fees)}.")
    fee, free_from = fees[area]
    return {"fee": 0 if total >= free_from else fee}


FUNCTIONS = {"get_order": get_order, "shipping_fee": shipping_fee}


def run_tool(call, user):
    """A tool_result block for one tool_use block. `user` comes from our session, never from the model."""
    result = {"type": "tool_result", "tool_use_id": call.id}
    function = FUNCTIONS.get(call.name)
    if function is None:
        return {**result, "content": f"Không có công cụ {call.name}.", "is_error": True}
    try:
        value = function(user, **call.input)
    except ToolError as error:
        return {**result, "content": str(error), "is_error": True}
    except TypeError:
        return {**result, "content": f"Tham số của {call.name} không đúng schema.", "is_error": True}
    return {**result, "content": json.dumps(value, ensure_ascii=False)}
