title: Stack đơn điệu: danh sách đang chờ câu trả lời

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra dạng "phần tử lớn hơn (nhỏ hơn) gần nhất" trong đề bài.
2. Viết stack đơn điệu lưu chỉ số và giải thích nó đang chờ điều gì.
3. Chứng minh thuật toán chạy O(n) bằng cách đếm số lần thêm và lấy ra.
4. Chọn đúng dấu so sánh khi có giá trị bằng nhau.

# Giải thích

Bài 020 dùng stack để ghép ngoặc: thứ mở sau cùng phải đóng trước. Ở đây stack giữ những phần tử **chưa
tìm được câu trả lời**.

## Hàng người đang chờ

Hãy tưởng tượng mỗi ngày đang chờ một ngày ấm hơn. Một ngày mới tới, nhiệt độ 25. Những ngày đang chờ có
nhiệt độ dưới 25 đều được trả lời ngay và rời hàng. Ngày nào nóng hơn thì chờ tiếp. Rồi ngày mới cũng vào
hàng chờ.

Vì những ngày lạnh hơn đã rời đi trước khi ngày mới vào, hàng chờ luôn **giảm dần từ đáy lên đỉnh**. Đó là
lý do nó có tên stack đơn điệu, và cũng là lý do ta chỉ cần nhìn đỉnh: đỉnh chưa được trả lời thì những
ngày bên dưới, vốn nóng hơn, cũng chưa.

## Vì sao là O(n)

Mỗi chỉ số vào stack đúng một lần và ra nhiều nhất một lần. Tổng số thao tác không quá `2n`, dù một bước có
thể lấy ra nhiều phần tử.

## Bốn biến thể

| Cần tìm | Stack giữ | Lấy ra khi |
|---|---|---|
| lớn hơn kế tiếp | giảm dần | đỉnh `<` phần tử mới |
| nhỏ hơn kế tiếp | tăng dần | đỉnh `>` phần tử mới |
| nhỏ hơn đứng trước | tăng dần | đỉnh `>=` phần tử mới, rồi đọc đỉnh |
| lớn hơn đứng trước | giảm dần | đỉnh `<=` phần tử mới, rồi đọc đỉnh |

# Ví dụ

## Ví dụ mẫu (I Do)

### 739. Daily Temperatures

Đề (tóm tắt): với mỗi ngày, còn bao nhiêu ngày nữa mới có ngày ấm hơn, hoặc 0 nếu không có. Đề gốc:
@@lc 739

@@func solutions.py daily_temperatures

Theo dõi với `[30, 28, 29, 31]`:

| Ngày | Nhiệt độ | Rời hàng chờ | Hàng chờ sau bước này |
|---|---|---|---|
| 0 | 30 | | `[0]` |
| 1 | 28 | | `[0, 1]` |
| 2 | 29 | ngày 1, đáp án 1 | `[0, 2]` |
| 3 | 31 | ngày 2, đáp án 1; ngày 0, đáp án 3 | `[3]` |

Stack lưu **chỉ số**, vì đề hỏi khoảng cách. Có chỉ số thì tra ra nhiệt độ, ngược lại thì không.

### 853. Car Fleet

Đề (tóm tắt): các xe chạy cùng chiều tới đích, không vượt nhau; xe đuổi kịp thì nhập thành một đoàn. Có mấy
đoàn tới đích? Đề gốc: @@lc 853

Xe phía trước không bị ai cản, nên xét từ xe **gần đích nhất**. Với mỗi xe, tính thời gian tới đích khi
đường trống. Nếu nó tới lâu hơn đoàn ngay trước thì nó không bao giờ đuổi kịp, và thành đoàn mới. Ngược lại,
nó nhập đoàn.

@@func solutions.py car_fleet

Bằng nhau thì vẫn nhập đoàn, vì gặp nhau đúng ở đích được tính là một đoàn. Sắp xếp O(n log n) là phần tốn
nhất. Stack ở đây chỉ dùng tới đỉnh, nên có thể thay bằng một biến và một bộ đếm.

## Cùng làm (We Do): giá trị lớn hơn kế tiếp

Với mỗi phần tử, trả về **giá trị** lớn hơn đầu tiên bên phải, hoặc -1:

```python
def next_greater(nums):
    result = [____] * len(nums)
    waiting = []
    for i, value in enumerate(nums):
        ____ waiting and nums[waiting[-1]] ____ value:
            result[____] = value
        waiting.append(____)
    return result
```

Gợi ý: phần tử nào còn nằm lại trong `waiting` khi hết vòng lặp? Giá trị ban đầu của `result` phải đúng cho
chúng.

Đáp án:

@@func solutions.py next_greater

## Tự làm (You Do)

