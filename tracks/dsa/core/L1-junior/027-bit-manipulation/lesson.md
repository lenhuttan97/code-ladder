---
title: "Thao tác bit"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/018-arrays-and-hashing
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/single-number/
  - https://leetcode.com/problems/number-of-1-bits/
  - https://leetcode.com/problems/counting-bits/
  - https://leetcode.com/problems/reverse-bits/
  - https://leetcode.com/problems/missing-number/
  - https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đổi số nhỏ sang nhị phân bằng tay và dùng `&`, `|`, `^`, `<<`, `>>`.
- Dùng tính chất của XOR để tìm phần tử lẻ cặp với O(1) bộ nhớ.
- Đọc, đếm và xóa từng bit.
- Giải LeetCode 136, 191, 338, 190, 268.

# Giải thích

Bài 018 tìm số trùng bằng `set`, tốn O(n) bộ nhớ. Vài bài kiểu đó có lời giải O(1) bộ nhớ nếu nhìn số như một dãy bit.

## 1. Số nhị phân

Mỗi vị trí là một lũy thừa của 2. `1101` là 8 + 4 + 0 + 1 = 13. Trong Python: `bin(13)` cho `'0b1101'`, và viết thẳng được `0b1101`.

## 2. Các phép toán

| Phép | Ý nghĩa trên từng bit | Ví dụ |
|---|---|---|
| `a & b` | 1 khi **cả hai** là 1 | `1100 & 1010 = 1000` |
| `a \| b` | 1 khi **ít nhất một** là 1 | `1100 \| 1010 = 1110` |
| `a ^ b` (XOR) | 1 khi **khác nhau** | `1100 ^ 1010 = 0110` |
| `a << k` | dịch trái, nhân 2ᵏ | `11 << 2 = 1100` |
| `a >> k` | dịch phải, chia 2ᵏ bỏ dư | `1101 >> 1 = 110` |

## 3. Ba mẹo

- `n & 1` là bit cuối: 1 thì số lẻ. `n >> 1` bỏ bit cuối.
- `n & (n - 1)` xóa bit 1 **thấp nhất**. `1100 - 1 = 1011`, và `1100 & 1011 = 1000`.
- `x ^ x = 0`, `x ^ 0 = x`, và thứ tự không quan trọng. XOR cả dãy thì mọi cặp giống nhau tự triệt tiêu.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 136 và 191

- 136, Single Number: mọi số xuất hiện đúng hai lần, trừ một số; tìm nó với O(1) bộ nhớ. Đề gốc: https://leetcode.com/problems/single-number/
- 191, Number of 1 Bits: đếm số bit 1. Đề gốc: https://leetcode.com/problems/number-of-1-bits/

File `single_and_count.py`:

```python
def single_number(numbers):
    result = 0
    for number in numbers:
        result ^= number
    return result


def count_ones(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


if __name__ == "__main__":
    print(single_number([4, 1, 2, 1, 2]))
    print(count_ones(0b1011), count_ones(128), count_ones(0))
```

Kết quả:

```text
4
3 1 0
```

Vì sao đúng?

- `4 ^ 1 ^ 2 ^ 1 ^ 2` đổi chỗ thành `4 ^ (1 ^ 1) ^ (2 ^ 2) = 4 ^ 0 ^ 0 = 4`.
- `count_ones`: mỗi vòng xóa đúng một bit 1, nên số vòng bằng số bit 1, không phải số bit. Với 128 chỉ một vòng.
- Bắt đầu XOR từ 0 vì `0 ^ x = x`.

## Cùng làm (We Do): 338 và 268

- 338, Counting Bits: mảng số bit 1 của mọi số từ 0 tới `n`, trong O(n). Đề gốc: https://leetcode.com/problems/counting-bits/
- 268, Missing Number: mảng chứa các số từ 0 tới `n` thiếu một số. Đề gốc: https://leetcode.com/problems/missing-number/

Điền các chỗ trống. Gợi ý: bỏ bit cuối của `i` thì được số nào đã tính rồi? Và ở bài 268, XOR cái gì với cái gì để các cặp triệt tiêu?

