title: Khoảng thời gian: sắp xếp rồi quét một lượt

# Mục tiêu

Sau bài này, người học làm được:

1. Viết đúng điều kiện hai khoảng chồng lấn, kể cả khi chúng chỉ chạm nhau.
2. Chọn sắp theo điểm đầu hay điểm cuối, và giải thích lựa chọn đó.
3. Gộp, chèn và loại bỏ khoảng trong O(n log n).
4. Đếm số khoảng chồng nhau nhiều nhất bằng cách quét các mốc sự kiện.

# Giải thích

Bài 042 lập luận trên dãy số. Khoảng `[đầu, cuối]` xuất hiện trong lịch họp, đặt phòng, dải IP. Dữ liệu lộn xộn thì mỗi khoảng phải
so với mọi khoảng khác, O(n²). Sắp xếp xong thì chỉ cần so với khoảng **ngay trước**.

## Hai khoảng có chồng lấn không?

Dễ nghĩ hơn khi hỏi ngược lại: chúng **rời nhau** khi một khoảng kết thúc trước khi khoảng kia bắt đầu. Chồng lấn là phủ định của điều
đó:

```text
chồng lấn  ⇔  a.đầu < b.cuối  và  b.đầu < a.cuối
```

Dấu `<` hay `<=` tùy đề: cuộc họp 9–10 và 10–11 **không** đụng nhau, còn khi gộp khoảng thì `[1, 4]` và `[4, 5]` được gộp. Đọc đề và ghi
rõ quy ước này trước khi viết code.

## Sắp theo đầu hay theo cuối?

| Việc | Sắp theo | Vì sao |
|---|---|---|
| gộp, chèn | điểm đầu | các khoảng có thể gộp với nhau đứng liền nhau |
| giữ được nhiều khoảng nhất | điểm **cuối** | khoảng kết thúc sớm nhất chừa lại nhiều chỗ nhất |
| đếm số khoảng cùng lúc | mọi mốc, đầu và cuối | mỗi mốc làm số đếm tăng hoặc giảm 1 |

# Ví dụ

## Ví dụ mẫu (I Do)

### 56. Merge Intervals

Đề (tóm tắt): gộp mọi khoảng chồng lấn hoặc chạm nhau. Đề gốc: @@lc 56

@@func solutions.py merge

- Sau khi sắp theo điểm đầu, khoảng mới chỉ có thể chạm khoảng **cuối cùng** trong `merged`.
- `max` là cần thiết: khoảng mới có thể nằm lọt trong khoảng cũ.
- Tạo danh sách mới `[start, end]` để không sửa dữ liệu của nơi gọi.

Theo dõi `[[1, 4], [6, 8], [3, 5]]`: sắp thành `[1, 4], [3, 5], [6, 8]`; `[3, 5]` chạm `[1, 4]` thành `[1, 5]`; `[6, 8]` đứng riêng.

### 435. Non-overlapping Intervals

Đề (tóm tắt): bỏ ít khoảng nhất để phần còn lại không chồng nhau (chạm nhau thì được). Đề gốc: @@lc 435

Bỏ ít nhất nghĩa là **giữ nhiều nhất**. Trong các khoảng có thể chọn đầu tiên, khoảng kết thúc sớm nhất là lựa chọn an toàn: thay khoảng đầu
tiên của một lời giải tối ưu bằng nó thì phần sau vẫn hợp lệ. Đó là lập luận đổi chỗ của bài 042.

@@func solutions.py erase_overlap

## Cùng làm (We Do): 253. Meeting Rooms II

Đề (tóm tắt, Premium): cần ít nhất mấy phòng cho mọi cuộc họp? Đề gốc: @@lc 253

Số phòng cần bằng số cuộc họp diễn ra **cùng lúc** nhiều nhất. Biến mỗi cuộc họp thành hai sự kiện:

```python
events = [(start, ____) for start, _ in meetings] + [(end, ____) for _, end in meetings]
rooms = busiest = 0
for _, change in ____(events):
    rooms += change
    busiest = ____
return busiest
```

Gợi ý: họp 9–10 và 10–11 dùng chung được một phòng. Lúc 10 giờ, sự kiện nào phải được xử lý trước? `sorted` so tuple thế nào?

Đáp án:

@@func solutions.py min_meeting_rooms

`(10, -1)` đứng trước `(10, 1)`, nên phòng được trả trước khi có người mượn. Một cách khác là min-heap chứa giờ kết thúc của các phòng đang
dùng.

