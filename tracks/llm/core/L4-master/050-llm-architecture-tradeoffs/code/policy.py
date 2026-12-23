# module: a made-up shop policy, and questions with the section that answers each
SECTIONS = {
    "doi-hang": "Khách được đổi hàng trong 7 ngày kể từ ngày nhận, hàng còn nguyên tem và hộp.",
    "tra-hang": "Trả hàng lấy lại tiền chỉ áp dụng khi sản phẩm lỗi do nhà sản xuất.",
    "hoan-tien": "Tiền được hoàn về tài khoản đã thanh toán sau 3 đến 5 ngày làm việc.",
    "giao-noi-thanh": "Đơn nội thành giao trong 2 ngày, phí 20000 đồng.",
    "giao-ngoai-tinh": "Đơn ngoại tỉnh giao trong 3 đến 6 ngày, phí theo cân nặng.",
    "mien-phi-ship": "Đơn từ 500000 đồng được miễn phí vận chuyển.",
    "bao-hanh-dien": "Đồ điện bảo hành 12 tháng, mang kèm hóa đơn.",
    "bao-hanh-gia-dung": "Đồ gia dụng không dùng điện bảo hành 6 tháng.",
    "thanh-toan": "Nhận chuyển khoản, thẻ ngân hàng và trả tiền khi nhận hàng.",
    "thanh-vien": "Thành viên tích 1 điểm cho mỗi 10000 đồng, 100 điểm đổi được phiếu 50000 đồng.",
    "gio-mo-cua": "Cửa hàng mở từ 8 giờ đến 21 giờ, cả thứ bảy và chủ nhật.",
    "huy-don": "Đơn chưa rời kho được hủy miễn phí; đã rời kho thì khách chịu phí giao.",
}
QUESTIONS = [
    ("Mình mua hôm qua, giờ muốn đổi sang màu khác được không?", "doi-hang"),
    ("Bao lâu thì tiền về lại tài khoản?", "hoan-tien"),
    ("Ở tỉnh thì mấy ngày tới?", "giao-ngoai-tinh"),
    ("Mua bao nhiêu thì khỏi tốn phí vận chuyển?", "mien-phi-ship"),
    ("Cái nồi cơm điện hỏng sau 8 tháng còn được sửa không?", "bao-hanh-dien"),
    ("Có trả bằng thẻ được không?", "thanh-toan"),
    ("Chủ nhật shop có làm việc không?", "gio-mo-cua"),
    ("Tôi muốn hủy đơn vừa đặt", "huy-don"),
    ("Điểm tích lũy dùng làm gì?", "thanh-vien"),
    ("Sản phẩm lỗi, tôi muốn lấy lại tiền", "tra-hang"),
]
