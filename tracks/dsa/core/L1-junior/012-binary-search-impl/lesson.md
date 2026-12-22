---
title: "Tự cài binary search đúng biên"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/007-searching-and-sorting-ideas
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # binary search
  - https://docs.python.org/3/library/bisect.html  # bisect_left, bisect_right
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html  # binarySearch
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết binary search bản lặp và bản đệ quy, đúng với mảng 0, 1, 2 phần tử.
- Phát biểu bất biến của vòng lặp và dùng nó để chọn `<` hay `<=`, `mid` hay `mid + 1`.
- Tìm vị trí **đầu tiên** của một giá trị bị lặp.
- Dùng `bisect` của thư viện chuẩn.

# Giải thích

Bài 007 cho thấy ý tưởng: mảng đã sắp xếp thì nhìn vào giữa, bỏ được một nửa. Một triệu phần tử chỉ cần khoảng 20 lần nhìn. Ý tưởng dễ, nhưng code
rất hay sai một đơn vị ở biên. Ta tránh bằng một câu phát biểu rõ ràng.

## 1. Bất biến

**Bất biến** là điều đúng trước mỗi vòng lặp. Ta chọn:

> Nếu `target` có trong mảng, nó nằm trong đoạn từ `low` tới `high`, **tính cả hai đầu**.

Mọi quyết định suy ra từ câu này:

- Bắt đầu: `low = 0`, `high = len(a) - 1`, vì cả mảng đều có thể.
- Còn tìm khi đoạn chưa rỗng: `low <= high`. Đoạn một phần tử (`low == high`) vẫn phải xem.
- `a[mid] < target`: `mid` và mọi thứ bên trái bị loại, nên `low = mid + 1`.
- `a[mid] > target`: `high = mid - 1`.

## 2. Vì sao chắc chắn dừng

Mỗi vòng, đoạn ngắn đi ít nhất một ô vì `mid` luôn bị loại. Viết `low = mid` thì khi `low == mid`, đoạn không ngắn đi và lặp mãi.

## 3. Tìm biên trái

Mảng `[1, 3, 3, 3, 7]` có ba số 3. Bản trên trả về một số 3 nào đó. Hay dùng hơn là câu hỏi "**vị trí đầu tiên có giá trị >= target**". Vị trí này
luôn tồn tại (có thể là `len(a)`), và cũng là chỗ cần chèn để mảng vẫn có thứ tự.

Với câu hỏi này, dùng đoạn **nửa mở**: đáp án nằm trong `[low, high]` với `high` bắt đầu từ `len(a)`, dừng khi `low == high`, và `a[mid] >= target`
thì `high = mid`, giữ lại `mid` vì nó có thể là đáp án.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `binary_search.py`

```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def trace(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        print(f"đoạn {low}-{high}, xem ô {mid} = {items[mid]}")
        if items[mid] == target:
            return
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    print("đoạn rỗng, không có")


if __name__ == "__main__":
    prices = [5, 8, 12, 20, 35, 50, 90]
    trace(prices, 35)
    trace(prices, 6)
    print(binary_search(prices, 35), binary_search(prices, 6), binary_search([], 1))
```

Kết quả:

```text
đoạn 0-6, xem ô 3 = 20
đoạn 4-6, xem ô 5 = 50
đoạn 4-4, xem ô 4 = 35
đoạn 0-6, xem ô 3 = 20
đoạn 0-2, xem ô 1 = 8
đoạn 0-0, xem ô 0 = 5
đoạn rỗng, không có
4 -1 -1
```

Vì sao viết thế này?

- Lần tìm 35 kết thúc ở đoạn `4-4`. Với `while low < high`, vòng lặp dừng trước đó và trả về `-1` sai.
- Mảng trống: `high = -1`, `0 <= -1` sai ngay, không đọc ô nào.
- `trace` làm đúng các bước của `binary_search` và in ra; khi nghi sai biên, hãy in ba số `low`, `mid`, `high` như vậy.

Thời gian O(log n), bộ nhớ O(1).

## Cùng làm (We Do): `we_do_lower_bound.py`

Yêu cầu: viết `lower_bound(items, target)` trả về vị trí đầu tiên có giá trị `>= target`, và bản đệ quy của binary search.

Điền các chỗ trống. Gợi ý: đọc lại mục 3, `mid` có thể là đáp án thì được loại nó không?

