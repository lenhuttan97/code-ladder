title: Tìm nhị phân trên đáp án: đoán, thử, thu hẹp
+ https://docs.python.org/3/library/bisect.html

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra bài "tìm giá trị nhỏ nhất sao cho làm được" và viết hàm kiểm tra cho nó.
2. Viết tìm nhị phân tìm **ranh giới** mà không lặp vô hạn.
3. Tìm phần tử trong mảng đã sắp rồi bị xoay, trong O(log n).
4. Dùng `bisect` để tìm mốc gần nhất không vượt quá một giá trị.

# Giải thích

Bài 021 tìm một số trong mảng đã sắp. Điều kiện thật sự của tìm nhị phân rộng hơn: chỉ cần một câu hỏi
có/không mà câu trả lời **đổi đúng một lần** trên miền tìm kiếm.

## Miền đáp án

"Tốc độ ăn chậm nhất để kịp giờ" không cho mảng nào để tìm. Nhưng hãy xếp mọi tốc độ từ 1 trở lên và hỏi
"tốc độ này có kịp không?":

```text
tốc độ:  1    2    3    4    5    6 ...
kịp?     sai  sai  sai  đúng đúng đúng
```

Nhanh hơn thì chắc chắn vẫn kịp, nên chuỗi chỉ đổi từ sai sang đúng một lần. Ta tìm ô **đúng đầu tiên**.

## Khung tìm ranh giới

```python
while low < high:
    middle = (low + high) // 2
    if ok(middle):
        high = middle        # middle may be the answer, keep it
    else:
        low = middle + 1     # middle is not the answer, drop it
return low
```

Đáp án luôn nằm trong `[low, high]`. Phép chia làm tròn xuống nên `middle < high`, và cả hai nhánh đều làm
đoạn ngắn lại. Vòng lặp chắc chắn dừng.

# Ví dụ

## Ví dụ mẫu (I Do)

### 875. Koko Eating Bananas

Đề (tóm tắt): có vài đống chuối và `hours` giờ. Mỗi giờ chọn một đống, ăn tối đa `speed` quả; hết đống thì
nghỉ phần còn lại của giờ đó. Tìm `speed` nhỏ nhất để ăn hết kịp giờ. Đề gốc: @@lc 875

Ba bước: tìm miền, viết hàm kiểm tra, dùng khung.

- Miền: chậm nhất là 1. Nhanh nhất cần xét là `max(piles)`, vì nhanh hơn nữa mỗi đống vẫn mất một giờ.
- Kiểm tra: mỗi đống mất `pile / speed` giờ, làm tròn **lên**.

@@func solutions.py min_eating_speed

Thời gian O(n log m) với `m` là đống lớn nhất. Đống một tỷ quả cũng chỉ cần khoảng 30 lần thử.

### 153. Find Minimum in Rotated Sorted Array

Đề (tóm tắt): mảng tăng dần, không trùng, bị xoay một số vị trí. Tìm số nhỏ nhất trong O(log n). Đề gốc:
@@lc 153

Mảng như `[5, 6, 7, 1, 2, 3]` gồm hai đoạn tăng. So `nums[middle]` với phần tử **cuối**:

- lớn hơn: `middle` nằm ở đoạn trái, số nhỏ nhất ở bên phải nó;
- nhỏ hơn hoặc bằng: `middle` ở đoạn phải, nó có thể chính là số nhỏ nhất.

@@func solutions.py find_min_rotated

Đây đúng là khung ranh giới, với câu hỏi "vị trí này đã sang đoạn phải chưa?".

## Cùng làm (We Do): 33. Search in Rotated Sorted Array

Đề (tóm tắt): như trên, nhưng tìm vị trí của `target`, hoặc -1. Đề gốc: @@lc 33

Cắt ở `middle` thì luôn có **ít nhất một nửa đã sắp**. Với nửa đã sắp, ta biết chắc `target` có nằm trong đó
không. Điền chỗ trống:

```python
if nums[low] <= nums[middle]:              # left half is sorted
    if ____ <= target < ____:
        high = middle - 1
    else:
        low = middle + 1
elif ____ < target <= ____:                # right half is sorted
    low = middle + 1
else:
    high = middle - 1
```

Gợi ý: `nums[middle]` đã được so với `target` trước đó, nên dấu ở phía `middle` là so sánh chặt.

Đáp án:

@@func solutions.py search_rotated

Bài này dùng `low <= high` và `middle ± 1`, vì nó tìm **một phần tử** chứ không tìm ranh giới.

## Tự làm (You Do)

1. **981. Time Based Key-Value Store** (@@lc 981): lưu giá trị theo mốc thời gian tăng dần; `get` trả về giá
   trị ở mốc gần nhất không vượt quá thời điểm hỏi. Gợi ý: `bisect_right(times, t)` trả về số mốc `<= t`.
2. `ship_capacity(weights, days)`: chở các kiện **theo đúng thứ tự** trong `days` ngày. Tải trọng nhỏ nhất
   của tàu là bao nhiêu? Xác định miền trước: cận dưới vì sao không phải là 1?

Lời giải:

@@func solutions.py TimeMap,ship_capacity

Cận dưới ở bài 2 là kiện nặng nhất: tàu nhỏ hơn thế thì có kiện không bao giờ chở được.

# Khác ở Java và Node.js

**Java**: `(low + high) / 2` có thể tràn `int` khi hai số lớn; viết `low + (high - low) / 2`. Tổng giờ ở bài
875 cũng nên dùng `long`. `TreeMap.floorEntry(t)` làm đúng việc của `bisect_right` rồi lùi một.

**Node.js**: `/` là chia số thực, phải viết `Math.floor((low + high) / 2)`. Dùng `(low + high) >> 1` thì tràn
ở 32 bit. Không có `bisect` sẵn, phải tự viết.

# Lỗi hay gặp

@@out misconceptions.py

1. **`low = middle` thay vì `middle + 1`** (dòng đầu, bị ép dừng ở 10 bước): khi `high = low + 1`, `middle`
   bằng `low` và đoạn không ngắn lại. Vòng lặp chạy mãi.
2. **Làm tròn lên bằng số thực**: với số lớn, phép chia số thực mất chính xác và lệch kết quả. Dùng
   `(a + b - 1) // b`.
3. **Dùng tìm nhị phân khi câu trả lời không đơn điệu.** Nếu "kịp" ở tốc độ 4 nhưng "không kịp" ở tốc độ 5
   thì thu hẹp là vô nghĩa. Trước khi viết, hãy nói thành lời: "nếu x được thì x + 1 cũng được, vì...".

# Tóm tắt

- Tìm nhị phân cần một câu hỏi có/không đổi đúng một lần, không cần mảng.
- Ba bước: xác định miền, viết hàm kiểm tra, dùng khung ranh giới.
- Tìm ranh giới: `low < high`, `high = middle`, `low = middle + 1`.
- Mảng bị xoay: luôn có một nửa đã sắp; dùng nửa đó để quyết định.

Bài tiếp theo: `034-linked-list-ii`, ghép danh sách liên kết với bảng băm để có cả hai ưu điểm.
=====QUIZ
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
