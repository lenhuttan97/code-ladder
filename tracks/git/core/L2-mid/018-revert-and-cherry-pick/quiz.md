# Quiz: Revert và cherry-pick

Trả lời mà không mở lại bài.

1. Vì sao `revert` an toàn trên nhánh chung còn `reset` thì không?
2. Lịch sử là A, B, C (C mới nhất). Sau `git revert B` có mấy commit? Thay đổi của C còn không?
3. Khi nào cần cherry-pick thay vì merge?
4. `-x` của cherry-pick thêm gì, và để làm gì?
5. `git revert <merge>` báo lỗi. Thiếu gì? Con số 1 nghĩa là gì?
6. Bạn đảo một merge, sửa nhánh, rồi gộp lại, nhưng code cũ không xuất hiện. Giải thích và nêu cách sửa.
7. Điền chỗ trống để chép các commit C và D (đứng sau B): `git cherry-pick ____`.
8. Chọn lệnh: (a) commit có lỗi nằm trên `main` từ hôm qua; (b) commit nháp vừa tạo, chưa push; (c) bản vá trên `main` cần có trong bản phát hành cũ.

<details><summary>Đáp án gợi ý</summary>

1. `revert` chỉ thêm commit; `reset` bỏ commit mà người khác đã có.
2. Bốn. Còn.
3. Khi chỉ cần một vài commit chứ không cần cả nhánh.
4. Dòng `(cherry picked from commit ...)`, để truy ngược về commit gốc.
5. `-m 1`: giữ phía cha thứ nhất, tức nhánh nhận merge.
6. Git coi các commit cũ là đã gộp; phần đảo là thay đổi đến sau. Đảo commit đảo trước khi gộp lại.
7. `B..D`.
8. (a) `revert`; (b) `reset` hoặc `rebase -i`; (c) `cherry-pick`.

</details>
