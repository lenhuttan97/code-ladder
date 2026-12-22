---
title: "Tự cài các thuật toán sắp xếp"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L0-beginner/007-searching-and-sorting-ideas
  - tracks/dsa/core/L1-junior/008-dynamic-array
status: verified
scene3d: null
sources:
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # selection, insertion, merge sort
  - https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts  # tính ổn định
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Arrays.html  # sort cho int[] và Object[]
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài insertion sort, selection sort, merge sort, quick sort.
- Đếm số lần so sánh để thấy O(n²) và O(n log n) khác nhau thế nào.
- Giải thích sắp xếp ổn định và chỉ ra thuật toán nào ổn định.
- Nêu trường hợp xấu nhất của quick sort và cách tránh.

# Giải thích

Bài 007 so ý tưởng của vài cách sắp xếp. Trong công việc bạn sẽ gọi `sorted()`, nhưng tự cài một lần giúp hiểu hai ý dùng lại khắp nơi: **trộn hai dãy đã
sắp** và **chia quanh một chốt**.

## 1. Hai cách O(n²)

- **Selection sort**: tìm nhỏ nhất trong phần còn lại, đổi chỗ về đầu. Luôn so khoảng n²/2 lần, dù mảng đã sắp sẵn.
- **Insertion sort**: phần bên trái luôn có thứ tự; lấy phần tử kế, chèn vào đúng chỗ. Mảng gần như có thứ tự thì chỉ O(n).

## 2. Merge sort: chia đôi, trộn lại

Chia đôi tới khi còn một phần tử, rồi **trộn** hai nửa đã sắp: so hai phần tử đầu, lấy cái nhỏ hơn. Có khoảng log n tầng, mỗi tầng trộn tổng cộng n phần
tử: O(n log n) trong **mọi** trường hợp. Giá phải trả là O(n) bộ nhớ.

## 3. Quick sort: chia quanh chốt

Chọn một **chốt** (pivot), dồn phần nhỏ hơn sang trái, lớn hơn sang phải, rồi làm tiếp với từng bên. Chốt chia đều thì O(n log n). Chốt luôn là nhỏ nhất hay
lớn nhất thì một bên rỗng, thành O(n²). Chọn chốt **ngẫu nhiên** khiến chuyện đó gần như không xảy ra.

## 4. Ổn định

Sắp xếp **ổn định** giữ nguyên thứ tự ban đầu của các phần tử bằng nhau. Cần khi sắp theo hai tiêu chí bằng hai lượt. Insertion và merge sort ổn định;
selection và quick sort trên mảng thì không, vì chúng đổi chỗ các phần tử ở xa nhau.

| Thuật toán | Trung bình | Xấu nhất | Bộ nhớ thêm | Ổn định |
|---|---|---|---|---|
| Selection | O(n²) | O(n²) | O(1) | không |
| Insertion | O(n²) | O(n²), gần có thứ tự: O(n) | O(1) | có |
| Merge | O(n log n) | O(n log n) | O(n) | có |
| Quick | O(n log n) | O(n²) | O(log n) | không |

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `sorts.py`

```python
def selection_sort(items):
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]


def insertion_sort(items):
    for i in range(1, len(items)):
        value = items[i]
        j = i
        while j > 0 and items[j - 1] > value:
            items[j] = items[j - 1]
            j -= 1
        items[j] = value


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def merge_sort(items):
    if len(items) <= 1:
        return items[:]
    middle = len(items) // 2
    return merge(merge_sort(items[:middle]), merge_sort(items[middle:]))


if __name__ == "__main__":
    for sort in (selection_sort, insertion_sort):
        numbers = [5, 2, 9, 2]
        sort(numbers)
        print(sort.__name__, numbers)
    print("merge", merge([2, 5], [2, 9]))
    print("merge_sort", merge_sort([5, 2, 9, 2]))
```

Kết quả:

```text
selection_sort [2, 2, 5, 9]
insertion_sort [2, 2, 5, 9]
merge [2, 2, 5, 9]
merge_sort [2, 2, 5, 9]
```

Vì sao viết thế này?

- `insertion_sort` cất `value` ra ngoài rồi mới dời, vì ô `i` sẽ bị ghi đè. Điều kiện là `>` chứ không phải `>=`: phần tử bằng nhau không vượt qua nhau, nhờ vậy
  ổn định.
- `merge` dùng `<=`: bằng nhau thì lấy bên trái trước. Đổi thành `<` là mất tính ổn định.
- Hết một bên thì phần còn lại của bên kia đã có thứ tự, nối thẳng vào.
- `merge_sort` trả về list mới; hai hàm đầu sửa tại chỗ.

## Đếm số lần so sánh: `count_comparisons.py`

```python
import random

from sorts import insertion_sort, merge_sort, selection_sort


class Counted:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.comparisons += 1
        return self.value < other.value

    def __le__(self, other):
        Counted.comparisons += 1
        return self.value <= other.value


def comparisons(sort, values):
    Counted.comparisons = 0
    sort([Counted(value) for value in values])
    return Counted.comparisons


n = 1000
shuffled = random.Random(1).sample(range(n), n)
for sort in (selection_sort, insertion_sort, merge_sort):
    mixed = comparisons(sort, shuffled)
    ordered = comparisons(sort, range(n))
    print(f"{sort.__name__}: hơn 100 nghìn lần: {mixed > 100_000}, đã sắp sẵn: {ordered}")
```

Kết quả:

```text
selection_sort: hơn 100 nghìn lần: True, đã sắp sẵn: 499500
insertion_sort: hơn 100 nghìn lần: True, đã sắp sẵn: 999
merge_sort: hơn 100 nghìn lần: False, đã sắp sẵn: 4932
```

