# Quiz: Blob, tree, commit

Trả lời mà không mở lại bài.

1. Blob, tree và commit, mỗi loại chứa gì?
2. Tên file nằm ở loại đối tượng nào? Làm sao chứng minh?
3. Hai file khác tên nhưng cùng nội dung tạo ra mấy blob?
4. Sắp xếp các lệnh theo đúng thứ tự để có một commit: `commit-tree`, `update-ref`, `hash-object -w`, `write-tree`, `update-index`.
5. Bạn đổi thông điệp của commit cách đây 5 commit. Bao nhiêu commit đổi mã? Vì sao?
6. `git show` báo `menu.txt => drinks.txt`. Git lấy thông tin đó ở đâu?
7. Repo có 1000 file, commit chỉ sửa một file ở thư mục gốc. Có bao nhiêu blob và tree mới?
8. Vì sao vẫn tìm lại được commit cũ sau `git commit --amend`?

<details><summary>Đáp án gợi ý</summary>

1. Blob: nội dung file. Tree: danh sách quyền, loại, mã, tên. Commit: mã tree, commit cha, tác giả, thời gian, thông điệp.
2. Trong tree. Đổi tên file thì mã blob giữ nguyên, chỉ tree đổi.
3. Một.
4. `hash-object -w`, `update-index`, `write-tree`, `commit-tree`, `update-ref`.
5. 6 commit nếu tính cả commit đó: mỗi commit chứa mã của cha nên thay đổi lan tới commit mới nhất.
6. Nó đoán lúc hiển thị, bằng cách so nội dung giữa hai ảnh chụp. Sai thường gặp: nghĩ commit có ghi việc đổi tên.
7. Một blob và một tree gốc. Các thư mục con dùng lại tree cũ.
8. Amend tạo commit mới và dời nhánh. Đối tượng cũ vẫn nằm trong kho cho tới khi bị dọn.

</details>
