---
title: "Đệ quy và chia để trị trong code"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/004-recursion
  - tracks/dsa/core/L1-junior/013-basic-sorts
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # recursion, divide and conquer
  - https://docs.python.org/3/library/sys.html#sys.setrecursionlimit  # giới hạn độ sâu
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết hàm đệ quy theo ba câu hỏi: trường hợp cơ sở, bài toán nhỏ hơn, cách ghép.
- Vẽ cây đệ quy và tính tổng công việc theo từng tầng.
- Nhận ra bài toán chia để trị và viết ba bước chia, trị, ghép.
- Đổi đệ quy đuôi sang vòng lặp khi độ sâu quá lớn.

# Giải thích

Merge sort ở bài 013 gọi chính nó hai lần. Bài này tách cách nghĩ đó ra để dùng cho bài khác.

## 1. Ba câu hỏi

Trước khi gõ, trả lời:

1. **Cơ sở**: đầu vào nhỏ tới đâu thì biết ngay đáp án?
2. **Nhỏ hơn**: gọi lại với đầu vào nào để tiến về cơ sở?
3. **Ghép**: giả sử lời gọi đó đã trả lời đúng, cần làm gì thêm?

Câu 3 là chỗ khó với người mới. Đừng lần theo mọi lời gọi trong đầu. Hãy **tin** lời gọi nhỏ đúng như mô tả của hàm, và chỉ lo phần ghép.

## 2. Cây đệ quy

Mỗi nút là một lời gọi, nút con là các lời gọi nó tạo ra. Từ cây đọc được:

- **Độ sâu** của cây: số lời gọi chờ cùng lúc, cũng là bộ nhớ call stack.
- **Tổng thời gian**: cộng công việc của mọi nút.

Merge sort với 8 phần tử: tầng 0 có một nút xử lý 8, tầng 1 có hai nút xử lý 4, tầng 2 có bốn nút xử lý 2. Tầng nào cũng cộng thành 8, và có log₂ 8 tầng
phải trộn.

## 3. Chia để trị

**Chia để trị** (divide and conquer) là đệ quy có ba bước: chia thành vài phần cùng dạng, giải từng phần, ghép kết quả. Hợp khi các phần **không phụ thuộc
nhau**. Nếu các phần bị trùng lặp nhiều, như Fibonacci, thì đó là chuyện của quy hoạch động (bài 026).

## 4. Độ sâu có giới hạn

Python mặc định dừng ở khoảng 1000 lời gọi lồng nhau với `RecursionError`. Chia đôi thì một tỷ phần tử cũng chỉ sâu 30. Còn giảm từng phần tử một thì sâu
bằng `n`; khi đó nên dùng vòng lặp.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `find_max.py`

Tìm số lớn nhất theo hai kiểu đệ quy, kèm độ sâu.

```python
def max_one_by_one(items, start=0, depth=1):
    if start == len(items) - 1:
        return items[start], depth
    rest, deepest = max_one_by_one(items, start + 1, depth + 1)
    return max(items[start], rest), deepest


def max_by_halves(items, low, high, depth=1):
    if low == high:
        return items[low], depth
    middle = (low + high) // 2
    left, left_depth = max_by_halves(items, low, middle, depth + 1)
    right, right_depth = max_by_halves(items, middle + 1, high, depth + 1)
    return max(left, right), max(left_depth, right_depth)


if __name__ == "__main__":
    print(max_one_by_one([3, 9, 2, 7]))
    print(max_by_halves([3, 9, 2, 7], 0, 3))
    numbers = list(range(512))
    print("Từng phần tử, sâu", max_one_by_one(numbers)[1])
    print("Chia đôi, sâu", max_by_halves(numbers, 0, 511)[1])
```

Kết quả:

```text
(9, 4)
(9, 3)
Từng phần tử, sâu 512
Chia đôi, sâu 10
```

Vì sao viết thế này?

- Cơ sở của cả hai: còn một phần tử thì nó là lớn nhất. Mảng trống không có đáp án nên không được phép gọi.
- Ghép: lớn nhất của cả hai phần là `max` của hai kết quả. Ta tin `rest`, `left`, `right` đã đúng.
- Truyền chỉ số `low`, `high` thay vì cắt `items[:middle]`; cắt mảng là chép, tốn thêm O(n) mỗi tầng.
- Cả hai đều O(n) thời gian: phần tử nào cũng phải xem. Khác nhau ở độ sâu: 512 so với 10.

## Cùng làm (We Do): `we_do_power.py`

Yêu cầu: tính `base ** exponent` (số mũ nguyên không âm) với ít phép nhân. Mẹo: `a^10 = (a^5)²`, và `a^5 = a · (a^2)²`.

