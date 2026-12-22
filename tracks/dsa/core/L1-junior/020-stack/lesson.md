---
title: "Ngăn xếp: cặp mở đóng và biểu thức"
track: dsa/core
level: L1
prereqs:
  - tracks/dsa/core/L1-junior/010-stack-queue-deque-impl
  - tracks/dsa/core/L1-junior/018-arrays-and-hashing
status: verified
scene3d: null
sources:
  - https://leetcode.com/problems/valid-parentheses/
  - https://leetcode.com/problems/min-stack/
  - https://leetcode.com/problems/evaluate-reverse-polish-notation/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra khi nào "cái mới nhất phải xử lý trước" và dùng stack.
- Giải LeetCode 20, 155, 150.
- Lưu thêm thông tin vào stack để trả lời câu hỏi phụ trong O(1).

# Giải thích

Bài 010 đã cài stack. Bài này học cách nhận ra bài toán cần nó. Dấu hiệu chung: khi đọc từ trái sang phải, bạn gặp thứ **chưa xử lý được ngay**, phải để dành, và lúc cần lại thì cần cái **để dành gần nhất**.

## 1. Cặp mở đóng

`{[()]}`: gặp `)` thì nó phải đóng cho dấu mở **gần nhất** còn đang chờ. Stack giữ các dấu mở đang chờ. Hết chuỗi mà stack còn phần tử là có dấu chưa đóng.

## 2. Tính biểu thức

Dạng hậu tố viết phép toán sau hai số: `3 4 +` là `3 + 4`. Không cần ngoặc, không cần thứ tự ưu tiên. Gặp số thì để dành; gặp phép toán thì lấy hai số gần nhất, tính, rồi để kết quả lại.

## 3. Stack kèm thông tin

"Nhỏ nhất hiện tại là bao nhiêu?" Khi lấy phần tử nhỏ nhất ra, phải biết nhỏ nhất **trước đó**. Vì stack luôn quay lại đúng trạng thái cũ, ta cất kèm "nhỏ nhất tính tới đây" cùng mỗi phần tử.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): 20. Valid Parentheses

Đề (tóm tắt): chuỗi chỉ gồm `()[]{}`; mọi dấu mở có được đóng đúng loại, đúng thứ tự không? Đề gốc: https://leetcode.com/problems/valid-parentheses/

File `parentheses.py`:

```python
PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(text):
    waiting = []
    for symbol in text:
        if symbol not in PAIRS:
            waiting.append(symbol)
        elif not waiting or waiting.pop() != PAIRS[symbol]:
            return False
    return not waiting


if __name__ == "__main__":
    for text in ["{[()]}", "([)]", "((", "))"]:
        print(text, is_valid(text))
```

Kết quả:

```text
{[()]} True
([)] False
(( False
)) False
```

Vì sao viết thế này?

- Dict đi từ dấu **đóng** tới dấu mở, vì lúc gặp dấu đóng ta mới cần tra.
- `not waiting or ...`: stack trống thì dừng ở vế đầu, không gọi `pop()` trên list trống.
- `return not waiting` bắt trường hợp `((`. Trả về `True` ở đây là lỗi hay gặp nhất.
- Đếm số mở bằng số đóng là chưa đủ: `([)]` có số lượng khớp nhưng sai thứ tự.

O(n) thời gian, O(n) bộ nhớ.

## Cùng làm (We Do): 150. Evaluate Reverse Polish Notation

Đề (tóm tắt): tính biểu thức hậu tố cho dưới dạng danh sách chuỗi; chia lấy phần nguyên, **cắt về phía 0**. Đề gốc: https://leetcode.com/problems/evaluate-reverse-polish-notation/

Điền các chỗ trống. Gợi ý: số được lấy ra **trước** là vế trái hay vế phải?

```python
def evaluate(tokens):
    numbers = []
    for token in tokens:
        if token not in OPERATIONS:
            ____
            continue
        ____ = numbers.pop()
        ____ = numbers.pop()
        numbers.append(OPERATIONS[token](left, right))
    return ____
```

Đáp án (`we_do_rpn.py`):

```python
OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: int(a / b),
}


def evaluate(tokens):
    numbers = []
    for token in tokens:
        if token not in OPERATIONS:
            numbers.append(int(token))
            continue
        right = numbers.pop()
        left = numbers.pop()
        numbers.append(OPERATIONS[token](left, right))
    return numbers.pop()


if __name__ == "__main__":
    print(evaluate(["8", "2", "-", "3", "*"]))
    print(evaluate(["-7", "2", "/"]))
```

Kết quả:

```text
18
-3
```

Stack với ví dụ đầu: `[8]`, `[8, 2]`, `[6]`, `[6, 3]`, `[18]`. Số lấy ra trước là vế **phải**. Dùng `int(a / b)` vì `-7 // 2` trong Python làm tròn xuống thành `-4`, trái với đề.

## Tự làm (You Do)

1. **`you_do_1_min_stack.py`** — LeetCode 155, Min Stack: stack có `push`, `pop`, `top`, `get_min`, tất cả O(1). Gợi ý: mục 3. Đẩy 5, 2, 7; in nhỏ nhất; lấy hai lần; in nhỏ nhất. Kết quả: `2`, `5`. Đề gốc:
   https://leetcode.com/problems/min-stack/
2. **`you_do_2_backspace.py`** — `#` là phím xóa lùi. Viết `typed(text)` trả về nội dung cuối cùng. Với `"ab#c"` và `"##a"`. Kết quả: `ac`, `a`.
3. **`you_do_3_depth.py`** — độ lồng sâu nhất của các dấu ngoặc tròn trong một chuỗi hợp lệ. Có thật sự cần stack không? Với `"(1+(2*3))"`. Kết quả: `2`.

# Khác ở Java và Node.js

**Java**: dùng `Deque<Character> stack = new ArrayDeque<>();`. Phép `/` với `int` đã cắt về phía 0, đúng như đề. So hai `Integer` lấy từ stack phải dùng `equals`, không dùng `==`.

**Node.js**: mảng là stack. `[].pop()` trả về `undefined` nên không báo lỗi khi trống. Chia ra số thực: dùng `Math.trunc(a / b)`.

# Lỗi hay gặp

## 1. Đảo hai vế

Đoạn này sai với phép trừ và chia (`wrong_operand_order.py`):

```python
numbers = [8, 2]
print(numbers.pop() - numbers.pop())
```

Kết quả:

```text
-6
```

Vì sao: 2 được lấy ra trước. Phép cộng và nhân không lộ lỗi này. Cách sửa: `right = pop()`, `left = pop()`, rồi `left - right`.

## 2. Quên kiểm tra stack trống

Sai (`broken_empty_pop.py`):

```python
waiting = []
for symbol in ")(":
    if symbol == "(":
        waiting.append(symbol)
    else:
        waiting.pop()
```

Lỗi thật:

```text
IndexError: pop from empty list
```

Vì sao: dấu đóng đến khi chưa có dấu mở nào. Cách sửa: `if not waiting: return False`.

## 3. Quên kiểm tra phần còn lại

Trả về `True` khi hết chuỗi sẽ chấp nhận `"(("`. Cách sửa: `return not waiting`.

# Tóm tắt

- Cần cái để dành gần nhất: dùng stack.
- Ngoặc: đẩy dấu mở, gặp dấu đóng thì so với đỉnh, cuối cùng stack phải trống.
- Hậu tố: lấy ra lần đầu là vế phải.
- Cất thêm thông tin vào mỗi phần tử để trả lời nhanh.

Bài tiếp theo: `021-binary-search` — chia đôi không gian tìm kiếm.
