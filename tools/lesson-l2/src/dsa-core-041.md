title: Quy hoạch động 1 chiều: định nghĩa ô trước, công thức sau

# Mục tiêu

Sau bài này, người học làm được:

1. Phát biểu bằng lời ý nghĩa của ô `dp[i]` trước khi viết công thức.
2. Tìm công thức truy hồi bằng cách hỏi "bước cuối cùng là gì?".
3. Xác định giá trị khởi đầu, thứ tự tính, và ô chứa đáp án.
4. Giảm bộ nhớ từ O(n) xuống O(1) khi chỉ cần vài ô trước đó.

# Giải thích

Bài 026 đã đi từ đệ quy sang bảng với bài leo cầu thang. Các bài Medium khó ở chỗ khác: đề không nói bảng chứa gì. Quy
trình bốn bước dưới đây áp dụng cho cả mười bài trong bài học này.

1. **Ô.** Viết một câu: "`dp[i]` là ... của **i phần tử đầu**" hoặc "... **kết thúc tại i**".
2. **Bước cuối.** Giả sử đã có mọi ô trước. Lựa chọn cuối cùng để tới ô `i` là gì? Mỗi lựa chọn cho một vế trong công thức.
3. **Khởi đầu.** Ô nhỏ nhất, thường là "không có gì", bằng bao nhiêu?
4. **Đáp án ở đâu?** Ô cuối, hay giá trị lớn nhất trong cả bảng?

"i phần tử đầu" và "kết thúc tại i" dẫn tới hai câu trả lời khác nhau ở bước 4. Với "i phần tử đầu", đáp án là ô cuối. Với "kết
thúc tại i", phải lấy tốt nhất trên mọi `i`.

# Ví dụ

## Ví dụ mẫu (I Do)

### 198. House Robber

Đề (tóm tắt): dãy nhà, mỗi nhà một số tiền; không lấy hai nhà kề nhau. Lấy được nhiều nhất bao nhiêu? Đề gốc: @@lc 198

1. Ô: `dp[i]` là số tiền nhiều nhất từ `i` nhà đầu.
2. Bước cuối: nhà thứ `i` **bỏ** (còn `dp[i-1]`) hoặc **lấy** (được `dp[i-2]` cộng tiền nhà này).
3. Khởi đầu: 0 nhà thì 0 đồng.
4. Đáp án: ô cuối.

Công thức chỉ nhìn lại hai ô, nên hai biến là đủ:

@@func solutions.py rob

Theo dõi `[2, 7, 9, 3]`: `previous` lần lượt là 2, 7, 11, 11. Thời gian O(n), bộ nhớ O(1).

### 322. Coin Change

Đề (tóm tắt): số đồng xu **ít nhất** để có đúng `amount`, mỗi loại dùng không giới hạn; -1 nếu không thể. Đề gốc: @@lc 322

1. Ô: `fewest[t]` là số xu ít nhất để có đúng `t`.
2. Bước cuối: đồng xu cuối cùng là `c` nào đó, trước nó cần `fewest[t - c]` xu. Thử mọi `c`.
3. Khởi đầu: `fewest[0] = 0`; các ô khác là "không thể".
4. Đáp án: `fewest[amount]`.

@@func solutions.py coin_change

"Không thể" được biểu diễn bằng `amount + 1`, lớn hơn mọi đáp án thật (tối đa `amount` đồng 1). Thời gian O(amount · số loại xu).

## Cùng làm (We Do): 139. Word Break

Đề (tóm tắt): chuỗi `s` có tách được thành các từ trong từ điển không? Đề gốc: @@lc 139

Ô: `reachable[end]` là "`end` ký tự đầu tách được". Bước cuối: từ cuối cùng bắt đầu ở `start` nào đó.

```python
reachable = [____] + [False] * len(s)
for end in range(1, len(s) + 1):
    reachable[end] = any(
        reachable[____] and s[____:____] in vocabulary for start in range(end)
    )
return ____
```

Gợi ý: chuỗi rỗng có tách được không? Nếu đặt `False` thì có ô nào thành `True` được không?

