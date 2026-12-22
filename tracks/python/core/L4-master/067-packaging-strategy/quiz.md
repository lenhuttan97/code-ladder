# Quiz: Chiến lược đóng gói

Trả lời mà không mở lại bài.

1. `httpx>=0.27` và `httpx==0.29.0` thuộc về hai file khác nhau. File nào, và mỗi file trả lời câu hỏi gì?
2. `pyproject.toml` không đổi, nhưng hôm nay cài ra phiên bản khác hôm qua. Giải thích.
3. Bộ giải chọn `web 1.0` dù đã có `web 2.0`. Nêu một lý do hợp lệ.
4. Vì sao thư viện không nên ghim chính xác phụ thuộc?
5. Vì sao `pip freeze` không thay được file khóa?
6. Đội dùng Poetry ổn định, có người muốn chuyển sang uv vì "nhanh hơn". Bạn hỏi gì trước tiên?
7. `pylock.toml` giải quyết vấn đề gì?
8. File khóa giữ mọi thứ ổn định suốt hai năm. Rủi ro là gì?

<details><summary>Đáp án gợi ý</summary>

1. `pyproject.toml`: chấp nhận phiên bản nào. File khóa: lần cài này dùng đúng phiên bản nào.
2. Có phiên bản mới của một gói, có thể là gói gián tiếp, nằm trong khoảng cho phép; và không có file khóa.
3. `web 2.0` cần một phiên bản của gói khác mà phần còn lại không chấp nhận.
4. Hai thư viện ghim khác nhau cùng một gói thì không cài chung được.
5. Nó chụp môi trường hiện tại, gồm cả gói thừa, không có mã băm, không phân biệt trực tiếp với gián tiếp.
6. Vấn đề nào đang đo được: thời gian build, lỗi khác máy? Rồi thử ở một dịch vụ.
7. Định dạng khóa chung giữa các công cụ, nên bớt phụ thuộc vào một công cụ.
8. Lỗ hổng bảo mật không được vá, và lần nâng cấp dồn lại sẽ rất lớn.

</details>
