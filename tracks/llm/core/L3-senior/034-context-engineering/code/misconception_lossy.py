from history import build_history, read_doc

summary = "Đã đọc chính sách hoàn tiền, giao hàng và bảo hành."
question = "Đồ rơi vỡ có được bảo hành không?"

print("Bản gốc có câu trả lời:", "không bảo hành rơi vỡ" in str(build_history()))
print("Bản tóm tắt có câu trả lời:", "rơi vỡ" in summary)
