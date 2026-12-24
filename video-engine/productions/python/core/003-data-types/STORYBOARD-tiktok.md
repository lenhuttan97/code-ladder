---
format: tiktok
lesson: tracks/python/core/L0-beginner/003-data-types/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.5s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cùng viết bốn mươi hai, một cái cộng được, một cái không. Khác nhau ở đâu?"
- slots: {"hook.text": "42 khác \"42\" ?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Tiền và chữ

- type: board
- duration: 9.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là tờ tiền thật và mấy chữ năm mươi nghìn viết trên giấy. Nhìn thì cùng nói một số, nhưng chỉ tờ tiền mới đem tiêu được. Máy tính cũng phân ra hai thứ như thế."
- slots: {"board.layout": "versus", "board.title": "Tiền và chữ", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Tờ tiền", "at": "tờ tiền thật", "icon": "money", "c": "ok", "l": ["Đem tiêu được"]}, {"t": "Chữ trên giấy", "at": "mấy chữ năm mươi nghìn", "icon": "pencil", "c": 5, "l": ["Chỉ để đọc"]}]}
- beats: "tờ tiền thật" → Tờ tiền; "mấy chữ năm mươi nghìn" → Chữ trên giấy

## Scene 4 — Số và chuỗi

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong Python cũng vậy. Bốn mươi hai không có nháy là số, đem tính toán được. Có dấu nháy thì nó là chuỗi, tức là hai ký tự bốn và hai. Nhìn qua giống nhau, nhưng máy xếp vào hai loại khác hẳn."
- slots: {"board.layout": "versus", "board.title": "Số và chuỗi", "board.kicker": "PYTHON", "board.items": [{"t": "42", "at": "không có nháy", "icon": "data", "c": 1, "l": ["Số nguyên", "tính toán được"]}, {"t": "\"42\"", "at": "Có dấu nháy", "icon": "chat", "c": 3, "l": ["Chuỗi", "hai ký tự 4 và 2"]}]}
- beats: "không có nháy" → 42; "Có dấu nháy" → "42"

## Scene 5 — Dấu cộng làm hai việc

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Dấu cộng gặp hai số thì cộng lại. Gặp hai chuỗi thì nối chữ vào nhau, như Hà nối với Nội thành Hà Nội. Cùng một dấu, việc làm tuỳ theo kiểu."
- slots: {"board.layout": "flow", "board.title": "Dấu cộng làm hai việc", "board.kicker": "CÙNG MỘT DẤU", "board.items": [{"t": "Số + số", "s": "cộng lại", "at": "gặp hai số", "icon": "data", "c": 1}, {"t": "Chuỗi + chuỗi", "s": "nối chữ", "at": "Gặp hai chuỗi", "icon": "chat", "c": 3}, {"t": "Hà Nội", "at": "thành Hà Nội", "icon": "check", "c": "ok"}]}
- beats: "gặp hai số" → Số + số; "Gặp hai chuỗi" → Chuỗi + chuỗi; "thành Hà Nội" → Hà Nội

## Scene 6 — Chuỗi cộng số

- type: board
- duration: 9.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Còn một chuỗi cộng một số thì sao? Python không đoán giùm. Nó báo Type Error, nghĩa là sai kiểu dữ liệu, và dừng lại. Ví dụ chữ Tuổi cộng với số hai mươi là bị ngay."
- slots: {"board.layout": "chat", "board.title": "Chuỗi cộng số", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "\"Tuổi: \" + 20", "at": "một chuỗi cộng một số", "who": "you", "mark": "err"}, {"t": "TypeError", "at": "Nó báo Type Error", "who": "ai", "mark": "err"}]}
- beats: "một chuỗi cộng một số" → "Tuổi: " + 20; "Nó báo Type Error" → TypeError
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 7 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Máy không chịu đoán giùm mình!"
- slots: {"react.pose": "shrug", "react.caption": "Máy *không* đoán giùm!"}

## Scene 8 — Sửa thế nào

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn in chữ kèm số, bạn dùng dấu phẩy trong lệnh in. Hoặc đổi số thành chuỗi trước, rồi mới nối. Cả hai cách đều in ra được đúng ý bạn."
- slots: {"board.layout": "rows", "board.title": "Sửa thế nào", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "Dùng dấu phẩy", "at": "dùng dấu phẩy", "icon": "check", "c": "ok"}, {"t": "Đổi số bằng str()", "at": "đổi số thành chuỗi", "icon": "repeat", "c": "ok"}]}
- beats: "dùng dấu phẩy" → Dùng dấu phẩy; "đổi số thành chuỗi" → Đổi số bằng str()

## Scene 9 — Bài tiếp

- type: cta
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy có nháy là chuỗi, không nháy là số. Bốn kiểu dữ liệu và cách đổi kiểu, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Kiểu dữ liệu cơ bản"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "Type Error" |
