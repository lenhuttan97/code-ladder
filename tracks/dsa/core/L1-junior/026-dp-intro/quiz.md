# Quiz: Nhập môn quy hoạch động

1. Hai dấu hiệu để nghĩ tới DP là gì?
2. Vẽ cây lời gọi của `cách(4)`. Bài con nào lặp lại?
3. So ghi nhớ và bảng: chiều tính, rủi ro, khi nào chọn cái nào?
4. Bốn câu hỏi khi viết DP?
5. Tính tay `ways[0..6]` cho bài leo bậc.
6. Tính tay `total` cho `cost = [5, 1, 2]`.
7. Vì sao `ways[0] = 1` chứ không phải 0?
8. **Tìm lỗi.** Bản ghi nhớ vẫn chậm như bản thô. Bạn kiểm tra điều gì?
   ```python
   def climb(n, known={}):
       if n <= 1:
           return 1
       if n in known:
           return known[n]
       return climb(n - 1) + climb(n - 2)
   ```
9. Merge sort cũng gọi đệ quy hai lần. Vì sao ghi nhớ không giúp gì cho nó?
10. Đồng xu `[1, 5, 6]`, trả 10. Tham lam cho mấy đồng, đáp án đúng mấy đồng?

<details>
<summary>Đáp án gợi ý</summary>

1. Đáp án ghép được từ đáp án của bài con, và các bài con lặp lại.
2. `cách(2)` tính hai lần, `cách(1)` ba lần.
3. Ghi nhớ: từ trên xuống, dễ viết từ đệ quy, có thể quá sâu. Bảng: từ dưới lên, không đệ quy, dễ giảm bộ nhớ.
4. `dp[i]` nghĩa là gì; công thức; ô đầu; đáp án ở đâu.
5. 1, 1, 2, 3, 5, 8, 13.
6. `[0, 0, min(0+1, 0+5) = 1, min(1+2, 0+1) = 1]`. Đáp án 1.
7. Có đúng một cách để ở yên tại chỗ xuất phát; nếu là 0 thì `ways[2]` ra 1 thay vì 2.
8. Tính xong không cất vào `known`. Thêm `known[n] = ...` rồi mới trả về.
9. Mỗi lời gọi xử lý một đoạn khác nhau, không có bài con trùng.
10. Tham lam 6+1+1+1+1: năm đồng. Đúng: 5+5, hai đồng.

</details>