Selection sort so 499500 lần dù mảng đã có thứ tự. Insertion sort chỉ 999. Merge sort với 1000 phần tử chưa tới 10 nghìn lần.

## Cùng làm (We Do): `we_do_quick_sort.py`

Yêu cầu: quick sort tại chỗ với chốt ngẫu nhiên. `partition` đưa chốt về cuối, dồn các phần tử nhỏ hơn chốt lên đầu, rồi đặt chốt vào giữa.

Điền các chỗ trống. Gợi ý: `boundary` là số phần tử nhỏ hơn chốt đã dồn được.

```python
def partition(items, low, high):
    pivot_index = random.randint(low, high)
    items[pivot_index], items[high] = items[high], items[pivot_index]
    boundary = low
    for i in range(low, high):
        if items[i] < ____:
            items[i], items[boundary] = items[boundary], items[i]
            ____
    items[boundary], items[high] = items[high], items[boundary]
    return ____


def quick_sort(items, low, high):
    if ____:
        return
    pivot = partition(items, low, high)
    quick_sort(items, low, ____)
    quick_sort(items, ____, high)
```

Đáp án (`we_do_quick_sort.py`):

```python
import random


def partition(items, low, high):
    pivot_index = random.randint(low, high)
    items[pivot_index], items[high] = items[high], items[pivot_index]
    boundary = low
    for i in range(low, high):
        if items[i] < items[high]:
            items[i], items[boundary] = items[boundary], items[i]
            boundary += 1
    items[boundary], items[high] = items[high], items[boundary]
    return boundary


def quick_sort(items, low, high):
    if low >= high:
        return
    pivot = partition(items, low, high)
    quick_sort(items, low, pivot - 1)
    quick_sort(items, pivot + 1, high)


if __name__ == "__main__":
    numbers = [5, 2, 9, 2, 7]
    quick_sort(numbers, 0, len(numbers) - 1)
    print(numbers)
```

Kết quả:

```text
[2, 2, 5, 7, 9]
```

Sau `partition`, chốt đã ở đúng vị trí cuối cùng của nó, nên hai lời gọi sau bỏ nó ra. Đây là lý do chắc chắn dừng.

## Tự làm (You Do)

1. **`you_do_1_stable.py`** — xếp các cặp `(tên, điểm)` theo điểm bằng insertion sort (so `điểm`). Dữ liệu `An 8`, `Bình 7`, `Chi 8`, `Dũng 7`. Kết quả:
   `Bình Dũng An Chi`.
2. **`you_do_2_merge_k.py`** — trộn ba dãy đã sắp `[1, 7]`, `[2, 8]`, `[3]` bằng cách dùng lại `merge`. Kết quả: `[1, 2, 3, 7, 8]`.
3. **`you_do_3_worst_quick.py`** — sửa `partition` luôn chọn phần tử cuối làm chốt và đếm số lần so trên mảng đã sắp 200 phần tử. Kết quả: `19900`.

# Khác ở Java và Node.js

**Python**: `sorted()` và `list.sort()` ổn định, xấu nhất O(n log n), và rất nhanh với dữ liệu có đoạn sẵn thứ tự.

**Java**: `Arrays.sort(int[])` dùng một loại quick sort, không ổn định (với số thì không ai phân biệt được). `Arrays.sort` cho đối tượng và `List.sort` thì ổn định.

**Node.js**: `sort()` ổn định và sửa tại chỗ, nhưng mặc định so theo **chuỗi**:

```javascript
[10, 9, 1].sort();                // [1, 10, 9]
[10, 9, 1].sort((a, b) => a - b); // [1, 9, 10]
```

# Lỗi hay gặp

## 1. Trộn mà quên phần còn lại

Đoạn này làm mất phần tử (`wrong_merge.py`):

```python
def merge(left, right):
    result = []
    while left and right:
        if left[0] <= right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    return result


print(merge([2, 5], [3, 9]))
```

Kết quả:

```text
[2, 3, 5]
```

Vì sao: `left` hết trước, số 9 còn trong `right` bị bỏ. Cách sửa: `return result + left + right`. Kiểm tra nhanh: độ dài kết quả phải bằng tổng độ dài hai bên.

## 2. Đệ quy cả chốt

Sai (`broken_quick_forever.py`):

```python
def quick_sort(items):
    if len(items) <= 1:
        return items
    pivot = items[0]
    small = [x for x in items if x <= pivot]
    large = [x for x in items if x > pivot]
    return quick_sort(small) + quick_sort(large)


print(quick_sort([3, 1, 2]))
```

Lỗi thật:

```text
RecursionError: maximum recursion depth exceeded
```

Vì sao: 3 là lớn nhất nên `small` vẫn là cả mảng, bài toán không nhỏ đi. Cách sửa: tách chốt ra, `quick_sort(small) + [pivot] + quick_sort(large)` với `small` lấy từ
`items[1:]`.

## 3. Nhầm sửa tại chỗ với trả về mới

`numbers = insertion_sort(numbers)` cho `None`, vì hàm sửa tại chỗ và không `return`. Cách sửa: gọi rồi dùng lại `numbers`, hoặc dùng hàm trả về list mới.

# Tóm tắt

- Selection và insertion sort O(n²); insertion rất nhanh khi gần có thứ tự.
- Merge sort O(n log n) mọi trường hợp, ổn định, tốn O(n) bộ nhớ.
- Quick sort trung bình O(n log n), chốt ngẫu nhiên để tránh O(n²), không ổn định.
- Khi làm việc thật, dùng hàm có sẵn của ngôn ngữ.

Bài tiếp theo: `014-recursion-and-divide-conquer` — cách nghĩ đứng sau merge sort và quick sort.
