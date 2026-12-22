# Quiz: Vì sao cần hàng đợi

1. Không nhìn bài, giải thích hàng đợi giúp gì cho request đăng ký tài khoản.
2. Làm sao biết một việc nên làm ngay hay làm sau?
3. Ngoài việc cho người dùng khỏi chờ, hàng đợi còn giúp gì lúc cao điểm?
4. **Tính.** Hàng đang có 30 việc. Phút này thêm 50, sức làm 60 mỗi phút. Cuối phút còn bao nhiêu?
5. Mỗi phút 50 đơn đến mà chỉ làm được 40, ngày nào cũng vậy. Hàng đợi có giúp được không? Phải đổi điều gì?
6. **Tính.** Với lượng đến `20, 20, 80, 60, 20, 10, 10` và sức làm 60, hàng dài nhất là bao nhiêu?
7. **Tìm lỗi trong cách nghĩ.** "Gửi thư mất 2 giây. Dùng hàng đợi rồi, giờ gửi thư mất 0 giây."
8. **Tìm lỗi trong cách nghĩ.** Trang web hiện "Đã gửi thư cho bạn" ngay khi bỏ tin vào hàng đợi. Sai ở đâu, nên ghi gì?
9. Kể hai cái giá phải trả khi thêm hàng đợi vào hệ thống.

<details>
<summary>Đáp án gợi ý</summary>

1. Máy chủ chỉ làm phần cần trả lời ngay (lưu tài khoản), ghi việc gửi thư vào hàng đợi rồi trả lời. Thư hỏng cũng không làm hỏng đăng ký.
2. Hỏi: câu trả lời cho người dùng có phụ thuộc vào việc này không? Có thì làm ngay.
3. Giữ phần việc dư lại để làm dần, thay vì từ chối.
4. 30 + 50 − 60 = 20.
5. Không. Mỗi phút hàng dài thêm 10. Phải tăng sức làm (thêm người xử lý) hoặc giảm lượng đến.
6. 20, ở phút 3 (80 − 60). Phút 4 có 20 + 60 = 80 việc, làm 60, vẫn còn 20.
7. Thư vẫn mất 2 giây để gửi. Chỉ là người dùng không phải chờ 2 giây đó.
8. Thư chưa gửi, mới được ghi lại. Nên ghi "Chúng tôi đang gửi thư cho bạn". Sai thường gặp: coi vào hàng là đã xong.
9. Hai trong số: việc xong trễ hơn; thêm hệ thống phải chạy và theo dõi; lỗi xảy ra khi người dùng đã rời đi.

</details>
