title: Mảng và băm nâng cao: chọn đúng khóa, tính sẵn hai phía

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn khóa băm để gom các phần tử "giống nhau" theo một tiêu chí.
2. Giải bài top-k bằng xô (bucket) theo tần suất trong O(n).
3. Tính tích trừ chính nó bằng tích phía trước và phía sau, không dùng phép chia.
4. Chứng minh `longest_consecutive` chạy O(n) dù có hai vòng lặp lồng nhau.

# Giải thích

Bài 018 dùng `set` và `dict` để hỏi "đã thấy chưa?". Khóa ở đó chính là phần tử. Các bài Medium khó hơn
ở một điểm: bạn phải **tự nghĩ ra khóa**, hoặc phải tính sẵn một thứ trước khi hỏi.

## Khóa là "chữ ký" của nhóm

Muốn gom các phần tử giống nhau theo một tiêu chí, tìm một giá trị sao cho hai phần tử cùng nhóm có cùng
giá trị đó, và khác nhóm thì khác. Ví dụ, `"lan"` và `"nal"` sắp chữ cái xong đều thành `"aln"`.

## Đổi vai trò của chỉ số

Tần suất của một phần tử nằm trong khoảng từ 1 tới `n`. Khi giá trị bị chặn trong khoảng nhỏ như vậy, ta
dùng chính nó làm **chỉ số mảng** thay vì đi sắp xếp. Cách này đổi O(n log n) thành O(n).

## Tính sẵn từ hai phía

Nhiều bài hỏi về "mọi thứ trừ vị trí i". Phần đó gồm đúng hai đoạn: trước `i` và sau `i`. Đi một lượt từ
trái, một lượt từ phải là có đủ cả hai.

| Đề hỏi | Nghĩ tới |
|---|---|
| Gom nhóm theo tiêu chí | `dict` với khóa là chữ ký |
| k phần tử xuất hiện nhiều nhất | đếm, rồi xô theo tần suất |
| Mọi thứ trừ phần tử i | prefix và suffix |
| Dãy liên tiếp, không cần thứ tự | `set`, chỉ đếm từ đầu dãy |

# Ví dụ

Mọi lời giải nằm trong `solutions.py`. `test_solutions.py` so chúng với cách vét cạn trên dữ liệu ngẫu
nhiên.

## Ví dụ mẫu (I Do)

### 49. Group Anagrams

Đề (tóm tắt): gom các từ là hoán vị chữ cái của nhau vào cùng nhóm. Đề gốc: @@lc 49

- Vét cạn: so từng cặp từ, O(n²) lần so.
- Tối ưu: hai từ cùng nhóm khi chữ cái **đã sắp xếp** của chúng giống nhau. Lấy chuỗi đó làm khóa.

@@func solutions.py group_anagrams

Với `n` từ dài tối đa `m`: thời gian O(n · m log m), bộ nhớ O(n · m). Có thể dùng bộ đếm 26 chữ làm khóa
để bỏ `log m`, nhưng khóa đó dài hơn và chỉ lợi khi từ rất dài.

### 238. Product of Array Except Self

Đề (tóm tắt): trả về mảng mà ô `i` là tích mọi phần tử **trừ** `nums[i]`. Không được dùng phép chia, và
cần O(n). Đề gốc: @@lc 238

Ý nghĩ đầu tiên là lấy tích tất cả rồi chia. Ngoài việc bị cấm, cách đó hỏng khi có số 0. Tách câu trả
lời thành hai phần: tích bên trái nhân tích bên phải.

@@func solutions.py product_except_self

Theo dõi với `[2, 3, 4]`:

| Bước | `result` |
|---|---|
| sau lượt từ trái | `[1, 2, 6]` (tích các số đứng trước) |
| sau lượt từ phải | `[12, 8, 6]` (nhân thêm tích các số đứng sau) |

`result[i]` được ghi **trước** khi nhân `nums[i]` vào `prefix`. Thứ tự này bảo đảm ô `i` không chứa chính
nó. Thời gian O(n), bộ nhớ thêm O(1) nếu không tính mảng kết quả.

### 128. Longest Consecutive Sequence

Đề (tóm tắt): mảng chưa sắp xếp, tìm độ dài dãy số nguyên liên tiếp dài nhất, trong O(n). Đề gốc:
@@lc 128

- Sắp xếp rồi quét: O(n log n), chưa đạt yêu cầu.
- Tối ưu: đưa vào `set`, rồi chỉ đếm từ những số là **đầu dãy**, tức là `value - 1` không có mặt.

@@func solutions.py longest_consecutive

Trông như O(n²) vì có `while` trong `for`. Nhưng `while` chỉ chạy từ đầu dãy, và mỗi số chỉ thuộc một
dãy, nên cộng mọi vòng `while` lại chỉ khoảng `n` bước. Tổng là O(n).

## Cùng làm (We Do): 347. Top K Frequent Elements

Đề (tóm tắt): trả về `k` giá trị xuất hiện nhiều nhất. Đề gốc: @@lc 347

Đếm bằng `Counter`, rồi đặt mỗi giá trị vào xô mang số thứ tự bằng tần suất của nó. Điền chỗ trống:

```python
def top_k_frequent(nums, k):
    buckets = [[] for _ in range(____)]
    for value, count in Counter(nums).items():
        buckets[____].append(____)
    result = []
    for bucket in ____(buckets):
        result.extend(bucket)
    return result[:k]
```

Gợi ý: nếu mọi phần tử đều giống nhau thì tần suất lớn nhất là bao nhiêu, và mảng `buckets` cần mấy ô để
chỉ số đó hợp lệ?

Đáp án:

