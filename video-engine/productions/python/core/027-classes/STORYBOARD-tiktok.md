---
format: tiktok
lesson: tracks/python/core/L1-junior/027-classes/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.4s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn tạo một cái đèn màu vàng, truyền màu vào đàng hoàng. Hỏi lại màu thì Python bảo đèn không có màu. Sao vậy?"
- slots: {"hook.text": "Đã truyền màu, sao mất?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Lớp và đối tượng

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lớp là cái khuôn, đối tượng là một món cụ thể làm từ khuôn. Ở đây khuôn tên Lamp, còn món là một chiếc đèn."
- slots: {"board.layout": "flow", "board.title": "Lớp và đối tượng", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "class Lamp: khuôn", "at": "Lớp là cái khuôn", "icon": "file", "c": 1}, {"t": "Lamp(\"vàng\"): đối tượng", "at": "một món cụ thể", "icon": "bulb", "c": 2}]}
- beats: "Lớp là cái khuôn" → class Lamp: khuôn; "một món cụ thể" → Lamp("vàng"): đối tượng

## Scene 4 — Lúc tạo đèn

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Khi tạo đèn, Python gọi hàm init để điền dữ liệu ban đầu. Chữ vàng được đưa vào tham số tên color. Lúc này chiếc đèn còn trống."
- slots: {"board.layout": "chat", "board.title": "Lúc tạo đèn", "board.kicker": "CHUYỆN GÌ XẢY RA", "board.items": [{"t": "Lamp(\"vàng\")", "at": "Khi tạo đèn", "who": "you"}, {"t": "__init__(self, color)", "at": "gọi hàm init", "who": "ai"}]}
- beats: "Khi tạo đèn" → Lamp("vàng"); "gọi hàm init" → __init__(self, color)

## Scene 5 — Đoạn code

- type: code
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong init chỉ có một dòng, color bằng color. Chạy lên thì nhận Attribute Error. Python bảo đối tượng không có thuộc tính đó."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/broken_missing_attribute.py", "code.highlight": "2-3,6", "code.lang": "python", "code.output": "AttributeError: 'Lamp' object has no attribute 'color'"}

## Scene 6 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Truyền vào rồi mà vẫn mất!"
- slots: {"react.pose": "surprised", "react.caption": "Truyền rồi mà *vẫn mất*!"}

## Scene 7 — Đoán biến đi đâu

- type: board
- duration: 10.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Dòng color bằng color vẫn chạy mà không báo lỗi. Vậy chữ vàng được cất ở đâu, và còn lại bao lâu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán biến đi đâu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "color = color", "at": "Dòng color bằng color", "icon": "pencil", "c": 1}, {"t": "cất ở đâu?", "at": "được cất ở đâu", "icon": "question", "c": 6}]}
- beats: "Dòng color bằng color" → color = color; "được cất ở đâu" → cất ở đâu?

## Scene 8 — Đáp án biến

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Nó chỉ gán biến cục bộ cho chính nó. Hết hàm là biến mất, còn chiếc đèn chẳng giữ được gì. Vì thế hỏi color thì không có."
- slots: {"board.layout": "big", "board.title": "Đáp án biến", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Cục bộ", "s": "hết hàm là mất", "at": "Nó chỉ gán", "c": "ok"}]}
- beats: "Nó chỉ gán" → Cục bộ
- sound: sfx__ui__ding-success__v1 @ "Nó chỉ gán"

## Scene 9 — Cất vào đối tượng

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn đèn giữ màu thì viết self chấm color bằng color. self chính là chiếc đèn đang được tạo ra. Cất vào đó thì sau này đọc lại được."
- slots: {"board.layout": "versus", "board.title": "Cất vào đối tượng", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "color = color", "at": "Muốn đèn giữ màu", "icon": "cross", "c": "err", "l": ["biến cục bộ"]}, {"t": "self.color = color", "at": "self chính là", "icon": "check", "c": "ok", "l": ["đèn giữ được"]}]}
- beats: "Muốn đèn giữ màu" → color = color; "self chính là" → self.color = color

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Dữ liệu muốn giữ thì cất vào self. Phương thức và những lỗi còn lại có trong bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Kế thừa và đa hình"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__ding-success__v1 | "Nó chỉ gán" |
