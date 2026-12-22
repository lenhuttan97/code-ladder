# Quiz: Design pattern

Trả lời mà không mở lại bài.

1. Ghép vấn đề với pattern: ba cách tính lương; hoàn tác thao tác; báo cho nhiều nơi khi có đơn mới; thêm ghi log quanh một dịch vụ có sẵn.
2. `list.sort(Comparator.comparing(User::name))` dùng pattern nào?
3. Vì sao phương thức `Contact.parse(text)` tốt hơn việc để mỗi nơi tự `new Email(...)` hoặc `new Phone(...)`?
4. Vì sao `subscribe` nên trả về cách hủy đăng ký?
5. Hai test chạy riêng thì xanh, chạy chung thì đỏ. Nghi ngờ gì đầu tiên?
6. Interface một phương thức và lambda liên quan thế nào tới Strategy?
7. Decorator khác kế thừa ở điểm nào khi muốn vừa thử lại vừa ghi log?
8. Đồng nghiệp tạo `UserFactory` chỉ có dòng `return new User(name)`. Nhận xét?

<details><summary>Đáp án gợi ý</summary>

1. Strategy; Command; Observer; Decorator.
2. Strategy.
3. Luật chọn nằm một chỗ, người gọi không phải biết các class, và lỗi được báo thống nhất.
4. Không hủy được thì người nghe bị giữ mãi trong bộ nhớ và vẫn chạy.
5. Trạng thái dùng chung, như Singleton hay biến `static`.
6. Mỗi cách làm chỉ là một lambda, không cần class riêng.
7. Bọc chồng được: `new Logging(new Retrying(fetcher))`. Kế thừa phải tạo class cho từng tổ hợp.
8. Không giải quyết vấn đề nào; dùng constructor.

</details>
