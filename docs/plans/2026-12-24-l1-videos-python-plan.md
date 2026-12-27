# Kế hoạch kịch bản video L1 python/core

Spec: [docs/specs/2026-12-24-l1-videos-python.md](../specs/2026-12-24-l1-videos-python.md).

## Bước

1. [x] Bài 012 (ngắn và dài), lead duyệt mẫu.
2. [x] 013–015, lead duyệt.
3. [x] 016–018, lead duyệt.
4. [x] 019–021, lead duyệt.
5. [x] 022–024, lead duyệt.
6. [x] 025–027, lead duyệt.
7. [x] 028–029, lead duyệt.
8. [x] Commit sau mỗi đợt đã duyệt (không push).

Mỗi bản đạt khi `fill_storyboard` không báo từ neo thiếu, `check_storyboard` không in `[LỖI]` hay
cảnh báo, và các snippet chạy ra đúng `.expected`.

Lead soát lại 008–029 ngày 2026-12-26 trước khi dựng: cảnh đứng yên quá 9 giây được thêm mục
hoặc câu kết (`board`), các cảnh thiếu đáp án trên hình được sửa (phần lớn thêm `code.title`),
sửa lệnh đọc sai ở 023 ngắn (`python3 main.py`). Tất cả vẫn 0 `[LỖI]`.

## Tiến độ

| Bài | Video ngắn | Video dài | Kết quả kiểm |
|---|---|---|---|
| 012 functions | **xong**, 66.4 s, -14.0 LUFS, -3.8 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 585.9 s, -14.0 LUFS, -3.6 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo; 6 snippet khớp `.expected` |
| 013 tuples-dicts-sets | **xong**, 64.3 s, -14.0 LUFS, -4.5 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 555.8 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 014 scope-and-lambda | **xong**, 62.7 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 520.2 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 015 sorting-with-key | **xong**, 65.1 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 546.8 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 016 exceptions | **xong**, 65.7 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 529.4 s, -14.0 LUFS, -3.4 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 017 modules-and-stdlib | **xong**, 75.7 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 535.6 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 018 project-contact-book | **xong**, 64.1 s, -14.0 LUFS, -4.6 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 514.7 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 2 cảnh báo `code_without_output` (lead chấp nhận) |
| 019 file-io | **xong**, 65.8 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 513.6 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 020 csv-and-json | **xong**, 62.9 s, -14.0 LUFS, -4.6 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 534.7 s, -14.0 LUFS, -3.8 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 021 datetime-zoneinfo | **xong**, 68.7 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 518.0 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 022 virtualenv-and-pip | **xong**, 69.3 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 535.7 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 023 uv-basics | **xong**, 69.3 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 552.8 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 024 project-expense-report | **xong**, 61.3 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 513.7 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | `check_storyboard` 0 `[LỖI]`, 2 cảnh báo `code_without_output` (lead yêu cầu) |
| 025 http requests | **xong**, 65.6 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 540.2 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 026 debugging | **xong**, 63.4 s, -14.0 LUFS, -4.5 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 534.1 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 0 cảnh báo |
| 027 classes | **xong**, 65.8 s, -14.0 LUFS, -4.4 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 515.9 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 2 cảnh báo `code_without_output` |
| 028 inheritance | **xong**, 67.3 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 528.4 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 2 cảnh báo `code_without_output` |
| 029 project-bank-accounts | **xong**, 62.1 s, -14.0 LUFS, -4.5 dBTP, lead duyệt 2026-12-27, chờ Q | **xong**, 514.1 s, -14.0 LUFS, -4.3 dBTP, lead duyệt 2026-12-27, chờ Q | `check_storyboard` 0 `[LỖI]`, 4 cảnh báo `code_without_output` |
