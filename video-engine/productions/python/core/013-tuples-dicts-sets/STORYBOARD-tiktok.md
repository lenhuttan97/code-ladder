---
format: tiktok
lesson: tracks/python/core/L1-junior/013-tuples-dicts-sets/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn tạo một cái hộp rỗng bằng cặp ngoặc nhọn, bỏ một cái tên vào, và Python báo lỗi. Tại sao?"
- slots: {"hook.text": "Hộp rỗng mà add lỗi?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Set để làm gì

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Set là kiểu chứa mà mỗi giá trị chỉ có một lần, rất hợp khi cần gom danh sách không trùng. Muốn thêm thì gọi add."
- slots: {"board.layout": "flow", "board.title": "Set để làm gì", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "Không trùng", "at": "chỉ có một lần", "icon": "check", "c": 1}, {"t": "Thêm bằng add", "at": "gọi add", "icon": "pencil", "c": 6}]}
- beats: "chỉ có một lần" → Không trùng; "gọi add" → Thêm bằng add

## Scene 4 — Đoạn code

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Người viết tạo seen bằng cặp ngoặc nhọn để trống, rồi gọi seen chấm add với tên Lan. Nhìn qua thì đúng kiểu viết của set."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "seen = {}", "at": "tạo seen bằng", "who": "you"}, {"t": "seen.add(\"Lan\")", "at": "gọi seen chấm add", "who": "you"}]}
- beats: "tạo seen bằng" → seen = {}; "gọi seen chấm add" → seen.add("Lan")

## Scene 5 — Máy trả lời

- type: code
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy lên, Python báo Attribute Error: kiểu dict không có add. Thứ bạn vừa tạo không hề là set, mà là một kiểu khác."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/broken_empty_set.py", "code.highlight": "1-2", "code.lang": "python", "code.output": "AttributeError: 'dict' object has no attribute 'add'"}
- sound: sfx__ui__error-buzz__v1 @ "Attribute Error"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Nhìn như set, hoá ra là dict!"
- slots: {"react.pose": "surprised", "react.caption": "Tưởng set, hoá ra *dict*!"}

## Scene 7 — Hai cách viết

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cặp ngoặc nhọn trống là dict rỗng, vì dict có trước và đã dùng cách viết đó. Muốn set rỗng thì viết set và cặp ngoặc tròn."
- slots: {"board.layout": "versus", "board.title": "Hai cách viết", "board.kicker": "CỐT LÕI", "board.items": [{"t": "{}", "at": "ngoặc nhọn trống", "icon": "cross", "c": "warn", "l": ["dict rỗng", "không có add"]}, {"t": "set()", "at": "viết set và", "icon": "check", "c": "ok", "l": ["set rỗng", "có add"]}]}
- beats: "ngoặc nhọn trống" → {}; "viết set và" → set()

## Scene 8 — Thử đếm

- type: board
- duration: 10.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. Đưa list gồm Lan viết hoa và lan viết thường vào set. Set đó giữ mấy phần tử?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đếm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "set([\"Lan\", \"lan\"])", "at": "Đưa list gồm", "icon": "data", "c": 1}, {"t": "Mấy phần tử?", "at": "giữ mấy phần tử", "icon": "question", "c": 6}]}
- beats: "Đưa list gồm" → set(["Lan", "lan"]); "giữ mấy phần tử" → Mấy phần tử?

## Scene 9 — Đáp án đếm

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hai phần tử. Chữ hoa và chữ thường là hai chuỗi khác nhau, nên set không coi là trùng và giữ lại cả hai."
- slots: {"board.layout": "big", "board.title": "Đáp án đếm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "2", "s": "Lan khác lan", "at": "Hai phần tử", "c": "ok"}]}
- beats: "Hai phần tử" → 2
- sound: sfx__ui__ding-success__v1 @ "Hai phần tử"

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy set rỗng phải viết là set, không phải ngoặc nhọn. Tuple và dict cùng các phép so hai nhóm, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Scope và lambda"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "Attribute Error" |
| 9 | sfx__ui__ding-success__v1 | "Hai phần tử" |
