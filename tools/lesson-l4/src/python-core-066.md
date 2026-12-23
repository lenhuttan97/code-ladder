title: "Type checking quy mô lớn: siết dần, không chặn ai"
+ https://mypy.readthedocs.io/en/stable/config_file.html
+ https://mypy.readthedocs.io/en/stable/type_inference_and_annotations.html  # --check-untyped-defs

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao mypy im lặng với code chưa có type hint.
2. Viết cấu hình mypy có ba nhóm module: đã siết, bình thường, đang nợ.
3. Chặn lỗi kiểu mới mà không bắt sửa hết lỗi cũ.
4. Chọn thứ tự module để thêm kiểu.

# Giải thích

Bài 052 bật mypy cho một project mới. Codebase cũ 100 000 dòng thì khác: chạy lần đầu ra 3000 lỗi, CI đỏ, và cả đội tắt mypy sau một tuần.

## Mypy bỏ qua hàm chưa có kiểu

Mặc định, thân của một hàm không có type hint nào sẽ **không** được kiểm tra. "Success: no issues found" có thể chỉ có nghĩa là chưa ai viết kiểu. Tùy chọn `check_untyped_defs` bắt mypy xem cả những hàm đó.

## Bánh cóc

Bánh cóc là cơ cấu chỉ quay một chiều. Áp dụng vào đây: số lỗi được phép giảm, không được phép tăng. Code mới phải sạch; nợ cũ trả dần. CI luôn xanh nên không ai có lý do tắt nó.

## Ba nhóm module

1. **Đã siết**: mọi hàm phải có kiểu. Danh sách này chỉ thêm.
2. **Bình thường**: luật mặc định.
3. **Đang nợ**: `ignore_errors = true`. Danh sách này chỉ bớt.

# Ví dụ

Code trong `shop/` là một package nhỏ mô phỏng codebase cũ. `run.sh` tải mypy 2.5.0 bằng `uvx`, không cài vào máy.

## Ví dụ mẫu (I Do): CI xanh từ ngày đầu

Bật mọi luật cùng lúc bằng `mypy --strict shop`:

@@out strict.txt

Ba lỗi trên bốn file. Trong codebase thật, con số này là hàng nghìn. Cấu hình có ba nhóm (`pyproject.toml`):

@@code pyproject.toml

Chạy `mypy` với cấu hình đó:

@@out project.txt

Lý do của từng phần:

1. `shop.money` là module nền, ít phụ thuộc, nhiều nơi dùng. Siết nó trước thì mọi nơi gọi đều được kiểm tra tốt hơn.
2. `shop.legacy_report` có hai lỗi thật. Ghi tên nó ra đây nghĩa là món nợ nhìn thấy được, thay vì nằm trong đầu ai đó.
3. `warn_unused_ignores` báo khi một `# type: ignore` không còn cần, để dọn đi.

Lỗi trong `legacy_report.py` đáng xem kỹ:

@@code shop/legacy_report.py

`find_discount` trả về `int | None`. Cộng chuỗi với số thì luôn hỏng. Hàm này chưa ai gọi, hoặc chưa ai nói cho bạn biết nó hỏng. Đó là lý do đáng trả nợ.

## Mypy im lặng không có nghĩa là đúng

`examples/untyped_function.py` có hai hàm cùng một lỗi:

@@code examples/untyped_function.py

`mypy examples/untyped_function.py`:

@@out default.txt

Chỉ báo dòng 9. Thêm `--check-untyped-defs`:

@@out untyped_defs.txt

Giờ cả hai. Tùy chọn này nên bật sớm: nó tìm lỗi trong code cũ mà chưa đòi ai viết thêm kiểu.

## Cùng làm (We Do): siết thêm một module

`shop/orders.py` còn một hàm chưa có kiểu:

```python
def print_total(prices, code):
    print(total(prices, code).amount)
```

1. Thêm kiểu cho hàm: `def print_total(prices: ____, code: ____) -> ____:`
2. Sửa cấu hình: `module = ["shop.money", ____]`
3. Từ giờ, ai thêm một hàm không kiểu vào `orders.py` thì chuyện gì xảy ra?

Đáp án: `list[Money]`, `str`, `None`; `"shop.orders"`; CI báo lỗi `no-untyped-def` ngay ở pull request đó. Mỗi pull request nhỏ như thế này đẩy bánh cóc thêm một nấc.

## Khi muốn giữ mức chi tiết hơn module

Một module có 40 lỗi, sửa một lần không xong. `ratchet.py` so số lỗi mỗi file với mốc đã lưu:

@@code ratchet.py

@@out ratchet.py

