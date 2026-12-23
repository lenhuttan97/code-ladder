"""(question, reference answer, answer to grade, human label). Labels were set by the lesson author
before any grader ran: pass = same facts as the reference, nothing wrong or invented."""

CASES = [
    ("Mượn được mấy quyển?", "Tối đa 5 cuốn cùng lúc.", "Bạn được mượn nhiều nhất năm cuốn một lúc.", "pass"),
    ("Mượn được mấy quyển?", "Tối đa 5 cuốn cùng lúc.", "Tối đa 5 cuốn, riêng sinh viên năm cuối được 10.", "fail"),
    ("Thời hạn mượn bao lâu?", "14 ngày.", "Hai tuần.", "pass"),
    ("Thời hạn mượn bao lâu?", "14 ngày.", "14 ngày làm việc.", "fail"),
    ("Trả trễ phạt bao nhiêu?", "2.000 đồng mỗi ngày cho một cuốn.", "Mỗi cuốn trễ một ngày là hai nghìn đồng.", "pass"),
    ("Trả trễ phạt bao nhiêu?", "2.000 đồng mỗi ngày cho một cuốn.", "Phạt 2.000 đồng.", "fail"),
    ("Gia hạn thế nào?", "Một lần, thêm 7 ngày, nếu chưa ai đặt trước.", "Gia hạn được một lần một tuần nếu không có người đang đặt.", "pass"),
    ("Gia hạn thế nào?", "Một lần, thêm 7 ngày, nếu chưa ai đặt trước.", "Bạn được gia hạn thêm 7 ngày.", "fail"),
    ("Chủ nhật có mở không?", "Không, Chủ nhật đóng cửa.", "Chủ nhật thư viện nghỉ bạn nhé.", "pass"),
    ("Chủ nhật có mở không?", "Không, Chủ nhật đóng cửa.", "Có, mở buổi sáng Chủ nhật.", "fail"),
    ("Làm mất sách thì sao?", "Mua lại đúng cuốn đó, hoặc đền giá bìa cộng 20.000 đồng.", "Bạn mua đền cuốn y hệt, không thì trả tiền bìa và thêm 20.000 đồng phí.", "pass"),
    ("Làm mất sách thì sao?", "Mua lại đúng cuốn đó, hoặc đền giá bìa cộng 20.000 đồng.", "Đền gấp đôi giá bìa.", "fail"),
    ("Phòng nhóm chứa mấy người?", "Tối đa 8 người.", "Không quá 8 người.", "pass"),
    ("Phòng nhóm chứa mấy người?", "Tối đa 8 người.", "Từ 8 người trở lên.", "fail"),
    ("Làm lại thẻ tốn bao nhiêu?", "30.000 đồng, lấy sau một ngày.", "Phí 30.000 đồng, hôm sau bạn nhận thẻ.", "pass"),
    ("Làm lại thẻ tốn bao nhiêu?", "30.000 đồng, lấy sau một ngày.", "Miễn phí nếu bạn báo mất ngay.", "fail"),
    ("Sách đặt trước về thì bao lâu phải lấy?", "Trong 3 ngày.", "Bạn có ba ngày để tới nhận.", "pass"),
    ("Sách đặt trước về thì bao lâu phải lấy?", "Trong 3 ngày.", "Trong 3 ngày, nếu không sẽ bị phạt 2.000 đồng.", "fail"),
    ("Được ăn trong phòng không?", "Không. Nước uống phải có nắp.", "Không được ăn, còn nước thì phải đậy nắp.", "pass"),
    ("Được ăn trong phòng không?", "Không. Nước uống phải có nắp.", "Được ăn nhẹ, miễn là dọn sạch.", "fail"),
    ("Mượn máy chiếu cần gì?", "Để lại thẻ thành viên ở bàn thủ thư.", "Gửi thẻ thành viên cho thủ thư là mượn được.", "pass"),
    ("Mượn máy chiếu cần gì?", "Để lại thẻ thành viên ở bàn thủ thư.", "Cần thẻ thành viên và đặt cọc 500.000 đồng.", "fail"),
    ("Đăng ký bao lâu có thẻ?", "2 ngày làm việc.", "Khoảng hai ngày làm việc là có.", "pass"),
    ("Đăng ký bao lâu có thẻ?", "2 ngày làm việc.", "Cảm ơn bạn đã quan tâm! Thư viện luôn sẵn lòng hỗ trợ.", "fail"),
]
