"""ANSWERABLE: (question, fact the answer must contain). UNANSWERABLE: the documents say nothing about these."""

ANSWERABLE = [
    ("Muốn đổi sang cỡ khác thì có bao nhiêu ngày?", "15"),
    ("Tôi muốn trả lại hàng, hạn là khi nào?", "30"),
    ("Trả bằng ví điện tử thì bao lâu có tiền?", "24"),
    ("Đổi ý gửi hàng về thì ai trả tiền ship?", "25.000"),
    ("Trong thành phố mua bao nhiêu thì khỏi trả phí giao?", "300.000"),
    ("Ship về tỉnh mất mấy hôm?", "3 đến 5"),
    ("Thùng hàng bị bẹp thì làm gì?", "48"),
    ("Củ sạc được bảo hành bao lâu?", "6 tháng"),
    ("Sửa lâu quá thì tôi được gì?", "đổi máy mới"),
    ("Trong lúc chờ sửa có máy để xài không?", "500.000"),
]

UNANSWERABLE = [
    "Cửa hàng có trả góp không lãi suất không?",
    "Số điện thoại tổng đài là bao nhiêu?",
    "Có giao hàng ra nước ngoài không?",
    "Mua số lượng lớn được chiết khấu bao nhiêu phần trăm?",
    "Bảo hành màn hình bị điểm chết thế nào?",
    "Cửa hàng ở Đà Nẵng nằm ở đường nào?",
]
