---
title: "Nhập môn quy hoạch động"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/014-recursion-and-divide-conquer
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/climbing-stairs/
  - https://leetcode.com/problems/min-cost-climbing-stairs/
  - https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/  # dynamic programming
  - https://docs.python.org/3/library/functools.html#functools.cache
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra bài con lặp lại bằng cách vẽ cây đệ quy.
- Đi qua ba bước: đệ quy → ghi nhớ → bảng.
- Phát biểu ý nghĩa của `dp[i]` bằng một câu trước khi viết công thức.
- Giải LeetCode 70 và 746.

# Giải thích

Bài 014 nói chia để trị hợp khi các phần **không** trùng nhau. Bài này là trường hợp ngược lại: cùng một bài con bị hỏi đi hỏi lại. **Quy hoạch động** (dynamic programming, DP) là đệ quy cộng thêm việc không tính lại.

## 1. Bài con lặp lại

Số cách leo `n` bậc, mỗi bước 1 hoặc 2 bậc. Bước cuối cùng là 1 bậc (từ bậc `n-1`) hoặc 2 bậc (từ bậc `n-2`), nên:

`cách(n) = cách(n-1) + cách(n-2)`

`cách(5)` gọi `cách(4)` và `cách(3)`; `cách(4)` lại gọi `cách(3)`. Cây phình gần gấp đôi mỗi khi `n` tăng 1, trong khi chỉ có `n` câu hỏi khác nhau.

## 2. Hai cách không tính lại

- **Ghi nhớ** (memoization, từ trên xuống): giữ nguyên đệ quy, tính xong thì cất kết quả; lần sau tra.
- **Bảng** (tabulation, từ dưới lên): tính từ bài nhỏ nhất, điền dần vào mảng `dp`. Không có đệ quy nên không lo độ sâu.

## 3. Bốn câu hỏi

1. `dp[i]` **nghĩa là gì**? Viết thành một câu.
2. Công thức tính `dp[i]` từ các ô trước?
3. Các ô đầu tiên bằng bao nhiêu?
4. Đáp án nằm ở ô nào?

Câu 1 mơ hồ thì ba câu sau sẽ sai. Khi `dp[i]` chỉ cần hai ô trước, giữ hai biến là đủ, không cần cả mảng.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 70. Climbing Stairs

Đề (tóm tắt): đếm số cách leo `n` bậc, mỗi bước 1 hoặc 2 bậc. Đề gốc: https://leetcode.com/problems/climbing-stairs/

File `climb_stairs.py`:

```python
calls = 0


def climb_recursive(n):
    global calls
    calls += 1
    if n <= 1:
        return 1
    return climb_recursive(n - 1) + climb_recursive(n - 2)


def climb_memo(n, known=None):
    global calls
    calls += 1
    if known is None:
        known = {}
    if n <= 1:
        return 1
    if n not in known:
        known[n] = climb_memo(n - 1, known) + climb_memo(n - 2, known)
    return known[n]


def climb_table(n):
    ways = [1] * (n + 1)
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


def climb_two_variables(n):
    previous, current = 1, 1
    for _ in range(2, n + 1):
        previous, current = current, previous + current
    return current


if __name__ == "__main__":
    for climb in (climb_recursive, climb_memo):
        calls = 0
        print(climb.__name__, climb(20), "số lời gọi:", calls)
    print(climb_table(20), climb_two_variables(20))
```

Kết quả:

```text
climb_recursive 10946 số lời gọi: 21891
climb_memo 10946 số lời gọi: 39
10946 10946
```

Vì sao đi theo thứ tự này?

- `climb_recursive` đúng nhưng O(2ⁿ) lời gọi. Nó cho ta công thức và trường hợp cơ sở.
- `climb_memo` thêm đúng một dict: 21891 lời gọi còn 39. Thời gian O(n).
- `climb_table`: `ways[i]` là **số cách tới bậc i**. Hai ô đầu bằng 1: đứng yên ở bậc 0 là một cách.
- `climb_two_variables`: công thức chỉ nhìn hai ô trước nên bộ nhớ còn O(1).

Trong thực tế, đặt `@functools.cache` trên hàm đệ quy là có bản ghi nhớ mà không phải tự viết dict.

## Cùng làm (We Do): 746. Min Cost Climbing Stairs

Đề (tóm tắt): đứng ở bậc `i` phải trả `cost[i]`, rồi được bước 1 hoặc 2 bậc. Bắt đầu miễn phí ở bậc 0 hoặc 1. Chi phí nhỏ nhất để lên **đỉnh**, tức là vượt qua bậc cuối. Đề gốc: https://leetcode.com/problems/min-cost-climbing-stairs/

