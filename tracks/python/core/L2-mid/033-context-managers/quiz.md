# Quiz: Context manager

Trả lời mà không mở lại bài.

1. Đoạn sau có thể để file mở mãi. Khi nào? Viết lại cho đúng.

   ```python
   file = open("a.txt")
   data = parse(file.read())
   file.close()
   ```

2. Thứ tự chạy của `__enter__`, khối lệnh, `__exit__` khi khối có lỗi là gì? Lỗi đi đâu sau đó?
3. Giá trị sau `as` đến từ đâu?
4. Trong `@contextmanager`, lỗi của khối `with` xuất hiện ở dòng nào của generator?
5. Viết context manager `banner(text)` in `text` trước khối, và in `end` sau khối dù có lỗi.
6. `__exit__` trả về `True` thì sao? Vì sao làm vậy mặc định là nguy hiểm?
7. Vì sao `transaction` không chỉ dùng `finally` được?
8. `with A() as a, B() as b:` thì cái nào được đóng trước?

<details><summary>Đáp án gợi ý</summary>

1. Khi `parse` ném lỗi, `close` không chạy. `with open("a.txt") as file: data = parse(file.read())`.
2. `__enter__`, khối lệnh tới chỗ lỗi, `__exit__`. Lỗi được ném tiếp ra ngoài trừ khi `__exit__` trả về giá trị đúng.
3. Từ giá trị trả về của `__enter__`, hoặc giá trị sau `yield`. Không phải lúc nào cũng là chính đối tượng.
4. Ở dòng `yield`.
5. `print(text)`; `try: yield`; `finally: print("end")`, có `@contextmanager`.
6. Lỗi bị nuốt, chương trình chạy tiếp như không có gì, kể cả với lỗi không ngờ tới.
7. Thành công thì phải `COMMIT`, lỗi thì phải `ROLLBACK`: hai việc khác nhau.
8. `B`, cái mở sau được đóng trước.

</details>
