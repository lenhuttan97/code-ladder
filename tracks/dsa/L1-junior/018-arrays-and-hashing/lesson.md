---
title: "Mảng và băm: đổi O(n²) thành O(n) bằng một cái túi nhớ"
track: dsa
level: L1
prereqs:
  - tracks/dsa/L0-beginner/003-hash-table
  - tracks/dsa/L1-junior/011-hash-map-impl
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
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

- Nhận ra dạng bài "mảng và băm": đề hỏi **đã thấy chưa**, **xuất hiện mấy lần**,
  hoặc **phần còn thiếu ở đâu**.
- Giải ba bài LeetCode 217, 242, 1 từ cách vét cạn tới cách tối ưu.
- Nói được độ phức tạp thời gian và bộ nhớ của mỗi cách.

# Giải thích

Cách vét cạn của nhiều bài mảng là hai vòng lặp lồng nhau: với mỗi phần tử, lại
duyệt cả mảng để tìm "bạn" của nó. Mảng `n` phần tử thì tốn khoảng `n²` bước.

Bảng băm (`HashSet`/`HashMap` trong Java, `set`/`dict` trong Python) tra cứu
trung bình O(1) (xem *Grokking Algorithms*, chương 5, mục dùng hash table để chặn
phần tử trùng). Ta duyệt mảng **một lần**, vừa đi vừa ghi những gì đã thấy vào
bảng. Mỗi phần tử chỉ cần hỏi bảng một câu, thay vì quét lại cả mảng.

Cái giá: tốn thêm O(n) bộ nhớ cho bảng. Đó là đánh đổi **bộ nhớ lấy thời gian**,
và đây là đánh đổi hay gặp nhất trong phỏng vấn.

Dấu hiệu nhận ra dạng bài:

| Đề hỏi | Dùng |
|---|---|
| Có phần tử nào lặp lại không? | `Set` các giá trị đã thấy |
| Hai chuỗi có cùng số lượng từng ký tự không? | Bảng đếm (`int[26]`, `Counter`) |
| Có cặp nào cộng lại bằng `target` không? | `Map` giá trị → vị trí |

# Ví dụ

Toàn bộ code nằm trong `code/`; chạy `bash code/run.sh`.

## 217. Contains Duplicate

Đề (tóm tắt): cho một mảng số nguyên, trả `true` nếu có giá trị xuất hiện ít nhất
hai lần, ngược lại trả `false`. Đề gốc: https://leetcode.com/problems/contains-duplicate/

- Vét cạn: so mọi cặp `(i, j)`. Thời gian O(n²), bộ nhớ O(1).
- Sắp xếp rồi so phần tử kề nhau: O(n log n), không cần bảng băm.
- Tối ưu: `Set` các số đã thấy. Gặp số đã có trong set là trả `true` ngay.
  Thời gian O(n), bộ nhớ O(n).

```java
static boolean containsDuplicate(int[] nums) {
    Set<Integer> seen = new HashSet<>();
    for (int n : nums) {
        if (!seen.add(n)) {
            return true;
        }
    }
    return false;
}
```

```python
def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)
```

`Set.add` trong Java trả `false` khi phần tử đã có, nên một lệnh vừa kiểm tra vừa
thêm. Bản Python ngắn hơn nhưng luôn duyệt hết mảng; bản Java dừng ngay khi gặp
số trùng.

## 242. Valid Anagram

Đề (tóm tắt): cho hai chuỗi chữ thường `s` và `t`, kiểm tra `t` có phải là `s`
sau khi xáo trộn thứ tự các chữ cái. Đề gốc: https://leetcode.com/problems/valid-anagram/

- Sắp xếp cả hai chuỗi rồi so: O(n log n).
- Tối ưu: đếm từng chữ. Chữ trong `s` thì cộng, chữ trong `t` thì trừ. Cuối cùng
  mọi ô phải bằng 0. Thời gian O(n), bộ nhớ O(1) vì bảng chữ cái chỉ có 26 chữ.

```java
static boolean isAnagram(String s, String t) {
    if (s.length() != t.length()) {
        return false;
    }
    int[] count = new int[26];
    for (int i = 0; i < s.length(); i++) {
        count[s.charAt(i) - 'a']++;
        count[t.charAt(i) - 'a']--;
    }
    for (int c : count) {
        if (c != 0) {
            return false;
        }
    }
    return true;
}
```

```python
def is_anagram(s: str, t: str) -> bool:
    return len(s) == len(t) and Counter(s) == Counter(t)
```

Miền giá trị nhỏ và cố định (26 chữ) thì dùng mảng đếm thay vì `HashMap`: nhanh
hơn và không tốn bộ nhớ theo `n`. Nếu đề cho cả ký tự Unicode thì quay về
`HashMap`/`Counter`.

## 1. Two Sum

Đề (tóm tắt): cho mảng số nguyên và một số `target`, trả về vị trí của hai phần tử
khác nhau có tổng bằng `target`. Đề đảm bảo có đúng một đáp án.
Đề gốc: https://leetcode.com/problems/two-sum/

- Vét cạn: thử mọi cặp. O(n²).
- Tối ưu: duyệt một lần, với mỗi số `n` hỏi bảng "đã thấy `target - n` chưa?".
  Có thì trả vị trí; chưa thì ghi `n` vào bảng. Thời gian O(n), bộ nhớ O(n).

```java
static int[] twoSum(int[] nums, int target) {
    Map<Integer, Integer> indexByValue = new HashMap<>();
    for (int i = 0; i < nums.length; i++) {
        Integer j = indexByValue.get(target - nums[i]);
        if (j != null) {
            return new int[] {j, i};
        }
        indexByValue.put(nums[i], i);
    }
    return new int[0];
}
```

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

# Lỗi hay gặp

- Two Sum: ghi vào bảng **trước** khi tra, nên `nums[i]` ghép với chính nó
  (ví dụ `[3, 2, 4]`, `target = 6` trả sai `[0, 0]`).
- Two Sum: dùng `if (j)` trong Python. Vị trí `0` là falsy nên bị bỏ qua; phải
  viết `if j is not None`.
- Valid Anagram: quên so độ dài trước, nên `"ab"` và `"abc"` có thể bị đếm sai
  hoặc chỉ số vượt ra ngoài chuỗi ngắn hơn.
- Java: dùng `assert` để tự kiểm tra rồi chạy `java File.java` mà không có `-ea`.
  JVM bỏ qua `assert`, nên test luôn "đúng". Code mẫu dùng hàm `check` riêng.
- Nghĩ bảng băm luôn O(1): đó là **trung bình**. Trường hợp xấu nhất (nhiều va
  chạm) chậm hơn; xem bài `003-hash-table` và `011-hash-map-impl`.

# Tóm tắt

- Dạng bài: hỏi "đã thấy chưa / mấy lần / phần còn thiếu" thì nghĩ tới bảng băm.
- Đổi O(n²) thời gian thành O(n) thời gian và O(n) bộ nhớ.
- Miền giá trị nhỏ và cố định thì dùng mảng đếm thay cho bảng băm.
- Bài tiếp theo: `019-two-pointers`, khi mảng đã sắp xếp và ta không muốn tốn bộ
  nhớ cho bảng.
