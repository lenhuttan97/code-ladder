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
