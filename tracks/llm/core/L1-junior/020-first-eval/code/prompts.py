PROMPT_A = "Phân loại tin nhắn khách. Chỉ trả lời đúng một nhãn: shipping, return, other."

PROMPT_B = """Bạn phân loại tin nhắn khách gửi tới một cửa hàng online.
- shipping: vận chuyển, địa chỉ, phí ship, đơn chưa tới.
- return: đổi, trả, hoàn tiền, hàng lỗi, sai hàng.
- other: mọi thứ còn lại.
Trả lời đúng một nhãn viết thường, không thêm chữ nào.
<examples>
<example><message>Khi nào kiện hàng tới nơi?</message><label>shipping</label></example>
<example><message>Váy bị rách, mình muốn gửi lại</message><label>return</label></example>
<example><message>Shop có chi nhánh ở Huế không?</message><label>other</label></example>
</examples>"""

# Viết sau khi thấy B chép nguyên khuôn của ví dụ: giữ định nghĩa nhãn, bỏ các ví dụ có thẻ.
PROMPT_C = PROMPT_B.split("<examples>")[0].strip()

PROMPTS = {"A": PROMPT_A, "B": PROMPT_B, "C": PROMPT_C}
