---
format: tiktok
lesson: tracks/python/core/L0-beginner/002-hello-world/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.5s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Dòng này đúng toán thì vô lý: age bằng age cộng một. Sao Python vẫn chạy?"
- slots: {"hook.text": "age = age + 1 ?!"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Hai kiểu dấu bằng

- type: board
- duration: 8.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong toán, dấu bằng nói rằng hai bên như nhau. Trong Python, dấu bằng là một mệnh lệnh: đặt giá trị bên phải vào cái tên bên trái. Hai nghĩa này khác hẳn nhau."
- slots: {"board.layout": "versus", "board.title": "Dấu = nghĩa là gì?", "board.kicker": "KHÁC NHAU", "board.items": [{"t": "Toán", "at": "Trong toán", "icon": "scale", "c": 5, "l": ["Hai bên như nhau", "là một lời khẳng định"]}, {"t": "Python", "at": "Trong Python", "icon": "pencil", "c": 1, "l": ["Đặt giá trị bên phải", "vào tên bên trái"]}]}
- beats: "Trong toán" → Toán; "Trong Python" → Python

## Scene 4 — Biến là nhãn

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cái tên đó gọi là biến. Giống như là một chiếc nhãn dán lên món đồ. Viết age bằng hai mươi, tức là dán nhãn age lên số hai mươi. Muốn dùng lại số đó, bạn chỉ cần gọi tên age."
- slots: {"board.layout": "flow", "board.title": "Biến là nhãn dán", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Nhãn age", "s": "cái tên", "at": "gọi là biến", "icon": "pencil", "c": 6}, {"t": "Số 20", "s": "giá trị", "at": "lên số hai mươi", "icon": "data", "c": 1}]}
- beats: "gọi là biến" → Nhãn age; "lên số hai mươi" → Số 20

## Scene 5 — Nhãn dùng để làm gì

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lợi ích rõ nhất: viết giá trị một lần, rồi gọi tên ở nhiều chỗ. Muốn đổi, bạn chỉ sửa đúng một dòng, mọi chỗ khác tự theo."
- slots: {"board.layout": "flow", "board.title": "Đặt tên để làm gì?", "board.kicker": "VÌ SAO", "board.items": [{"t": "Viết một lần", "at": "viết giá trị một lần", "icon": "pencil", "c": 1}, {"t": "Gọi nhiều chỗ", "at": "gọi tên ở nhiều chỗ", "icon": "repeat", "c": 6}, {"t": "Sửa một dòng", "at": "chỉ sửa đúng một dòng", "icon": "check", "c": "ok"}]}
- beats: "viết giá trị một lần" → Viết một lần; "gọi tên ở nhiều chỗ" → Gọi nhiều chỗ; "chỉ sửa đúng một dòng" → Sửa một dòng

## Scene 6 — Đọc từ bên phải

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giờ tới dòng kia. Máy làm bên phải trước: đọc age đang là hai mươi, cộng một thành hai mươi mốt. Rồi dán lại nhãn age lên số mới. Vì làm bên phải trước, dòng này chẳng có gì vô lý."
- slots: {"board.layout": "flow", "board.title": "Máy chạy thế nào?", "board.kicker": "TỪNG BƯỚC", "board.items": [{"t": "Đọc age: 20", "at": "đọc age", "icon": "eye", "c": 1}, {"t": "Cộng 1: 21", "at": "cộng một", "icon": "data", "c": 1}, {"t": "Dán nhãn lại", "at": "dán lại nhãn age", "icon": "pencil", "c": 6}]}
- beats: "đọc age" → Đọc age: 20; "cộng một" → Cộng 1: 21; "dán lại nhãn age" → Dán nhãn lại

## Scene 7 — Số cũ đi đâu

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Nhưng có một chỗ nhiều người không ngờ. Gán lại thì tên age quên luôn số cũ. In age ra lúc này, bạn chỉ thấy hai mươi mốt, không còn hai mươi nữa. Máy cũng không hỏi lại bạn câu nào."
- slots: {"board.layout": "versus", "board.title": "Gán lại là ghi đè", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "Trước", "at": "không ngờ", "icon": "clock", "c": 1, "l": ["age trỏ tới 20"]}, {"t": "Sau khi gán lại", "at": "quên luôn số cũ", "icon": "repeat", "c": "warn", "l": ["age trỏ tới 21", "20 bị quên"]}]}
- beats: "không ngờ" → Trước; "quên luôn số cũ" → Sau khi gán lại
- sound: sfx__ui__error-buzz__v1 @ "quên luôn số cũ"

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Số cũ biến mất, không báo trước!"
- slots: {"react.pose": "surprised", "react.caption": "Số cũ *biến mất* luôn!"}

## Scene 9 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy dấu bằng không phải là bằng nhau, mà là đặt vào tên. Đặt tên biến thế nào, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Biến và in ra màn hình"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__error-buzz__v1 | "quên luôn số cũ" |
