---
format: tiktok
lesson: tracks/python/core/L1-junior/001-install-and-run/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.4s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn chép đúng y một dòng lệnh trên mạng vào file rồi chạy. Python lại báo sai cú pháp. Dòng đó sai chỗ nào?"
- slots: {"hook.text": "Chép y nguyên, sao vẫn lỗi?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Dòng được chép

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trên trang hướng dẫn, dòng in lời chào có ba dấu lớn hơn đứng trước. Bạn chép cả cụm vào file rồi chạy."
- slots: {"board.layout": "chat", "board.title": "Dòng được chép", "board.kicker": "CHUYỆN GÌ VẬY", "board.items": [{"t": ">>> print(\"Xin chào\")", "at": "dòng in lời chào", "who": "you"}, {"t": "SyntaxError: invalid syntax", "at": "rồi chạy", "who": "ai", "mark": "err"}]}
- beats: "dòng in lời chào" → >>> print("Xin chào"); "rồi chạy" → SyntaxError: invalid syntax

## Scene 4 — Hai nơi gõ code

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python có hai nơi để gõ. Một là R E P L, gõ dòng nào chạy dòng đó. Hai là file, viết xong mới chạy cả bài."
- slots: {"board.layout": "versus", "board.title": "Hai nơi gõ code", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "REPL", "at": "Một là R E P L", "icon": "chat", "c": 1, "l": ["gõ từng dòng"]}, {"t": "File .py", "at": "Hai là file", "icon": "file", "c": 2, "l": ["chạy cả file"]}]}
- beats: "Một là R E P L" → REPL; "Hai là file" → File .py

## Scene 5 — Đoán dấu của ai

- type: board
- duration: 11.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ba dấu lớn hơn ở đầu dòng không do người viết hướng dẫn nghĩ ra. Theo bạn, ai đã in chúng lên màn hình?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dấu của ai", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": ">>>", "at": "Ba dấu lớn hơn", "icon": "question", "c": 6}, {"t": "ai in ra?", "at": "ai đã in", "icon": "question", "c": 6}]}
- beats: "Ba dấu lớn hơn" → >>>; "ai đã in" → ai in ra?

## Scene 6 — Đáp án dấu của ai

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chính R E P L in ra, để mời bạn gõ. Nó là dấu nhắc, không phải một phần của lệnh Python. Trong file thì nó thừa."
- slots: {"board.layout": "big", "board.title": "Đáp án dấu của ai", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "REPL", "s": "dấu nhắc chờ bạn gõ", "at": "Chính R E P L", "c": "ok"}]}
- beats: "Chính R E P L" → REPL
- sound: sfx__ui__ding-success__v1 @ "Chính R E P L"

## Scene 7 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lời mời mà tưởng là lệnh!"
- slots: {"react.pose": "surprised", "react.caption": "Lời mời, *không phải lệnh*!"}

## Scene 8 — Đoán xoá một dấu

- type: board
- duration: 11.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chép hai dòng như vậy vào file, xoá ba dấu ở dòng đầu, dòng sau để nguyên. Chạy lên, dòng đầu có in ra không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán xoá một dấu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "dòng 1: đã xoá >>>", "at": "ở dòng đầu", "icon": "check", "c": 1}, {"t": "dòng 2: còn >>>", "at": "dòng sau để nguyên", "icon": "warning", "c": 6}, {"t": "dòng 1 có in?", "at": "có in ra không", "icon": "question", "c": 6}]}
- beats: "ở dòng đầu" → dòng 1: đã xoá >>>; "dòng sau để nguyên" → dòng 2: còn >>>; "có in ra không" → dòng 1 có in?

## Scene 9 — Đáp án xoá một dấu

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Không. Lỗi cú pháp bị bắt khi Python soát cả file, trước khi chạy bất cứ dòng nào. Còn sót một chỗ là cả file đứng im."
- slots: {"board.layout": "big", "board.title": "Đáp án xoá một dấu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không in", "s": "soát cả file trước", "at": "Không. Lỗi", "c": "ok"}]}
- beats: "Không. Lỗi" → Không in
- sound: sfx__ui__ding-success__v1 @ "Không. Lỗi"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chép vào file thì bỏ ba dấu ở mọi dòng. Cách cài và chạy đầy đủ có ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Biến và in ra màn hình"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "Chính R E P L" |
| 9 | sfx__ui__ding-success__v1 | "Không. Lỗi" |
