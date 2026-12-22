# Quiz: Rebase tương tác

Trả lời mà không mở lại bài.

1. Trong danh sách của `rebase -i`, commit nào ở trên cùng?
2. `squash` và `fixup` khác nhau ở điểm nào?
3. Danh sách có `pick A`, `pick B`, `pick C`. Sửa thế nào để gộp C vào A và giữ B?
4. Vì sao `git push` thường bị từ chối sau khi rebase một nhánh đã push?
5. `--force-with-lease` bảo vệ bạn khỏi điều gì? Khi nào nó không còn bảo vệ được?
6. Viết hai lệnh để sửa lỗi nhỏ thuộc về commit `abc1234` đã cũ.
7. Bạn vừa commit chung hai việc không liên quan (chưa push). Tách thế nào?
8. Có nên `rebase -i` trên `main` của nhóm để lịch sử đẹp hơn không?

<details><summary>Đáp án gợi ý</summary>

1. Commit cũ nhất.
2. `squash` ghép cả hai thông điệp; `fixup` bỏ thông điệp của commit bị gộp.
3. `pick A`, `fixup C`, `pick B`.
4. Lịch sử mới không chứa các commit cũ mà server đang có.
5. Không đè lên commit mới mà bạn chưa thấy. Mất tác dụng nếu vừa `fetch` mà không xem.
6. `git commit --fixup abc1234`, rồi `git rebase --autosquash abc1234~1` (hoặc lên `main`).
7. `git reset HEAD~1`, rồi `add` và `commit` từng phần.
8. Không: mọi người đang dùng các commit đó.

</details>