Điền các chỗ trống. Gợi ý: gọi đệ quy **một** lần rồi dùng kết quả hai lần.

```python
def power(base, exponent):
    if ____:
        return 1
    half = power(base, ____)
    if exponent % 2 == 0:
        return ____
    return ____
```

Đáp án (`we_do_power.py`):

```python
multiplications = 0


def multiply(a, b):
    global multiplications
    multiplications += 1
    return a * b


def power(base, exponent):
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    square = multiply(half, half)
    if exponent % 2 == 0:
        return square
    return multiply(square, base)


if __name__ == "__main__":
    print(power(2, 10))
    multiplications = 0
    assert power(3, 1000) == 3**1000
    print("Số phép nhân cho mũ 1000:", multiplications)
```

Kết quả:

```text
1024
Số phép nhân cho mũ 1000: 16
```

Nhân lần lượt cần 1000 phép. Ở đây mỗi tầng chia đôi số mũ nên có 10 tầng, mỗi tầng một hoặc hai phép nhân: O(log n). Viết
`power(base, e // 2) * power(base, e // 2)` thì gọi hai lần, cây phình ra và trở lại O(n).

## Tự làm (You Do)

1. **`you_do_1_digits.py`** — tính tổng các chữ số của một số nguyên không âm bằng đệ quy. Với 9045 và 7. Kết quả: `18`, `7`.
2. **`you_do_2_count_less.py`** — chia để trị: đếm số phần tử nhỏ hơn `limit` trong mảng, mảng trống trả về 0. Với `[4, 9, 1, 7]`, giới hạn 5. Kết quả: `2`.
3. **`you_do_3_inversions.py`** — đếm số cặp ngược thứ tự (`i < j` mà `a[i] > a[j]`) bằng cách sửa merge sort: khi lấy phần tử bên phải, mọi phần tử còn lại
   bên trái đều lớn hơn nó. Với `[3, 1, 2]` và `[4, 3, 2, 1]`. Kết quả: `2`, `6`.

# Khác ở Java và Node.js

**Java**: không có giới hạn 1000; hết bộ nhớ của stack thì ném `StackOverflowError`, thường ở vài nghìn tới vài chục nghìn tầng. Không nên bắt lỗi này để chạy
tiếp.

**Node.js**: báo `RangeError: Maximum call stack size exceeded`, thường quanh mười nghìn tầng, tùy kích thước mỗi lời gọi. Cả hai ngôn ngữ đều không tự đổi đệ
quy đuôi thành vòng lặp trong thực tế.

# Lỗi hay gặp

## 1. Quên `return` ở lời gọi đệ quy

Đoạn này không báo lỗi mà trả về `None` (`wrong_no_return.py`):

```python
def last_digit_sum(n):
    if n < 10:
        return n
    last_digit_sum(sum(int(digit) for digit in str(n)))


print(last_digit_sum(7))
print(last_digit_sum(48))
```

Kết quả:

```text
7
None
```

Vì sao: lời gọi bên trong tính đúng nhưng kết quả bị bỏ. Cách sửa: `return last_digit_sum(...)`.

## 2. Bài toán không nhỏ đi

Sai (`broken_no_progress.py`):

```python
def total(items, low, high):
    if low > high:
        return 0
    middle = (low + high) // 2
    return total(items, low, middle) + total(items, middle + 1, high)


print(total([5], 0, 0))
```

Lỗi thật:

```text
RecursionError: maximum recursion depth exceeded
```

Vì sao: với `low == high == 0`, `total(items, 0, 0)` gọi lại chính `total(items, 0, 0)`. Cách sửa: thêm cơ sở một phần tử, `if low == high: return items[low]`.

## 3. Đệ quy quá sâu với dữ liệu lớn

Đoạn này hỏng khi mảng dài (`broken_too_deep.py`):

```python
from find_max import max_one_by_one

max_one_by_one(list(range(100_000)))
```

Lỗi thật:

```text
RecursionError: maximum recursion depth exceeded
```

Vì sao: sâu bằng số phần tử. Cách sửa: vòng lặp hoặc chia đôi. Tăng giới hạn bằng `sys.setrecursionlimit` chỉ dời vấn đề đi, và có thể làm cả tiến trình sập.

# Tóm tắt

- Ba câu hỏi: cơ sở, nhỏ hơn, ghép; tin lời gọi nhỏ.
- Cây đệ quy: độ sâu là bộ nhớ, tổng mọi nút là thời gian.
- Chia để trị hợp khi các phần độc lập.
- Dùng một kết quả hai lần thì gọi một lần rồi cất lại.

Bài tiếp theo: `015-binary-tree-and-bst-impl` — cấu trúc mà bản thân nó đã đệ quy.
