---
format: tiktok
lesson: tracks/python/core/L0-beginner/005-strings/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chữ đầu tiên của từ Python là chữ số mấy? Máy không trả lời là số một."
- slots: {"hook.text": "Chữ đầu là số mấy?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Đoàn tàu đánh số

- type: board
- duration: 9.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là một đoàn tàu có đánh số toa. Mỗi chữ trong chuỗi ngồi một toa riêng, xếp liên tiếp nhau, và toa đầu tiên mang số không. Bạn đọc đúng số toa thì lấy đúng chữ."
- slots: {"board.layout": "flow", "board.title": "Đoàn tàu đánh số", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Chuỗi: đoàn tàu", "at": "một đoàn tàu", "icon": "data"}, {"t": "Mỗi chữ một toa", "at": "ngồi một toa", "icon": "file", "c": 1}, {"t": "Toa đầu: số 0", "at": "mang số không", "icon": "target", "c": "warn"}]}
- beats: "một đoàn tàu" → Chuỗi: đoàn tàu; "ngồi một toa" → Mỗi chữ một toa; "mang số không" → Toa đầu: số 0

## Scene 4 — Từ Python

- type: board
- duration: 9.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Với từ Python, chữ P ở toa số không, chữ y ở toa một, chữ t ở toa hai. Đếm tiếp thì chữ n cuối cùng ở toa số năm. Sáu chữ mà số cuối chỉ là năm."
- slots: {"board.layout": "rows", "board.title": "Từ Python", "board.kicker": "XEM THỬ", "board.items": [{"t": "P ở số 0", "at": "chữ P ở", "icon": "check", "c": 1}, {"t": "y ở số 1", "at": "chữ y ở", "icon": "check", "c": 1}, {"t": "n ở số 5", "at": "chữ n cuối", "icon": "check", "c": 1}]}
- beats: "chữ P ở" → P ở số 0; "chữ y ở" → y ở số 1; "chữ n cuối" → n ở số 5

## Scene 5 — Đếm từ cuối

- type: board
- duration: 8.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn lấy chữ cuối thì không cần đếm cả đoàn. Python cho đếm ngược: toa số âm một là toa cuối, âm hai là toa kế cuối. Từ dài mấy thì cách này vẫn đúng."
- slots: {"board.layout": "flow", "board.title": "Đếm từ cuối", "board.kicker": "MẸO", "board.items": [{"t": "Đếm ngược", "at": "cho đếm ngược", "icon": "repeat"}, {"t": "-1: toa cuối", "at": "âm một là", "icon": "target", "c": 1}, {"t": "-2: kế cuối", "at": "âm hai là", "icon": "target", "c": 1}]}
- beats: "cho đếm ngược" → Đếm ngược; "âm một là" → -1: toa cuối; "âm hai là" → -2: kế cuối

## Scene 6 — Sửa một chữ

- type: board
- duration: 9.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giờ thử đổi chữ ở toa số không thành chữ khác. Máy không cho. Nó báo Type Error, vì chuỗi đã tạo ra rồi thì không sửa tại chỗ được. Lỗi này ai mới học cũng gặp một lần."
- slots: {"board.layout": "chat", "board.title": "Sửa một chữ", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "Đổi chữ ở số 0", "at": "thử đổi chữ", "who": "you", "mark": "err"}, {"t": "TypeError", "at": "Nó báo Type Error", "who": "ai", "mark": "err"}]}
- beats: "thử đổi chữ" → Đổi chữ ở số 0; "Nó báo Type Error" → TypeError
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Toa tàu này đã hàn chết rồi!"
- slots: {"react.pose": "surprised", "react.caption": "Toa tàu đã *hàn chết*!"}

## Scene 8 — Muốn đổi thì sao

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cách làm là ghép một chuỗi mới. Lấy chữ mới, nối với phần còn lại của chuỗi cũ, rồi đặt tên đó vào chuỗi vừa ghép. Chuỗi cũ không bị đụng tới."
- slots: {"board.layout": "flow", "board.title": "Muốn đổi thì sao", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "Lấy chữ mới", "at": "Lấy chữ mới", "icon": "pencil"}, {"t": "Nối phần còn lại", "at": "nối với phần", "icon": "plug"}, {"t": "Đặt lại tên", "at": "đặt tên đó", "icon": "check", "c": "ok"}]}
- beats: "Lấy chữ mới" → Lấy chữ mới; "nối với phần" → Nối phần còn lại; "đặt tên đó" → Đặt lại tên

## Scene 9 — Bài tiếp

- type: cta
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy chữ đầu là số không, và chuỗi thì không sửa tại chỗ. Cắt chuỗi và chèn giá trị vào câu, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Chuỗi"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "Type Error" |
