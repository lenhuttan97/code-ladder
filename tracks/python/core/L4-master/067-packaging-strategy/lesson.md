---
title: ""Chiến lược đóng gói: pip, Poetry hay uv cho đội của bạn""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L2-mid/047-build-and-publish
  - tracks/python/core/L2-mid/048-poetry-vs-uv
  - tracks/python/core/L4-master/066-type-checking-at-scale
status: verified
scene3d: null
sources:
  - https://packaging.python.org/en/latest/guides/tool-recommendations/
  - https://docs.astral.sh/uv/concepts/projects/sync/  # uv.lock, export
  - https://python-poetry.org/docs/basic-usage/
  - https://pip.pypa.io/en/stable/cli/pip_lock/
  - https://packaging.python.org/en/latest/specifications/pylock-toml/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt khai báo phụ thuộc (khoảng phiên bản) với file khóa (phiên bản chính xác).
2. Áp dụng khác nhau cho ứng dụng và thư viện.
3. So sánh pip, Poetry, uv theo nhu cầu của đội.
4. Lập kế hoạch chuyển công cụ mà vẫn còn đường lui.

# Giải thích

Bài 048 dạy lệnh của Poetry và uv. Ở mức này, câu hỏi khác đi: mười người, ba dịch vụ, một thư viện dùng chung. Chọn gì để máy ai cũng chạy giống nhau?

## Hai câu hỏi khác nhau

- "Code của tôi **chấp nhận** những phiên bản nào?" Trả lời trong `pyproject.toml`, bằng khoảng: `httpx>=0.27`.
- "Lần cài này **dùng** đúng phiên bản nào?" Trả lời trong **file khóa** (lock file): từng gói, kể cả gói gián tiếp, kèm mã băm.

## Ứng dụng và thư viện

**Ứng dụng** là điểm cuối: bạn quyết định mọi phiên bản. Khóa lại và commit file khóa.

**Thư viện** nằm chung môi trường với những thư viện khác. Khóa chính xác thì chúng không sống chung được. Hãy khai báo khoảng rộng nhất mà bạn có test.

## Phần chung ngày càng nhiều

`pyproject.toml` là chuẩn chung của cả ba công cụ. Từ PEP 751 còn có định dạng khóa chung, `pylock.toml`. uv xuất được định dạng này, pip tạo được bằng `pip lock`. Nhờ vậy, đổi công cụ rẻ hơn trước nhiều.

# Ví dụ

## Ví dụ mẫu (I Do): vì sao cần file khóa

`resolver.py` là bộ giải phụ thuộc thu nhỏ: thử phiên bản mới nhất trước, vướng thì lùi lại.

```python
def resolve(wanted, index, chosen=None):
    """`wanted` is [(name, lowest, below)]. Return {name: version}, or None when nothing fits."""
    chosen = chosen or {}
    if not wanted:
        return chosen
    (name, low, below), *rest = wanted
    if name in chosen:
        return resolve(rest, index, chosen) if low <= chosen[name] < below else None
    for version in sorted(index[name], reverse=True):
        if low <= version < below:
            needs = [(other, *limits) for other, limits in index[name][version].items()]
            found = resolve(rest + needs, index, chosen | {name: version})
            if found:
                return found
    return None
```

`demo.py`:

```python
from copy import deepcopy

from resolver import INDEX, resolve

ANY = ((0, 0), (99, 0))
wanted = [("web", *ANY), ("report", *ANY)]


def show(result):
    return ", ".join(f"{name} {'.'.join(map(str, version))}" for name, version in sorted(result.items()))


monday = resolve(wanted, INDEX)
print("monday:   ", show(monday))

tuesday_index = deepcopy(INDEX)
tuesday_index["http"][(1, 6)] = {}
print("tuesday:  ", show(resolve(wanted, tuesday_index)))
print("with lock:", show(monday))
```

```
monday:    http 1.5, report 1.0, web 1.0
tuesday:   http 1.6, report 1.0, web 1.0
with lock: http 1.5, report 1.0, web 1.0
```

1. **Thứ hai**: `web 2.0` cần `http 2.x`, `report` cần `http 1.x`. Không sống chung được, nên bộ giải lùi `web` về 1.0. Phiên bản bạn nhận được là kết quả của cả tập, không phải của từng gói.
2. **Thứ ba**: ai đó phát hành `http 1.6`. Cùng một `pyproject.toml`, kết quả đã khác. Đồng nghiệp cài hôm nay không giống máy bạn hôm qua.
3. **Có khóa**: vẫn là kết quả của thứ hai, cho tới khi bạn chủ động nâng cấp.

## Ba công cụ trên cùng một project

Project chỉ khai báo `httpx>=0.27`. Mỗi công cụ tạo file khóa (chạy ngày 2026-12-22):

| | uv 0.13.14 | Poetry 2.5.3 | pip 26.3.1 |
|---|---|---|---|
| Lệnh khóa | `uv lock` | `poetry lock` | `pip lock httpx` |
| File khóa | `uv.lock` | `poetry.lock` | `pylock.toml` |
| Xuất chuẩn chung | `uv export --format pylock.toml` | tùy phiên bản và plugin | chính là định dạng gốc |
| Quản lý môi trường ảo | tự động | tự động | tự làm với `venv` |
| Cài luôn Python | có | có (`poetry python install`) | không |

`uv tree` cho thấy một dòng khai báo kéo theo bao nhiêu thứ:

```
shop v0.1.0
└── httpx v0.29.0
    ├── anyio v4.16.0
    │   ├── idna v3.22
    │   └── typing-extensions v4.16.0
    ├── certifi v2026.11.20
    ├── httpcore v1.0.9
    │   ├── certifi v2026.11.20
    │   └── h11 v0.16.0
    └── idna v3.22
```

Bảy gói cho một dòng. Không có file khóa thì sáu gói gián tiếp có thể đổi mà không ai hay.

uv nhanh hơn rõ khi khóa và cài. Nhưng nếu CI của bạn mất 12 phút chạy test, giảm 20 giây cài đặt không phải lý do để cả đội đổi công cụ.

## Cùng làm (We Do): một đội thật

Mười người. Ba dịch vụ đang dùng Poetry, có `poetry.lock`, triển khai bằng Docker. Một thư viện nội bộ. Hai người muốn chuyển hết sang uv.

```
Vấn đề đo được của hiện tại:            ____
Việc thử nghiệm nhỏ nhất:               ____
Điều kiện để chuyển tiếp:               ____
Đường lui:                              ____
Riêng thư viện nội bộ khai báo httpx:   ____
```

Đáp án tham khảo: thời gian build Docker và số lần "máy tôi chạy được" trong tháng; chuyển **một** dịch vụ trong hai tuần; build nhanh hơn có số đo và không ai bị kẹt; giữ `poetry.lock` trong lịch sử, chưa xóa cấu hình cũ tới khi hết thử nghiệm; `httpx>=0.27,<1`, không ghim chính xác.

Nếu không nêu được vấn đề ở dòng đầu, câu trả lời đúng là chưa chuyển.

## Tự làm (You Do)

1. Viết hàm `suggest` gợi ý cách làm theo loại dự án, rồi tự phản biện: trường hợp nào nó sai?
2. Trong một project thật, đếm số gói trực tiếp và gián tiếp. Gói gián tiếp nào bạn chưa từng nghe tên?
3. Xóa môi trường ảo, cài lại từ file khóa, chạy test. Có bước nào phải làm tay không?

Lời giải bài 1:

`you_do.py`:

```python
def suggest(kind, has_poetry=False, needs_system_libraries=False):
    """Exercise 1: a starting point, not a law."""
    if needs_system_libraries:
        return "container or conda, plus a lock file inside"
    if kind == "script":
        return "uv run with inline metadata"
    if kind == "library":
        return "pyproject.toml with ranges, any build backend, lock only for CI"
    return "keep Poetry and its lock" if has_poetry else "uv with uv.lock"


if __name__ == "__main__":
    print(suggest("application"))
    print(suggest("application", has_poetry=True))
    print(suggest("library"))
```

```
uv with uv.lock
keep Poetry and its lock
pyproject.toml with ranges, any build backend, lock only for CI
```

# Lỗi hay gặp

## 1. Ghim chính xác trong thư viện

`misconception_library_pin.py`:

```python
from resolver import INDEX, resolve

library_pins = {
    "a": {(1, 0): {"http": ((1, 4), (1, 5))}},
    "b": {(1, 0): {"http": ((1, 5), (1, 6))}},
    "http": INDEX["http"],
}
library_ranges = {
    "a": {(1, 0): {"http": ((1, 4), (2, 0))}},
    "b": {(1, 0): {"http": ((1, 5), (2, 0))}},
    "http": INDEX["http"],
}
wanted = [("a", (0, 0), (9, 0)), ("b", (0, 0), (9, 0))]
print("libraries pin exactly:", resolve(wanted, library_pins))
print("libraries give ranges:", resolve(wanted, library_ranges))
```

```
libraries pin exactly: None
libraries give ranges: {'a': (1, 0), 'b': (1, 0), 'http': (1, 5)}
```

Vì sao: `a` đòi đúng 1.4, `b` đòi đúng 1.5. Không có đáp án, người dùng không cài được cả hai. Sửa: khai báo khoảng, và test với cả phiên bản thấp nhất lẫn cao nhất.

## 2. Không commit file khóa của ứng dụng

Mỗi lần build là một lần giải lại. Bản hỏng trên production không dựng lại được ở máy bạn. Sửa: commit file khóa, CI cài bằng chế độ bắt buộc khớp (`uv sync --locked`, `poetry sync`).

## 3. Khóa rồi quên nâng cấp

File khóa cũng giữ lại lỗ hổng đã biết. Sửa: lịch nâng cấp đều đặn, mỗi lần một pull request có test, thay vì một lần lớn mỗi năm.

## 4. Dùng `pip freeze` làm file khóa

`pip freeze` ghi lại mọi thứ **đang có** trong môi trường, kể cả gói bạn cài thử hôm trước, và không có mã băm. Sửa: để công cụ khóa từ `pyproject.toml`.

# Tóm tắt

- `pyproject.toml` nói chấp nhận gì; file khóa nói dùng gì.
- Ứng dụng khóa; thư viện khai báo khoảng.
- Cả ba công cụ đọc `pyproject.toml`; `pylock.toml` là định dạng khóa chung.
- Đổi công cụ vì một vấn đề đo được, thử ở một dịch vụ, giữ đường lui.
- Khóa phải đi cùng lịch nâng cấp.

Bài tiếp theo: `068-llm-pipeline-foundation`, dùng mọi thứ đã học để dựng nền cho ứng dụng LLM.
