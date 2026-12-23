title: "Phân tích khấu hao: thao tác đôi khi chậm mà tổng vẫn nhanh"
+ https://docs.python.org/3/faq/design.html#how-are-lists-implemented-in-cpython
+ https://leetcode.com/problems/implement-queue-using-stacks/

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích chi phí khấu hao và phân biệt nó với chi phí trung bình ngẫu nhiên.
2. Chứng minh `append` của mảng động là O(1) khấu hao bằng cách "trả trước".
3. Nêu vì sao union-find gần như O(1), và mỗi mẹo tối ưu đóng góp gì.
4. Dùng định lý thợ để đọc độ phức tạp của thuật toán chia để trị.

# Giải thích

Bài 008 nói mảng động tăng gấp đôi khi đầy. Bài 040 dùng union-find và nói nó "gần như hằng số". Cả hai câu cần một lời giải thích chặt hơn, vì trong cả hai có những thao tác riêng lẻ rất chậm.

## Khấu hao là chia đều cho cả dãy

**Chi phí khấu hao** của một thao tác là tổng chi phí tệ nhất của cả dãy, chia cho số thao tác. Nó không dựa vào may rủi. Dù dữ liệu xấu tới đâu, tổng vẫn nằm trong giới hạn đó.

Bảng băm thì khác: O(1) trung bình của nó dựa trên giả định hàm băm rải đều.

## Trả trước

Một cách chứng minh: tính phí cao hơn cho thao tác rẻ và gửi phần dư vào quỹ. Khi tới thao tác đắt, lấy quỹ ra trả. Nếu quỹ không bao giờ âm, mức phí đó là một chặn trên hợp lệ.

## Định lý thợ

Thuật toán chia để trị thường có dạng T(n) = a·T(n/b) + n^d: gọi lại `a` lần trên phần nhỏ đi `b` lần, cộng việc chia và ghép. **Định lý thợ** (master theorem) so `d` với log_b(a):

| So sánh | Việc nặng nằm ở | Kết quả |
|---|---|---|
| d > log_b(a) | tầng trên cùng | n^d |
| d = log_b(a) | chia đều mọi tầng | n^d · log n |
| d < log_b(a) | tầng dưới cùng | n^(log_b a) |

# Ví dụ

## Ví dụ mẫu (I Do): `append` trên mảng động

`growth.py` đếm số lần ghi phần tử, gồm cả sao chép khi mở rộng:

@@code growth.py

@@out growth.py

Các lần thứ 2, 3, 5, 9, 17 rất đắt. Nhưng khoảng cách giữa hai lần đắt cũng tăng gấp đôi. Cộng lại, mỗi `append` tốn chưa tới 3 lần ghi, dù dài bao nhiêu.

Mở rộng thêm 10 ô mỗi lần thì khác hẳn: chi phí trung bình tăng theo n, nên cả dãy là O(n²).

Vì sao đúng là 3? Mỗi phần tử trả 3 đồng khi được thêm:

- 1 đồng để ghi chính nó.
- 1 đồng để dành cho lần nó bị sao chép.
- 1 đồng để dành cho một phần tử cũ ở nửa đầu, vì phần tử đó đã tiêu hết tiền từ lần trước.

`potential.py` theo dõi quỹ:

@@code potential.py

@@out potential.py

Quỹ xuống thấp sau mỗi lần mở rộng nhưng không bao giờ âm.

## Union-find: hai mẹo

`union_find.py` cho bật tắt riêng hai mẹo: nối cây nhỏ vào cây lớn (by size) và nén đường khi tìm (compress).

@@func union_find.py UnionFind,chain,tournament

Hai cách nối: `chain` gộp từng phần tử một, `tournament` luôn gộp hai nhóm bằng nhau. Số bước trung bình cho mỗi lần `find`:

@@out union_find.py

- **plain** trên `chain` tạo thành một sợi dây dài, mỗi lần tìm đi nửa sợi.
- **by size** chặn chiều cao ở log₂ n: một phần tử chỉ xuống sâu thêm một bậc khi nhóm của nó lớn ít nhất gấp đôi. `tournament` là trường hợp gần chạm mức đó.
- **compress** cho mọi nút trên đường đi trỏ thẳng về gốc. Lần tìm đầu trả giá, các lần sau hưởng lợi. Đây là khấu hao.

Có cả hai mẹo, chi phí khấu hao là O(α(n)), với α là hàm Ackermann ngược. α(n) không quá 4 với mọi n gặp trong thực tế, nên thường nói "gần như hằng số".

## Kiểm tra định lý thợ bằng cách đếm

@@code master_theorem.py

@@out master_theorem.py

Nhân đôi n thì `merge sort` tăng hơn 2 lần một chút (phần dôi là log n), Karatsuba tăng khoảng 3 lần, còn dạng cuối tăng 4 lần. Khớp với công thức.

## Cùng làm (We Do): bộ đếm nhị phân

Tăng bộ đếm từ 0 lên n. Mỗi lần tăng, tính số bit bị lật: từ `0111` lên `1000` lật 4 bit. Chứng minh trung bình mỗi lần tăng lật chưa tới 2 bit. Điền chỗ trống:

```
Bit cuối (hàng đơn vị) lật mỗi    1  lần tăng  → n lần
Bit kế tiếp lật mỗi              ____ lần tăng → ____ lần
Bit thứ k lật mỗi                ____ lần tăng → ____ lần
Tổng: n + ____ + ____ + ...  <  ____
```

Đáp án: 2 và n/2; 2^k và n/2^k; tổng n + n/2 + n/4 + ... < 2n. Hàm `binary_counter_flips` đếm được 1994 lần lật cho 1000 lần tăng.

