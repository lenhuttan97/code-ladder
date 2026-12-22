# Quiz: Tài khoản ngân hàng

Trả lời mà không mở lại bài.

1. Ba loại tài khoản khác nhau ở câu hỏi nào? Thiết kế đã tận dụng điều đó ra sao?
2. Vì sao chỉ một phương thức `#record` được thay đổi số dư?
3. `transfer` nạp trước rồi mới rút thì hỏng thế nào khi bên gửi thiếu tiền?
4. Vì sao từ chối `deposit(0.1)`? Muốn hỗ trợ xu lẻ thì lưu thế nào?
5. `account.history.push(...)` có làm hỏng lịch sử không? Vì sao?
6. Một test chỉ kiểm tra "chuyển quá số dư thì ném lỗi". Nó bỏ sót điều gì?
7. Thêm loại "tài khoản sinh viên: rút tối đa 500 mỗi lần". Viết phần khác biệt.
8. Lớp con ghi đè cả `canWithdraw` lẫn `withdraw`, đều cộng phí. Lỗi gì xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. "Có được rút số này không?" Lớp cha giữ quy trình, lớp con ghi đè `canWithdraw` hoặc `limit`.
2. Để số dư và lịch sử luôn khớp nhau.
3. Bên nhận đã có tiền mà bên gửi không bị trừ.
4. Số thập phân có sai số. Lưu bằng đơn vị nhỏ nhất (xu), dạng số nguyên.
5. Không: getter trả về bản sao.
6. Không kiểm tra số dư hai bên còn nguyên sau lỗi.
7. `canWithdraw(amount) { return amount <= 500 && super.canWithdraw(amount); }`
8. `withdraw` của cha gọi lại `canWithdraw` của con, nên phí bị cộng hai lần khi kiểm tra và từ chối nhầm.

</details>
