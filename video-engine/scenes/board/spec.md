# Cảnh `board`: bảng nội dung hiện theo lời đọc

Dùng cho cảnh có nhiều mục (bảng, danh sách, đoạn chat, thanh xác suất, chuỗi
bước). Mỗi mục sáng lên đúng từ được đọc. Chạy được 9:16 và 16:9.

## Slot

| Slot | Bắt buộc | Nghĩa |
|---|---|---|
| `board.layout` | có | `cards`, `rows`, `chat`, `bars`, `flow`, `versus`, `big` |
| `board.items` | có | mảng JSON các mục, xem dưới |
| `board.kicker` | không | nhãn nhỏ 2–4 chữ, mặc định `Ý CHÍNH` |
| `board.title` | không | tiêu đề, tối đa 40 ký tự |
| `board.note` | không | dòng nhỏ cuối khung, ví dụ `số minh hoạ`, `Nguồn: …` |
| `board.loop` | không | chỉ `flow`: `true` vẽ mũi tên quay về bước đầu |
| `board.verdict` | không | chỉ `versus`: một câu kết |
| `board.verdict_at` | không | từ neo của câu kết |

Trường của một mục:

| Trường | Layout | Nghĩa |
|---|---|---|
| `t` | mọi layout | chữ chính |
| `s` | cards, rows, flow, big, bars | dòng phụ |
| `at` | mọi layout | từ neo: cụm chữ **có nguyên văn trong `voiceover`**, đúng thứ tự các mục. Bỏ trống thì mục có mặt từ đầu cảnh |
| `icon` | cards, rows, flow, versus | tên trong danh sách biểu tượng |
| `c` | mọi layout | `1`–`6` (màu xoay vòng), `"ok"`, `"err"`, `"warn"`; bỏ trống thì tự xoay vòng |
| `who` | chat | `"you"` (phải, xanh dương) hoặc `"ai"` (trái, xanh lá) |
| `mark` | chat | `"ok"` hoặc `"err"`: dấu đúng/sai ở góc bong bóng |
| `v` | bars | số 0–100 |
| `pick` | bars | `true`: thanh được chọn, sáng vàng |
| `l` | versus | mảng các dòng ngắn |

## Giới hạn chữ

| Layout | Số mục | `t` | `s` |
|---|---|---|---|
| cards | 2–6 | ≤ 24 ký tự | ≤ 60 |
| rows | 2–6 | ≤ 34 | ≤ 60 |
| chat | 1–4 | ≤ 140 | — |
| bars | 2–6 | ≤ 18 | ≤ 30 |
| flow | 2–5 | ≤ 18 | ≤ 40 |
| versus | đúng 2 | ≤ 18 | `l`: ≤ 4 dòng, mỗi dòng ≤ 38 |
| big | 1–2 | ≤ 10 | ≤ 60 |

Chữ dài hơn sẽ tự co lại nhưng khó đọc trên điện thoại.

## Biểu tượng

`chat` `search` `file` `brain` `lock` `mail` `calendar` `person` `people` `robot`
`check` `cross` `warning` `globe` `clock` `money` `book` `trash` `gear` `plug`
`data` `eye` `pencil` `scale` `bulb` `pill` `heart` `phone` `chip` `target`
`shield` `home` `question` `repeat` `key` `image`

## Hình người (Q, 2026-12-23)

Hình người luôn là mascot của kênh, tên **Code Ladder**; không vẽ người khác. Trong
`chat`, bong bóng `you` tự có mặt mascot, `ai` có biểu tượng robot. Biểu tượng
`person` là mặt mascot. Nhân vật trong ví dụ (như "Lan", "Minh" trong bài học) đổi
thành Code Ladder trong lời đọc.

## Ví dụ

```json
{"board.layout": "bars", "board.title": "Hôm nay trời rất ___", "board.note": "số minh hoạ",
 "board.items": [{"t": "đẹp", "v": 45, "at": "đẹp bốn mươi lăm"}, {"t": "nóng", "v": 25, "at": "nóng"}]}
```
