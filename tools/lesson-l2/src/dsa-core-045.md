title: Thao tác bit nâng cao: phép cộng từ bên trong, và tràn số
+ https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types
+ https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html  # integer overflow wraps

# Mục tiêu

Sau bài này, người học làm được:

1. Tách phép cộng thành "cộng không nhớ" và "phần nhớ" bằng XOR và AND.
2. Giải thích số âm được lưu thế nào trong 32 bit (bù hai).
3. Dùng mặt nạ (mask) để mô phỏng số nguyên 32 bit trong Python.
4. Kiểm tra tràn số **trước khi** phép tính xảy ra.

# Giải thích

Bài 027 dùng XOR và AND như những mẹo riêng lẻ. Ở đây ta ghép chúng thành phép cộng, giống mạch điện bên trong CPU.

## Cộng = XOR + nhớ

Cộng từng cột ở hệ nhị phân, có bốn trường hợp:

| a | b | tổng không nhớ (`a ^ b`) | nhớ (`a & b`) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Phần nhớ phải cộng vào cột **bên trái**, nên dịch trái một bit: `(a & b) << 1`. Rồi lại phải cộng hai số đó với nhau: lặp lại cho tới khi
không còn nhớ.

## Số âm: bù hai

Với 32 bit, số âm `-x` được lưu là `2³² - x`. Vậy `-1` là 32 bit toàn số 1. Hai hệ quả:

- Mạch cộng không cần biết số âm hay dương; cộng rồi bỏ bit thứ 33 là đúng.
- `-x == ~x + 1`: đảo mọi bit rồi cộng 1.

## Python không có 32 bit

Số nguyên Python dài tùy ý. Số âm được coi như có vô hạn bit 1 ở bên trái, nên phần nhớ có thể chạy sang trái mãi. Ta phải tự cắt còn 32 bit
bằng `& 0xFFFFFFFF`, rồi cuối cùng đọc lại theo dấu.

# Ví dụ

## Ví dụ mẫu (I Do)

### 371. Sum of Two Integers

Đề (tóm tắt): cộng hai số nguyên mà không dùng `+` và `-`. Đề gốc: @@lc 371

@@func solutions.py to_signed,add

Theo dõi `add(5, 3)`:

| Vòng | `a` | `b` (nhớ) |
|---|---|---|
| bắt đầu | `0101` | `0011` |
| 1 | `0110` | `0010` |
| 2 | `0100` | `0100` |
| 3 | `0000` | `1000` |
| 4 | `1000` | `0000` |

Kết quả `1000` là 8. Mỗi vòng đẩy bit nhớ thấp nhất sang trái ít nhất một cột, nên có tối đa 32 vòng. `to_signed` vẫn dùng phép trừ vì đó là bước
**đọc** kết quả; trong Java, `int` tự làm việc này.

### 7. Reverse Integer

Đề (tóm tắt): đảo chữ số của số nguyên 32 bit; kết quả vượt 32 bit thì trả 0. Giả sử máy **không** lưu được số 64 bit. Đề gốc: @@lc 7

Không được tính ra rồi mới so, vì lúc đó đã tràn. Phải hỏi trước: `result * 10 + digit` có vượt `limit` không? Chuyển vế để không phép tính nào vượt quá:

```text
result * 10 + digit > limit   ⇔   result > (limit - digit) // 10
```

@@func solutions.py reverse_integer

Python không tràn, nhưng viết như vậy thì chép sang Java hay C vẫn đúng.

## Cùng làm (We Do): phép trừ

Trừ là cộng với số đối. Dùng `add` ở trên:

```python
def subtract(a, b):
    return add(a, ____)
```

Gợi ý: `-b == ~b + 1`. Không được viết dấu `+`.

Đáp án:

@@func solutions.py subtract

## Tự làm (You Do)

1. `add_would_overflow(a, b)`: phép cộng hai số 32 bit có tràn không? Chỉ dùng `add` và phép bit. Gợi ý: tràn khi hai số **cùng dấu** mà tổng
   **khác dấu**, và bit cao nhất cho biết dấu.
2. Chạy tay `add(-1, 1)` với 4 bit. Bit nhớ cuối cùng đi đâu?
3. Vì sao `reverse_integer(1534236469)` trả về 0?