## Tự làm (You Do)

1. **252. Meeting Rooms** (Premium, @@lc 252): một người có dự được hết các cuộc họp không?
2. **57. Insert Interval** (@@lc 57): chèn một khoảng vào danh sách đã sắp và không chồng nhau, trong O(n). Chia danh sách thành ba phần nào?
3. Tính tổng thời gian có **ít nhất một** cuộc họp diễn ra. Dùng lại hàm nào?

Lời giải bài 1 và 2:

@@func solutions.py can_attend_all,insert

Bài 3: gọi `merge`, rồi cộng `end - start`.

# Khác ở Java và Node.js

**Java**: `Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]))`. Đừng dùng `(a, b) -> a[0] - b[0]` vì có thể tràn. Kết quả là
`list.toArray(new int[0][])`.

**Node.js**: `sort((a, b) => a[0] - b[0])`; với mảng sự kiện phải so cả thành phần thứ hai: `a[0] - b[0] || a[1] - b[1]`. Không có hàm so sánh thì
`[10, 11]` bị xếp trước `[9, 10]`, vì so theo chuỗi.

# Lỗi hay gặp

@@out misconceptions.py

1. **Quên `max` khi gộp** (`merge_without_max`): khoảng nhỏ nằm trong khoảng lớn làm khoảng lớn bị **ngắn lại**.
2. **Sắp theo điểm đầu khi cần giữ nhiều nhất** (`erase_sorted_by_start`): khoảng dài bắt đầu sớm nhất chiếm hết chỗ của các khoảng ngắn.
3. **Xử lý bắt đầu trước kết thúc ở cùng một mốc** (`rooms_start_before_end`): hai cuộc họp nối tiếp bị tính cần hai phòng.

# Tóm tắt

- Chồng lấn khi mỗi khoảng bắt đầu trước lúc khoảng kia kết thúc.
- Gộp và chèn: sắp theo điểm đầu. Giữ nhiều nhất: sắp theo điểm cuối.
- Nhiều nhất cùng lúc: quét các mốc, +1 khi bắt đầu, -1 khi kết thúc.
- Quy ước "chạm nhau có tính không" quyết định dấu so sánh và thứ tự sự kiện.

Bài tiếp theo: `044-math-and-matrix`, đi trong ma trận và nhân nhanh.
=====QUIZ
# Quiz: Khoảng thời gian

Trả lời mà không mở lại bài.

1. Viết điều kiện hai khoảng `a` và `b` chồng lấn, khi chỉ chạm nhau thì không tính.
2. Vì sao sau khi sắp theo điểm đầu, chỉ cần so với khoảng cuối cùng đã gộp?
3. Gộp `[[1, 10], [2, 3], [11, 12]]`. Kết quả là gì? `max` cứu trường hợp nào?
4. Muốn giữ nhiều khoảng nhất thì sắp theo gì? Cho phản ví dụ khi sắp theo điểm đầu.
5. Bài phòng họp: ở cùng một mốc, vì sao phải xử lý kết thúc trước?
6. Với `[[1, 5], [2, 6], [5, 7]]` cần mấy phòng?
7. Chèn `[4, 8]` vào `[[1, 2], [3, 5], [6, 7], [9, 10]]`. Kết quả là gì?
8. Hệ thống tính `[1, 4]` và `[4, 5]` là chồng nhau. Phải đổi gì trong `min_meeting_rooms`?

<details><summary>Đáp án gợi ý</summary>

1. `a[0] < b[1] and b[0] < a[1]`.
2. Mọi khoảng đã gộp trước đó đều kết thúc trước khi khoảng cuối cùng bắt đầu, và khoảng mới bắt đầu không sớm hơn.
3. `[[1, 10], [11, 12]]`. `[2, 3]` nằm trong `[1, 10]`; không có `max` thì thành `[1, 3]`.
4. Theo điểm cuối. `[[1, 9], [2, 3], [4, 5]]`: sắp theo đầu chỉ giữ được 1, đúng ra là 2.
5. Để phòng vừa trống được dùng lại ngay. Ngược lại thì họp nối tiếp bị tính chồng nhau.
6. 2: lúc 5 giờ, cuộc đầu vừa trả phòng.
7. `[[1, 2], [3, 8], [9, 10]]`.
8. Ở cùng mốc phải xử lý bắt đầu trước kết thúc.

</details>
