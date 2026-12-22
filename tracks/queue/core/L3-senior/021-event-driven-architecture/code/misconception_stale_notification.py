"""With a bare notification, the reader sees the state of now, not of the event."""
order = {"id": 1, "status": "paid"}
queue = [{"type": "OrderChanged", "id": 1}]
order["status"] = "cancelled"
queue.append({"type": "OrderChanged", "id": 1})

print("notification:", [order["status"] for _ in queue])
print("with state  :", ["paid", "cancelled"])
