title: Stream và xử lý lỗi
+ https://platform.claude.com/docs/en/api/handle-errors  # bắt lỗi theo loại, lỗi giữa stream (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận câu trả lời theo từng mẩu bằng `messages.stream`, và lấy lại message hoàn chỉnh.
2. Giải thích lỗi nào SDK tự thử lại, lỗi nào không, và đặt giới hạn bằng `max_retries`, `timeout`.
3. Viết chuỗi `except` từ hẹp tới rộng mà không nuốt lỗi của chính mình.
4. Xử lý lỗi xảy ra giữa một stream.

# Giải thích

Ở `013-call-model-api` bạn gọi `create` và đợi trọn câu. Câu dài thì người dùng nhìn màn hình trống. Và API là dịch vụ qua mạng: sẽ có lúc bận, chậm hoặc từ chối.

## Stream

**Stream** nghĩa là server gửi câu trả lời thành nhiều sự kiện nhỏ trên cùng một kết nối (chuẩn **SSE**, server-sent events). Bạn dùng `client.messages.stream(...)` trong khối `with`:

- `stream.text_stream` cho từng mẩu chữ;
- `stream.get_final_message()` cho message đầy đủ, có `usage` và `stop_reason`.

Stream không làm mô hình viết nhanh hơn, chỉ cho người dùng thấy sớm hơn. Câu trả lời rất dài cũng nên stream để khỏi đụng giới hạn thời gian của kết nối.

## Lỗi trước khi có câu trả lời

| Mã | Ý nghĩa | Thử lại? |
|---|---|---|
| 400 | request sai | không, sửa code |
| 401, 403 | khóa sai, không có quyền | không |
| 429 | quá giới hạn tốc độ hoặc chi tiêu | có, sau thời gian `retry-after` |
| 500, 529 | API lỗi hoặc quá tải | có |

SDK đã tự thử lại lỗi kết nối, timeout, 408, 409, 429 và 5xx, mặc định tối đa 2 lần, chờ lâu dần hoặc theo header `retry-after`. Vì vậy **đừng bọc thêm vòng thử lại của riêng bạn** nếu chưa tính: 3 lần của bạn nhân 3 lần của SDK là 9 request. Muốn đổi thì đặt `max_retries` và `timeout` khi tạo client.

## Lỗi giữa stream

Khi stream đã bắt đầu, server đã trả mã 200. Lỗi về sau tới dưới dạng một sự kiện `error`; SDK ném `APIStatusError` và **không tự thử lại**. Phải kiểm tra `error.type`, không kiểm tra mã HTTP.

Đứt kết nối giữa stream thì khác nữa: không có sự kiện nào, và lỗi là `httpx2.TransportError` từ thư viện HTTP bên dưới.

Các output dưới đây do server giả trong `fake_claude.py` tạo theo kịch bản (xem bài 013). Nó mô phỏng mã lỗi và stream, còn tốc độ thật và giới hạn thật thì không. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): stream

`client.py` giữ phần dùng chung:

@@code client.py

@@code stream_demo.py

@@out stream_demo.py

Vòng `for` chạy ngay khi mẩu đầu tới. `get_final_message` gọi sau vòng lặp, vẫn trong `with`, để lấy `stop_reason` và số token. Độ dài mỗi mẩu do server quyết định; code không được giả định một mẩu là một từ.

## Thử lại có giới hạn

@@code retry_demo.py

@@out retry_demo.py

Ca đầu: hai lỗi tạm thời rồi thành công, code của bạn không thấy gì. Ca hai: `max_retries=1` nghĩa là tổng cộng 2 lần gửi. Ca ba: 400 gửi đúng một lần. `request_id` là thứ cần gửi kèm khi hỏi hỗ trợ.

## Bắt lỗi từ hẹp tới rộng

@@code handle.py

@@out handle.py

Thứ tự có ý nghĩa: `APITimeoutError` là con của `APIConnectionError`, và `RateLimitError` là con của `APIStatusError`. Đặt lớp cha trước thì nhánh con không bao giờ chạy. Nhánh cuối `raise` lại các lỗi 4xx: che chúng đi thì không ai biết code sai.

