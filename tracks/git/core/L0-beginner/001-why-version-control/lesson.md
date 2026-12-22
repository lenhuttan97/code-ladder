---
title: "Vì sao cần Git"
track: git/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://git-scm.com/about  # Git là hệ thống quản lý phiên bản, làm việc trên máy của mình
  - https://git-scm.com/docs/gitglossary  # định nghĩa commit, repository
  - https://docs.github.com/en/get-started/start-your-journey/about-github-and-git  # phân biệt Git và GitHub
  - https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control  # chỉ đọc để kiểm chứng (CC BY-NC-SA)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Kể ba rắc rối khi giữ nhiều bản của một file bằng cách đổi tên.
- Giải thích commit là gì và một commit ghi lại những thông tin nào.
- Phân biệt Git và GitHub, cho ví dụ việc nào làm được khi không có mạng.
- Chọn được lúc nào nên lưu một commit.

# Giải thích

Đây là bài đầu của track, không cần biết lập trình trước.

## 1. Rắc rối khi lưu bằng cách đổi tên

Bạn viết một bài luận và không dám sửa thẳng vào bản cũ, nên thư mục dần thành thế này:

```text
bai-luan.docx
bai-luan-sua.docx
bai-luan-cuoi.docx
bai-luan-cuoi-that.docx
bai-luan-cuoi-that-co-Minh-sua.docx
```

Có ba câu hỏi mà các tên file này không trả lời được:

1. **Bản nào mới nhất?** Tên ghi "cuối" không có nghĩa là cuối.
2. **Hai bản khác nhau chỗ nào, và vì sao lại sửa?** Phải mở cả hai ra dò.
3. **Minh sửa trên bản nào?** Nếu Minh sửa bản cũ thì ghép lại rất mệt.

Code còn khó hơn bài luận: một chương trình có hàng chục file, và sửa một chỗ có thể làm hỏng chỗ khác. Khi hỏng, bạn cần quay về đúng lúc nó còn chạy.

## 2. Commit: một ảnh chụp có ghi chú

**Git** là chương trình ghi lại lịch sử của một thư mục. Thư mục được Git theo dõi gọi là **repository**, nói tắt là **repo**.

Mỗi lần bạn thấy đáng lưu, bạn tạo một **commit**. Có thể hiểu commit là một ảnh chụp các file bạn đang theo dõi, kèm theo:

- ai chụp, lúc nào,
- một dòng ghi chú bạn viết, ví dụ "Thêm phần kết luận",
- commit đứng ngay trước nó.

Vì commit nào cũng biết commit trước mình, chúng nối thành một chuỗi: đó là **lịch sử**. Tên file giữ nguyên, thư mục không đầy thêm, mà bản nào cũng xem lại được.

Git không tự chụp. Bạn quyết định lúc nào chụp, giống như lưu lại trước khi vào màn khó trong trò chơi.

## 3. Git và GitHub

| | Git | GitHub |
|---|---|---|
| Là gì | Chương trình cài trên máy bạn | Trang web giữ repo trên mạng |
| Làm gì | Tạo commit, xem lịch sử, quay lại | Lưu bản sao, chia sẻ, bàn bạc về code |
| Cần mạng? | Không | Có |
| Thay thế được? | Hầu hết dự án dùng Git | Có GitLab, Bitbucket và nơi khác |

Bạn dùng Git mà không cần tài khoản GitHub. Lịch sử nằm đầy đủ trên máy bạn, và bài 005 mới đưa nó lên GitHub.

# Ví dụ

Bài này không có lệnh nào. Mỗi ví dụ là một tình huống để suy nghĩ.

## Ví dụ mẫu (I Do): năm file thành một lịch sử

Tôi chuyển năm file bài luận ở trên sang cách nghĩ của Git. Chỉ còn một file `bai-luan.docx`, và lịch sử:

| Commit | Ai | Ghi chú |
|---|---|---|
| 1 | Lan | Viết bản nháp đầu |
| 2 | Lan | Sửa phần mở bài cho ngắn |
| 3 | Lan | Thêm phần kết luận |
| 4 | Lan | Đổi ví dụ ở đoạn 2 |
| 5 | Minh | Sửa lỗi chính tả |

