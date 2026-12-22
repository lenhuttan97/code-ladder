---
title: "Mảng và băm: đổi O(n²) thành O(n) bằng một cái túi nhớ"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/011-hash-map-impl
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/contains-duplicate/
  - https://leetcode.com/problems/valid-anagram/
  - https://leetcode.com/problems/two-sum/
  - https://neetcode.io/roadmap
  - https://www.manning.com/books/grokking-algorithms  # Grokking Algorithms 1st ed., ch. 5 Hash tables
  - https://github.com/dipjul/NeetCode-150
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html
  - https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/add
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra dạng bài "mảng và băm": đề hỏi **đã thấy chưa**, **xuất hiện mấy lần**,
  hoặc **phần còn thiếu ở đâu**.
- Giải ba bài LeetCode 217, 242, 1 từ cách vét cạn tới cách tối ưu.
- Tính độ phức tạp thời gian và bộ nhớ của mỗi cách.

# Giải thích

Bài 011 tự cài bảng băm và cho thấy tra cứu trung bình chỉ tốn một lần so. Từ bài này, ta
dùng bảng băm có sẵn để giải bài. Cách vét cạn của nhiều bài mảng là hai vòng lặp lồng nhau: với mỗi phần tử, lại
duyệt cả mảng để tìm "bạn" của nó. Mảng `n` phần tử thì tốn khoảng `n²` bước.

Bảng băm (`set`/`dict` trong Python) tra cứu
trung bình O(1).
Ta duyệt mảng **một lần**, vừa đi vừa ghi những gì đã thấy vào
bảng. Mỗi phần tử chỉ cần hỏi bảng một câu, thay vì quét lại cả mảng.

Cái giá: tốn thêm O(n) bộ nhớ cho bảng. Đó là đánh đổi **bộ nhớ lấy thời gian**,
và đây là đánh đổi hay gặp nhất trong phỏng vấn.

Dấu hiệu nhận ra dạng bài:

| Đề hỏi | Dùng |
|---|---|
| Có phần tử nào lặp lại không? | `Set` các giá trị đã thấy |
| Hai chuỗi có cùng số lượng từng ký tự không? | Bảng đếm (`Counter`, hoặc mảng 26 ô) |
| Có cặp nào cộng lại bằng `target` không? | `Map` giá trị → vị trí |

# Ví dụ

Lời giải viết bằng Python, nằm trong `code/`; chạy `bash code/run.sh`. Chỗ Java
và Node.js làm khác nằm ở mục "Khác ở Java và Node.js".

## 217. Contains Duplicate

Đề (tóm tắt): cho một mảng số nguyên, trả `true` nếu có giá trị xuất hiện ít nhất
hai lần, ngược lại trả `false`. Đề gốc: https://leetcode.com/problems/contains-duplicate/

- Vét cạn: so mọi cặp `(i, j)`. Thời gian O(n²), bộ nhớ O(1).
- Sắp xếp rồi so phần tử kề nhau: O(n log n), không cần bảng băm.
- Tối ưu: `Set` các số đã thấy. Gặp số đã có trong set là trả `true` ngay.
  Thời gian O(n), bộ nhớ O(n).

```python
def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)
```

Bản này ngắn nhưng luôn duyệt hết mảng để dựng set. Muốn dừng ngay khi gặp số
trùng thì viết vòng lặp: `if n in seen: return True`, rồi `seen.add(n)`.

## 242. Valid Anagram

Đề (tóm tắt): cho hai chuỗi chữ thường `s` và `t`, kiểm tra `t` có phải là `s`
sau khi xáo trộn thứ tự các chữ cái. Đề gốc: https://leetcode.com/problems/valid-anagram/

- Sắp xếp cả hai chuỗi rồi so: O(n log n).
- Tối ưu: đếm từng chữ. Chữ trong `s` thì cộng, chữ trong `t` thì trừ. Cuối cùng
  mọi ô phải bằng 0. Thời gian O(n), bộ nhớ O(1) vì bảng chữ cái chỉ có 26 chữ.

```python
def is_anagram(s: str, t: str) -> bool:
    return len(s) == len(t) and Counter(s) == Counter(t)
```

Miền giá trị nhỏ và cố định (26 chữ) thì có thể dùng mảng đếm 26 ô thay cho bảng
băm: bộ nhớ không tăng theo `n`. Nếu đề cho cả ký tự Unicode thì quay về
`dict`/`Counter`.

## 1. Two Sum

Đề (tóm tắt): cho mảng số nguyên và một số `target`, trả về vị trí của hai phần tử
khác nhau có tổng bằng `target`. Đề đảm bảo có đúng một đáp án.
Đề gốc: https://leetcode.com/problems/two-sum/

- Vét cạn: thử mọi cặp. O(n²).
- Tối ưu: duyệt một lần, với mỗi số `n` hỏi bảng "đã thấy `target - n` chưa?".
  Có thì trả vị trí; chưa thì ghi `n` vào bảng. Thời gian O(n), bộ nhớ O(n).

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    index_by_value: dict[int, int] = {}
    for i, n in enumerate(nums):
        j = index_by_value.get(target - n)
        if j is not None:
            return [j, i]
        index_by_value[n] = i
    return []
