# Quiz: fetch

1. Vì sao có hai lần `await` khi gọi API?
2. Server trả 500. `fetch` có ném lỗi không? Phát hiện bằng gì?
3. Kể ba tình huống `fetch` ném lỗi.
4. Viết lời gọi có timeout 3 giây.
5. `Promise.all` và `Promise.allSettled` khác nhau thế nào khi có một lỗi?
6. Gửi JSON cần ba thứ gì trong tùy chọn của `fetch`?
7. **Đoán.** Ba API mất 100, 200, 300 ms. Gọi nối tiếp và gọi cùng lúc mất khoảng bao lâu?
8. **Tìm lỗi.** `Unexpected token '<'` khi `response.json()`. Server đã trả gì?
9. **Tìm lỗi.** `Body has already been read`. Vì sao?
10. Lỗi nào nên thử lại: 404, 503, quá giờ, 400?

<details>
<summary>Đáp án gợi ý</summary>

1. Lần đầu có trạng thái và header; lần hai đọc hết nội dung.
2. Không. `response.ok` hoặc `response.status`.
3. Mất mạng, sai địa chỉ, bị hủy hoặc quá giờ.
4. `fetch(url, { signal: AbortSignal.timeout(3000) })`.
5. `all` ném ngay lỗi đầu tiên; `allSettled` chờ hết và báo từng kết quả.
6. `method`, header `Content-Type: application/json`, `body` là `JSON.stringify(...)`.
7. 600 ms; 300 ms.
8. Một trang HTML, thường là trang lỗi. Kiểm tra `ok` trước.
9. Nội dung chỉ đọc được một lần.
10. 503 và quá giờ (với thao tác idempotent).

</details>