@@func solutions.py top_k_frequent

Thời gian O(n), bộ nhớ O(n). Cách dùng heap (bài 037) tốn O(n log k), và hợp hơn khi dữ liệu đến liên tục.

## Tự làm (You Do)

Tự viết trước, rồi so với `solutions.py`.

1. **36. Valid Sudoku** (@@lc 36): bảng 9×9 điền dở có vi phạm luật hàng, cột, ô 3×3 không? Gợi ý: ô 3×3
   của `(row, col)` có chữ ký gì?
2. **271. Encode and Decode Strings** (Premium, @@lc 271): biến danh sách chuỗi thành một chuỗi rồi khôi
   phục lại. Chuỗi có thể chứa **mọi** ký tự. Gợi ý: ghi độ dài trước nội dung.
3. Sửa `longest_consecutive` để trả về chính dãy số thay vì độ dài.

Lời giải bài 1 và 2:

@@func solutions.py is_valid_sudoku,encode,decode

# Khác ở Java và Node.js

**Java**

- Khóa là chữ đã sắp: `char[] a = word.toCharArray(); Arrays.sort(a); String key = new String(a);`. Đừng
  dùng `char[]` làm khóa: mảng so sánh theo địa chỉ, nên hai mảng cùng nội dung là hai khóa khác nhau.
- `groups.computeIfAbsent(key, k -> new ArrayList<>()).add(word)` thay cho `defaultdict(list)`.
- Tích có thể tràn `int`; đề 238 bảo đảm vừa 32 bit, còn bài khác thì dùng `long`.

**Node.js**

- `[...word].sort().join('')` cho khóa. Mảng làm khóa của `Map` cũng so theo địa chỉ, nên phải `join`.
- `nums.sort()` mặc định sắp theo **chuỗi**: `[10, 9].sort()` ra `[10, 9]`. Sắp số phải viết
  `(a, b) => a - b`.

# Lỗi hay gặp

`misconceptions.py` chạy ba lỗi dưới đây:

@@out misconceptions.py

1. **Nối chuỗi bằng một dấu phân cách.** `",".join(["a,b", "c"])` tách ra thành ba phần thay vì hai, vì
   dấu phẩy có thể nằm trong dữ liệu. Sửa: ghi độ dài trước mỗi chuỗi.
2. **Quên kiểm tra đầu dãy ở bài 128.** Bỏ `if value - 1 in values: continue` vẫn ra đáp án đúng, nên test
   nhỏ không phát hiện. Với một dãy dài, mỗi số lại đếm tới cuối và thuật toán thành O(n²).
3. **Dùng `list` làm khóa.** `sorted("lan")` trả về `list`, là kiểu thay đổi được nên không băm được. Sửa:
   `"".join(...)` hoặc `tuple(...)`.

# Tóm tắt

- Gom nhóm: tìm chữ ký giống nhau trong nhóm và khác nhau giữa các nhóm.
- Giá trị bị chặn trong khoảng nhỏ thì dùng làm chỉ số mảng, khỏi phải sắp xếp.
- "Mọi thứ trừ i" bằng phần trước ghép với phần sau.
- Vòng lặp lồng nhau chưa chắc là O(n²): đếm tổng số bước của vòng trong.

Bài tiếp theo: `030-two-pointers-ii`, khi sắp xếp trước giúp bỏ hẳn một vòng lặp.
=====QUIZ
# Quiz: Mảng và băm nâng cao

Trả lời mà không mở lại bài.

1. Một khóa dùng để gom nhóm phải thỏa hai điều kiện nào?
2. Gom các từ có cùng **tập** chữ cái (`"aab"` và `"ab"` cùng nhóm). Khóa là gì?
3. Vì sao `top_k_frequent` không cần sắp xếp? Mảng `buckets` cần bao nhiêu ô?
4. Với `nums = [1, 2, 3, 4]`, viết `result` sau lượt từ trái và sau lượt từ phải của bài 238.
5. Cách "lấy tích tất cả rồi chia cho `nums[i]`" hỏng với đầu vào nào?
6. Giải thích vì sao `longest_consecutive` là O(n) dù có `while` trong `for`.
7. Bỏ dòng kiểm tra đầu dãy thì kết quả có sai không? Điều gì thay đổi?
8. Mã hóa `["ab", "", "c#"]` theo cách độ dài kèm `#`. Vì sao dấu `#` trong dữ liệu không gây nhầm?
9. Tìm lỗi: `groups[sorted(word)].append(word)`.

<details><summary>Đáp án gợi ý</summary>

1. Cùng nhóm thì cùng khóa; khác nhóm thì khác khóa.
2. `"".join(sorted(set(word)))` hoặc `frozenset(word)`.
3. Tần suất nằm trong 1 tới `n`, nên dùng làm chỉ số. Cần `n + 1` ô, vì có thể có phần tử xuất hiện cả
   `n` lần. Sai hay gặp: `n` ô.
4. `[1, 1, 2, 6]`, rồi `[24, 12, 8, 6]`.
5. Có số 0: chia cho 0, và nếu có đúng một số 0 thì kết quả ở ô đó khác 0.
6. `while` chỉ bắt đầu ở đầu dãy, mỗi số thuộc một dãy, nên tổng số bước của mọi vòng `while` không quá
   `n`.
7. Kết quả vẫn đúng, thời gian thành O(n²) khi có dãy dài.
8. `2#ab0#2#c#`. Khi giải mã, ta đọc đúng số ký tự đã ghi rồi nhảy qua, không tìm `#` trong phần nội dung.
9. `sorted` trả về `list`, không băm được. Đổi thành `"".join(sorted(word))` hoặc `tuple`.

</details>
