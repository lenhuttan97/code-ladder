title: Toán và ma trận: chỉ số, biên, và nhân đôi số mũ

# Mục tiêu

Sau bài này, người học làm được:

1. Xoay ma trận tại chỗ bằng cách ghép hai phép biến đổi đơn giản.
2. Đi xoắn ốc với bốn biên, đúng cả khi ma trận chỉ có một hàng hoặc một cột.
3. Tính lũy thừa trong O(log n) và giải thích bằng số mũ viết ở hệ nhị phân.
4. Nhân hai số lớn dạng chuỗi như phép nhân đặt tính.

# Giải thích

Bài 028 mô phỏng phép tính trên từng chữ số. Các bài ở đây không cần cấu trúc dữ liệu mới. Chúng khó vì **chỉ số**: lệch một là sai, và
trường hợp một hàng hay một cột rất dễ sót. Ba thói quen giúp tránh sai:

- Đặt tên biên có nghĩa (`top`, `bottom`, `left`, `right`) thay cho `i`, `j`, `n - 1 - i`.
- Ghép các bước đơn giản đã biết là đúng, thay vì tìm một công thức phức tạp.
- Thử tay với 1×1, 1×n, n×1 trước khi thử 3×3.

## Bình phương liên tiếp

`x¹³` không cần 12 phép nhân. Viết 13 ở hệ nhị phân là `1101`, tức `8 + 4 + 1`, nên `x¹³ = x⁸ · x⁴ · x¹`. Các lũy thừa `x¹, x², x⁴, x⁸`
có được bằng cách bình phương liên tiếp. Số bước là số chữ số nhị phân của số mũ: một tỷ chỉ cần khoảng 30 vòng.

# Ví dụ

## Ví dụ mẫu (I Do)

### 48. Rotate Image

Đề (tóm tắt): xoay ma trận vuông 90 độ theo chiều kim đồng hồ, không dùng ma trận thứ hai. Đề gốc: @@lc 48

Có công thức đổi chỗ bốn ô một vòng, nhưng dễ sai. Hai bước đơn giản cho cùng kết quả: **chuyển vị** (hàng thành cột), rồi **đảo từng hàng**.

```text
1 2 3      1 4 7      7 4 1
4 5 6  ->  2 5 8  ->  8 5 2
7 8 9      3 6 9      9 6 3
        chuyển vị   đảo từng hàng
```

@@func solutions.py rotate

`col` bắt đầu từ `row + 1` để mỗi cặp ô chỉ đổi chỗ một lần. Thời gian O(n²), bộ nhớ thêm O(1).

### 54. Spiral Matrix

Đề (tóm tắt): đọc ma trận theo đường xoắn ốc từ ngoài vào. Đề gốc: @@lc 54

Giữ bốn biên. Đọc xong một cạnh thì thu biên đó vào.

@@func solutions.py spiral_order

Hai câu `if` xử lý lúc chỉ còn một hàng hoặc một cột. Sau khi đọc hàng trên và cột phải, `top` và `right` đã đổi, nên phải kiểm tra lại
trước khi đọc ngược về.

## Cùng làm (We Do): 50. Pow(x, n)

Đề (tóm tắt): tính `x` mũ `n`, `n` có thể âm. Đề gốc: @@lc 50

```python
def power(base, exponent):
    if exponent < 0:
        base, exponent = ____, ____
    result = 1.0
    while exponent:
        if ____:
            result *= base
        base *= ____
        exponent //= ____
    return result
```

Gợi ý: `exponent % 2` là chữ số nhị phân cuối cùng. Chữ số đó bằng 1 nghĩa là lũy thừa hiện tại có mặt trong tích.

Đáp án:

@@func solutions.py power

## Tự làm (You Do)

1. **73. Set Matrix Zeroes** (@@lc 73): ô nào bằng 0 thì cả hàng và cả cột của nó thành 0. Làm với bộ nhớ thêm O(1): ghi chú ở đâu nếu không
   được tạo mảng mới?
2. **43. Multiply Strings** (@@lc 43): nhân hai số dạng chuỗi, không đổi cả chuỗi sang số. Chữ số `i` nhân chữ số `j` đóng góp vào vị trí nào?
3. **2013. Detect Squares** (@@lc 2013): thêm điểm và đếm số hình vuông có cạnh song song với trục, nhận một điểm làm đỉnh. Biết điểm **chéo** thì suy
   ra hai đỉnh còn lại thế nào?

