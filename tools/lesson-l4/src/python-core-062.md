title: "Case study: thread, process hay async cho ba bài toán"
+ https://docs.python.org/3/library/concurrent.futures.html
+ https://docs.python.org/3/library/asyncio-dev.html  # running blocking code

# Mục tiêu

Sau bài này, người học làm được:

1. Phân loại công việc: tính bằng Python, tính trong thư viện C, hay chờ.
2. Đo bốn cách chạy trên cùng một công việc và đọc kết quả.
3. Chọn cách chạy và nêu lý do bằng số đo.
4. Nhận ra khi nào song song làm chậm hơn.

# Giải thích

Ba bài trước dạy từng công cụ: `asyncio` (049), `threading` (054), `multiprocessing` (055). Bài 061 giải thích giới hạn của chúng. Giờ là lúc chọn.

## Hỏi một câu: chương trình đang bận hay đang chờ?

| Loại việc | Ví dụ | Bị giới hạn bởi |
|---|---|---|
| Tính bằng Python thuần | chấm điểm văn bản, phân tích log | GIL |
| Tính trong thư viện C có nhả GIL | băm, nén, NumPy | số nhân CPU |
| Chờ | gọi API, truy vấn cơ sở dữ liệu | bên kia trả lời lâu |

## Mỗi cách có cái giá riêng

- **Thread**: rẻ, dùng chung dữ liệu, phải khóa. Không tăng tốc Python thuần trên bản có GIL.
- **Process**: mỗi tiến trình có GIL riêng nên dùng được nhiều nhân. Khởi động chậm, dữ liệu phải đóng gói gửi qua lại.
- **Async**: một thread phục vụ hàng nghìn việc chờ. Mọi thư viện trên đường đi phải hỗ trợ `await`, và một đoạn tính lâu làm dừng tất cả.

# Ví dụ

## Ví dụ mẫu (I Do): ba công việc, bốn cách chạy

@@code workloads.py

@@code measure.py

Một lần đo (Python 3.14.4 bản thường, 16 nhân, máy đang chạy việc khác, 2026-12-22):

```
score_text  one_by_one 3.01 s, threads 2.72 s, processes 0.79 s
hash_file   one_by_one 0.44 s, threads 0.23 s, processes 0.28 s
call_api    one_by_one 0.80 s, threads 0.20 s, processes 0.22 s, event_loop 0.10 s
```

Đọc từng dòng:

1. **`score_text`**: thread gần như không giúp gì, GIL cho từng thread chạy lần lượt. Bốn tiến trình nhanh gấp gần 4. Chọn **process**.
2. **`hash_file`**: `hashlib` nhả GIL khi băm khối lớn, nên thread đã nhanh gấp đôi. Process không hơn, vì tốn công khởi động. Chọn **thread**.
3. **`call_api`**: 8 việc, mỗi việc chờ 0,1 giây. Bốn thread làm trong hai lượt. Async chờ cả 8 cùng lúc. Với 8 việc, thread đơn giản hơn và đủ nhanh. Với 5000 việc, chọn **async**.

Chạy ba lần, con số lệch nhau tới 30%. Thứ tự hơn kém thì không đổi. Hãy kết luận từ thứ tự và tỷ lệ lớn, đừng từ vài phần trăm.

## Cùng làm (We Do): dịch vụ tạo ảnh thu nhỏ

Mỗi yêu cầu: tải ảnh từ kho (chờ 200 ms), thu nhỏ (tính 300 ms trong thư viện C có nhả GIL), ghi lại (chờ 50 ms). Máy có 4 nhân, 20 yêu cầu cùng lúc.

```
Tổng thời gian chờ mỗi yêu cầu:   ____ ms
Tổng thời gian tính mỗi yêu cầu:  ____ ms
Giới hạn trên của máy:            4 nhân ÷ 0,3 s = ____ ảnh mỗi giây
Cách chạy đầu tiên nên thử:       ____   vì ____
```

Đáp án: 250; 300; khoảng 13 ảnh mỗi giây; thread pool, vì phần chờ lẫn phần tính đều nhả GIL. Dù chọn cách nào, 13 ảnh mỗi giây vẫn là trần. Muốn hơn phải thêm nhân hoặc giảm việc. Phép chia này mất mười giây và tránh được một tuần viết lại bằng async.

## Tự làm (You Do)

