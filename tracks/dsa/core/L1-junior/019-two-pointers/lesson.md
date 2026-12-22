---
title: "Hai con trỏ: đi từ hai đầu"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/008-dynamic-array
  - tracks/dsa/core/L1-junior/018-arrays-and-hashing
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/valid-palindrome/
  - https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
  - https://docs.python.org/3/library/stdtypes.html#str.isalnum
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra dạng "hai con trỏ" từ đề: mảng đã sắp, hoặc cần so hai đầu.
- Giải LeetCode 125 và 167 với O(1) bộ nhớ thêm.
- Giải thích vì sao mỗi bước dời con trỏ không bỏ sót đáp án.

# Giải thích

Bài 018 giải Two Sum bằng bảng băm: O(n) thời gian nhưng tốn O(n) bộ nhớ. Nếu mảng **đã sắp xếp**, thứ tự đó là thông tin có sẵn, và ta không cần bảng nữa.

## 1. Ý tưởng

Đặt `left` ở đầu, `right` ở cuối. Mỗi bước nhìn hai phần tử, rồi dời một con trỏ vào trong. Hai con trỏ gặp nhau thì dừng: tối đa `n` bước, O(n).

## 2. Vì sao không bỏ sót

Mỗi lần dời phải **loại được chắc chắn** một phần tử. Với mảng tăng dần cần tổng `target`:

- Tổng quá nhỏ: `left` đang ghép với số lớn nhất còn lại mà vẫn thiếu, nên ghép với ai cũng thiếu. Bỏ `left`.
- Tổng quá lớn: `right` ghép với số nhỏ nhất còn lại mà vẫn thừa. Bỏ `right`.

Mảng chưa sắp thì lập luận này sai, và cách làm cũng sai.

## 3. Dấu hiệu

| Đề có | Nghĩ tới |
|---|---|
| mảng đã sắp, tìm cặp | hai con trỏ từ hai đầu |
| chuỗi đối xứng, đảo ngược tại chỗ | hai con trỏ từ hai đầu |
| dồn hay xóa phần tử tại chỗ | hai con trỏ cùng chiều, một nhanh một chậm |

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 167. Two Sum II

Đề (tóm tắt): mảng tăng dần, tìm hai vị trí (đánh số **từ 1**) có tổng bằng `target`; chắc chắn có đúng một đáp án; chỉ dùng O(1) bộ nhớ thêm. Đề gốc:
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

- Vét cạn: mọi cặp, O(n²).
- Bảng băm: O(n) nhưng tốn bộ nhớ, trái yêu cầu.
- Hai con trỏ: O(n) thời gian, O(1) bộ nhớ.

File `two_sum_sorted.py`:

```python
def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


if __name__ == "__main__":
    print(two_sum_sorted([1, 3, 4, 6, 9], 10))
    print(two_sum_sorted([2, 2], 4))
```

Kết quả:

```text
[1, 5]
[1, 2]
```

Theo dõi với `[1, 3, 4, 6, 9]`, `target = 7`: `1 + 9 = 10` thừa nên bỏ 9; `1 + 6 = 7` đúng, trả về `[1, 4]`.

- `left < right` chứ không phải `<=`: không được ghép một phần tử với chính nó.
- `+ 1` vì đề đánh số từ 1. Đọc kỹ điều này trong đề trước khi viết.

## Cùng làm (We Do): 125. Valid Palindrome

Đề (tóm tắt): bỏ qua ký tự không phải chữ hay số và không phân biệt hoa thường, chuỗi đọc xuôi ngược có giống nhau không? Đề gốc:
https://leetcode.com/problems/valid-palindrome/

Điền các chỗ trống. Gợi ý: gặp ký tự cần bỏ qua thì chỉ dời **một** con trỏ.

```python
def is_palindrome(text):
    left, right = 0, len(text) - 1
    while ____:
        if not text[left].isalnum():
            ____
        elif not text[right].isalnum():
            ____
        elif text[left].lower() != ____:
            return False
        else:
            left += 1
            right -= 1
    return ____
```

Đáp án (`we_do_palindrome.py`):

```python
def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalnum():
            left += 1
        elif not text[right].isalnum():
            right -= 1
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True


if __name__ == "__main__":
    print(is_palindrome("Was it a car or a cat I saw?"))
    print(is_palindrome("abca"), is_palindrome(" "))
```

Kết quả:

```text
True
False True
```

Cách ngắn hơn là lọc chuỗi rồi so với bản đảo, nhưng tốn O(n) bộ nhớ. Mỗi vòng ở đây dời ít nhất một con trỏ nên vẫn O(n).

## Tự làm (You Do)

1. **`you_do_1_reverse.py`** — đảo ngược một list tại chỗ bằng hai con trỏ. `[1, 2, 3, 4]`. Kết quả: `[4, 3, 2, 1]`.
2. **`you_do_2_squares.py`** — mảng tăng dần có cả số âm, trả về bình phương xếp tăng dần trong O(n). Gợi ý: bình phương lớn nhất nằm ở một trong hai đầu. Với
   `[-4, -1, 0, 3]`. Kết quả: `[0, 1, 9, 16]`.
3. **`you_do_3_dedupe.py`** — mảng tăng dần, dồn các giá trị khác nhau lên đầu, trả về số lượng (hai con trỏ cùng chiều). Với `[1, 1, 2, 3, 3]`. Kết quả: `3 [1, 2, 3]`.

# Khác ở Java và Node.js

**Java**: dùng `s.charAt(i)`, `Character.isLetterOrDigit(c)`, `Character.toLowerCase(c)`. Tổng hai `int` có thể tràn; đổi sang `long` nếu đề cho số lớn.

**Node.js**: không có `isalnum`; dùng biểu thức chính quy `/[a-z0-9]/i.test(ch)`.

# Lỗi hay gặp

## 1. Dùng trên mảng chưa sắp

Đoạn này không tìm ra dù có đáp án (`wrong_unsorted.py`):

```python
from two_sum_sorted import two_sum_sorted

print(two_sum_sorted([5, 1, 4], 9))
print(two_sum_sorted([4, 9, 1], 13))
```

Kết quả:

```text
[1, 3]
[]
```

Vì sao: `4 + 1 = 5` thiếu nên bỏ số 4, nhưng số lớn nhất là 9 lại nằm giữa. Dòng đầu đúng chỉ là may. Cách sửa: sắp trước (mất chỉ số gốc), hoặc dùng bảng băm như bài 018.

## 2. `while left <= right`

Với `[3, 4]` và `target = 6`, vòng cuối có `left == right` ở số 3, trả về `[1, 1]`: ghép 3 với chính nó. Cách sửa: `<`.

## 3. Quên giữ biên khi bỏ qua ký tự

Viết `while not text[left].isalnum(): left += 1` lồng bên trong mà không kiểm `left < right` thì chuỗi toàn dấu câu chạy vượt cuối, báo `IndexError`. Cách sửa: mỗi vòng ngoài chỉ
dời một bước như trên.

# Tóm tắt

- Mảng đã sắp hoặc so hai đầu: nghĩ tới hai con trỏ.
- Mỗi bước phải loại chắc chắn một phần tử; đó là lý do đúng.
- O(n) thời gian, O(1) bộ nhớ.

Bài tiếp theo: `020-stack` — khi phần tử mới nhất phải được xử lý trước.
