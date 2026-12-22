---
title: "Ruff: kiểm tra và định dạng code tự động"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/045-pyproject-toml
status: verified
scene3d: null
sources:
  - https://docs.astral.sh/ruff/tutorial/
  - https://docs.astral.sh/ruff/rules/
  - https://docs.astral.sh/ruff/configuration/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt *lint* (tìm lỗi) với *format* (sắp lại hình thức).
2. Chạy `ruff check`, `ruff check --fix` và `ruff format`, và biết lệnh nào sửa file.
3. Chọn nhóm quy tắc trong `pyproject.toml` cho dự án.
4. Đọc mã lỗi, tra lý do, và bỏ qua một dòng khi có lý do chính đáng.

# Giải thích

Khi review, người ta hay tốn thời gian cho những việc máy làm được: thiếu dòng trống, import thừa, nháy đơn hay nháy kép. Tệ hơn, trong lúc mải nhìn những thứ đó, lỗi thật lọt qua.

- **Formatter** sắp lại hình thức: khoảng trắng, xuống dòng, dấu nháy. Ý nghĩa của code không đổi, và cả nhóm khỏi tranh luận.
- **Linter** đọc code tìm chỗ **đáng ngờ**: biến không dùng, `except:` trống, danh sách làm giá trị mặc định.

**Ruff** làm cả hai trong một công cụ rất nhanh. Nó đọc cấu hình từ `pyproject.toml` (bài 045).

| Lệnh | Sửa file? |
|---|---|
| `ruff check` | không, chỉ báo |
| `ruff check --fix` | có, những lỗi sửa được an toàn |
| `ruff format` | có |
| `ruff format --check` | không; dùng trong CI |

## Mã quy tắc

Mỗi quy tắc có mã: chữ cái chỉ nhóm, số chỉ quy tắc.

| Nhóm | Bắt được |
|---|---|
| `F` | import thừa, biến không dùng, tên không tồn tại |
| `E` | lỗi về phong cách theo PEP 8 |
| `I` | thứ tự `import` |
| `UP` | cú pháp cũ có cách viết mới hơn |
| `B` | những cái bẫy hay gây bug |
| `SIM` | đoạn viết được gọn hơn |

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): dọn một file lộn xộn

`messy.py`:

```python
# module: messy on purpose
import os, sys
import json
from typing import List, Optional

def load( path, seen = [] ):
    seen.append(path)
    try:
        f = open(path)
        return json.load(f)
    except:
        return None

def find(items:List[str], name:Optional[str]=None):
    for item in items:
        if item == name:
            return True
    return False

def report(total):
    unused = 5
    print(f"done")
    if total == None: return
    print('total: ' + str(total))
```

Cấu hình trong `pyproject.toml`:

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "SIM"]

[tool.ruff.lint.per-file-ignores]
"test_*.py" = ["B017"]
```

Chạy lần lượt ba lệnh (`demo.sh`):

```
$ ruff check --output-format=concise
messy.py:2:1: E401 [*] Multiple imports on one line
messy.py:2:1: I001 [*] Import block is un-sorted or un-formatted
messy.py:2:8: F401 [*] `os` imported but unused
messy.py:2:12: F401 [*] `sys` imported but unused
messy.py:4:1: UP035 `typing.List` is deprecated, use `list` instead
messy.py:6:24: B006 Do not use mutable data structures for parameter defaults
messy.py:9:13: SIM115 Use a context manager for opening files
messy.py:11:5: E722 Do not use bare `except`
messy.py:14:16: UP006 [*] Use `list` instead of `List` for type annotation
messy.py:14:32: UP045 [*] Use `X | None` for type annotations
messy.py:15:5: SIM110 Use `return any(item == name for item in items)` instead of `for` loop
messy.py:21:5: F841 Local variable `unused` is assigned to but never used
messy.py:22:11: F541 [*] f-string without any placeholders
messy.py:23:17: E711 Comparison to `None` should be `cond is None`
messy.py:23:21: E701 Multiple statements on one line (colon)
Found 15 errors.
[*] 7 fixable with `--fix` (4 unsafe fixes available with `--fix --unsafe-fixes`).

$ ruff check --fix --output-format=concise
messy.py:5:24: B006 Do not use mutable data structures for parameter defaults
messy.py:8:13: SIM115 Use a context manager for opening files
messy.py:10:5: E722 Do not use bare `except`
messy.py:14:5: SIM110 Use `return any(item == name for item in items)` instead of `for` loop
messy.py:20:5: F841 Local variable `unused` is assigned to but never used
messy.py:22:17: E711 Comparison to `None` should be `cond is None`
messy.py:22:21: E701 Multiple statements on one line (colon)
Found 16 errors (9 fixed, 7 remaining).
4 unsafe fixes available with `--fix --unsafe-fixes`.

$ ruff format
1 file reformatted
$ cat messy.py
# module: messy on purpose
import json


