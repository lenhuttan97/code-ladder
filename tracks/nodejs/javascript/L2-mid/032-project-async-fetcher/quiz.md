# Quiz: Tải nhiều nguồn

Trả lời mà không mở lại bài.

1. Vì sao `results[index] = value` đúng còn `results.push(value)` sai trong trường hợp này?
2. `Promise.race([load(), timeout(100)])` trả về lỗi hết giờ. `load()` lúc đó ra sao?
3. Vì sao `load` phải là hàm chứ không phải một Promise có sẵn?
4. `fetchOne` trả về `{ ok: false }` thay vì ném lỗi. Điều gì xảy ra nếu nó ném?
5. Quên `clearTimeout` thì triệu chứng nhìn thấy là gì?
6. `await fetch(url)` nhận mã 500. Nó có ném lỗi không? Phải làm gì?
7. Một test cho `limit` chỉ kiểm tra `busiest <= 3`. Nó bỏ sót lỗi nào?
8. 12 nguồn, mỗi nguồn 100 ms, `limit` là 4. Ước lượng tổng thời gian.

<details><summary>Đáp án gợi ý</summary>

1. Thứ tự hoàn thành thay đổi; chỉ số thì cố định theo đầu vào.
2. Vẫn chạy tiếp, chỉ là không ai chờ nó nữa.
3. Thử lại cần gọi lại từ đầu. Promise chỉ chạy một lần.
4. `Promise.all` thất bại ngay và mất kết quả của các nguồn khác.
5. Chương trình đã in xong nhưng chưa thoát cho tới khi timer hết hạn.
6. Không. Kiểm tra `response.ok` rồi tự ném lỗi.
7. Code chạy từng cái một (`busiest` bằng 1).
8. 3 lượt, khoảng 300 ms.

</details>
