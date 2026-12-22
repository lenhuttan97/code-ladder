# Quiz: Quy hoạch động 1 chiều

Trả lời mà không mở lại bài.

1. Nêu bốn bước thiết kế một lời giải quy hoạch động.
2. "`dp[i]` là tổng lớn nhất của đoạn con **kết thúc tại i**". Đáp án của bài nằm ở đâu? Vì sao không phải ô cuối?
3. Viết công thức truy hồi của House Robber và giải thích từng vế.
4. Tính `coin_change([2, 5], 3)` và `coin_change([1, 3, 4], 6)`.
5. Vì sao Word Break đặt `reachable[0] = True`?
6. Decode Ways với `"10"`, `"30"` và `"06"`: mỗi chuỗi có mấy cách?
7. Vì sao House Robber giảm được xuống O(1) bộ nhớ còn Coin Change thì không?
8. Trong Maximum Product, tại sao phải tính `highest` và `lowest` **cùng lúc**?
9. `smallest_tail` sau khi chạy `[3, 4, 1]` là `[1, 4]`. Đây có phải một dãy con tăng của mảng không?

<details><summary>Đáp án gợi ý</summary>

1. Định nghĩa ô, tìm công thức từ bước cuối, đặt khởi đầu, xác định đáp án nằm ở đâu.
2. Giá trị lớn nhất trong cả bảng, vì đoạn tốt nhất có thể kết thúc ở bất kỳ đâu.
3. `dp[i] = max(dp[i-1], dp[i-2] + money[i])`: bỏ nhà này, hoặc lấy nhà này và phải bỏ nhà trước.
4. -1; 2.
5. Chuỗi rỗng tách được (không dùng từ nào). Nếu là `False` thì không ô nào thành `True`.
6. 1 (`J`), 0, 0.
7. House Robber chỉ nhìn lại hai ô; Coin Change nhìn lại `t - c` với `c` bất kỳ.
8. Cả hai cần giá trị cũ của nhau. Cập nhật `highest` trước thì `lowest` dùng nhầm giá trị mới.
9. Không: 1 đứng sau 4. Chỉ độ dài 2 là đúng.

</details>
