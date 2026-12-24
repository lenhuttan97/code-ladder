---
format: tiktok
lesson: tracks/python/core/L1-junior/028-inheritance/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn viết lớp ô tô kế thừa lớp phương tiện, lớp cha có cất biển số. Vậy mà hỏi biển số thì Python bảo ô tô không có. Sao thế?"
- slots: {"hook.text": "Kế thừa rồi, biển số đâu?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Cha và con

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Kế thừa cho lớp con nhận sẵn mọi thứ của lớp cha. Vehicle là lớp cha, giữ biển số. Car là lớp con, thêm số chỗ ngồi."
- slots: {"board.layout": "flow", "board.title": "Cha và con", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "Vehicle: giữ plate", "at": "Vehicle là lớp cha", "icon": "file", "c": 1}, {"t": "Car: thêm seats", "at": "Car là lớp con", "icon": "file", "c": 2}]}
- beats: "Vehicle là lớp cha" → Vehicle: giữ plate; "Car là lớp con" → Car: thêm seats

## Scene 4 — Tạo một ô tô

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ta tạo một chiếc ô tô, truyền vào biển số và số chỗ ngồi là năm, rồi hỏi lại biển số của nó."
- slots: {"board.layout": "chat", "board.title": "Tạo một ô tô", "board.kicker": "CHUYỆN GÌ XẢY RA", "board.items": [{"t": "Car(\"51G-222\", 5)", "at": "tạo một chiếc ô tô", "who": "you"}, {"t": ".plate = ?", "at": "hỏi lại biển số", "who": "you"}]}
- beats: "tạo một chiếc ô tô" → Car("51G-222", 5); "hỏi lại biển số" → .plate = ?

## Scene 5 — Đoạn code

- type: code
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Car có hàm init riêng, trong đó chỉ cất số chỗ ngồi. Hỏi plate thì chương trình dừng với Attribute Error. Lỗi nói đối tượng Car không có thuộc tính plate."
- slots: {"code.file": "video-engine/productions/python/core/028-inheritance/snippets/short_no_super.py", "code.highlight": "4-6,8", "code.lang": "python", "code.output": "AttributeError: 'Car' object has no attribute 'plate'"}

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Con có, mà của cha thì mất!"
- slots: {"react.pose": "surprised", "react.caption": "Của cha *biến đâu mất*?"}

## Scene 7 — Đoán nguyên nhân

- type: board
- duration: 11.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lớp cha vẫn còn nguyên dòng cất biển số. Vậy vì sao dòng đó không hề chạy khi bạn tạo một chiếc ô tô?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán nguyên nhân", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "self.plate = plate", "at": "dòng cất biển số", "icon": "pencil", "c": 1}, {"t": "sao không chạy?", "at": "không hề chạy", "icon": "question", "c": 6}]}
- beats: "dòng cất biển số" → self.plate = plate; "không hề chạy" → sao không chạy?

## Scene 8 — Đáp án init

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Car đã viết init của riêng nó, trùng tên nên bản của lớp cha bị thay thế và không ai gọi tới. Vì thế biển số không được cất."
- slots: {"board.layout": "big", "board.title": "Đáp án init", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Bị ghi đè", "s": "init của cha không chạy", "at": "Car đã viết", "c": "ok"}]}
- beats: "Car đã viết" → Bị ghi đè
- sound: sfx__ui__ding-success__v1 @ "Car đã viết"

## Scene 9 — Gọi super

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thêm super chấm init, truyền biển số, ngay dòng đầu. Lớp cha lo phần của cha, lớp con lo phần của con. Chạy lại là có biển số."
- slots: {"board.layout": "versus", "board.title": "Gọi super", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "chỉ cất seats", "at": "Thêm super", "icon": "cross", "c": "err", "l": ["mất plate"]}, {"t": "super().__init__(plate)", "at": "Lớp cha lo", "icon": "check", "c": "ok", "l": ["đủ cả hai"]}]}
- beats: "Thêm super" → chỉ cất seats; "Lớp cha lo" → super().__init__(plate)

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lớp con có init riêng thì nhớ gọi super. Đa hình và các lỗi còn lại có trong bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Mini-project: tài khoản ngân hàng"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__ding-success__v1 | "Car đã viết" |