Hỏi lại ba câu cũ:

- *Bản nào mới nhất?* Commit 5, vì không có commit nào đứng sau nó.
- *Khác nhau chỗ nào, vì sao?* Ghi chú cho biết lý do. Git so được hai commit để chỉ ra từng dòng khác nhau (với file chữ thường như code; file Word thì Git không so từng dòng được).
- *Minh sửa trên bản nào?* Trên commit 4, vì commit 5 nối vào commit 4.

Tôi viết ghi chú nói **đổi gì**, không viết "sửa" hay "cuối". Hai chữ đó đưa ta về đúng rắc rối ban đầu.

## Cùng làm (We Do): lúc nào nên commit?

Bạn làm một trang web nhỏ trong buổi chiều. Điền "nên" hoặc "chưa nên" và lý do:

1. 14:00, trang chủ hiện đúng. → ____, vì ____
2. 14:20, đang sửa dở menu, trang bị vỡ. → ____, vì ____
3. 14:50, menu xong, bấm được. → ____, vì ____
4. 15:00, sắp thử đổi toàn bộ màu sắc. Từ 14:50 chưa sửa gì thêm. → ____, vì ____

Gợi ý: nếu phải quay lại, bạn muốn quay về lúc nào?

Đáp án:

1. Nên: đây là một mốc chạy được.
2. Chưa nên: quay về đây cũng chỉ gặp trang vỡ.
3. Nên: xong một việc trọn vẹn, ghi chú viết được một câu.
4. Không cần commit thêm: commit lúc 14:50 đã là chỗ quay về. Commit ghi thay đổi, mà chưa có thay đổi nào.

## Tự làm (You Do)

1. Mở một thư mục bài tập của bạn, tìm các file kiểu `ban-2`, `final`, `copy`. Viết lại chúng thành một bảng lịch sử như ví dụ mẫu.
2. Việc nào cần mạng, việc nào không: (a) tạo commit, (b) xem lịch sử trên máy, (c) gửi code lên GitHub, (d) quay lại bản hôm qua?
3. Sửa các ghi chú commit này cho người khác hiểu được: "sửa", "xong", "asdf". Tự nghĩ ra nội dung thay đổi hợp lý.
4. Bạn của bạn nói "tôi chưa có tài khoản GitHub nên chưa học Git được". Trả lời trong hai câu.

Đáp án câu 2 và 4 ở câu 5 và 6 của `quiz.md`. Câu 1 và 3 đạt khi người khác đọc mà biết đã đổi gì, không cần hỏi bạn.

# Lỗi hay gặp

1. **"Git và GitHub là một."** Vì hai tên giống nhau và thường xuất hiện cùng nhau. Nghĩ đúng: Git là chương trình trên máy, GitHub là một trang web dùng Git.
2. **"Cài Git rồi thì file tự được lưu lại."** Git không giống Google Docs. Nghĩ đúng: phần nào chưa commit thì lịch sử không có, xóa nhầm có thể mất luôn.
3. **"Có Git là có bản sao dự phòng."** Repo chỉ nằm trên máy bạn; hỏng ổ cứng là mất cả lịch sử. Nghĩ đúng: đẩy repo lên một nơi khác (bài 005).
4. **"Cuối ngày commit một lần cho gọn."** Mười việc trong một commit thì không quay lại riêng từng việc được. Nghĩ đúng: xong một việc nhỏ thì commit.

# Tóm tắt

- Đổi tên file để lưu bản cũ không cho biết bản nào mới, khác gì, vì sao.
- Repo là thư mục được Git theo dõi; commit là ảnh chụp kèm người, giờ, ghi chú và commit trước nó.
- Bạn chọn lúc commit: khi xong một việc nhỏ và mọi thứ còn chạy.
- Git chạy trên máy, không cần mạng; GitHub là nơi đặt repo trên mạng.

Bài tiếp theo: `002-install-and-first-commit` — cài Git và tự tạo commit đầu tiên.
