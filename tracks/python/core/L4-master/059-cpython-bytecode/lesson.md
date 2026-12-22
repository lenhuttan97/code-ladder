---
title: ""Bytecode: Python thật sự chạy cái gì""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L2-mid/034-dunder-and-overloading
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/dis.html
  - https://docs.python.org/3/whatsnew/3.14.html
  - https://docs.python.org/3/reference/executionmodel.html  # names and scopes
  - https://peps.python.org/pep-0659/  # specializing adaptive interpreter
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc bytecode của một hàm ngắn bằng `dis` và theo dõi stack.
2. Giải thích frame và vòng lặp đánh giá.
3. Dùng bytecode để lý giải hai chuyện khó hiểu: `UnboundLocalError` và việc `+=` không nguyên khối.
4. Biết điều gì trong bytecode không được dựa vào.

# Giải thích

Bài 034 cho thấy `a + b` gọi `__add__`. Ai gọi? Ở giữa mã nguồn và kết quả còn một tầng nữa mà bài này mở ra.

## Biên dịch rồi mới chạy

CPython dịch mã nguồn thành **bytecode**: dãy lệnh nhỏ cho một máy ảo. Bước này xảy ra khi nạp file, kết quả của module được cất trong `__pycache__`. Mỗi hàm mang bytecode của mình trong đối tượng `__code__`.

## Máy ảo dùng stack

Lệnh không nhận tham số bằng tên. Nó lấy giá trị ở đỉnh **stack** và đặt kết quả trở lại. Tính `price * count + 5`: đẩy hai số, nhân (lấy hai, trả một), đẩy 5, cộng.

## Frame là một lần gọi hàm

Mỗi lần gọi hàm có một **frame**: biến cục bộ, stack riêng, và vị trí lệnh đang chạy. Traceback chính là dãy frame in ra. **Vòng lặp đánh giá** lấy lệnh kế tiếp của frame hiện tại, thực hiện, rồi lặp lại.

# Ví dụ

Tên lệnh thay đổi theo từng phiên bản Python. Kết quả ở đây chạy trên Python 3.14; ở bản khác, `run.sh` có thể báo khác output.

## Ví dụ mẫu (I Do): đọc một hàm

`read_bytecode.py`:

```python
import dis


def total(price, count):
    return price * count + 5


dis.dis(total)
print("constants:", total.__code__.co_consts)
print("locals:   ", total.__code__.co_varnames)
print("stack size:", total.__code__.co_stacksize)
```

```
  4           RESUME                   0

  5           LOAD_FAST_BORROW_LOAD_FAST_BORROW 1 (price, count)
              BINARY_OP                5 (*)
              LOAD_SMALL_INT           5
              BINARY_OP                0 (+)
              RETURN_VALUE
constants: (5,)
locals:    ('price', 'count')
stack size: 2
```

Cột trái là số dòng trong file. Theo dõi stack với `price = 10`, `count = 3`:

| Lệnh | Stack sau lệnh |
|---|---|
| `LOAD_FAST_BORROW_LOAD_FAST_BORROW` | 10, 3 |
| `BINARY_OP (*)` | 30 |
| `LOAD_SMALL_INT 5` | 30, 5 |
| `BINARY_OP (+)` | 35 |
| `RETURN_VALUE` | trả 35 |

- `FAST` nghĩa là biến cục bộ, đọc theo số thứ tự, không phải tra tên trong `dict`.
- Tên dài là hai lệnh hay đi liền nhau được gộp làm một.
- `BORROW` là một tối ưu: đọc biến mà không tăng số đếm tham chiếu. Bài 060 giải thích số đếm này.

## Tự chạy bytecode

Cách chắc nhất để hiểu vòng lặp đánh giá là viết một cái. `tiny_vm.py` chạy được các hàm đơn giản:

