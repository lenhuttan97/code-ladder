# Quiz: Endpoint bất đồng bộ

Trả lời mà không mở lại bài.

1. FastAPI chạy endpoint `def` và `async def` ở đâu?
2. Chọn `def` hay `async def`: (a) `requests.get`; (b) `await client.get`; (c) SQLAlchemy đồng bộ; (d) trả về một hằng số.
3. Endpoint `async def` gọi `time.sleep(1)`. 10 người vào cùng lúc thì người cuối chờ bao lâu?
4. Vì sao test với một request không phát hiện được lỗi ở câu 3?
5. Bạn đang ở trong `async def` và phải gọi một thư viện chặn. Viết thế nào?
6. Vì sao phải đặt giới hạn thời gian cho lời gọi ra ngoài, kể cả trong endpoint `def`?
7. `BackgroundTasks` hợp với việc nào: ghi thống kê lượt xem, hay trừ tiền?
8. Nén ảnh mất 5 giây CPU. Đặt trong `async def` hay `def` có giải quyết được không?

<details><summary>Đáp án gợi ý</summary>

1. `def` trong nhóm luồng; `async def` trên vòng lặp sự kiện.
2. (a) `def`; (b) `async def`; (c) `def`; (d) cách nào cũng được.
3. Khoảng 10 giây.
4. Không có ai khác để bị chặn.
5. `await asyncio.to_thread(ham, tham_so)`.
6. Luồng có hạn; dịch vụ treo sẽ chiếm hết chúng.
7. Ghi thống kê. Trừ tiền không được phép mất.
8. Không hẳn: `def` không chặn vòng lặp nhưng vẫn tranh CPU với mọi request. Đưa sang tiến trình khác qua hàng đợi.

</details>