CI chạy mypy, đếm, so với file mốc trong repo. Tăng thì đỏ. Giảm thì nhắc cập nhật mốc.

## Tự làm (You Do)

1. Sửa hai lỗi trong `legacy_report.py`, gồm trường hợp mã giảm giá không tồn tại. Xóa nó khỏi nhóm đang nợ, chạy lại `mypy`.
2. Lấy một project của bạn, chạy `mypy --strict` và đếm lỗi theo module. Xếp ba module nên làm đầu tiên, kèm lý do.
3. Viết cấu hình ba nhóm cho project đó sao cho lần chạy đầu tiên xanh.

Gợi ý bài 1:

```python
def describe(code: str) -> str:
    discount = find_discount(code)
    return "no discount" if discount is None else f"discount {discount}%"
```

Gợi ý bài 2: ưu tiên module được nhiều nơi import và ít import nơi khác, rồi tới module hay gây sự cố.

# Lỗi hay gặp

## 1. Rải `Any` và `# type: ignore` cho hết lỗi

`def total(prices: Any) -> Any` tắt kiểm tra ở mọi nơi dùng kết quả. Số lỗi về 0 mà không bắt thêm được lỗi nào. Sửa: ghi rõ mã lỗi `# type: ignore[operator]` kèm lý do, và để module trong nhóm đang nợ thay vì giả vờ đã xong.

## 2. Một pull request thêm kiểu cho 200 file

Không ai review nổi, và nó xung đột với mọi nhánh đang mở. Sửa: từng module một, kèm công việc đang làm ở đó.

## 3. Đổi hành vi trong lúc thêm kiểu

Thấy `None` có thể xảy ra liền thêm `if x is None: return 0`. Chương trình giờ âm thầm trả 0 ở chỗ trước đây báo lỗi. Sửa: thêm kiểu và sửa lỗi ở hai commit khác nhau, commit sau có test.

## 4. Không ghim phiên bản mypy

Bản mypy mới có thể tìm ra lỗi mới, và CI đỏ dù không ai sửa code. Sửa: ghim phiên bản trong nhóm dependency của dev, nâng cấp bằng một pull request riêng.

# Tóm tắt

- Mypy mặc định bỏ qua hàm chưa có kiểu; bật `check_untyped_defs` sớm.
- Ba nhóm module: đã siết chỉ thêm, đang nợ chỉ bớt.
- Bánh cóc giữ CI xanh và chặn lỗi mới.
- Bắt đầu từ module nền được nhiều nơi dùng.
- Thêm kiểu không được lẫn với đổi hành vi.

Bài tiếp theo: `067-packaging-strategy`, chọn công cụ quản lý gói cho cả đội.
=====QUIZ
# Quiz: Type checking quy mô lớn

Trả lời mà không mở lại bài.

1. Mypy báo "no issues found" trên codebase 50 000 dòng chưa có type hint. Kết luận được gì?
2. `check_untyped_defs` khác `disallow_untyped_defs` thế nào?
3. Mô tả ba nhóm module và chiều thay đổi của mỗi nhóm.
4. Vì sao module nền ít phụ thuộc nên được siết trước?
5. "Bánh cóc" giải quyết vấn đề gì so với việc bắt sửa hết 3000 lỗi trước khi bật CI?
6. Đồng nghiệp đưa số lỗi về 0 bằng cách đổi mọi kiểu thành `Any`. Điều gì đã mất?
7. CI đỏ sáng nay dù không ai đổi code. Nêu một nguyên nhân liên quan tới mypy.
8. Trong lúc thêm kiểu, bạn phát hiện một hàm có thể nhận `None` và sẽ hỏng. Làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Gần như không gì cả: thân hàm chưa có kiểu bị bỏ qua. Sai thường gặp: coi đó là bằng chứng code đúng.
2. Cái đầu kiểm tra thân của hàm chưa có kiểu. Cái sau báo lỗi vì hàm chưa có kiểu.
3. Đã siết: chỉ thêm. Bình thường: luật mặc định. Đang nợ: bỏ qua lỗi, chỉ bớt.
4. Kiểu của nó lan tới mọi nơi gọi, và nó không phải chờ kiểu của module khác.
5. Bật được ngay hôm nay, chặn lỗi mới, trả nợ cũ dần mà không chặn việc của ai.
6. Mọi kiểm tra ở nơi dùng các giá trị đó. `Any` khớp với mọi thứ.
7. Phiên bản mypy không ghim, bản mới phát hiện thêm lỗi.
8. Tách commit: thêm kiểu trước (kể cả `| None`), rồi sửa lỗi ở commit khác, có test cho trường hợp `None`.

</details>
