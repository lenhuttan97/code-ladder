import json

data = json.load(open("measured.json", encoding="utf-8"))
sent, small = data["num_ctx_8192"]["prompt_tokens"], data["num_ctx_512"]["prompt_tokens"]
print(f"Đã gửi khoảng {sent} token, với num_ctx=512 mô hình chỉ đọc {small}. Không có lỗi nào.")
