title: "Tổng hợp toàn khóa: bảng tra, khuôn mẫu và kế hoạch ôn"
+ https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
+ https://neetcode.io/roadmap
+ https://leetcode.com/problems/top-k-frequent-words/
+ https://docs.python.org/3/library/heapq.html

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn cấu trúc dữ liệu theo thao tác cần nhanh, và nêu chi phí từ trí nhớ.
2. Viết lại bảy khuôn mẫu chính của khóa mà không nhìn tài liệu.
3. Lập kế hoạch ôn trộn dạng cho bốn tuần.
4. Dạy lại một pattern cho người mới trong năm phút.

# Giải thích

Đây là bài cuối. Không có thuật toán mới. Việc của bài là nối 58 bài trước thành một thứ bạn dùng được khi không có ai nhắc.

Trước khi đọc tiếp, lấy giấy ra và viết: mười cấu trúc dữ liệu bạn nhớ, mỗi cái nhanh ở thao tác nào. Sau đó mới so với bảng dưới. Chỗ trống trên giấy là chỗ cần ôn.

## Bảng tra cấu trúc dữ liệu

| Cần nhanh ở | Dùng | Chi phí | Đổi lại | Bài |
|---|---|---|---|---|
| đọc theo vị trí | mảng | O(1) | chèn giữa O(n) | 001, 008 |
| thêm/bỏ ở hai đầu | deque | O(1) | không đọc giữa nhanh | 010 |
| tra theo khóa | bảng băm | O(1) trung bình | không có thứ tự | 003, 011 |
| nhỏ/lớn nhất liên tục | heap | O(log n) | không tìm phần tử bất kỳ | 016, 025 |
| tra theo khóa và theo khoảng | cây tìm kiếm cân bằng | O(log n) | code phức tạp | 015, 035 |
| tìm theo tiền tố | trie | O(độ dài từ) | tốn bộ nhớ | 036 |
| gộp nhóm, hỏi cùng nhóm | union-find | gần O(1) khấu hao | không tách nhóm được | 040, 055 |

## Bảng tra pattern

| Câu hỏi trong đề | Pattern | Điều kiện | Bài |
|---|---|---|---|
| cặp số trên mảng đã sắp | hai con trỏ | đã sắp | 019, 030 |
| đoạn con dài nhất hợp lệ | cửa sổ trượt | đổi một chiều | 022, 031, 046 |
| phần tử lớn hơn kế tiếp | stack đơn điệu | | 032, 047 |
| nhỏ nhất sao cho đủ | tìm nhị phân đáp án | đủ rồi thì luôn đủ | 021, 033 |
| ít bước nhất | BFS | mỗi bước giá bằng nhau | 039 |
| rẻ nhất | Dijkstra | giá không âm | 051 |
| thứ tự phụ thuộc | topo | không có vòng | 040 |
| liệt kê mọi cách | quay lui | n nhỏ | 038, 050 |
| tối ưu, bài con lặp lại | quy hoạch động | trạng thái đủ thông tin | 041, 052, 057 |
| chọn từng bước | tham lam | lập luận hoán đổi | 042, 056 |
| khoảng chồng nhau | sắp theo đầu/cuối | | 043, 054 |

# Ví dụ

## Ví dụ mẫu (I Do): ghép hai cấu trúc cho một bài