```python
"""An evaluation loop for a handful of opcodes: enough to run simple functions."""
import dis
import operator

BINARY = {"+": operator.add, "-": operator.sub, "*": operator.mul}
COMPARE = {"<": operator.lt, ">": operator.gt, "==": operator.eq}


def run(function, *arguments, trace=False):
    code = function.__code__
    variables = dict(zip(code.co_varnames, arguments))
    instructions = list(dis.get_instructions(function))
    position = {instruction.offset: index for index, instruction in enumerate(instructions)}
    stack, index = [], 0
    while True:
        instruction = instructions[index]
        index += 1
        name, value = instruction.opname, instruction.argval
        if name in ("RESUME", "NOT_TAKEN"):
            continue
        if name in ("LOAD_FAST", "LOAD_FAST_BORROW"):
            stack.append(variables[value])
        elif name in ("LOAD_FAST_LOAD_FAST", "LOAD_FAST_BORROW_LOAD_FAST_BORROW"):
            stack += [variables[item] for item in value]
        elif name in ("LOAD_CONST", "LOAD_SMALL_INT"):
            stack.append(value)
        elif name == "STORE_FAST":
            variables[value] = stack.pop()
        elif name == "BINARY_OP":
            right, left = stack.pop(), stack.pop()
            stack.append(BINARY[instruction.argrepr.rstrip("=")](left, right))
        elif name == "COMPARE_OP":
            right, left = stack.pop(), stack.pop()
            stack.append(COMPARE[instruction.argrepr.removeprefix("bool(").rstrip(")")](left, right))
        elif name == "POP_JUMP_IF_FALSE":
            if not stack.pop():
                index = position[value]
        elif name in ("JUMP_BACKWARD", "JUMP_FORWARD"):
            index = position[value]
        elif name == "RETURN_VALUE":
            return stack.pop()
        else:
            raise NotImplementedError(name)
        if trace:
            print(f"{name:<34} stack={stack}")
```

`run_vm.py`:

```python
from tiny_vm import run


def total(price, count):
    return price * count + 5


def sum_to(n):
    result = 0
    while n > 0:
        result += n
        n -= 1
    return result


print("result:", run(total, 10, 3, trace=True))
print("sum_to(100):", run(sum_to, 100), "real:", sum_to(100))
```

```
LOAD_FAST_BORROW_LOAD_FAST_BORROW  stack=[10, 3]
BINARY_OP                          stack=[30]
LOAD_SMALL_INT                     stack=[30, 5]
BINARY_OP                          stack=[35]
result: 35
sum_to(100): 5050 real: 5050
```

`while` trong mã nguồn biến thành `POP_JUMP_IF_FALSE` và `JUMP_BACKWARD`: chỉ là đổi giá trị của `index`. Vòng lặp thật của CPython viết bằng C, có hàng trăm lệnh, nhưng cùng một khung.

## Nhìn thấy frame

`frames.py`:

```python
import sys


def inner():
    frame = sys._getframe()
    while frame:
        names = sorted(frame.f_locals) if frame.f_back and frame.f_code.co_name != "<module>" else "(module names)"
        print(frame.f_code.co_name, "line", frame.f_lineno, "locals", names)
        frame = frame.f_back if frame.f_code.co_name != "<module>" else None


def outer(order_id):
    status = "new"
    inner()


outer(7)
```

```
inner line 8 locals ['frame']
outer line 14 locals ['order_id', 'status']
<module> line 17 locals (module names)
```

Mỗi frame nhớ dòng đang chạy và biến cục bộ của riêng nó. Debugger và traceback đọc đúng những thứ này.

## Lệnh tự thay đổi khi chạy nhiều

`specialize.py`:

```python
import dis


def add(a, b):
    return a + b


def opcode():
    return next(i.opname for i in dis.get_instructions(add, adaptive=True) if i.opname.startswith("BINARY_OP"))


print("before:     ", opcode())
for number in range(1000):
    add(number, 1)
print("after ints: ", opcode())
for _ in range(1000):
    add("a", "b")
print("after texts:", opcode())
```

```
before:      BINARY_OP
after ints:  BINARY_OP_ADD_INT
after texts: BINARY_OP_ADD_UNICODE
```

Từ Python 3.11, một lệnh chạy đủ nhiều với cùng kiểu dữ liệu sẽ được thay bằng bản chuyên dụng (`BINARY_OP_ADD_INT`). Gặp kiểu khác thì nó quay về bản chung rồi chuyên hóa lại. Vì vậy hàm luôn nhận cùng một kiểu dữ liệu chạy nhanh hơn chút ít.

## Cùng làm (We Do): vì sao hàm này lỗi?

`broken_unbound.py`:

