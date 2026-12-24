---
format: tiktok
lesson: tracks/python/core/L1-junior/025-http-requests/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.6s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn gọi API lấy tên một cuốn sách. Chương trình chết với Key Error title, chẳng nhắc một chữ nào về mạng. Sai ở đâu?"
- slots: {"hook.text": "KeyError mà lỗi ở đâu?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Gọi một API

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "API là địa chỉ để chương trình gọi tới lấy dữ liệu. Ở đây ta xin sách số chín mươi chín bằng thư viện httpx."
- slots: {"board.layout": "flow", "board.title": "Gọi một API", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "API: địa chỉ lấy dữ liệu", "at": "API là địa chỉ", "icon": "globe", "c": 1}, {"t": "httpx.get: xin sách 99", "at": "xin sách số", "icon": "search", "c": 2}]}
- beats: "API là địa chỉ" → API: địa chỉ lấy dữ liệu; "xin sách số" → httpx.get: xin sách 99

## Scene 4 — Sách không có

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Sách đó không tồn tại, máy chủ trả mã bốn trăm lẻ bốn kèm một dòng báo lỗi, không hề có trường title."
- slots: {"board.layout": "chat", "board.title": "Sách không có", "board.kicker": "CHUYỆN GÌ VỀ", "board.items": [{"t": "GET /books/99", "at": "Sách đó không tồn tại", "who": "you"}, {"t": "404 {\"error\": ...}", "at": "trả mã", "who": "ai", "mark": "err"}]}
- beats: "Sách đó không tồn tại" → GET /books/99; "trả mã" → 404 {"error": ...}

## Scene 5 — Đoạn code

- type: code
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Code đọc thẳng title mà không nhìn mã trạng thái, nên lỗi nổ ở dòng in, dưới dạng Key Error. Mã bốn trăm lẻ bốn trôi qua mất."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/broken_no_status_check.py", "code.highlight": "3-4", "code.lang": "python", "code.output": "KeyError: 'title'"}
- sound: sfx__ui__error-buzz__v1 @ "Key Error"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lỗi nổ một nơi, gốc một nẻo!"
- slots: {"react.pose": "surprised", "react.caption": "Nổ *một nơi*, gốc *một nẻo*!"}

## Scene 7 — Kiểm trạng thái

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thêm raise for status ngay sau lời gọi. Mã bốn trăm hay năm trăm sẽ thành ngoại lệ, nói đúng chuyện đã xảy ra."
- slots: {"board.layout": "versus", "board.title": "Kiểm trạng thái", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "không kiểm", "at": "Thêm raise for status", "icon": "warning", "c": "warn", "l": ["KeyError khó hiểu"]}, {"t": "raise_for_status()", "at": "sẽ thành ngoại lệ", "icon": "check", "c": "ok", "l": ["báo đúng mã lỗi"]}]}
- beats: "Thêm raise for status" → không kiểm; "sẽ thành ngoại lệ" → raise_for_status()

## Scene 8 — Thử đoán

- type: board
- duration: 11.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. Nếu bạn đặt raise for status xuống sau dòng đọc title, sách chín mươi chín còn được báo đúng mã lỗi không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "đọc title trước", "at": "xuống sau dòng đọc title", "icon": "pencil", "c": 6}, {"t": "Còn báo đúng không?", "at": "còn được báo đúng", "icon": "question", "c": 6}]}
- beats: "xuống sau dòng đọc title" → đọc title trước; "còn được báo đúng" → Còn báo đúng không?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Không. Dòng đọc title hỏng trước và chương trình dừng ở đó, chưa kịp chạy tới dòng kiểm tra. Lỗi vẫn là Key Error."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "Key Error nổ trước", "at": "Không. Dòng", "c": "ok"}]}
- beats: "Không. Dòng" → Không
- sound: sfx__ui__ding-success__v1 @ "Không. Dòng"

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy là thứ tự quyết định: kiểm trạng thái trước, đọc JSON sau. Timeout và thử lại, có trong bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Gỡ lỗi có phương pháp"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "Key Error" |
| 9 | sfx__ui__ding-success__v1 | "Không. Dòng" |
