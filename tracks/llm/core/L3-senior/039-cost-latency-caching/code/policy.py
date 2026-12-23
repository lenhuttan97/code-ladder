"""Phần tĩnh dài mà mọi câu hỏi dùng chung."""
RULES = "\n".join(
    f"Điều {n}: đơn thuộc nhóm {n} được đổi trả trong {7 + n % 3} ngày nếu còn nguyên tem và hóa đơn."
    for n in range(1, 41)
)
SYSTEM = "Bạn là trợ lý cửa hàng, trả lời theo quy định sau.\n" + RULES
QUESTIONS = ["Đơn nhóm 3 đổi trong mấy ngày?", "Mất hóa đơn thì sao?", "Đơn nhóm 8 còn đổi được không?"]