1. Viết `choose(...)` gợi ý cách chạy từ thời gian tính, thời gian chờ và số việc. So với bảng ở trên.
2. Đổi `JOBS` thành 200 cho `call_api`. Dự đoán ba con số trước khi đo.
3. Chạy `measure.py` bằng `python3.14t` (bài 061). Dòng nào đổi nhiều nhất?

Lời giải bài 1:

@@code you_do.py

@@out you_do.py

Bài 3: `score_text` với thread, vì không còn GIL chặn. Bản free-threaded làm lựa chọn "process cho Python thuần" bớt cần thiết.

# Lỗi hay gặp

## 1. Gọi hàm chặn trong async

@@code misconception_blocking.py

@@out misconception_blocking.py

Vì sao: `time.sleep`, `requests.get` hay một vòng lặp tính toán không trả quyền cho event loop, nên mọi người dùng khác cùng đứng chờ. Sửa: dùng thư viện async, hoặc đẩy sang thread bằng `asyncio.to_thread`. Việc tính Python thuần lâu thì đẩy sang process pool.

## 2. Gửi việc quá nhỏ cho process pool

@@code misconception_small_jobs.py

@@out misconception_small_jobs.py

Vì sao: mỗi lần nhân hai tốn vài chục nano giây, còn đóng gói và gửi đi tốn hàng chục micro giây. Sửa: gộp việc bằng `chunksize`, hoặc để nguyên vòng lặp.

## 3. Mở số thread bằng số việc

1000 thread cùng gọi một API thì API chặn bạn, hoặc cơ sở dữ liệu hết kết nối. Sửa: giới hạn bằng `max_workers`, hoặc `asyncio.Semaphore`.

## 4. Song song hóa trước khi tối ưu

Bốn tiến trình cho nhanh nhất gấp 4. Đổi một `list` thành `set` có thể cho gấp 100. Sửa: đo và sửa thuật toán trước (bài 064).

# Tóm tắt

- Đang chờ: thread cho vài chục việc, async cho hàng nghìn.
- Đang tính bằng Python thuần: process (hoặc bản free-threaded).
- Đang tính trong thư viện C nhả GIL: thread.
- Việc nhỏ thì để nguyên.
- Tính trần của máy trước khi viết code.

Bài tiếp theo: `063-profiling-tools`, làm sao biết chương trình đang bận ở đâu.
=====QUIZ
# Quiz: Thread, process hay async

Trả lời mà không mở lại bài.

1. Câu hỏi đầu tiên cần trả lời trước khi chọn cách chạy song song là gì?
2. Phân tích 100 file log bằng Python thuần, mỗi file 2 giây, máy 8 nhân. Chọn gì? Thời gian tốt nhất khoảng bao nhiêu?
3. Vì sao thread tăng tốc được `hashlib` mà không tăng tốc được vòng lặp Python?
4. Theo dõi 5000 kết nối, phần lớn thời gian im lặng. Chọn gì, vì sao không dùng 5000 thread?
5. Endpoint async gọi `time.sleep(2)`. Điều gì xảy ra với những người dùng khác? Nêu một cách sửa.
6. Process pool chậm hơn vòng lặp thường. Nêu lý do và cách sửa.
7. Máy 4 nhân, mỗi yêu cầu cần 0,5 giây CPU. Có cách viết code nào phục vụ được 20 yêu cầu mỗi giây không?
8. Hai lần đo cho 0,21 s và 0,23 s. Kết luận được cách nào nhanh hơn chưa?

<details><summary>Đáp án gợi ý</summary>

1. Chương trình đang bận tính hay đang chờ? Nếu tính thì bằng Python thuần hay trong thư viện C?
2. Process pool 8 tiến trình; khoảng 200 ÷ 8 = 25 giây cộng phí khởi động.
3. `hashlib` nhả GIL khi băm khối lớn. Vòng lặp Python phải giữ GIL để chạy.
4. Async. Mỗi thread tốn bộ nhớ và chi phí chuyển đổi, trong khi hầu hết chỉ ngồi chờ.
5. Mọi người cùng đứng 2 giây vì event loop bị chặn. Dùng `await asyncio.sleep`, thư viện async, hoặc `asyncio.to_thread`.
6. Việc quá nhỏ so với phí đóng gói và gửi dữ liệu. Tăng `chunksize`, gộp việc, hoặc bỏ pool.
7. Không. Trần là 4 ÷ 0,5 = 8 yêu cầu mỗi giây. Phải giảm CPU mỗi yêu cầu hoặc thêm máy.
8. Chưa. Chênh lệch nằm trong mức nhiễu; đo nhiều lần rồi so.

</details>
