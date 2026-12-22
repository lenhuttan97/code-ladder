# Quiz: Repo lớn

Trả lời mà không mở lại bài.

1. Clone chậm vì lịch sử có nhiều phiên bản ảnh cũ. Chọn công cụ nào cho máy lập trình viên, công cụ nào cho CI?
2. Sparse checkout giảm thứ gì: dữ liệu tải về, hay file hiện ra trong thư mục?
3. Repo cha lưu gì về một submodule?
4. Clone xong, thư mục `libs/ui` rỗng. Vì sao, sửa thế nào?
5. Vì sao 10 phiên bản của một file văn bản 1 MB nhẹ hơn nhiều so với 10 phiên bản của một video 1 MB?
6. File `design.psd` do LFS quản lý. Trong Git thật ra có gì?
7. `git rm video.mp4` rồi commit. `.git` có nhỏ lại không?
8. Đồng nghiệp báo "commit không tồn tại" khi cập nhật submodule. Nguyên nhân?
9. Nêu một lợi ích và một cái giá của monorepo.

<details><summary>Đáp án gợi ý</summary>

1. Partial clone (`--filter=blob:none`); shallow (`--depth 1`).
2. File hiện ra. Muốn giảm cả tải về thì kết hợp với partial clone.
3. Đường dẫn, địa chỉ và mã của đúng một commit.
4. Clone thường không lấy submodule. `git submodule update --init`.
5. Các phiên bản văn bản gần giống nhau nên nén được phần chung; video thì gần như lưu trọn.
6. File con trỏ có mã băm và kích thước.
7. Không, lịch sử vẫn giữ.
8. Có người commit trong submodule nhưng chưa push repo con.
9. Lợi: đổi thư viện và nơi dùng trong một commit. Giá: cần công cụ để chỉ build và test phần bị ảnh hưởng.

</details>
