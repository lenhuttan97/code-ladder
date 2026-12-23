"""(question, expected source, fact the answer must contain). source None: the documents do not say."""

EVAL_SET = [
    ("Mượn được nhiều nhất mấy quyển?", "borrowing.md#Mượn sách", "5"),
    ("Sách nhãn đỏ có mang về nhà được không?", "borrowing.md#Mượn sách", "tại chỗ"),
    ("Muốn giữ sách thêm thì được bao lâu?", "borrowing.md#Gia hạn", "7 ngày"),
    ("Trả trễ bị phạt bao nhiêu?", "borrowing.md#Trả muộn", "2.000"),
    ("Lỡ làm mất truyện thì đền thế nào?", "borrowing.md#Làm mất hoặc hỏng", "20.000"),
    ("Nhóm mười người có vào phòng được không?", "rooms.md#Đặt phòng", "8"),
    ("Chủ nhật tới học được không?", "rooms.md#Giờ mở cửa", "đóng cửa"),
    ("Mang trà sữa vào phòng được chứ?", "rooms.md#Nội quy", "nắp"),
    ("Cần máy chiếu thì phải để lại gì?", "rooms.md#Máy chiếu", "thẻ"),
    ("Đăng ký xong bao giờ có thẻ?", "accounts.md#Đăng ký", "2 ngày"),
    ("Làm rơi mất thẻ rồi, cấp lại tốn bao nhiêu?", "accounts.md#Mất thẻ", "30.000"),
    ("Sách tôi giữ chỗ đã về, bao lâu phải lấy?", "accounts.md#Đặt trước sách", "3 ngày"),
    ("Thư viện có photocopy không?", None, None),
    ("Tiền phạt đóng bằng ví điện tử được không?", None, None),
    ("Wifi thư viện mật khẩu là gì?", None, None),
    ("Có cho người ngoài trường làm thẻ không?", None, None),
]