1. `previous_smaller(nums)`: giá trị nhỏ hơn gần nhất **bên trái**, hoặc -1. Dùng bảng bốn biến thể.
2. **22. Generate Parentheses** (@@lc 22): sinh mọi chuỗi `n` cặp ngoặc đúng. Bài này không dùng stack đơn
   điệu; stack chỉ giữ chuỗi đang dựng. Khi nào được thêm `(`, khi nào được thêm `)`?

Lời giải:

@@func solutions.py previous_smaller,generate_parentheses

Ở bài 2, `stack.pop()` sau mỗi lời gọi trả chuỗi về trạng thái cũ để thử nhánh khác. Bài 038 học kỹ kỹ
thuật quay lui này.

# Khác ở Java và Node.js

**Java**: dùng `ArrayDeque<Integer>` với `push`, `pop`, `peek`, không dùng lớp `Stack` cũ. Khi so hai đỉnh
kiểu `Integer`, `==` so địa chỉ và chỉ đúng với số nhỏ từ -128 tới 127; ở đây ta tra `temperatures[i]` kiểu
`int` nên an toàn. Trong bài 853, `(target - position) / speed` là phép chia nguyên: phải ép sang `double`.

**Node.js**: mảng có `push` và `pop` sẵn; đỉnh là `waiting.at(-1)`. Với stack rỗng, nó trả `undefined`, và so
sánh với `undefined` luôn là `false`, nên quên kiểm tra rỗng thường không gây lỗi mà che mất ý định.

# Lỗi hay gặp

@@out misconceptions.py

1. **Lưu giá trị thay vì chỉ số** (`temperatures_by_value`): khi hai ngày cùng 30 độ, không biết đang nói
   ngày nào. `index` luôn trả về ngày đầu tiên.
2. **Dùng `if` thay cho `while`** (`next_greater_with_if`): số 4 trả lời được cho cả 1, 2, 3 nhưng chỉ một
   phần tử được lấy ra.
3. **Nhầm `<` với `<=`**: ở bài 739, ngày cùng nhiệt độ **không** phải ngày ấm hơn. Dùng `<=` sẽ trả lời quá
   sớm. Hãy thử với `[30, 30, 31]` trước khi nộp.

# Tóm tắt

- Dấu hiệu: đề hỏi phần tử lớn hơn hoặc nhỏ hơn **gần nhất** về một phía.
- Stack giữ các vị trí còn chờ câu trả lời; phần tử mới trả lời cho mọi vị trí nó thắng.
- Mỗi phần tử vào một lần, ra tối đa một lần, nên O(n).
- Lưu chỉ số; từ chỉ số suy ra được cả giá trị lẫn khoảng cách.

Bài tiếp theo: `033-binary-search-ii`, tìm nhị phân khi không có mảng nào để tìm.
=====QUIZ
# Quiz: Stack đơn điệu

Trả lời mà không mở lại bài.

1. Stack trong bài 739 chứa những ngày nào? Vì sao nhiệt độ trong đó giảm dần từ đáy lên đỉnh?
2. Chứng minh thuật toán là O(n) dù có vòng `while` bên trong.
3. Chạy tay `daily_temperatures([25, 24, 24, 26])`, ghi stack sau mỗi bước.
4. Khi hết mảng mà stack còn phần tử, chúng có ý nghĩa gì?
5. Cần "phần tử **nhỏ hơn** kế tiếp bên phải". Stack giữ thứ tự nào, lấy ra khi nào?
6. Vì sao lưu chỉ số tốt hơn lưu giá trị?
7. Bài Car Fleet: vì sao phải xét từ xe gần đích nhất?
8. Đổi `while` thành `if` trong `next_greater`. Cho một đầu vào làm lộ lỗi.

<details><summary>Đáp án gợi ý</summary>

1. Các ngày chưa gặp ngày ấm hơn. Ngày lạnh hơn ngày mới đã bị lấy ra trước khi ngày mới vào.
2. Mỗi chỉ số được thêm đúng một lần, lấy ra tối đa một lần: tổng không quá `2n`.
3. `[0]`, `[0, 1]`, `[0, 1, 2]`, `[3]`. Kết quả `[3, 2, 1, 0]`. Ngày 2 không lấy ngày 1 ra, vì 24 không ấm
   hơn 24.
4. Không có phần tử lớn hơn nào phía sau; giữ giá trị mặc định.
5. Tăng dần từ đáy lên đỉnh; lấy ra khi đỉnh lớn hơn phần tử mới.
6. Từ chỉ số suy ra giá trị và khoảng cách, và không nhầm khi có giá trị trùng.
7. Xe trước quyết định tốc độ của xe sau; xe gần đích nhất không bị ai cản.
8. `[2, 1, 3]`: chỉ số 1 được trả lời, chỉ số 0 vẫn là -1.

</details>
