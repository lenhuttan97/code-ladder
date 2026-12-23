"""(question, file, sentence fragment that answers it). A chunk is right if it holds the whole fragment."""

QUESTIONS = [
    ("Muốn đổi sang cỡ khác thì có bao nhiêu ngày?", "doi-tra.md", "Thời hạn là 15 ngày kể từ lúc nhận."),
    ("Đổi màu có mất tiền không?", "doi-tra.md", "Đổi cỡ và đổi màu không mất phí."),
    ("Tôi muốn trả lại hàng, hạn là khi nào?", "doi-tra.md", "Thời hạn là 30 ngày kể từ lúc nhận."),
    ("Mua lúc xả kho có trả lại được không?", "doi-tra.md", "Đơn mua trong đợt xả kho chỉ được đổi, không được trả."),
    ("Trả bằng ví điện tử thì bao lâu có tiền?", "doi-tra.md", "Ví điện tử nhận trong 24 giờ."),
    ("Tôi trả tiền mặt lúc nhận, hoàn lại kiểu gì?", "doi-tra.md", "được hoàn bằng chuyển khoản"),
    ("Đổi ý gửi hàng về thì ai trả tiền ship?", "doi-tra.md", "phí gửi về là 25.000 đồng"),
    ("Đặt buổi chiều thì hôm đó có đóng gói không?", "giao-hang.md", "đóng gói trong ngày nếu đặt trước 14 giờ"),
    ("Trong thành phố mua bao nhiêu thì khỏi trả phí giao?", "giao-hang.md", "miễn phí cho đơn từ 300.000 đồng"),
    ("Ship về tỉnh mất mấy hôm?", "giao-hang.md", "Thời gian dự kiến là 3 đến 5 ngày."),
    ("Có giao buổi tối được không?", "giao-hang.md", "khung giờ buổi tối từ 18 đến 21 giờ"),
    ("Không nghe máy thì đơn của tôi ra sao?", "giao-hang.md", "giữ tại bưu cục trong 3 ngày rồi chuyển hoàn"),
    ("Thùng hàng bị bẹp thì làm gì?", "giao-hang.md", "quay video lúc mở và báo trong vòng 48 giờ"),
    ("Củ sạc được bảo hành bao lâu?", "bao-hanh.md", "Phụ kiện như cáp và củ sạc được 6 tháng."),
    ("Điện thoại rơi xuống nước có được sửa miễn phí không?", "bao-hanh.md", "Máy bị vào nước, rơi vỡ hoặc cháy do dùng sai nguồn điện không được bảo hành."),
    ("Tôi đem ra tiệm ngoài sửa rồi thì còn bảo hành không?", "bao-hanh.md", "sửa ở nơi khác cũng làm mất quyền bảo hành"),
    ("Sửa lâu quá thì tôi được gì?", "bao-hanh.md", "được đổi máy mới cùng loại"),
    ("Trong lúc chờ sửa có máy để xài không?", "bao-hanh.md", "được mượn máy trong lúc chờ"),
]
