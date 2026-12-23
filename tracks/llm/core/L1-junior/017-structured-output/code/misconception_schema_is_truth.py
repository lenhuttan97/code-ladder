from schema import Ticket

# Đúng schema, nhưng tin nhắn không hề nêu mã đơn
message = "Đơn của mình trễ 5 ngày rồi!"
ticket = Ticket.model_validate_json('{"category": "shipping", "priority": 4, "order_id": "DH-0000"}')
print("Hợp lệ:", ticket.order_id)
print("Mã có trong tin nhắn:", ticket.order_id in message)