def load(path, seen=[]):
    seen.append(path)
    try:
        f = open(path)
        return json.load(f)
    except:
        return None


def find(items: list[str], name: str | None = None):
    for item in items:
        if item == name:
            return True
    return False


def report(total):
    unused = 5
    print("done")
    if total == None:
        return
    print("total: " + str(total))
```

Đọc kết quả:

- Lần đầu báo tất cả, chưa sửa gì. Dấu `[*]` là lỗi Ruff tự sửa được.
- `--fix` xử lý những lỗi an toàn: xóa import thừa, sắp thứ tự, đổi `List[str]` thành `list[str]`.
- Phần còn lại cần **bạn** quyết định. Ruff không biết `except:` nên bắt lỗi nào.
- `ruff format` lo dấu nháy và khoảng trắng.

### Sửa phần còn lại

Mỗi mã đều tra được lý do ngay trong terminal. `ruff rule B006` bắt đầu như sau (`explain.sh`):

```
# mutable-parameter-default (B006)

Derived from the **flake8-bugbear** linter.

Fix is sometimes available.

## What it does
Checks for uses of mutable objects as function parameter defaults.

## Why is this bad?
Function defaults are evaluated once, when the function is defined.
```

`clean.py` là bản sau khi sửa tay:

```python
# module: the same code after the remaining fixes
import json


def load(path, seen=None):
    if seen is not None:
        seen.append(path)
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return None


def find(items: list[str], name: str | None = None):
    return any(item == name for item in items)


def report(total):
    print("done")
    if total is None:
        return
    print("total: " + str(total))
```

```
$ ruff check clean.py && ruff format --check clean.py
All checks passed!
1 file already formatted
```

Hai lỗi trong số đó là bug thật: danh sách `seen=[]` được dùng chung cho mọi lần gọi, và `except:` nuốt cả `Ctrl+C`.

## Cùng làm (We Do): thêm vào một dự án cũ

Dự án có 400 file chưa từng dùng linter. Bật hết quy tắc thì ra 5000 lỗi. Xếp các bước sau theo thứ tự hợp lý:

- a. bật thêm nhóm `B`, sửa, rồi tới nhóm khác
- b. `ruff format` trong **một** commit riêng
- c. chỉ bật nhóm `F`, sửa hết
- d. thêm `ruff check` và `ruff format --check` vào CI

Gợi ý: nhóm nào bắt lỗi thật nhiều nhất với ít tranh cãi nhất? Vì sao định dạng nên nằm riêng một commit?

Đáp án: b, c, d, a. Commit chỉ có định dạng thì người review bỏ qua được, và `git blame -w` hoặc `.git-blame-ignore-revs` bỏ qua được nó.

## Tự làm (You Do)

1. Chép `messy.py` ra ngoài và tự sửa tới khi `ruff check` báo `All checks passed!`, không nhìn `clean.py`.
2. Thêm nhóm `S` (bảo mật) vào `select` rồi chạy trên một dự án của bạn. Nó tìm ra gì?
3. Cài tiện ích Ruff cho VS Code và bật định dạng khi lưu.
4. Viết hai bước cho GitHub Actions (`git/core#022`) để chặn code chưa định dạng.

Bài 4: `ruff check .` và `ruff format --check .`; cả hai trả về mã khác 0 khi có vấn đề.

# Lỗi hay gặp

1. **`# noqa` không ghi mã.** Nó tắt **mọi** quy tắc trên dòng đó, gồm cả lỗi mới sau này. Viết `# noqa: F401`, kèm lý do. Quy tắc `RUF100` tìm những `noqa` đã thừa (`noqa.sh`):

```
a.py:3:14: RUF100 [*] Unused `noqa` directive (unused: `F841`)
Found 1 error.
[*] 1 fixable with `--fix`.
```

2. **Chạy `--unsafe-fixes` cho nhanh.** Những sửa đổi đó có thể làm đổi hành vi. Chỉ dùng khi đọc lại từng chỗ.
3. **Mỗi người một phiên bản Ruff.** Quy tắc thay đổi theo phiên bản, nên máy bạn xanh mà CI đỏ. Đặt nó vào nhóm `dev` và để file khóa giữ phiên bản.
4. **Tin rằng sạch lỗi lint là code đúng.** Linter không biết yêu cầu của bạn. Vẫn cần test và type hint.
5. **Dùng thêm Black, isort, Flake8 song song.** Chúng làm cùng việc và có thể sửa qua sửa lại lẫn nhau.

# Tóm tắt

- `ruff check` tìm lỗi, `ruff format` sắp hình thức.
- `--fix` chỉ sửa chỗ an toàn; phần còn lại cần suy nghĩ.
- Chọn nhóm quy tắc trong `pyproject.toml`, bật dần.
- `noqa` luôn kèm mã.
- Chạy cả hai lệnh trong CI.

Bài tiếp theo: `047-build-and-publish`, đóng gói để người khác cài bằng `pip`.
