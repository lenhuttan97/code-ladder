title: Quay lui: chọn, đi tiếp, bỏ chọn
+ https://docs.python.org/3/library/itertools.html

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ cây lựa chọn của một bài sinh tổ hợp.
2. Viết khung quay lui ba bước: chọn, đi tiếp, bỏ chọn.
3. Chọn đúng biến thể: có thứ tự hay không, được dùng lại hay không, có phần tử trùng hay không.
4. Cắt nhánh sớm, và ước lượng số nghiệm để biết khi nào bài toán quá lớn.

# Giải thích

Bài 024 đi qua một cây có sẵn. Ở đây cây không có sẵn: mỗi nút là một **lựa chọn dở dang**, và ta dựng cây bằng
chính lời gọi đệ quy.

Các tập con của `[1, 2, 3]`:

```text
[]
├─ [1]
│   ├─ [1, 2]
│   │   └─ [1, 2, 3]
│   └─ [1, 3]
├─ [2]
│   └─ [2, 3]
└─ [3]
```

## Khung ba bước

```python
def explore(state):
    if done(state):
        result.append(path[:])      # copy
        return
    for choice in choices(state):
        path.append(choice)         # choose
        explore(next_state)         # go on
        path.pop()                  # undo
```

Cả chương trình dùng chung **một** danh sách `path`. Bước bỏ chọn trả nó về đúng trạng thái trước khi chọn, để
nhánh kế tiếp bắt đầu sạch.

## Bốn câu hỏi chọn biến thể

| Câu hỏi | Nếu có | Nếu không |
|---|---|---|
| Thứ tự có quan trọng? | thử mọi phần tử chưa dùng (`used`) | chỉ thử từ `start` trở đi |
| Được dùng lại một phần tử? | gọi tiếp với `i` | gọi tiếp với `i + 1` |
| Đầu vào có phần tử trùng? | sắp xếp, bỏ trùng trong **cùng một tầng** | không cần |
| Biết sớm là nhánh hỏng? | dừng ngay | đi tới hết |

## Cái giá

Có `2ⁿ` tập con và `n!` hoán vị. Với `n = 20` là hơn một triệu tập con, còn 13 phần tử đã có hơn 6 tỷ hoán vị.
Đề cho `n` rất nhỏ (khoảng 10 tới 20) là dấu hiệu của quay lui.

# Ví dụ

## Ví dụ mẫu (I Do)

### 78. Subsets

Đề (tóm tắt): liệt kê mọi tập con của mảng không trùng. Đề gốc: @@lc 78

@@func solutions.py subsets

Mỗi nút của cây là một tập con, nên ghi kết quả ngay khi vào hàm. `start` chỉ cho phép chọn phần tử đứng sau, nên
`[2, 1]` không xuất hiện khi đã có `[1, 2]`. Thời gian O(n · 2ⁿ), vì mỗi tập con phải được chép ra.

### 39. Combination Sum

Đề (tóm tắt): chọn các số có tổng bằng `target`, mỗi số được dùng nhiều lần. Đề gốc: @@lc 39

@@func solutions.py combination_sum

- Gọi tiếp với `i`, không phải `i + 1`, vì được dùng lại.
- Mảng đã sắp nên gặp số lớn hơn phần còn thiếu là `break`: mọi số sau đó cũng quá lớn. Đây là **cắt nhánh**.

## Cùng làm (We Do): 46. Permutations

Đề (tóm tắt): liệt kê mọi hoán vị của mảng không trùng. Đề gốc: @@lc 46

Giờ thứ tự quan trọng, nên không có `start`; phải nhớ phần tử nào đã dùng:

```python
def explore():
    if ____:
        result.append(____)
        return
    for i, value in enumerate(nums):
        if used[i]:
            continue
        used[i] = True
        path.append(value)
        explore()
        ____
        ____
```

Gợi ý: có hai thứ bị thay đổi trước khi đi tiếp. Cả hai phải được trả lại.

Đáp án:

@@func solutions.py permutations

## Tự làm (You Do)

Trả lời bốn câu hỏi ở trên trước khi viết code.

1. **90. Subsets II** (@@lc 90): như 78 nhưng mảng có phần tử trùng, kết quả không được trùng.
2. **40. Combination Sum II** (@@lc 40): như 39 nhưng mỗi phần tử dùng tối đa một lần, và có phần tử trùng.
3. **131. Palindrome Partitioning** (@@lc 131): cắt chuỗi thành các đoạn đối xứng. Lựa chọn ở mỗi bước là gì?
4. **17. Letter Combinations of a Phone Number** (@@lc 17): các chuỗi chữ ứng với dãy phím số.
5. **79. Word Search** (@@lc 79): tìm một từ trên lưới chữ, không đi lại ô cũ. "Bỏ chọn" ở đây là gì?

