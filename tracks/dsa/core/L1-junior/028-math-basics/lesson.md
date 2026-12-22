---
title: "Toán cơ bản: từng chữ số và chu trình"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/018-arrays-and-hashing
  - tracks/dsa/core/L1-junior/023-linked-list
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/happy-number/
  - https://leetcode.com/problems/plus-one/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tách số thành từng chữ số bằng `%` và `//`.
- Mô phỏng phép cộng có nhớ trên mảng chữ số.
- Phát hiện một quá trình lặp mãi bằng `set` hoặc bằng nhanh/chậm.
- Giải LeetCode 202 và 66.

# Giải thích

Vài bài không cần cấu trúc dữ liệu nào lạ, chỉ cần làm đúng những gì ta làm trên giấy, và biết khi nào dừng.

## 1. Tách chữ số

`n % 10` là chữ số cuối, `n // 10` là phần còn lại. Lặp tới khi `n` bằng 0. Chữ số ra theo thứ tự **từ phải sang trái**.

## 2. Phép cộng có nhớ

Cộng từ phải sang: chữ số mới là `tổng % 10`, nhớ là `tổng // 10`. Hết mảng mà vẫn còn nhớ thì thêm một chữ số ở đầu. Trường hợp `999 + 1` là chỗ dễ quên.

## 3. Quá trình lặp mãi

Một quy tắc "từ số này ra đúng một số kế" mà các giá trị chỉ nằm trong khoảng hữu hạn thì sớm muộn cũng gặp lại giá trị cũ, và từ đó lặp mãi. Đây chính là danh sách liên kết có vòng ở bài 023: mỗi số là một nút, quy tắc là mũi tên `next`. Hai cách phát hiện cũng y như vậy: nhớ bằng
`set`, hoặc đi nhanh/chậm.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 202. Happy Number

Đề (tóm tắt): thay số bằng tổng bình phương các chữ số, lặp lại. Tới 1 thì là số hạnh phúc; lặp mãi không tới 1 thì không. Đề gốc: https://leetcode.com/problems/happy-number/

File `happy.py`:

```python
def next_number(n):
    total = 0
    while n > 0:
        total += (n % 10) ** 2
        n //= 10
    return total


def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = next_number(n)
    return n == 1


if __name__ == "__main__":
    path = [19]
    while path[-1] != 1:
        path.append(next_number(path[-1]))
    print(path)
    print(is_happy(19), is_happy(2))
```

Kết quả:

```text
[19, 82, 68, 100, 1]
True False
```

Vì sao chắc chắn dừng?

- Số có 3 chữ số cho tổng tối đa 9² × 3 = 243. Số lớn hơn thì tụt nhanh xuống dưới mức này. Vậy từ một lúc nào đó chỉ còn 243 giá trị có thể, và phải lặp lại.
- Vòng lặp dừng vì một trong hai lý do; dòng `return n == 1` phân biệt chúng.

Bản O(1) bộ nhớ dùng nhanh/chậm, là bài tự làm số 1.

## Cùng làm (We Do): 66. Plus One

Đề (tóm tắt): một số lớn cho dưới dạng mảng chữ số; cộng 1 và trả về mảng. Đề gốc: https://leetcode.com/problems/plus-one/

Điền các chỗ trống. Gợi ý: gặp chữ số nhỏ hơn 9 thì còn phải đi tiếp không?

```python
def plus_one(digits):
    for i in range(____, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            ____
        digits[i] = ____
    return ____
```

Đáp án (`we_do_plus_one.py`):

```python
def plus_one(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


if __name__ == "__main__":
    print(plus_one([1, 2, 9]), plus_one([9, 9]))
```

Kết quả:

```text
[1, 3, 0] [1, 0, 0]
```

Ra khỏi vòng lặp nghĩa là mọi chữ số đều là 9 và đã thành 0. Trong Python có thể ghép thành số rồi cộng, nhưng đề muốn cách này: ở ngôn ngữ khác, số 100 chữ số không vừa kiểu nào.

## Tự làm (You Do)

1. **`you_do_1_happy_two_pointers.py`** — `is_happy` với O(1) bộ nhớ, dùng nhanh/chậm. In các số hạnh phúc dưới 30. Kết quả: `[1, 7, 10, 13, 19, 23, 28]`.
2. **`you_do_2_add.py`** — cộng hai mảng chữ số dài khác nhau. `[9, 9]` và `[2, 5]`; `[5]` và `[1, 0, 0]`. Kết quả: `[1, 2, 4]`, `[1, 0, 5]`.
3. **`you_do_3_palindrome_number.py`** — số nguyên có đọc xuôi ngược như nhau không, không đổi sang chuỗi. Với 121, -121, 10. Kết quả: `True False False`.

# Khác ở Java và Node.js

**Java**: phép `/` trên `int` đã bỏ phần dư. Khi đảo số, kết quả có thể tràn `int`; dùng `long`. `n % 10` với số âm cho số âm; Python thì cho số dương.

**Node.js**: chia ra số thực: `Math.floor(n / 10)`. Quên làm tròn thì vòng `while (n > 0)` chạy rất nhiều lần với các số lẻ nhỏ dần.

# Lỗi hay gặp

## 1. Không phát hiện chu trình

Đoạn này sẽ chạy mãi nếu không chặn (`wrong_no_cycle_check.py`):

```python
from happy import next_number

n = 2
path = []
for _ in range(10):
    path.append(n)
    n = next_number(n)
print(path)
```

Kết quả:

```text
[2, 4, 16, 37, 58, 89, 145, 42, 20, 4]
```

Vì sao: số 4 quay lại, rồi mọi thứ lặp y như cũ; `while n != 1` không bao giờ dừng. Cách sửa: nhớ các số đã gặp.

## 2. Quên chữ số nhớ cuối cùng

Trả về `[0, 0]` cho `[9, 9]`. Cách sửa: sau vòng lặp, thêm `[1]` ở đầu. Luôn thử một dãy toàn 9.

## 3. Vòng tách chữ số với 0

`while n > 0` không chạy lần nào khi `n = 0`, nên danh sách chữ số của 0 bị rỗng. Cách sửa: xử lý 0 riêng nếu bài cần đếm chữ số.

# Tóm tắt

- `% 10` lấy chữ số cuối, `// 10` bỏ nó.
- Cộng có nhớ: đi từ phải, xử lý nhớ cuối cùng.
- Một quy tắc trên hữu hạn giá trị luôn tạo chu trình: dùng `set` hoặc nhanh/chậm.

Đây là bài cuối L1 của `dsa/core`. L2 bắt đầu với `029-arrays-and-hashing-ii`.
