# Quiz: Packfile và hiệu năng

Trả lời mà không mở lại bài.

1. Đối tượng rời khác đối tượng trong packfile thế nào?
2. File 100 KB được sửa 50 lần, mỗi lần một dòng. Vì sao pack có thể nhỏ hơn 100 KB?
3. Git lưu nguyên bản mới hay bản cũ? Lý do?
4. "Git lưu diff giữa các commit." Phần nào đúng, phần nào sai?
5. Bạn `git rm` một video 2 GB rồi chạy `git gc`. Repo không nhỏ lại. Vì sao?
6. So sánh `--depth 1` với `--filter=blob:none`: mỗi cái hợp với việc gì?
7. `git status` chậm trên thư mục có rất nhiều file. Vì sao `gc` không giúp được?
8. Vì sao delta hoạt động kém với file `.zip` hoặc `.mp4`?

<details><summary>Đáp án gợi ý</summary>

1. Rời: mỗi đối tượng một file nén riêng. Pack: nhiều đối tượng trong một file, cái giống nhau lưu bằng delta, có index để tìm.
2. Một bản được lưu nguyên và nén, các bản khác chỉ là vài byte chênh lệch.
3. Thường là bản mới, vì nó hay được đọc nhất nên cần đọc nhanh.
4. Sai về mô hình: commit trỏ tới ảnh chụp đầy đủ. Đúng một phần ở tầng lưu trữ: pack dùng delta giữa các đối tượng giống nhau, không nhất thiết giữa hai commit liền kề.
5. Commit cũ vẫn trỏ tới blob, nên nó còn được dùng. Phải viết lại lịch sử.
6. `--depth 1`: CI dùng một lần. `--filter=blob:none`: làm việc hằng ngày, vẫn cần lịch sử.
7. Thời gian nằm ở việc quét file trên đĩa, không phải đọc đối tượng.
8. Dữ liệu đã nén: đổi nhỏ ở nguồn làm đổi phần lớn byte, nên không tìm được đoạn chung.

</details>