## Cùng làm (We Do): thử lại một stream

```python
for attempt in range(1, attempts + 1):
    chunks = []
    try:
        stream_text(client, chunks.append, **request)
    except anthropic.____ as problem:
        if problem.type != "____" or attempt == ____:
            raise
    else:
        return "".join(chunks)
```

Gợi ý: `chunks` được tạo lại ở mỗi vòng. Nghĩ xem vì sao.

Đáp án: `APIStatusError`, `overloaded_error`, `attempts`. Phần dở của lần hỏng bị bỏ đi.

## Tự làm (You Do)

1. `is_retryable(status)`: trả `True` đúng với các mã SDK thử lại.
2. `stream_text(client, on_chunk, **request)`: gọi `on_chunk` cho mỗi mẩu, trả toàn bộ chữ.
3. `stream_with_retry(client, attempts, **request)`: thử lại khi stream lỗi `overloaded_error`, tối đa `attempts` lần, không để lại phần dở.

Lời giải:

@@code answers.py

Chúng được kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Thử lại lỗi 400.**

@@code misconception_retry_400.py

@@out misconception_retry_400.py

Ba request giống hệt nhau thì hỏng giống hệt nhau. Sửa: chỉ thử lại lỗi tạm thời, và để SDK làm.

**Nuốt mọi lỗi.**

@@code misconception_silent.py

@@out misconception_silent.py

Khóa sai mà người dùng chỉ thấy câu trả lời rỗng. Sửa: bắt đúng loại lỗi bạn xử lý được.

**Thử lại mà giữ phần đã in.**

@@code misconception_partial.py

@@out misconception_partial.py

Màn hình có hai câu dính nhau. Sửa: xóa phần dở trước khi gửi lại, hoặc chỉ hiển thị sau khi xong.

**Không bắt lỗi quá tải.**

@@code broken_overloaded.py

@@out broken_overloaded.py

Lớp lỗi cho 529 là `OverloadedError`, con của `InternalServerError` và `APIStatusError`.

# Tóm tắt

- `messages.stream` cho chữ sớm; `get_final_message` cho message đầy đủ.
- SDK tự thử lại lỗi tạm thời, tối đa 2 lần; chỉnh bằng `max_retries`, `timeout`.
- `except` từ hẹp tới rộng; lỗi của mình thì `raise`.
- Lỗi giữa stream không được thử lại tự động; nhớ bỏ phần dở.

Bài tiếp theo: `015-tokens-and-cost`, đếm token và tính tiền.
=====QUIZ
# Quiz: Stream và lỗi

Trả lời mà không mở lại bài.

1. Stream cải thiện điều gì, và không cải thiện điều gì?
2. Với `max_retries=2`, một request luôn nhận 529 được gửi mấy lần?
3. Vì sao đặt `except anthropic.APIStatusError` trước `except anthropic.RateLimitError` là sai?
4. Lỗi nào trong số 400, 429, 401, 529 đáng thử lại?
5. Một stream hỏng sau khi in nửa câu. SDK có thử lại không? Bạn làm gì?
6. Bạn tự viết vòng thử lại 3 lần, để SDK mặc định. Tối đa bao nhiêu request?
7. Tìm lỗi: `except Exception: return ""`.
8. Lỗi giữa stream được nhận diện bằng gì, khi mã HTTP đã là 200?

<details><summary>Đáp án gợi ý</summary>

1. Người dùng thấy chữ sớm hơn; mô hình không viết nhanh hơn.
2. 3 lần. Hay nhầm: 2.
3. `RateLimitError` là lớp con, nên nhánh của nó không bao giờ chạy.
4. 429 và 529.
5. Không. Bỏ phần dở và gửi lại, có giới hạn số lần.
6. 9.
7. Nuốt cả lỗi khóa sai và lỗi code; người gọi không phân biệt được với câu trả lời rỗng.
8. `error.type` của `APIStatusError`, ví dụ `overloaded_error`.

</details>
