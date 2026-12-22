# Quiz: Tìm nhị phân trên đáp án

Trả lời mà không mở lại bài.

1. Điều kiện để dùng được tìm nhị phân là gì, nếu không có mảng đã sắp?
2. Trong khung ranh giới, vì sao `high = middle` mà `low = middle + 1`?
3. Bài Koko: vì sao cận trên là `max(piles)`?
4. Chia 10 kẹo cho mỗi túi 3 cái, cần mấy túi? Viết phép làm tròn lên chỉ bằng số nguyên.
5. Tìm số nhỏ nhất trong `[4, 5, 1, 2, 3]`: ghi `low, middle, high` từng bước.
6. Trong mảng bị xoay, vì sao cắt ở giữa luôn có ít nhất một nửa đã sắp?
7. Vòng lặp sau treo với `low = 3, high = 4`. Vì sao?

   ```python
   while low < high:
       middle = (low + high) // 2
       if ok(middle):
           high = middle
       else:
           low = middle
   ```

8. Đề: "chia mảng thành `k` đoạn liền nhau sao cho tổng lớn nhất là nhỏ nhất". Miền đáp án và câu hỏi
   kiểm tra là gì?

<details><summary>Đáp án gợi ý</summary>

1. Một câu hỏi có/không mà câu trả lời đổi đúng một lần trên miền có thứ tự.
2. `ok(middle)` đúng thì `middle` có thể là đáp án, phải giữ. Sai thì chắc chắn không phải, bỏ được.
3. Từ tốc độ đó trở lên mỗi đống đều mất đúng một giờ, nhanh hơn không lợi thêm.
4. 4 túi: `(10 + 3 - 1) // 3`.
5. `0,2,4`: `1 <= 3` nên `high = 2`. `0,1,2`: `5 > 1` nên `low = 2`. Dừng, đáp án 1.
6. Mảng chỉ có một chỗ gãy, nên nó nằm ở nhiều nhất một nửa.
7. `middle = 3`; nếu `ok(3)` sai thì `low = 3`, không đổi, lặp mãi. Phải là `middle + 1`.
8. Miền từ phần tử lớn nhất tới tổng cả mảng. Hỏi: "với giới hạn x, có chia được thành tối đa k đoạn mà
   đoạn nào cũng có tổng không quá x không?".

</details>
