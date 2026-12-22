# Quiz: Ref, HEAD và index

Trả lời mà không mở lại bài.

1. Trong một repo bình thường, file `.git/HEAD` chứa gì? Khi detached thì chứa gì?
2. Vì sao tạo nhánh trong repo 10 GB vẫn tức thì?
3. Đang ở nhánh `feature`, bạn commit. Những file nào trong `.git` đổi nội dung: `HEAD`, `refs/heads/feature`, `refs/heads/main`?
4. Điền nội dung ba bản sau `git reset HEAD~1` (mixed), biết commit trước là `A`, commit cuối là `B`, không có thay đổi khác.
5. Kiểu `reset` nào có thể làm mất việc chưa commit?
6. Đồng nghiệp nói: "Xóa nhánh đã merge sẽ mất các commit của nó." Sai ở đâu?
7. Bạn commit khi detached rồi `git switch main`. Viết hai lệnh để cứu commit đó.
8. Tag thường và tag có chú thích khác nhau thế nào trong kho đối tượng?

<details><summary>Đáp án gợi ý</summary>

1. `ref: refs/heads/<nhánh>`. Khi detached: thẳng mã của một commit.
2. Nhánh chỉ là một ref dài 41 byte. Không file nào được chép.
3. Chỉ `refs/heads/feature`. Sai thường gặp: nghĩ `HEAD` đổi; nó vẫn ghi tên nhánh.
4. HEAD = A, index = A, đĩa = B.
5. `--hard`, vì nó ghi đè file trên đĩa.
6. Nhánh chỉ trỏ tới commit cuối. Commit đã merge vẫn tới được từ nhánh kia.
7. `git reflog` để tìm mã, rồi `git branch rescue <mã>`.
8. Tag thường trỏ thẳng tới commit. Tag có chú thích là một đối tượng riêng chứa người tạo, ngày, thông điệp và trỏ tới commit.

</details>
