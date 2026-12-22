# Quiz: async/await

Trả lời mà không mở lại bài.

1. Vì sao một luồng duy nhất có thể chờ 100 lời gọi mạng cùng lúc?
2. Gọi `fetch()` (là `async def`) mà không `await` thì được gì? Việc tải có xảy ra không?
3. Ba việc mất 1, 2 và 3 giây. Tổng thời gian khi `await` lần lượt, và khi dùng `gather`?
4. `gather(a(), b())` với `b` xong trước. Kết quả của `b` nằm ở vị trí nào?
5. Khi một việc lỗi, `gather(return_exceptions=True)` và `TaskGroup` hành xử khác nhau thế nào?
6. Một coroutine gọi `time.sleep(5)`. Các coroutine khác ra sao trong 5 giây đó?
7. Tìm lỗi về hiệu năng:

   ```python
   results = []
   for url in urls:
       results.append(await fetch(url))
   ```

8. Chọn `asyncio`, thread hay process: (a) nén 50 video; (b) gọi 200 API bằng thư viện `async`; (c) gọi 10 API bằng thư viện chỉ có hàm thường.

<details><summary>Đáp án gợi ý</summary>

1. Phần lớn thời gian là chờ. Khi một việc `await`, event loop cho việc khác chạy.
2. Một đối tượng coroutine; không, kèm cảnh báo `never awaited`.
3. 6 giây; khoảng 3 giây.
4. Vị trí thứ hai: theo thứ tự truyền vào.
5. `gather` đợi hết và trả lỗi lẫn trong kết quả; `TaskGroup` hủy các việc còn lại rồi ném `ExceptionGroup`.
6. Đứng im, vì luồng duy nhất bị giữ.
7. Chạy lần lượt. `results = await asyncio.gather(*(fetch(url) for url in urls))`.
8. (a) process; (b) `asyncio`; (c) thread.

</details>