Đề (tóm tắt) **692. Top K Frequent Words** (https://leetcode.com/problems/top-k-frequent-words/): k từ xuất hiện nhiều nhất, bằng nhau thì theo bảng chữ cái.

Suy nghĩ thành lời:

1. "Xuất hiện bao nhiêu lần" là tra theo khóa: bảng băm.
2. "k phần tử nhiều nhất" là nhỏ/lớn nhất liên tục: heap cỡ k.
3. Thứ tự có hai tiêu chí ngược chiều: số lần giảm, chữ cái tăng. Dùng khóa `(-count, word)`.

@@code capstone.py

@@out capstone.py

Chi phí O(n + m log k) với m từ khác nhau. Phần lớn bài thật là như thế này: hai ba cấu trúc quen ghép lại, không phải một thuật toán lạ.

## Khuôn mẫu của khóa

`templates.py` gom bảy khuôn mẫu, đã kiểm tra với vét cạn trong `test_templates.py`. Đừng đọc lướt. Che code lại, viết theo tên hàm và câu mô tả, rồi mới so.

@@code templates.py

## Cùng làm (We Do): dạy lại hai con trỏ

Bạn có năm phút để dạy hai con trỏ cho một người vừa học vòng lặp. Ví dụ (`teach_two_pointers.py`) tìm cặp có tổng cho trước trên mảng đã sắp, trường hợp không có đáp án:

@@code teach_two_pointers.py

@@out teach_two_pointers.py

Điền lời giảng:

```
Tình huống:       ____
Câu hỏi dự đoán:  1000 số thì cách thử mọi cặp cần khoảng bao nhiêu lần thử?
Con số:           ____
Vì sao bỏ được:   khi tổng nhỏ hơn đích, số bên trái ____
Hiểu lầm cần sửa: ____
Câu kiểm tra:     ____
```

Đáp án tham khảo: hai món hàng vừa đủ tiền thẻ quà tặng; 499 500 so với 999; số bên trái ghép với số **lớn nhất** còn lại vẫn thiếu, nên ghép với ai cũng thiếu, bỏ hẳn được; hiểu lầm là dùng cho mảng chưa sắp; câu kiểm tra: "tổng lớn hơn đích thì bỏ bên nào, vì sao?".

Câu "vì sao bỏ được" chính là bất biến của bài 056, nói bằng lời thường.

## Tự làm (You Do): bốn tuần sau khóa học

1. Viết lại từ trí nhớ bảy khuôn mẫu. Đánh dấu cái nào sai hoặc phải nhìn.
2. Chạy `review_plan.py` để có lịch trộn dạng, mỗi tuần bốn buổi. Mỗi buổi giải một bài mới của pattern đó, viết bốn dòng phân tích của bài 058 trước.
3. Chọn một pattern và dạy cho người khác theo khung ở phần Cùng làm.
4. Tự ra một đề cần ghép hai cấu trúc, viết lời giải và bản vét cạn để so.

@@code review_plan.py

@@out review_plan.py

Đổi `seed` để có lịch khác. Pattern nào làm sai thì cho nó quay lại sau vài ngày, đừng làm lại ngay lập tức: nhớ lại sau khi đã hơi quên mới giữ được lâu.

# Khác ở Java và Node.js

| Cần | Python | Java | Node.js |
|---|---|---|---|
| mảng động | `list` | `ArrayList` | `Array` |
| bảng băm | `dict`, `Counter` | `HashMap` | `Map` |
| hai đầu | `deque` | `ArrayDeque` | tự cài (`shift` có thể O(n)) |
| heap | `heapq` (nhỏ nhất) | `PriorityQueue` (nhỏ nhất) | tự cài |
| cây có thứ tự | không có sẵn | `TreeMap` | không có sẵn |
| ghi nhớ | `@cache` | mảng hoặc `HashMap` | mảng hoặc `Map` |

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **BFS cho đồ thị có giá**: BFS đếm số cạnh. Đường một cạnh ở đây giá 10, còn đường vòng hai cạnh chỉ giá 2. Dùng `cheapest`.
2. **Nhầm "O(1)" của bảng băm là vô điều kiện**: đó là trung bình, và cần khóa không đổi được. Dùng danh sách làm khóa trong Python sẽ gặp `TypeError`.
3. **Chọn cấu trúc vì quen tay**: hãy bắt đầu từ thao tác lặp lại nhiều nhất trong bài, rồi tra cột đầu của bảng.
4. **Kết thúc khóa bằng cách đọc lại**: đọc lại cho cảm giác đã thuộc. Viết từ trí nhớ mới cho biết đã thuộc hay chưa.

# Tóm tắt

- Chọn cấu trúc theo thao tác cần nhanh; chọn pattern theo điều kiện của nó.
- Bài khó thường là hai cấu trúc quen ghép lại.
- Ôn bằng cách viết lại từ trí nhớ, trộn dạng, giãn ngày.
- Dạy được một pattern gồm cả lý do nó đúng thì mới là nắm chắc.

Đây là bài cuối của `dsa/core`. Từ đây, mỗi tuần vài bài trộn dạng là đủ giữ kỹ năng; các track khác sẽ dùng lại bảng băm, cây và hàng đợi mà bạn vừa tự cài.
=====QUIZ
# Quiz: Tổng hợp toàn khóa

Trả lời mà không mở lại bài. Đây cũng là bài tự kiểm tra cuối khóa.

1. Cần thêm phần tử liên tục và luôn lấy ra phần tử nhỏ nhất. Dùng gì, chi phí mỗi thao tác?
2. Cần tra theo khóa **và** liệt kê các khóa trong một khoảng. Vì sao bảng băm không đủ?
3. Viết từ trí nhớ hàm tìm giá trị nhỏ nhất thỏa `is_ok` bằng tìm nhị phân.
4. Dijkstra hỏng với cạnh âm vì giả định nào bị phá?
5. Thuật toán Kahn phát hiện vòng bằng cách nào?
6. Mô tả ba động tác của quay lui. Quên động tác cuối thì kết quả hỏng thế nào?
7. Thiết kế cấu trúc: thêm số, và lấy trung vị bất cứ lúc nào. Ghép hai cấu trúc nào?
8. Giải thích cho người mới trong ba câu vì sao hai con trỏ được phép bỏ hẳn một số.
9. Trong Node.js, vì sao dùng `array.shift()` cho BFS trên đồ thị lớn là ý không hay?

<details><summary>Đáp án gợi ý</summary>

1. Heap; thêm và lấy ra đều O(log n), xem phần tử nhỏ nhất O(1).
2. Bảng băm không giữ thứ tự, nên phải duyệt mọi khóa. Dùng cây tìm kiếm cân bằng hoặc mảng đã sắp nếu ít thay đổi.
3. `while low < high: middle = (low + high) // 2; if is_ok(middle): high = middle; else: low = middle + 1; return low`.
4. Đỉnh lấy ra khỏi heap có giá nhỏ nhất và không thể giảm nữa. Cạnh âm khiến đường đi sau có thể rẻ hơn.
5. Các đỉnh trong vòng luôn còn đỉnh đứng trước chưa xong, nên không bao giờ vào hàng đợi. Số đỉnh trong thứ tự ít hơn tổng số đỉnh.
6. Chọn, đi tiếp, bỏ chọn. Quên bỏ chọn thì lựa chọn của nhánh này rò sang nhánh khác.
7. Hai heap: nửa nhỏ dùng heap lớn nhất, nửa lớn dùng heap nhỏ nhất, giữ kích thước lệch nhau nhiều nhất 1.
8. Mảng đã sắp. Số bên trái cộng với số lớn nhất còn lại mà vẫn thiếu, thì cộng với số nào khác cũng thiếu. Vậy nó không thể nằm trong đáp án.
9. `shift()` có thể phải dời cả mảng, mỗi lần O(n), làm BFS chậm thành O(n²). Giữ một chỉ số đầu hoặc tự cài queue.

</details>