```python
stock = 5


def sell():
    print("before:", stock)
    stock = stock - 1


sell()
```

```
Traceback (most recent call last):
  File "broken_unbound.py", line 9, in <module>
    sell()
    ~~~~^^
  File "broken_unbound.py", line 5, in sell
    print("before:", stock)
                     ^^^^^
UnboundLocalError: cannot access local variable 'stock' where it is not associated with a value
```

Dòng lỗi là `print`, dòng **trước** phép gán. Hoàn thành lời giải thích:

```
Trình biên dịch thấy phép gán `stock = ...` ở đâu đó trong hàm,
nên coi stock là biến ____ trong ____ hàm.
Lệnh đọc nó là LOAD_FAST..., không phải ____.
Lúc print chạy, ô của stock ____.
```

Đáp án: cục bộ; toàn bộ; `LOAD_GLOBAL`; chưa có giá trị. Phạm vi của tên được quyết định lúc biên dịch, cho cả hàm. Cách sửa tốt nhất là nhận `stock` làm tham số và trả về giá trị mới.

## Tự làm (You Do)

1. `60 * 60 * 24` trong hàm: phép nhân chạy mỗi lần gọi hay chỉ một lần?
2. List comprehension có tạo hàm con không? Tìm `MAKE_FUNCTION` trong bytecode.
3. Thêm lệnh `LOAD_GLOBAL` vào `tiny_vm.py` để hàm đọc được hằng số của module.

Lời giải bài 1 và 2:

`you_do.py`:

```python
import dis


def opcodes(function):
    return [i.opname for i in dis.get_instructions(function)]


def folded():
    return 60 * 60 * 24


def with_list(items):
    return [item * 2 for item in items]


if __name__ == "__main__":
    print("1.", folded.__code__.co_consts, opcodes(folded))
    print("2.", "MAKE_FUNCTION" in opcodes(with_list), "FOR_ITER" in opcodes(with_list))
```

```
1. (60, 86400) ['RESUME', 'LOAD_CONST', 'RETURN_VALUE']
2. False True
```

Bài 1: trình biên dịch tính sẵn 86400. Cứ viết `60 * 60 * 24` cho dễ đọc. Bài 2: từ Python 3.12, comprehension được viết thẳng vào hàm, không còn hàm con.

# Lỗi hay gặp

## 1. "`counter += 1` là một thao tác"

`misconception_atomic.py`:

```
['LOAD_GLOBAL', 'LOAD_SMALL_INT', 'BINARY_OP', 'STORE_GLOBAL']
```

Vì sao: bốn lệnh gồm đọc, đẩy số 1, cộng, ghi. Thread khác có thể chen vào giữa đọc và ghi. Sửa: dùng `threading.Lock` (bài 054). Bài 061 quay lại chuyện này.

## 2. Tối ưu bằng cách đếm lệnh bytecode

Ít lệnh hơn không có nghĩa là nhanh hơn: một lệnh `CALL` có thể chạy cả giây. Sửa: đo bằng `timeit` (bài 063). Dùng `dis` để hiểu, không dùng để so tốc độ.

## 3. Viết chương trình phụ thuộc vào tên lệnh

Tài liệu của `dis` nói bytecode là chi tiết cài đặt của CPython, có thể đổi giữa các phiên bản. `tiny_vm.py` cũng sẽ hỏng khi Python thêm lệnh mới; nó chỉ để học.

## 4. "Python là ngôn ngữ thông dịch nên không có bước biên dịch"

Có bước biên dịch, nên lỗi cú pháp ở dòng cuối làm cả file không chạy dòng nào. Nhưng nó không kiểm tra kiểu hay tên biến toàn cục, nên những lỗi đó chờ tới lúc chạy mới lộ.

# Tóm tắt

- Mã nguồn được dịch thành bytecode, lưu trong `__code__`.
- Máy ảo lấy và đặt giá trị trên stack của frame.
- Phạm vi của tên được quyết định lúc biên dịch, cho cả hàm.
- `+=` là nhiều lệnh, nên không an toàn giữa các thread.
- Bytecode là chi tiết của phiên bản: đọc để hiểu, đừng phụ thuộc.

Bài tiếp theo: `060-object-model-and-gc`, các giá trị trên stack sống bao lâu và ai dọn chúng.
