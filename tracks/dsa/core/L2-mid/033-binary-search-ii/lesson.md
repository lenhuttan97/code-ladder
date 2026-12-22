---
title: "Tìm nhị phân trên đáp án: đoán, thử, thu hẹp"
track: dsa/core
level: L2
prereqs:
  - tracks/dsa/core/L1-junior/021-binary-search
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/koko-eating-bananas/
  - https://leetcode.com/problems/search-in-rotated-sorted-array/
  - https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
  - https://leetcode.com/problems/time-based-key-value-store/
  - https://docs.python.org/3/library/bisect.html
video:
  youtube: null
  tiktok: null
---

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

Lời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.
Các đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.

## Ví dụ mẫu (I Do)

### 875. Koko Eating Bananas

Đề (tóm tắt): có vài đống chuối và `hours` giờ. Mỗi giờ chọn một đống, ăn tối đa `speed` quả; hết đống thì
nghỉ phần còn lại của giờ đó. Tìm `speed` nhỏ nhất để ăn hết kịp giờ. Đề gốc: https://leetcode.com/problems/koko-eating-bananas/

Ba bước: tìm miền, viết hàm kiểm tra, dùng khung.

- Miền: chậm nhất là 1. Nhanh nhất cần xét là `max(piles)`, vì nhanh hơn nữa mỗi đống vẫn mất một giờ.
- Kiểm tra: mỗi đống mất `pile / speed` giờ, làm tròn **lên**.

```python
def min_eating_speed(piles: list[int], hours: int) -> int:
    def can_finish(speed: int) -> bool:
        return sum((pile + speed - 1) // speed for pile in piles) <= hours

    low, high = 1, max(piles)
    while low < high:
        middle = (low + high) // 2
        if can_finish(middle):
            high = middle
        else:
            low = middle + 1
    return low
```

Thời gian O(n log m) với `m` là đống lớn nhất. Đống một tỷ quả cũng chỉ cần khoảng 30 lần thử.

### 153. Find Minimum in Rotated Sorted Array

Đề (tóm tắt): mảng tăng dần, không trùng, bị xoay một số vị trí. Tìm số nhỏ nhất trong O(log n). Đề gốc:
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Mảng như `[5, 6, 7, 1, 2, 3]` gồm hai đoạn tăng. So `nums[middle]` với phần tử **cuối**:

- lớn hơn: `middle` nằm ở đoạn trái, số nhỏ nhất ở bên phải nó;
- nhỏ hơn hoặc bằng: `middle` ở đoạn phải, nó có thể chính là số nhỏ nhất.

```python
def find_min_rotated(nums: list[int]) -> int:
    low, high = 0, len(nums) - 1
    while low < high:
        middle = (low + high) // 2
        if nums[middle] > nums[high]:
            low = middle + 1
        else:
            high = middle
    return nums[low]
```

Đây đúng là khung ranh giới, với câu hỏi "vị trí này đã sang đoạn phải chưa?".

## Cùng làm (We Do): 33. Search in Rotated Sorted Array

Đề (tóm tắt): như trên, nhưng tìm vị trí của `target`, hoặc -1. Đề gốc: https://leetcode.com/problems/search-in-rotated-sorted-array/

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

```python
def search_rotated(nums: list[int], target: int) -> int:
    low, high = 0, len(nums) - 1
    while low <= high:
        middle = (low + high) // 2
        if nums[middle] == target:
            return middle
        if nums[low] <= nums[middle]:
            if nums[low] <= target < nums[middle]:
                high = middle - 1
            else:
                low = middle + 1
        elif nums[middle] < target <= nums[high]:
            low = middle + 1
        else:
            high = middle - 1
    return -1
```

Bài này dùng `low <= high` và `middle ± 1`, vì nó tìm **một phần tử** chứ không tìm ranh giới.

## Tự làm (You Do)

1. **981. Time Based Key-Value Store** (https://leetcode.com/problems/time-based-key-value-store/): lưu giá trị theo mốc thời gian tăng dần; `get` trả về giá
   trị ở mốc gần nhất không vượt quá thời điểm hỏi. Gợi ý: `bisect_right(times, t)` trả về số mốc `<= t`.
2. `ship_capacity(weights, days)`: chở các kiện **theo đúng thứ tự** trong `days` ngày. Tải trọng nhỏ nhất
   của tàu là bao nhiêu? Xác định miền trước: cận dưới vì sao không phải là 1?

Lời giải:

```python
class TimeMap:
    def __init__(self) -> None:
        self._times: defaultdict[str, list[int]] = defaultdict(list)
        self._values: defaultdict[str, list[str]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self._times[key].append(timestamp)
        self._values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self._times:
            return ""
        i = bisect_right(self._times[key], timestamp)
        return self._values[key][i - 1] if i > 0 else ""


def ship_capacity(weights: list[int], days: int) -> int:
    def fits(capacity: int) -> bool:
        used_days, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                used_days += 1
                load = 0
            load += weight
        return used_days <= days

    low, high = max(weights), sum(weights)
    while low < high:
        middle = (low + high) // 2
        if fits(middle):
            high = middle
        else:
            low = middle + 1
    return low
```

Cận dưới ở bài 2 là kiện nặng nhất: tàu nhỏ hơn thế thì có kiện không bao giờ chở được.

# Khác ở Java và Node.js

**Java**: `(low + high) / 2` có thể tràn `int` khi hai số lớn; viết `low + (high - low) / 2`. Tổng giờ ở bài
875 cũng nên dùng `long`. `TreeMap.floorEntry(t)` làm đúng việc của `bisect_right` rồi lùi một.

**Node.js**: `/` là chia số thực, phải viết `Math.floor((low + high) / 2)`. Dùng `(low + high) >> 1` thì tràn
ở 32 bit. Không có `bisect` sẵn, phải tự viết.

# Lỗi hay gặp

```
low = middle:     (10, 5, 6)
low = middle + 1: (3, 6, 6)
float ceil: 10000000000000000 integer ceil: 10000000000000001
```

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
