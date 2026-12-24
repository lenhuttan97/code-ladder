---
format: tiktok
lesson: tracks/python/core/L1-junior/024-project-expense-report/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Sổ tay ghi ba khoản, cộng tay ra một trăm năm mươi nghìn. Chương trình cộng ra một trăm hai mươi nghìn mà không báo lỗi. Tiền đâu?"
- slots: {"hook.text": "Mất 30.000, không một lỗi?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Ba khoản tiền

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ba khoản được nhập dạng chữ: tám mươi nghìn, ba mươi nghìn viết có dấu phẩy, và bốn mươi nghìn. Cả ba đều là tiền thật."
- slots: {"board.layout": "rows", "board.title": "Ba khoản tiền", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "\"80000\"", "at": "tám mươi nghìn", "icon": "money", "c": 1}, {"t": "\"30,000\"", "at": "viết có dấu phẩy", "icon": "money", "c": 2}, {"t": "\"40000\"", "at": "bốn mươi nghìn", "icon": "money", "c": 3}]}
- beats: "tám mươi nghìn" → "80000"; "viết có dấu phẩy" → "30,000"; "bốn mươi nghìn" → "40000"

## Scene 4 — Vòng cộng

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vòng lặp đổi từng chữ sang số bằng int rồi cộng vào total. Khoản nào đổi không được thì except bỏ qua bằng pass."
- slots: {"board.layout": "chat", "board.title": "Vòng cộng", "board.kicker": "XEM CODE", "board.items": [{"t": "total = total + int(text)", "at": "đổi từng chữ", "who": "you"}, {"t": "except ValueError: pass", "at": "except bỏ qua", "who": "you"}]}
- beats: "đổi từng chữ" → total = total + int(text); "except bỏ qua" → except ValueError: pass

## Scene 5 — Máy trả lời

- type: code
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Dấu phẩy làm int báo lỗi, pass nuốt luôn, nên ba mươi nghìn biến mất trong im lặng. Chương trình vẫn chạy trơn."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/wrong_silent_skip.py", "code.highlight": "1-7", "code.lang": "python", "code.output": "Tổng: 120000"}
- sound: sfx__ui__error-buzz__v1 @ "biến mất"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Tiền bay mất không một tiếng động!"
- slots: {"react.pose": "surprised", "react.caption": "Tiền *bay mất*, im re!"}

## Scene 7 — Bỏ thì phải báo

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đừng bỏ im lặng. Gom dòng hỏng kèm lý do rồi in ra, bạn sẽ biết khoản nào chưa được cộng. Sửa dữ liệu rồi chạy lại."
- slots: {"board.layout": "versus", "board.title": "Bỏ thì phải báo", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "pass", "at": "Đừng bỏ im lặng", "icon": "warning", "c": "warn", "l": ["mất mà không biết"]}, {"t": "problems", "at": "Gom dòng hỏng", "icon": "check", "c": "ok", "l": ["ghi dòng và lý do"]}]}
- beats: "Đừng bỏ im lặng" → pass; "Gom dòng hỏng" → problems

## Scene 8 — Thử đoán

- type: board
- duration: 11.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. Vẫn vòng cộng đó, list có chuỗi hai nghìn, và chuỗi một chấm năm trăm viết dấu chấm. Tổng ra mấy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "\"2000\", \"1.500\"", "at": "chuỗi hai nghìn", "icon": "money", "c": 1}, {"t": "Tổng ra mấy?", "at": "Tổng ra mấy", "icon": "question", "c": 6}]}
- beats: "chuỗi hai nghìn" → "2000", "1.500"; "Tổng ra mấy" → Tổng ra mấy?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ra hai nghìn. Chuỗi có dấu chấm cũng làm int báo lỗi, và pass lại nuốt mất. Một nghìn năm trăm không được cộng."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "2000", "s": "1.500 bị bỏ", "at": "Ra hai nghìn", "c": "ok"}]}
- beats: "Ra hai nghìn" → 2000
- sound: sfx__ui__ding-success__v1 @ "Ra hai nghìn"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy bỏ dòng hỏng thì phải báo lại. Cả dự án báo cáo chi tiêu, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Gọi API qua HTTP bằng httpx"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "biến mất" |
| 9 | sfx__ui__ding-success__v1 | "Ra hai nghìn" |
