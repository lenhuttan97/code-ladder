# Quiz: Coding agent và skill

Trả lời mà không mở lại bài.

1. File hướng dẫn và skill khác nhau về thời điểm được nạp thế nào?
2. Repo có cả `AGENTS.md` và `CLAUDE.md`. Mặc định Claude Code đọc file nào?
3. `description` của skill cần nói hai điều gì?
4. Agent báo "tất cả test đã qua". Bạn xem gì tiếp, theo thứ tự nào?
5. Diff sửa lỗi có dòng `-        self.assertEqual(total, 90)`. Kết luận gì?
6. Vì sao nên để test tái hiện lỗi **trước** khi sửa?
7. Bạn viết "không bao giờ xóa dữ liệu" vào `CLAUDE.md`. Đã an toàn chưa?
8. Skill không bao giờ được tự gọi, dù thư mục đúng chỗ. Nêu một nguyên nhân ở phần đầu file.

<details><summary>Đáp án gợi ý</summary>

1. File hướng dẫn: mỗi phiên. Skill: nội dung nạp khi được dùng.
2. `CLAUDE.md`. Muốn đọc cả hai thì import hoặc đổi cài đặt. Sai hay gặp: cả hai luôn được đọc.
3. Làm gì và khi nào dùng.
4. Diff của test, rồi diff của code, rồi phạm vi file và thư viện mới.
5. Một assert cũ bị bỏ hoặc sửa: phải giải thích được vì sao, mặc định là không nhận.
6. Để biết test thật sự kiểm đúng lỗi; test chưa bao giờ đỏ thì không chứng minh gì.
7. Chưa: đó là ngữ cảnh. Dùng quyền hoặc hook.
8. `---` không ở dòng 1, YAML hỏng, hoặc `description` thiếu hay mơ hồ.

</details>