```

Thứ tự "hỏi trước, ghi sau" là chỗ quan trọng: với `[3, 3]` và `target = 6`, số 3
đầu tiên chưa tìm thấy bạn nên được ghi vào; số 3 thứ hai tìm thấy nó. Nếu ghi
trước rồi mới hỏi, một phần tử có thể tự ghép với chính nó.

## Cùng làm (We Do): `we_do_first_unique.py`

Đề tự đặt: trả về vị trí của chữ cái **đầu tiên** chỉ xuất hiện một lần trong chuỗi, không
có thì trả về `-1`.

Điền các chỗ trống. Gợi ý: đọc hết chuỗi rồi mới biết chữ nào xuất hiện một lần, nên cần
mấy lượt duyệt?

```python
def first_unique(text):
    counts = ____
    for i, letter in enumerate(text):
        if ____:
            return i
    return ____
```

Đáp án:

```python
def first_unique(text):
    counts = Counter(text)
    for i, letter in enumerate(text):
        if counts[letter] == 1:
            return i
    return -1
```

`first_unique("banana")` cho `0`, `first_unique("aabbc")` cho `4`, `first_unique("aa")` cho
`-1`. Hai lượt duyệt nối tiếp nhau vẫn là O(n).

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, `run.sh` kiểm tra chúng.

1. `common(a, b)`: các giá trị có ở cả hai mảng, mỗi giá trị một lần, xếp tăng dần. Với
   `[1, 2, 2, 5]` và `[2, 5, 9]`. Kết quả: `[2, 5]`.
2. `has_close_duplicate(nums, k)`: có hai số bằng nhau cách nhau không quá `k` vị trí không?
   Với `[1, 2, 3, 1]`: `k = 3` cho `True`, `k = 2` cho `False`. Gợi ý: nhớ vị trí gần nhất.
3. `can_build(note, letters)`: ghép được `note` từ các chữ cắt ra trong `letters` không, mỗi chữ
   dùng một lần? `("aab", "baa")` cho `True`, `("aab", "ab")` cho `False`.

# Khác ở Java và Node.js

Ý tưởng giống hệt bản Python; chỉ khác thư viện và vài cái bẫy.

**Java**

- `Set.add` trả `false` khi phần tử đã có, nên một lệnh vừa kiểm tra vừa thêm và
  dừng sớm được:

  ```java
  Set<Integer> seen = new HashSet<>();
  for (int n : nums) {
      if (!seen.add(n)) return true;
  }
  return false;
  ```

- Không có `Counter`. Bảng đếm chữ cái thường là mảng `int[26]`:
  `count[s.charAt(i) - 'a']++`.
- `Map.get` trả `null` khi chưa có khóa, nên Two Sum dùng `Integer j` (không phải
  `int`) và kiểm `j != null`.
- `assert` bị JVM bỏ qua nếu chạy `java File.java` mà không có `-ea`, nên test tự
  viết bằng `assert` luôn "đúng". Dùng hàm `check` riêng ném `AssertionError`.

**Node.js (JavaScript)**

- Có `Set` và `Map` sẵn, nhưng `set.add(x)` trả về **chính set**, không phải
  `true`/`false`. Phải hỏi `seen.has(x)` trước rồi mới `add`.
- Đừng dùng object `{}` làm bảng băm cho số: khóa bị đổi thành chuỗi (`obj[1]` và
  `obj['1']` là một ô). Dùng `Map`.
- Không có `Counter`: đếm bằng `Map` hoặc `new Array(26).fill(0)` với
  `s.charCodeAt(i) - 97`.
- `map.get` trả `undefined` khi chưa có khóa. Bẫy giống Python: `if (j)` bỏ qua vị
  trí `0`, phải viết `j !== undefined`:

  ```javascript
  const j = indexByValue.get(target - nums[i]);
  if (j !== undefined) return [j, i];
  indexByValue.set(nums[i], i);
  ```

# Lỗi hay gặp

- Two Sum: ghi vào bảng **trước** khi tra, nên `nums[i]` ghép với chính nó
  (ví dụ `[3, 2, 4]`, `target = 6` trả sai `[0, 0]`).
- Two Sum: dùng `if (j)` trong Python. Vị trí `0` là falsy nên bị bỏ qua; phải
  viết `if j is not None`.
- Valid Anagram: quên so độ dài trước, nên `"ab"` và `"abc"` có thể bị đếm sai
  hoặc chỉ số vượt ra ngoài chuỗi ngắn hơn.
- Nghĩ bảng băm luôn O(1): đó là **trung bình**. Trường hợp xấu nhất (nhiều va
  chạm) chậm hơn; xem bài `003-hash-table` và `011-hash-map-impl`.

# Tóm tắt

- Dạng bài: hỏi "đã thấy chưa / mấy lần / phần còn thiếu" thì nghĩ tới bảng băm.
- Đổi O(n²) thời gian thành O(n) thời gian và O(n) bộ nhớ.
- Miền giá trị nhỏ và cố định thì dùng mảng đếm thay cho bảng băm.
- Bài tiếp theo: `019-two-pointers`, khi mảng đã sắp xếp và ta không muốn tốn bộ
  nhớ cho bảng.