Lời giải bài 1:

@@func solutions.py add_would_overflow

`a ^ total` âm khi `a` và tổng khác dấu. AND hai kết quả lại thì chỉ âm khi **cả hai** đều khác dấu với tổng. Bài 2: `1111 + 0001`, bit nhớ chạy hết 4
cột rồi rơi ra ngoài, còn `0000`. Bài 3: đảo thành 9646324351, lớn hơn 2147483647.

# Khác ở Java và Node.js

**Java**: `int` đã là 32 bit bù hai, nên không cần mặt nạ:

```java
while (b != 0) {
    int carry = (a & b) << 1;
    a ^= b;
    b = carry;
}
return a;
```

Tràn số trong Java **không báo lỗi**: `Integer.MAX_VALUE + 1` ra `Integer.MIN_VALUE`. Muốn bị báo thì dùng `Math.addExact`. `>>` giữ dấu, `>>>` chèn số 0.

**Node.js**: phép bit đổi số sang 32 bit có dấu trước khi tính, nên vòng lặp trên chạy đúng nguyên văn. Nhưng `2 ** 31 | 0` ra `-2147483648`, và phép bit
trên số lớn hơn 32 bit làm mất phần cao. Dùng `BigInt` khi cần.

# Lỗi hay gặp

@@out misconceptions.py

1. **Quên mặt nạ trong Python**: `-1 + 1` không bao giờ dừng. Sau 1000 vòng, phần nhớ đã dài hơn 1000 bit và vẫn còn tăng.
2. **Chia lấy dư số âm.** Python làm tròn xuống: `-7 // 10` là -1 và `-7 % 10` là 3, trong khi Java cho 0 và -7. Vì vậy `reverse_integer` tách dấu ra trước.
3. **Kiểm tra tràn sau khi tính.** Trong Java, `if (result * 10 + digit > Integer.MAX_VALUE)` luôn sai, vì vế trái đã tràn trước khi so.

# Tóm tắt

- `a ^ b` là tổng không nhớ, `(a & b) << 1` là phần nhớ; lặp tới khi hết nhớ.
- Bù hai: `-x == ~x + 1`, nên một mạch cộng dùng được cho cả số âm.
- Python cần mặt nạ 32 bit và bước đọc lại dấu.
- Kiểm tra tràn bằng cách chuyển vế, trước khi nhân hoặc cộng.

Bài tiếp theo: `046-hard-two-pointers-and-window` (bậc L3), ghép hai con trỏ và cửa sổ cho các bài Hard.
=====QUIZ
# Quiz: Thao tác bit nâng cao

Trả lời mà không mở lại bài.

1. Trong phép cộng nhị phân, `a ^ b` và `(a & b) << 1` là gì? Vì sao phải dịch trái?
2. Chạy tay `6 + 3` bằng hai phép đó, ghi từng vòng.
3. `-1` trông thế nào trong 8 bit? Còn `-2`?
4. Vì sao đoạn cộng bằng bit chạy mãi trong Python với `-1` và `1`, nhưng dừng trong Java?
5. Viết `-b` mà không dùng dấu trừ.
6. Trong Java, `Integer.MAX_VALUE + 1` cho gì? Có ngoại lệ không?
7. Vì sao so `result * 10 + digit > limit` là sai trong ngôn ngữ có số nguyên cố định? Viết lại cho đúng.
8. `-13 % 10` trong Python và trong Java ra bao nhiêu?

<details><summary>Đáp án gợi ý</summary>

1. Tổng không nhớ và phần nhớ. Nhớ thuộc về cột kế bên trái.
2. `0110, 0011` thành `0101, 0100`; thành `0001, 1000`; thành `1001, 0000`: 9.
3. `11111111`; `11111110`.
4. Số âm trong Python như có vô hạn bit 1 bên trái nên phần nhớ không hết. `int` Java chỉ có 32 bit, bit nhớ rơi ra ngoài.
5. `~b + 1`.
6. `Integer.MIN_VALUE`, không có ngoại lệ.
7. Vế trái tràn trước khi so. `result > (limit - digit) / 10`.
8. 7 và -3.

</details>