```python
def counting_bits(n):
    ones = [0] * (n + 1)
    for i in range(1, n + 1):
        ones[i] = ones[____] + ____
    return ones


def missing_number(numbers):
    result = ____
    for i, number in enumerate(numbers):
        result ^= ____
    return result
```

Đáp án (`we_do_count_and_missing.py`):

```python
def counting_bits(n):
    ones = [0] * (n + 1)
    for i in range(1, n + 1):
        ones[i] = ones[i >> 1] + (i & 1)
    return ones


def missing_number(numbers):
    result = len(numbers)
    for i, number in enumerate(numbers):
        result ^= i ^ number
    return result


if __name__ == "__main__":
    print(counting_bits(5))
    print(missing_number([3, 0, 1]))
```

Kết quả:

```text
[0, 1, 1, 2, 1, 2]
2
```

`counting_bits` là quy hoạch động (bài 026): đáp án của `i` dựa vào `i >> 1` nhỏ hơn. Ở `missing_number`, các vị trí là 0..n-1, cộng thêm `len(numbers)` cho đủ 0..n; số nào có mặt sẽ gặp vị trí bằng nó và triệt tiêu.

## Tự làm (You Do)

1. **`you_do_1_reverse_bits.py`** — 190, Reverse Bits: đảo thứ tự 32 bit. Đề gốc: https://leetcode.com/problems/reverse-bits/. Với `1` và `43261596`. Kết quả: `2147483648`, `964176192`.
2. **`you_do_2_power_of_two.py`** — `n` có phải lũy thừa của 2 không, một dòng, không vòng lặp. Với 16, 18, 0. Kết quả: `True False False`.
3. **`you_do_3_flags.py`** — quyền đọc = 4, ghi = 2, chạy = 1. Viết `has(permissions, flag)`, `grant`, `revoke`. Từ 5: thêm quyền ghi, bỏ quyền chạy, hỏi quyền đọc. Kết quả: `7`, `6`, `True`.

# Khác ở Java và Node.js

**Python**: số nguyên dài tùy ý, `-1` có vô hạn bit 1 phía trước. Muốn giữ 32 bit thì `x & 0xFFFFFFFF`. Có sẵn `n.bit_count()`.

**Java**: `int` đúng 32 bit có dấu. `>>` giữ dấu, `>>>` điền 0; với số âm phải dùng `>>>`, nếu không vòng `while (n != 0)` chạy mãi. Có sẵn `Integer.bitCount(n)`.

**Node.js**: phép bit đổi số sang 32 bit **có dấu**: `1 << 31` cho `-2147483648`. Thêm `>>> 0` ở cuối để có số không dấu.

# Lỗi hay gặp

## 1. Quên ngoặc quanh phép bit

Đoạn này cộng sai (`wrong_precedence.py`):

```python
i = 6
print(2 + i & 1)
print(2 + (i & 1))
```

Kết quả:

```text
0
2
```

Vì sao: `+` ưu tiên hơn `&`, nên dòng đầu là `(2 + 6) & 1`. Trong Java và JavaScript, `==` cũng ưu tiên hơn `&`. Cách sửa: luôn bọc phép bit trong ngoặc.

## 2. `^` không phải lũy thừa

Đoạn này không tính 2 mũ 3 (`wrong_power.py`):

```python
print(2 ^ 3, 2**3)
```

Kết quả:

```text
1 8
```

Vì sao: `^` là XOR: `10 ^ 11 = 01`. Cách sửa: `**`.

## 3. Coi 0 là lũy thừa của 2

`n & (n - 1) == 0` cũng đúng với `n = 0`. Cách sửa: thêm `n > 0`.

# Tóm tắt

- `n & 1` bit cuối, `n >> 1` bỏ bit cuối, `n & (n - 1)` xóa bit 1 thấp nhất.
- XOR triệt tiêu cặp giống nhau: tìm số lẻ cặp, số thiếu, O(1) bộ nhớ.
- Bọc phép bit trong ngoặc; để ý số âm và độ rộng 32 bit ở Java, Node.js.

Bài tiếp theo: `028-math-basics` — mô phỏng phép tính và phát hiện chu trình.
