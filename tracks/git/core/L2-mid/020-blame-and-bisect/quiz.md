# Quiz: Blame và bisect

Trả lời mà không mở lại bài.

1. Chọn lệnh: (a) dòng 40 này ai viết và vì sao; (b) hàm `sendMail` biến mất từ lúc nào; (c) trang chủ chậm hẳn so với bản tháng trước.
2. Có 200 commit giữa bản tốt và bản hỏng. Cần thử khoảng mấy lần?
3. `git bisect run` hiểu kết quả của script dựa vào đâu? Mã 125 nghĩa là gì?
4. Vì sao thêm `-w` khi `blame`?
5. Đang bisect mà muốn dừng và về nhánh cũ. Dùng lệnh gì?
6. Vì sao nên đặt script kiểm tra ở ngoài repo?
7. `blame` chỉ ra commit "Format code". Làm gì tiếp theo?
8. Commit nhỏ và luôn chạy được giúp gì cho bisect?

<details><summary>Đáp án gợi ý</summary>

1. (a) `git blame` rồi `git show`; (b) `git log -S'sendMail'`; (c) `git bisect`.
2. Khoảng 8 (2⁸ = 256).
3. Mã thoát: 0 là tốt, khác 0 là hỏng; 125 là không thử được, bỏ qua.
4. Để bỏ qua commit chỉ đổi khoảng trắng.
5. `git bisect reset`.
6. Khi chuyển về commit cũ, file trong repo thay đổi hoặc biến mất.
7. Thử `-w`, hoặc `blame` tại commit cha: `git blame <id>~1 -- file`.
8. Không phải bỏ qua commit nào, và commit tìm được đủ nhỏ để thấy ngay nguyên nhân.

</details>