Lời giải:

@@func solutions.py set_zeroes,multiply,DetectSquares

Bài 1 dùng chính hàng đầu và cột đầu làm chỗ ghi chú. Ô `[0][0]` thuộc cả hai, nên cột đầu cần một biến riêng. Lượt ghi đi từ **dưới lên** để hàng đầu,
nơi chứa ghi chú, được sửa sau cùng.

# Khác ở Java và Node.js

**Java**: bài 50, `-n` tràn khi `n = Integer.MIN_VALUE`, vì `int` không chứa được số đối của nó. Chép sang `long` trước. Bài 43 dùng
`c - '0'` để đổi ký tự sang số.

**Node.js**: `exponent // 2` không tồn tại (đó là chú thích!); dùng `Math.floor(exponent / 2)`. `Number` chỉ chính xác tới `2⁵³ - 1`, nên bài 43 không
kiểm chứng được bằng phép nhân thường; dùng `BigInt`.

# Lỗi hay gặp

@@out misconceptions.py

1. **Chuyển vị hai lần** (`transpose_twice`): cho `col` chạy từ 0 thì mỗi cặp bị đổi rồi đổi lại, và ma trận y như cũ.
2. **Ghi số 0 ngay khi đang quét** (`zeroes_while_scanning`): các số 0 **mới** bị coi là số 0 gốc, và lan ra toàn ma trận. Phải ghi chú trước, sửa sau.
3. **Xoắn ốc không kiểm tra lại biên** (`spiral_without_checks`): ma trận một hàng bị đọc ngược lại lần nữa. Ví dụ 3×3 không làm lộ lỗi này.

# Tóm tắt

- Xoay 90 độ bằng chuyển vị rồi đảo từng hàng.
- Xoắn ốc: bốn biên thu dần, và kiểm tra lại biên giữa vòng.
- Lũy thừa nhanh: bình phương cơ số, chia đôi số mũ, O(log n).
- Đang quét thì đừng sửa thứ mà lượt quét còn dựa vào.
- Luôn thử với ma trận một hàng và một cột.

Bài tiếp theo: `045-bit-manipulation-ii`, cộng hai số mà không dùng dấu cộng.
=====QUIZ
# Quiz: Toán và ma trận

Trả lời mà không mở lại bài.

1. Hai bước để xoay ma trận 90 độ theo chiều kim đồng hồ là gì? Ngược chiều thì sao?
2. Khi chuyển vị, vì sao `col` chạy từ `row + 1`?
3. Tính `x¹⁰` bằng bình phương liên tiếp. Những lũy thừa nào được nhân vào kết quả?
4. Đọc xoắn ốc ma trận `[[1, 2], [3, 4], [5, 6]]`.
5. Ma trận nào làm lộ lỗi thiếu hai câu `if` trong `spiral_order`?
6. Đổi hàng và cột thành 0 ngay khi gặp số 0 thì sai thế nào?
7. Chữ số `a[i]` nhân `b[j]` (đếm từ trái) rơi vào những ô nào của mảng dài `len(a) + len(b)`?
8. Trong Java, `Math.abs(Integer.MIN_VALUE)` cho kết quả gì? Nó ảnh hưởng bài 50 ra sao?

<details><summary>Đáp án gợi ý</summary>

1. Chuyển vị rồi đảo từng hàng. Ngược chiều: chuyển vị rồi đảo thứ tự các hàng.
2. Để mỗi cặp ô đối xứng chỉ đổi chỗ một lần.
3. 10 = 8 + 2, nên nhân `x²` và `x⁸`.
4. `[1, 2, 4, 6, 5, 3]`.
5. Ma trận chỉ còn một hàng hoặc một cột ở vòng cuối, ví dụ `[[1, 2, 3]]`.
6. Số 0 vừa ghi bị coi là số 0 gốc và tiếp tục lan.
7. `i + j + 1` (hàng đơn vị) và `i + j` (nhớ).
8. Vẫn là số âm đó, vì tràn. Đổi dấu số mũ phải làm ở kiểu `long`.

</details>