Đáp án, có thêm giới hạn theo từ dài nhất để không thử thừa:

@@func solutions.py word_break

## Tự làm (You Do)

Với mỗi bài, viết ra bốn bước trước khi xem lời giải.

1. **213. House Robber II** (@@lc 213): các nhà xếp thành **vòng**. Nhà đầu và nhà cuối không thể cùng lấy, vậy chia thành hai bài nào?
2. **91. Decode Ways** (@@lc 91): `"1"` tới `"26"` ứng với A tới Z. Có mấy cách giải mã? Số 0 làm hỏng lựa chọn nào?
3. **152. Maximum Product Subarray** (@@lc 152): vì sao phải nhớ cả tích **nhỏ nhất** kết thúc tại `i`?
4. **300. Longest Increasing Subsequence** (@@lc 300): viết bản O(n²) trước, với ô "kết thúc tại i".
5. **416. Partition Equal Subset Sum** (@@lc 416): chia mảng thành hai phần có tổng bằng nhau. Tập các tổng tạo được thay đổi thế nào
   khi có thêm một số?

Lời giải:

@@func solutions.py rob_circle,num_decodings,max_product,length_of_lis,can_partition

Bài 4 ở đây là bản O(n log n). `smallest_tail[k]` là số cuối nhỏ nhất của mọi dãy tăng dài `k + 1`; số cuối càng nhỏ thì càng dễ nối
tiếp. Danh sách này luôn tăng nên tìm nhị phân được, nhưng nó **không** phải là dãy con cần tìm; chỉ độ dài là đúng.

### Hai bài chuỗi đối xứng

**647. Palindromic Substrings** (@@lc 647) và **5. Longest Palindromic Substring** (@@lc 5) giải được bằng bảng 2 chiều, nhưng nở ra từ
tâm gọn hơn. Có `2n - 1` tâm: tại mỗi ký tự, và giữa hai ký tự.

@@func solutions.py palindromes,count_palindromes,longest_palindrome

# Khác ở Java và Node.js

**Java**: `Integer.MAX_VALUE + 1` tràn thành số âm, nên đừng dùng nó cho "không thể"; dùng `amount + 1` như trên. Đếm số cách (bài 91)
trên đầu vào lớn thì cần `long`. Gán song song `a, b = b, a + b` không có: phải dùng biến tạm.

**Node.js**: `Infinity + 1` vẫn là `Infinity`, nên dùng `Infinity` an toàn. `Math.min(...array)` với mảng rất lớn có thể vượt giới hạn
số đối số.

# Lỗi hay gặp

@@out misconceptions.py

1. **Tham lam với bài đồng xu** (`coin_change_greedy`): lấy xu lớn nhất trước cho 6 = 4 + 1 + 1, trong khi 3 + 3 chỉ cần hai xu. Bài 042 nói
   kỹ khi nào tham lam đúng.
2. **Chỉ nhớ tích lớn nhất** (`max_product_highest_only`): số âm nhân số âm thành dương, nên tích nhỏ nhất hôm nay có thể thành lớn nhất
   ngày mai.
3. **Đệ quy không lưu kết quả** (`rob_slow`): chỉ 25 nhà mà số lời gọi đã lớn như trên, vì cùng một ô được tính lại nhiều lần.
4. **Sai ô khởi đầu.** Trong bài đếm số cách, chuỗi rỗng có **1** cách, không phải 0. Đặt 0 thì mọi ô sau đều bằng 0.

# Tóm tắt

- Viết ý nghĩa của ô thành một câu trước khi viết công thức.
- Hỏi "bước cuối cùng là gì?"; mỗi lựa chọn là một vế của công thức.
- "i phần tử đầu": đáp án ở ô cuối. "Kết thúc tại i": lấy tốt nhất trên cả bảng.
- Chỉ nhìn lại vài ô thì giữ vài biến thay cho cả bảng.
- Một ô có thể cần nhớ hai giá trị, như tích lớn nhất và nhỏ nhất.

Bài tiếp theo: `042-greedy`, khi chỉ cần một lựa chọn tốt nhất ở mỗi bước.
=====QUIZ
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
