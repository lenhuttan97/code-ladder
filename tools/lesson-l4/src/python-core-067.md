title: "Chiến lược đóng gói: pip, Poetry hay uv cho đội của bạn"
+ https://docs.astral.sh/uv/concepts/projects/sync/  # uv.lock, export
+ https://python-poetry.org/docs/basic-usage/
+ https://pip.pypa.io/en/stable/cli/pip_lock/
+ https://packaging.python.org/en/latest/specifications/pylock-toml/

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

@@func resolver.py resolve

@@code demo.py

@@out demo.py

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

@@code you_do.py

@@out you_do.py

# Lỗi hay gặp

## 1. Ghim chính xác trong thư viện

@@code misconception_library_pin.py

@@out misconception_library_pin.py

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
=====QUIZ
# Quiz: Chiến lược đóng gói

Trả lời mà không mở lại bài.

1. `httpx>=0.27` và `httpx==0.29.0` thuộc về hai file khác nhau. File nào, và mỗi file trả lời câu hỏi gì?
2. `pyproject.toml` không đổi, nhưng hôm nay cài ra phiên bản khác hôm qua. Giải thích.
3. Bộ giải chọn `web 1.0` dù đã có `web 2.0`. Nêu một lý do hợp lệ.
4. Vì sao thư viện không nên ghim chính xác phụ thuộc?
5. Vì sao `pip freeze` không thay được file khóa?
6. Đội dùng Poetry ổn định, có người muốn chuyển sang uv vì "nhanh hơn". Bạn hỏi gì trước tiên?
7. `pylock.toml` giải quyết vấn đề gì?
8. File khóa giữ mọi thứ ổn định suốt hai năm. Rủi ro là gì?

<details><summary>Đáp án gợi ý</summary>

1. `pyproject.toml`: chấp nhận phiên bản nào. File khóa: lần cài này dùng đúng phiên bản nào.
2. Có phiên bản mới của một gói, có thể là gói gián tiếp, nằm trong khoảng cho phép; và không có file khóa.
3. `web 2.0` cần một phiên bản của gói khác mà phần còn lại không chấp nhận.
4. Hai thư viện ghim khác nhau cùng một gói thì không cài chung được.
5. Nó chụp môi trường hiện tại, gồm cả gói thừa, không có mã băm, không phân biệt trực tiếp với gián tiếp.
6. Vấn đề nào đang đo được: thời gian build, lỗi khác máy? Rồi thử ở một dịch vụ.
7. Định dạng khóa chung giữa các công cụ, nên bớt phụ thuộc vào một công cụ.
8. Lỗ hổng bảo mật không được vá, và lần nâng cấp dồn lại sẽ rất lớn.

</details>
