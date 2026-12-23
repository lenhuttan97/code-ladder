title: "Nhận diện dạng bài: từ đề lạ tới pattern đúng"
+ https://leetcode.com/problems/subarray-sum-equals-k/
+ https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
+ https://leetcode.com/problems/rotting-oranges/
+ https://leetcode.com/problems/k-closest-points-to-origin/
+ https://leetcode.com/problems/partition-labels/
+ https://leetcode.com/problems/coin-change/

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc giới hạn của đề để biết độ phức tạp nào chấp nhận được.
2. Nêu dấu hiệu trong đề dẫn tới từng pattern, và điều kiện khiến pattern đó hỏng.
3. Kiểm tra giả thuyết bằng ví dụ nhỏ trước khi viết code.
4. Giải được các bài trộn dạng mà không được báo trước dạng nào.

# Giải thích

Từ bài 018 tới 054, tên bài học đã cho bạn biết nên dùng gì. Phỏng vấn và công việc thật thì không. Bài này luyện đúng phần còn thiếu: **chọn**.

## Bước 1: giới hạn của đề

Máy làm được cỡ 10⁷ đến 10⁸ phép tính đơn giản mỗi giây (Python gần mức dưới).

| n tối đa | Độ phức tạp vừa sức | Thường là |
|---|---|---|
| 20 | O(2ⁿ) | quay lui, tập con |
| 500 | O(n³) | DP trên khoảng |
| 5000 | O(n²) | DP hai chiều |
| 10⁵ | O(n log n) | sắp xếp, heap, tìm nhị phân |
| 10⁶ | O(n) | hai con trỏ, cửa sổ, bảng băm |

Bảng này loại được nhiều hướng trước khi bạn nghĩ tới thuật toán.

## Bước 2: dấu hiệu và điều kiện

| Đề hỏi | Thử | Chỉ đúng khi |
|---|---|---|
| đoạn con liên tiếp dài/ngắn nhất | cửa sổ trượt | thu cửa sổ làm điều kiện đổi theo một chiều |
| đếm đoạn con có tổng bằng k | tổng tiền tố + map | luôn dùng được |
| nhỏ nhất sao cho đủ... | tìm nhị phân trên đáp án | x đủ thì x + 1 cũng đủ |
| ít bước nhất | BFS | mỗi bước giá như nhau |
| k phần tử lớn/nhỏ nhất | heap cỡ k | |
| mọi cách chọn | quay lui | n nhỏ |
| tối ưu, đếm số cách | DP | bài con lặp lại |
| tối ưu, chọn từng món | tham lam | có lập luận hoán đổi |
| thứ tự phụ thuộc | topo | đồ thị có hướng |

Cột thứ ba quan trọng nhất. Người mới nhớ cột hai và quên cột ba.

## Bước 3: thử phá giả thuyết

Tự hỏi: đầu vào nào làm điều kiện hỏng? Số âm, số 0, phần tử trùng, mảng một phần tử, đồ thị có vòng. Tìm được thì đổi hướng, chưa mất dòng code nào.

# Ví dụ

## Ví dụ mẫu (I Do): 560. Subarray Sum Equals K

Đề (tóm tắt): đếm số đoạn con liên tiếp có tổng bằng k. Mảng dài tới 20 000, số có thể âm. Đề gốc: https://leetcode.com/problems/subarray-sum-equals-k/

1. **Giới hạn**: O(n²) là 4 × 10⁸, quá chậm. Cần O(n) hoặc O(n log n).
2. **Dấu hiệu**: "đoạn con liên tiếp", nghĩ ngay tới cửa sổ trượt.
3. **Phá giả thuyết**: cửa sổ dựa vào việc thêm số thì tổng tăng, bớt số thì tổng giảm. Đề cho số âm. Điều kiện hỏng.
4. **Đổi hướng**: tổng đoạn `i..j` là `prefix[j] - prefix[i]`. Vậy tại mỗi `j`, đếm số `prefix[i]` trước đó bằng `prefix[j] - k`. Đếm giá trị đã gặp là việc của map.

@@func solutions.py subarray_sum

`seen = {0: 1}` là đoạn rỗng ở đầu, cần cho các đoạn bắt đầu từ chỉ số 0.

Thử cả hai cách (`misconceptions.py`):

@@code misconceptions.py

@@out misconceptions.py

Với số dương, cả hai đều đúng. Đó là lý do lỗi này hay lọt qua ví dụ trong đề.

## Cùng làm (We Do): 1011. Capacity To Ship Packages Within D Days

Đề (tóm tắt): các kiện hàng phải đi theo đúng thứ tự, mỗi ngày một chuyến. Tìm tải trọng tàu nhỏ nhất để chở hết trong D ngày. Tối đa 50 000 kiện. Đề gốc: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Trả lời trước khi xem đáp án:

```
1. Giới hạn cho phép độ phức tạp nào?              ____
2. Cụm từ nào trong đề là dấu hiệu?                ____
3. Điều kiện của pattern đó, và nó có đúng không?  ____
4. Đoạn tìm kiếm bắt đầu và kết thúc ở đâu?        low = ____, high = ____
```

Đáp án: (1) O(n log n) trở xuống. (2) "nhỏ nhất để đủ": tìm nhị phân trên đáp án. (3) Tàu tải trọng x chở kịp thì x + 1 cũng kịp, nên đúng. (4) `low = max(weights)` vì phải chở được kiện nặng nhất; `high = sum(weights)` là chở hết trong một ngày.

@@func solutions.py ship_within_days

## Tự làm (You Do): bốn bài trộn

