---
title: "Tìm kiếm nhị phân trong bài toán"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/012-binary-search-impl
  - tracks/dsa/core/L1-junior/019-two-pointers
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/binary-search/
  - https://leetcode.com/problems/search-a-2d-matrix/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra binary search ngay cả khi đề không đưa ra một mảng phẳng.
- Giải LeetCode 704 và 74.
- Đổi chỉ số một chiều sang hàng và cột.
- Tìm "điểm đổi" trong dãy sai...sai đúng...đúng.

# Giải thích

Bài 012 đã viết binary search đúng biên. Bài này trả lời câu "lúc nào dùng được". Điều kiện thật sự không phải là "mảng đã sắp" mà rộng hơn: nhìn vào giữa thì **biết chắc bỏ được nửa nào**.

## 1. Dấu hiệu

- Dữ liệu có thứ tự, đề đòi O(log n).
- Có một câu hỏi đúng/sai mà khi đã đúng thì đúng mãi: "phiên bản này có lỗi chưa?", "tốc độ này đủ nhanh chưa?".

## 2. Điểm đổi

Dãy câu trả lời dạng `sai sai sai đúng đúng`. Tìm chữ `đúng` đầu tiên chính là `lower_bound` ở bài 012: đúng thì giữ `mid` (`high = mid`), sai thì bỏ (`low = mid + 1`).

## 3. Bảng là mảng dài gập lại

Bảng `R` hàng `C` cột, mỗi hàng tăng dần và đầu hàng sau lớn hơn cuối hàng trước: nối các hàng lại được một mảng tăng dần dài `R × C`. Phần tử thứ `i` nằm ở hàng `i // C`, cột `i % C`. Không cần nối thật.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 704. Binary Search

Đề (tóm tắt): mảng tăng dần không trùng, trả về vị trí của `target` hoặc `-1`, trong O(log n). Đề gốc: https://leetcode.com/problems/binary-search/

File `search.py`:

```python
def search(numbers, target):
    low, high = 0, len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == target:
            return middle
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def first_true(low, high, check):
    """Smallest value in low..high with check(value); check(high) must hold."""
    while low < high:
        middle = (low + high) // 2
        if check(middle):
            high = middle
        else:
            low = middle + 1
    return low


if __name__ == "__main__":
    print(search([-3, 0, 4, 9], 9), search([-3, 0, 4, 9], 5))
    print("Bản lỗi đầu tiên:", first_true(1, 100, lambda version: version >= 37))
```

Kết quả:

```text
3 -1
Bản lỗi đầu tiên: 37
```

`first_true` không đụng tới mảng nào. Nó chỉ cần một câu hỏi đúng/sai; ở đây tối đa 7 lần hỏi cho 100 phiên bản.

## Cùng làm (We Do): 74. Search a 2D Matrix

Đề (tóm tắt): bảng như mục 3, `target` có trong đó không? Cần O(log(R × C)). Đề gốc: https://leetcode.com/problems/search-a-2d-matrix/

Điền các chỗ trống. Gợi ý: chia cho số **cột**, không phải số hàng.

```python
def search_matrix(matrix, target):
    rows, columns = len(matrix), len(matrix[0])
    low, high = 0, ____
    while low <= high:
        middle = (low + high) // 2
        value = matrix[____][____]
        if value == target:
            return True
        if value < target:
            ____
        else:
            ____
    return False
```

Đáp án (`we_do_matrix.py`):

```python
def search_matrix(matrix, target):
    rows, columns = len(matrix), len(matrix[0])
    low, high = 0, rows * columns - 1
    while low <= high:
        middle = (low + high) // 2
        value = matrix[middle // columns][middle % columns]
        if value == target:
            return True
        if value < target:
            low = middle + 1
        else:
            high = middle - 1
    return False


if __name__ == "__main__":
    matrix = [[1, 3, 5], [7, 9, 11]]
    print(search_matrix(matrix, 9), search_matrix(matrix, 4))
```

Kết quả:

```text
True False
```

`divmod(middle, columns)` trả về cả hàng lẫn cột trong một lần. Chỉ khác bản gốc ở dòng lấy `value`.

## Tự làm (You Do)

1. **`you_do_1_insert.py`** — mảng tăng dần, trả về vị trí của `target`, không có thì vị trí cần chèn. Dùng `first_true`. Với `[1, 3, 5]`: 3, 4, 9. Kết quả: `1 2 3`.
2. **`you_do_2_rotated_min.py`** — mảng tăng dần bị xoay, như `[4, 5, 1, 2, 3]`, không trùng. Tìm số nhỏ nhất trong O(log n). Gợi ý: so ô giữa với ô **cuối**. Kết quả: `1`.
3. **`you_do_3_speed.py`** — có các chồng sách `[3, 6, 7]`, mỗi giờ đọc tối đa `k` cuốn của **một** chồng. Tìm `k` nhỏ nhất để xong trong 5 giờ. Gợi ý: `k` đủ thì mọi số lớn hơn cũng đủ. Kết quả: `4`.

# Khác ở Java và Node.js

**Java**: `rows * columns` có thể tràn `int` với bảng rất lớn. `Arrays.binarySearch` chỉ dùng cho mảng một chiều.

**Node.js**: nhớ `Math.floor((low + high) / 2)` và `Math.floor(middle / columns)`.

# Lỗi hay gặp

## 1. Chia cho số hàng

Sai (`broken_rows.py`):

```python
matrix = [[1, 3, 5], [7, 9, 11]]
rows, columns = 2, 3
middle = 5
print(matrix[middle // rows][middle % rows])
```

Lỗi thật:

```text
IndexError: list index out of range
```

Vì sao: mỗi hàng dài `columns` ô, nên đủ `columns` ô mới xuống hàng. Bảng vuông thì lỗi này không lộ ra. Cách sửa: chia cho `columns`; luôn thử bảng **không** vuông.

## 2. Dùng khi câu trả lời không "đúng mãi"

Đoạn này trả về kết quả sai (`wrong_not_monotonic.py`):

```python
from search import first_true

answers = [False, True, False, False, True]
print(first_true(0, 4, lambda i: answers[i]))
```

Kết quả:

```text
4
```

Vì sao: `True` đầu tiên ở vị trí 1, nhưng ô giữa là `False` nên nửa trái bị bỏ. Cách sửa: trước khi dùng, tự chứng minh "đã đúng thì đúng mãi".

## 3. Trộn hai kiểu biên

`high = middle` đi với `while low < high`; `high = middle - 1` đi với `while low <= high`. Trộn lẫn thì lặp mãi hoặc bỏ sót. Cách sửa: chọn một trong hai khuôn ở `search.py` và giữ nguyên.

# Tóm tắt

- Dùng được khi nhìn giữa là bỏ chắc một nửa.
- Tìm chính xác: `<=`, `±1`. Tìm điểm đổi: `<`, `high = middle`.
- Bảng gập: hàng `i // C`, cột `i % C`.

Bài tiếp theo: `022-sliding-window` — đoạn con liên tiếp thỏa điều kiện.