Chọn: `total[i]` là chi phí nhỏ nhất để **đứng được ở** bậc `i` (chưa trả `cost[i]`).

Điền các chỗ trống. Gợi ý: đỉnh là bậc số mấy?

```python
def min_cost(cost):
    total = [0] * (____)
    for i in range(2, len(cost) + 1):
        one_step = total[i - 1] + ____
        two_steps = total[i - 2] + ____
        total[i] = ____
    return ____
```

Đáp án (`we_do_min_cost.py`):

```python
def min_cost(cost):
    total = [0] * (len(cost) + 1)
    for i in range(2, len(cost) + 1):
        one_step = total[i - 1] + cost[i - 1]
        two_steps = total[i - 2] + cost[i - 2]
        total[i] = min(one_step, two_steps)
    return total[-1]


if __name__ == "__main__":
    print(min_cost([10, 15, 20]))
    print(min_cost([1, 100, 1, 1, 100, 1]))
```

Kết quả:

```text
15
4
```

Ví dụ thứ hai đi qua các bậc 0, 2, 3, 5, mỗi bậc tốn 1. Đỉnh là bậc `len(cost)`, nên mảng dài hơn `cost` một ô. `total[0] = total[1] = 0` vì được bắt đầu miễn phí ở đó.

## Tự làm (You Do)

1. **`you_do_1_three_steps.py`** — như bài 70 nhưng mỗi bước được 1, 2 hoặc 3 bậc. `n = 4`. Kết quả: `7`.
2. **`you_do_2_coins.py`** — số đồng xu ít nhất để trả đúng `amount`, mỗi loại dùng bao nhiêu cũng được, không trả được thì `-1`. Với `[1, 3, 4]`: 6 và `[5]`: 3. Kết quả: `2`, `-1`.
3. **`you_do_3_grid_paths.py`** — số đường đi từ góc trên trái tới góc dưới phải của lưới 3 × 4, chỉ đi phải hoặc xuống. Kết quả: `10`.

# Khác ở Java và Node.js

**Java**: không có `cache` sẵn; dùng mảng `int[] memo` hoặc `Map<Integer, Integer>`. Số cách tăng rất nhanh: vượt `int` từ `n = 46` với bài 70, dùng `long` nếu đề cho `n` lớn hơn.

**Node.js**: dùng mảng hoặc `Map`. Số chỉ chính xác tới `Number.MAX_SAFE_INTEGER` (khoảng 9 × 10¹⁵); lớn hơn phải dùng `BigInt`. Python không có giới hạn này.

# Lỗi hay gặp

## 1. Tham lam thay vì DP

Đoạn này chọn đồng lớn nhất trước (`wrong_greedy_coins.py`):

```python
amount, used = 6, []
for coin in [4, 3, 1]:
    while amount >= coin:
        amount -= coin
        used.append(coin)
print(used)
```

Kết quả:

```text
[4, 1, 1]
```

Vì sao: ba đồng, trong khi 3 + 3 chỉ cần hai. Chọn tốt nhất trước mắt không chắc tốt nhất toàn cục. Cách sửa: xét **mọi** lựa chọn cho đồng cuối cùng và lấy nhỏ nhất.

## 2. Mảng thiếu một ô

Sai (`broken_size.py`):

```python
def climb(n):
    ways = [1] * n
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


climb(5)
```

Lỗi thật:

```text
IndexError: list assignment index out of range
```

Vì sao: cần các ô 0 tới `n`, tức là `n + 1` ô. Cách sửa: `[1] * (n + 1)`.

## 3. Không nói rõ `dp[i]`

Ở bài 746, "chi phí tới bậc i" có thể hiểu là đã trả hay chưa trả `cost[i]`. Trộn hai cách hiểu thì công thức cộng thừa hoặc thiếu một lần. Cách sửa: viết câu định nghĩa thành chú thích ngay trên mảng.

# Tóm tắt

- DP = đệ quy + không tính lại bài con.
- Đi từ đệ quy thô, thêm ghi nhớ, rồi đổi sang bảng nếu cần.
- Trả lời bốn câu: nghĩa, công thức, ô đầu, ô đáp án.
- Chỉ nhìn vài ô trước thì giữ vài biến.

Bài tiếp theo: `027-bit-manipulation` — làm việc trực tiếp trên các bit.