## Tự làm (You Do)

1. **232. Implement Queue using Stacks** (https://leetcode.com/problems/implement-queue-using-stacks/): dựng queue từ hai stack. Lần `pop` đầu có thể chuyển n phần tử. Vì sao vẫn là O(1) khấu hao?
2. Stack đơn điệu ở bài 032 có vòng `while` nằm trong vòng `for`. Vì sao không phải O(n²)? Đếm số lần `pop` để chứng minh.
3. Dùng định lý thợ cho T(n) = 4·T(n/2) + n và T(n) = 2·T(n/4) + n.

Lời giải:

@@code solutions.py

@@out solutions.py

Bài 1: mỗi phần tử được chuyển đúng một lần trong đời. Bài 2: mỗi chỉ số vào stack một lần nên ra nhiều nhất một lần, tổng số `pop` không quá n. Bài 3: n² (log₂4 = 2 > 1) và n (log₄2 = 0,5 < 1).

# Khác ở Java và Node.js

**Java**: `ArrayList` tăng khoảng 1,5 lần, không phải 2. Vẫn là O(1) khấu hao, vì hệ số nào lớn hơn 1 cũng được; chỉ hằng số thay đổi. Biết trước số phần tử thì gọi `new ArrayList<>(n)` để khỏi sao chép.

**Node.js**: V8 cũng mở rộng mảng theo tỷ lệ. Còn `array.shift()` có thể phải dời cả mảng, nên đừng dùng mảng làm queue lớn; dùng hai stack như bài 1 hoặc giữ một chỉ số đầu.

# Lỗi hay gặp

@@code misconceptions.py

@@out misconceptions.py

1. **Thu nhỏ quá sớm** (`thrashing`): thu mảng ngay khi còn một nửa. Thêm rồi xóa liên tục ở đúng ranh giới thì lần nào cũng sao chép cả mảng. Sửa: chỉ thu khi còn một phần tư, để hai lần đổi cỡ luôn cách xa nhau.
2. **"O(1) khấu hao nghĩa là lần nào cũng nhanh"** (`one_slow_request`): trong một triệu lần thêm, có một lần tốn hơn 500 000 lần ghi. Hệ thống thời gian thực phải quan tâm tới lần đó, không chỉ tới tổng.
3. **Nhầm khấu hao với trung bình**: khấu hao là lời hứa cho mọi dãy thao tác. Trung bình của bảng băm phụ thuộc vào dữ liệu và hàm băm.
4. **Dùng định lý thợ khi các phần không đều nhau**: T(n) = T(n−1) + n không có dạng n/b. Cộng thẳng ra n².

# Tóm tắt

- Khấu hao: tổng chi phí tệ nhất của cả dãy chia cho số thao tác.
- Tăng theo tỷ lệ thì O(1) khấu hao; tăng thêm một lượng cố định thì cả dãy O(n²).
- Cách trả trước: tìm mức phí để quỹ không bao giờ âm.
- Vòng lặp lồng nhau vẫn có thể O(n) nếu mỗi phần tử chỉ vào ra một lần.
- Định lý thợ so việc ở tầng trên với số nhánh ở tầng dưới.

Bài tiếp theo: `056-correctness-proofs`, thuật toán nhanh rồi, làm sao biết nó đúng?
=====QUIZ
# Quiz: Phân tích khấu hao

Trả lời mà không mở lại bài.

1. Chi phí khấu hao là gì? Nó khác chi phí trung bình của bảng băm ở điểm nào?
2. Mảng động mở rộng thêm 100 ô mỗi lần đầy. Tổng chi phí của n lần `append` là bao nhiêu? Vì sao 100 hay 1000 ô cũng không cứu được?
3. Trong cách trả trước với phí 3 đồng, ba đồng đó dùng vào việc gì?
4. Vì sao không nên thu nhỏ mảng ngay khi nó còn đầy một nửa? Nêu một dãy thao tác xấu.
5. Vòng `while` trong vòng `for` của stack đơn điệu: vì sao tổng vẫn O(n)?
6. Nối cây nhỏ vào cây lớn giữ chiều cao union-find ở mức nào? Lập luận bằng một câu.
7. Dùng định lý thợ: T(n) = 3·T(n/3) + n; T(n) = 8·T(n/2) + n².
8. Dịch vụ của bạn cam kết mỗi yêu cầu dưới 1 ms. Vì sao "O(1) khấu hao" chưa đủ để yên tâm?

<details><summary>Đáp án gợi ý</summary>

1. Tổng chi phí tệ nhất của cả dãy chia đều cho mỗi thao tác, đúng với mọi dữ liệu. O(1) của bảng băm dựa trên giả định hàm băm rải đều.
2. O(n²): có n/100 lần mở rộng, mỗi lần chép trung bình n/2 phần tử. Đổi 100 thành 1000 chỉ chia cho hằng số.
3. Ghi chính nó, để dành cho lần nó bị chép, để dành cho lần một phần tử cũ bị chép.
4. Thêm, xóa, thêm, xóa ở đúng ranh giới: lần nào cũng sao chép cả mảng.
5. Mỗi phần tử vào stack một lần và ra nhiều nhất một lần. Sai thường gặp: thấy hai vòng lặp là kết luận O(n²).
6. Log₂ n: một phần tử sâu thêm một bậc chỉ khi nhóm chứa nó lớn ít nhất gấp đôi, và việc đó xảy ra nhiều nhất log₂ n lần.
7. n log n (d = 1 = log₃3); n³ (log₂8 = 3 > 2).
8. Từng thao tác riêng lẻ vẫn có thể rất chậm, ví dụ lần mở rộng phải chép cả mảng.

</details>
