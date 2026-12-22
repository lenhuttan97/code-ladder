# Quiz: Reset và reflog

Trả lời mà không mở lại bài.

1. Điền vào bảng: sau `--soft`, `--mixed`, `--hard`, thay đổi của commit bị lùi nằm ở đâu?
2. Muốn gộp ba commit cuối thành một, dùng kiểu reset nào?
3. Bạn vừa `git reset --hard HEAD~3` nhầm. Viết lệnh quay lại.
4. Reflog có được đẩy lên GitHub không? Đồng nghiệp có dùng nó để cứu commit của bạn được không?
5. Sửa file cả buổi, chưa `add`, rồi `git reset --hard`. Cứu được không?
6. Commit nhầm lên `main`, chưa push. Nêu các bước chuyển nó sang nhánh mới.
7. `ORIG_HEAD` dùng để làm gì?
8. Vì sao nên tạo nhánh ở commit tìm thấy trong reflog thay vì chỉ `git switch --detach` tới nó?

<details><summary>Đáp án gợi ý</summary>

1. Soft: trong staging. Mixed: trong thư mục, chưa `add`. Hard: không còn ở đâu, chỉ còn trong commit cũ.
2. `--soft HEAD~3` rồi `git commit`.
3. `git reset --hard HEAD@{1}`, sau khi xem `git reflog`.
4. Không, và không: nó chỉ ở máy bạn.
5. Không bằng Git. Có thể trình soạn thảo còn lịch sử riêng.
6. `git branch feature`; `git reset --hard HEAD~1`; `git switch feature`.
7. Vị trí trước lần `reset`, `merge` hoặc `rebase` gần nhất, để quay lại.
8. Không có nhánh giữ thì commit lại thành mồ côi và cuối cùng bị dọn.

</details>
