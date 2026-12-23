"""Solutions for the You Do exercises."""


def missing_fields(tool, tool_input):
    """Required parameters the model did not send."""
    return [name for name in tool["input_schema"]["required"] if name not in tool_input]


def results_match(assistant_content, user_content):
    """True when every tool_use has exactly one result and the results come first."""
    asked = [b["id"] for b in assistant_content if b["type"] == "tool_use"]
    head = user_content[: len(asked)]
    return all(b["type"] == "tool_result" for b in head) and sorted(b["tool_use_id"] for b in head) == sorted(asked)


def cancel_order(user, orders, order_id):
    """Cancel only the user's own order, and only before it ships. Returns the new status."""
    order = orders.get(order_id)
    if order is None or order["owner"] != user:
        raise LookupError(order_id)
    if order["status"] != "paid":
        raise ValueError(f"cannot cancel an order that is {order['status']}")
    order["status"] = "cancelled"
    return order["status"]