Lời giải bài 2, 3, 5 (bài 1 và 4 nằm trong `solutions.py`):

@@func solutions.py combination_sum_once,palindrome_partitions,word_exists

Bài 5 đánh dấu ô đã đi bằng cách tạm xóa chữ trong ô, rồi viết lại sau khi thử xong. Nhờ vậy không cần thêm một
`set`, và bảng trở về nguyên vẹn.

# Khác ở Java và Node.js

**Java**: `result.add(path)` mắc đúng lỗi 1 bên dưới; phải viết `result.add(new ArrayList<>(path))`. Xóa phần tử cuối
bằng `path.remove(path.size() - 1)`, hoặc `removeLast()` từ Java 21. Với `List<Integer>`, `remove(int)` xóa theo **vị
trí**, còn `remove(Integer)` xóa theo giá trị.

**Node.js**: chép bằng `[...path]`. Đệ quy sâu hàng chục nghìn tầng sẽ báo `RangeError: Maximum call stack size
exceeded`, nhưng quay lui hiếm khi sâu như vậy.

# Lỗi hay gặp

@@out misconceptions.py

1. **Không chép `path`** (`subsets_without_copy`): mọi phần tử trong kết quả là **cùng một** danh sách, và cuối cùng nó
   rỗng. Sửa: `path[:]`.
2. **Quên bỏ chọn** (`subsets_without_undo`): lựa chọn của nhánh trước dính sang nhánh sau.
3. **Bỏ trùng bằng `i > 0`** (`subsets_wrong_skip`): mất tập `[1, 1]`. Điều kiện đúng là `i > start`: chỉ cấm chọn hai
   giá trị giống nhau **ở cùng một tầng**. Chọn số 1 thứ hai sau khi đã chọn số 1 đầu là hợp lệ.

# Tóm tắt

- Quay lui là DFS trên cây lựa chọn: chọn, đi tiếp, bỏ chọn.
- Thứ tự không quan trọng thì dùng `start`; thứ tự quan trọng thì dùng `used`.
- Phần tử trùng: sắp xếp rồi bỏ qua khi `i > start` và bằng phần tử trước.
- Chép `path` khi lưu kết quả.
- Số nghiệm tăng theo hàm mũ; cắt nhánh sớm là cách duy nhất để chạy kịp.

Bài tiếp theo: `039-graphs-traversal`, đi trên đồ thị và nhớ những nơi đã tới.
=====QUIZ
# Quiz: Quay lui

Trả lời mà không mở lại bài.

1. Kể ba bước của khung quay lui. Bước nào hay bị quên, và hậu quả là gì?
2. Vì sao phải chép `path` khi đưa vào kết quả?
3. Vẽ cây lựa chọn của mọi hoán vị `[1, 2, 3]`. Có mấy lá?
4. Khi nào gọi đệ quy với `i`, khi nào với `i + 1`?
5. Với `[1, 1, 2]`, vì sao điều kiện bỏ trùng là `i > start` chứ không phải `i > 0`?
6. Đoán kết quả của `combination_sum([2, 3], 6)`.
7. Vì sao `break` trong Combination Sum chỉ đúng khi mảng đã sắp?
8. Đề cho `n <= 100000` và hỏi "đếm số tập con có tổng bằng k". Có nên quay lui không?
9. Trong Word Search, quên trả lại chữ cho ô sau khi thử thì lỗi gì xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Chọn, đi tiếp, bỏ chọn. Hay quên bỏ chọn: lựa chọn cũ dính sang nhánh khác.
2. `path` là một danh sách dùng chung và còn bị sửa tiếp.
3. 6 lá.
4. `i` khi được dùng lại phần tử, `i + 1` khi không.
5. `i > start` chỉ cấm trùng trong cùng một tầng. `i > 0` cấm luôn việc chọn cả hai số 1.
6. `[[2, 2, 2], [3, 3]]`.
7. `break` bỏ mọi số phía sau; chỉ an toàn khi chúng đều lớn hơn hoặc bằng số hiện tại.
8. Không: `2ⁿ` quá lớn. Đề đếm kiểu này thường cần quy hoạch động.
9. Các đường đi sau thấy ô trống và không đi qua được, nên bỏ sót đáp án; bảng của nơi gọi cũng bị hỏng.

</details>
