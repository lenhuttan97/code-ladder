"""Documents as (topic, text). QUERIES[i] is answered by DOCS[i]. CODE_QUERIES ask about one exact code."""

DOCS = [
    ("account", "Đổi mật khẩu trong mục Cài đặt, phần Bảo mật."),
    ("order", "Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc."),
    ("shipping", "Phí giao hàng nội thành là 20.000 đồng."),
    ("store", "Cửa hàng mở cửa từ 8 giờ sáng đến 9 giờ tối."),
    ("warranty", "Sản phẩm điện tử được bảo hành 12 tháng."),
    ("returns", "Bạn có thể trả hàng trong vòng 30 ngày kể từ khi nhận."),
    ("account", "Điểm thành viên hết hạn vào cuối năm."),
    ("payment", "Chúng tôi chấp nhận thẻ ngân hàng và ví điện tử."),
    ("account", "Muốn xóa tài khoản, hãy gửi yêu cầu cho bộ phận hỗ trợ."),
    ("promo", "Mã giảm giá không áp dụng cho hàng đang khuyến mãi."),
    ("order", "Hóa đơn điện tử được gửi vào email đăng ký."),
    ("support", "Nhân viên tư vấn trả lời tin nhắn trong vòng 15 phút."),
    ("store", "Bãi đỗ xe máy ở tầng hầm, miễn phí cho khách mua hàng."),
    ("promo", "Gói quà miễn phí cho đơn từ 500.000 đồng."),
    ("shipping", "Kiểm tra tình trạng đơn bằng mã vận đơn trên trang theo dõi."),
    ("store", "Trẻ em dưới 6 tuổi vào khu vui chơi không mất tiền."),
    ("account", "Lỗi E-1024: phiên đăng nhập đã hết hạn."),
    ("payment", "Lỗi E-1042: ngân hàng từ chối thanh toán."),
    ("shipping", "Lỗi E-2041: địa chỉ giao hàng không hợp lệ."),
    ("order", "Lỗi E-4012: kho đã hết sản phẩm."),
]

QUERIES = [
    "Tôi quên pass thì làm sao?",
    "Bao lâu thì tiền về lại tài khoản của tôi?",
    "Ship trong thành phố hết bao nhiêu?",
    "Mấy giờ thì các bạn đóng cửa?",
    "Cái tai nghe bị hỏng sau nửa năm có được sửa không?",
    "Mua về không ưng thì đem đổi được tới khi nào?",
    "Điểm tích lũy có giữ được sang năm sau không?",
    "Quẹt thẻ được không?",
    "Tôi không muốn dùng dịch vụ nữa, hủy hồ sơ thế nào?",
    "Sao nhập voucher mà giá vẫn vậy?",
    "Công ty cần chứng từ mua hàng thì lấy ở đâu?",
    "Nhắn tin hỏi thì bao giờ có người trả lời?",
    "Đi xe đến thì gửi ở đâu?",
    "Đặt làm quà tặng có được bọc đẹp không tốn thêm tiền không?",
    "Kiện hàng của tôi đang ở đâu rồi?",
    "Con tôi 4 tuổi chơi có phải mua vé không?",
]

# (query, index of the right document)
CODE_QUERIES = [("E-1024", 16), ("E-1042", 17), ("E-2041", 18), ("E-4012", 19)]
