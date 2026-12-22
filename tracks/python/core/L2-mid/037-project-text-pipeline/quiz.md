# Quiz: Dây chuyền generator

Trả lời mà không mở lại bài.

1. Trong dây chuyền `read → parse → summarise`, trạm nào quyết định khi nào một dòng được đọc?
2. Vì sao bộ nhớ gần như không đổi khi file lớn gấp 100 lần? Cấu trúc nào vẫn có thể lớn lên?
3. Nêu ba cách xử lý dòng hỏng và nhược điểm của từng cách.
4. Đoạn sau báo `ValueError: I/O operation on closed file`. Vì sao?

   ```python
   with open(path) as file:
       rows = (parse(line) for line in file)
   print(sum(1 for _ in rows))
   ```

5. Thêm `sorted(...)` vào giữa dây chuyền ảnh hưởng gì tới bộ nhớ?
6. Làm sao kiểm tra bằng test rằng một trạm là lười?
7. Muốn đọc thêm file nén, vì sao chỉ cần viết trạm đọc mới?
8. Báo cáo ghi "0 lỗi" cho một file mà mọi dòng đều sai dạng. Con số nào trong `Report` giúp phát hiện?

<details><summary>Đáp án gợi ý</summary>

1. Trạm cuối: nó hỏi thì các trạm trước mới chạy.
2. Mỗi lúc chỉ có một dòng trong bộ nhớ. `Counter` vẫn lớn theo số khóa khác nhau, ví dụ số đường dẫn.
3. Dừng: mất báo cáo vì một dòng. Bỏ qua im lặng: số liệu sai mà không biết. Bỏ qua và đếm: phải nhớ đọc con số đó.
4. Generator chỉ đọc khi được hỏi, lúc đó file đã đóng.
5. `sorted` phải giữ mọi phần tử, nên bộ nhớ tăng theo file.
6. Cho nguồn dữ liệu ném lỗi nếu bị đọc quá phần cần thiết, rồi chỉ lấy một phần tử.
7. Các trạm sau chỉ cần một iterable các dòng, không quan tâm dòng đến từ đâu.
8. `skipped` lớn trong khi `total` bằng 0.

</details>