Với mỗi bài, viết ra giấy bốn dòng như trên **trước** khi viết code. Tên dạng không được cho biết.

1. **994. Rotting Oranges** (https://leetcode.com/problems/rotting-oranges/): lưới cam, mỗi phút cam hỏng lây sang bốn ô kề. Sau bao nhiêu phút không còn cam tươi?
2. **973. K Closest Points to Origin** (https://leetcode.com/problems/k-closest-points-to-origin/): k điểm gần gốc tọa độ nhất.
3. **763. Partition Labels** (https://leetcode.com/problems/partition-labels/): chia chuỗi thành nhiều phần nhất sao cho mỗi chữ cái chỉ nằm trong một phần.
4. **322. Coin Change** (https://leetcode.com/problems/coin-change/): ít đồng xu nhất để đủ số tiền.

Lời giải:

@@func solutions.py oranges_rotting,k_closest,partition_labels,coin_change

| Bài | Pattern | Dấu hiệu | Hướng sai dễ chọn |
|---|---|---|---|
| 994 | BFS nhiều nguồn | mỗi phút lan một bước | DFS: không cho số phút nhỏ nhất |
| 973 | heap cỡ k | k phần tử gần nhất | sắp hết: đúng, nhưng tốn O(n log n) |
| 763 | tham lam | phải kéo tới lần xuất hiện cuối | DP: đúng nhưng thừa |
| 322 | DP | ít nhất, dùng lại được | tham lam: sai với đồng 1, 3, 4 (bài 056) |

# Khác ở Java và Node.js

**Java**: giới hạn thời gian thường rộng hơn Python cho cùng thuật toán. Cẩn thận tràn `int`: tổng tiền tố của 10⁵ số cỡ 10⁹ cần `long`.

**Node.js**: không có heap trong thư viện chuẩn. Bài 973 có thể sắp hết bằng `sort((a, b) => ...)` nếu n vừa phải. Số nguyên chính xác tới 2⁵³ − 1.

# Lỗi hay gặp

1. **Thấy "đoạn con" là dùng cửa sổ trượt**: phải kiểm tra tính một chiều. Có số âm mà đếm tổng thì không dùng được, như ví dụ mẫu.
2. **Nhảy vào code sau khi đọc tên đề**: viết bốn dòng phân tích tốn hai phút. Viết lại từ đầu tốn hai mươi phút.
3. **Tìm nhị phân trên đáp án khi điều kiện không một chiều**: nếu x đủ mà x + 1 lại không đủ thì phép loại một nửa vô nghĩa.
4. **Học thuộc lời giải**: đề đổi một chữ (được lấy lại, có số âm, có hướng) là sai. Hãy học điều kiện của pattern, không học code.
5. **Luyện 10 bài cùng dạng liền nhau**: thấy trơn tru vì đã biết trước dạng. Hãy trộn dạng khi ôn; cảm giác khó hơn, nhưng đó là lúc luyện khả năng chọn.

# Tóm tắt

- Giới hạn của đề loại hướng đi trước khi dấu hiệu gợi hướng đi.
- Mỗi pattern có một điều kiện. Kiểm tra điều kiện đó trước khi viết code.
- Cố phá giả thuyết bằng số âm, số trùng, trường hợp rỗng.
- Ôn bằng bài trộn dạng.

Bài tiếp theo: `059-course-review`, gom cả khóa vào một bảng tra và một kế hoạch ôn.
=====QUIZ
# Quiz: Nhận diện dạng bài

Trả lời mà không mở lại bài.

1. Đề cho n ≤ 20. Độ phức tạp nào chấp nhận được, và nó gợi ý pattern gì?
2. n = 100 000. Vì sao loại được O(n²) ngay?
3. Cửa sổ trượt cần điều kiện gì? Cho một mảng khiến nó đếm sai tổng.
4. Đề hỏi "tốc độ ăn nhỏ nhất để ăn hết trong H giờ". Pattern nào? Điều kiện của nó phát biểu ra sao?
5. Khi nào BFS **không** cho đường đi tốt nhất? Thay bằng gì?
6. Trong lời giải tổng tiền tố, bỏ `{0: 1}` thì đoạn con nào bị đếm thiếu?
7. Đề: "mỗi môn học có môn tiên quyết, xếp được lịch không?" Nêu pattern và trường hợp trả lời "không".
8. Vì sao ôn trộn dạng khó chịu hơn nhưng có ích hơn làm 10 bài cùng dạng?

<details><summary>Đáp án gợi ý</summary>

1. O(2ⁿ), khoảng một triệu trường hợp: quay lui, tập con, hoặc DP trên bitmask.
2. 10¹⁰ phép tính, vượt xa mức 10⁷–10⁸ mỗi giây.
3. Thêm phần tử thì đại lượng theo dõi đi một chiều, bớt thì đi chiều ngược lại. Với `[3, -1, 1, 2]` và tổng 3, cửa sổ chỉ thấy 2 trong 3 đoạn.
4. Tìm nhị phân trên đáp án. Tốc độ x ăn kịp thì mọi tốc độ lớn hơn cũng kịp.
5. Khi các cạnh có giá khác nhau. Dùng Dijkstra nếu giá không âm. Sai thường gặp: nghĩ ít cạnh nhất là rẻ nhất.
6. Những đoạn bắt đầu từ chỉ số 0.
7. Sắp xếp topo; trả lời "không" khi đồ thị có vòng.
8. Làm cùng dạng thì đã biết trước phải dùng gì. Trộn dạng buộc phải chọn, đúng việc cần làm khi gặp đề lạ.

</details>