```python
def lower_bound(items, target):
    low, high = 0, ____
    while ____:
        mid = (low + high) // 2
        if items[mid] < target:
            low = ____
        else:
            high = ____
    return low


def search_recursive(items, target, low, high):
    if ____:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return search_recursive(items, target, ____, high)
    return search_recursive(items, target, low, ____)
```

Đáp án (`we_do_lower_bound.py`):

```python
def lower_bound(items, target):
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def search_recursive(items, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return search_recursive(items, target, mid + 1, high)
    return search_recursive(items, target, low, mid - 1)


if __name__ == "__main__":
    scores = [1, 3, 3, 3, 7]
    print([lower_bound(scores, target) for target in [0, 3, 5, 9]])
    print(search_recursive(scores, 7, 0, len(scores) - 1))
```

Kết quả:

```text
[0, 1, 4, 5]
4
```

`high = mid` mà vẫn dừng: `mid` làm tròn xuống nên luôn nhỏ hơn `high` khi `low < high`, đoạn vẫn ngắn lại. Bản đệ quy có trường hợp cơ sở là đoạn
rỗng, và tốn O(log n) bộ nhớ cho call stack.

## Tự làm (You Do)

1. **`you_do_1_count.py`** — đếm số lần xuất hiện của `target` trong mảng đã sắp xếp bằng hai lần gọi `lower_bound` (số nguyên). Với `[1, 3, 3, 3, 7]`,
   đếm 3 và 4. Kết quả: `3`, `0`.
2. **`you_do_2_bisect.py`** — dùng `bisect.insort` thêm 6 vào `[1, 4, 9]` mà vẫn giữ thứ tự. Kết quả: `[1, 4, 6, 9]`.
3. **`you_do_3_sqrt.py`** — tìm phần nguyên của căn bậc hai bằng binary search trên các số `0..n`. Với 26 và 0. Kết quả: `5`, `0`.

# Khác ở Java và Node.js

**Java**: `(low + high) / 2` có thể tràn `int` với mảng rất lớn; viết `low + (high - low) / 2`. `Arrays.binarySearch(a, x)` có sẵn: không tìm thấy thì
trả về `-(vị trí chèn) - 1`, luôn âm. Có phần tử trùng thì không bảo đảm trả về cái nào.

**Node.js**: không có sẵn. Chia hai cho số thực, phải làm tròn: `Math.floor((low + high) / 2)`. Quên thì `mid = 2.5` và `a[2.5]` là `undefined`. Nhớ rằng
`sort()` của JavaScript mặc định so theo chuỗi; sắp số phải viết `a.sort((x, y) => x - y)` trước khi tìm.

# Lỗi hay gặp

## 1. `while low < high` với đoạn tính cả hai đầu

Đoạn này bỏ sót phần tử (`wrong_strict.py`):

```python
def search(items, target):
    low, high = 0, len(items) - 1
    while low < high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


print([search([5, 8, 12], target) for target in [5, 8, 12]])
```

Kết quả:

```text
[-1, 1, -1]
```

Vì sao: đoạn còn một phần tử thì dừng mà chưa xem. Cách sửa: `<=`. Kiểm tra bằng cách tìm **mọi** phần tử của một mảng nhỏ, như trên.

## 2. Mảng chưa sắp xếp

Đoạn này trả về sai (`wrong_unsorted.py`):

```python
from binary_search import binary_search

print(binary_search([30, 5, 20, 10, 40], 5))
```

Kết quả:

```text
-1
```

Vì sao: ô giữa là 20 > 5 nên bỏ nửa phải, rồi ô 0 là 30 > 5 nên bỏ tiếp; số 5 ở ô 1 bị loại vì phép loại chỉ đúng khi mảng có thứ tự. Cách sửa: sắp xếp
trước. Chỉ tìm một lần thì duyệt thẳng O(n) còn rẻ hơn sắp xếp O(n log n).

## 3. `low = mid`

Với `low = 3`, `high = 4`: `mid = 3`, `low = mid` vẫn là 3, lặp mãi. Cách sửa: `low = mid + 1`.

# Tóm tắt

- Viết bất biến trước; các biên suy ra từ đó.
- Đoạn tính cả hai đầu: `low <= high`, `mid + 1`, `mid - 1`.
- Tìm biên trái: `high = len(a)`, `low < high`, `high = mid`.
- O(log n); mảng phải có thứ tự; thư viện có `bisect`.

Bài tiếp theo: `013-basic-sorts` — tự cài các thuật toán sắp xếp.
