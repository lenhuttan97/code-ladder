---
format: tiktok
lesson: tracks/python/core/L1-junior/017-modules-and-stdlib/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn viết đúng ba dòng để tung xúc xắc, vậy mà Python bảo module random không có hàm randint. Vì đâu?"
- slots: {"hook.text": "random mất randint?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Module là file

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong Python, mỗi file đuôi py là một module. random là module có sẵn, dùng lệnh import để lấy hàm của nó. Lấy hàm qua tên module."
- slots: {"board.layout": "flow", "board.title": "Module là file", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "file .py: module", "at": "mỗi file đuôi py", "icon": "file", "c": 1}, {"t": "import để lấy hàm", "at": "lệnh import", "icon": "plug", "c": 6}]}
- beats: "mỗi file đuôi py" → file .py: module; "lệnh import" → import để lấy hàm

## Scene 4 — Đoạn code

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đoạn code nạp module random rồi in một số từ một đến sáu. Cùng thư mục, người viết còn có một file tên random chấm py."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "import random", "at": "nạp module random", "who": "you"}, {"t": "randint(1, 6)", "at": "một đến sáu", "who": "you"}, {"t": "thư mục có random.py", "at": "file tên random chấm py", "who": "you"}]}
- beats: "nạp module random" → import random; "một đến sáu" → randint(1, 6); "file tên random chấm py" → thư mục có random.py

## Scene 5 — Máy trả lời

- type: code
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy lên là báo Attribute Error. Python nạp file random của bạn, chứ không phải module chuẩn. Thông báo chỉ nói random không có randint."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/shadow/broken_shadow.py", "code.highlight": "1,3", "code.lang": "python", "code.output": "AttributeError: module 'random' has no attribute 'randint'"}
- sound: sfx__ui__error-buzz__v1 @ "Attribute Error"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "File của mình che mất hàng thật!"
- slots: {"react.pose": "surprised", "react.caption": "File mình *che* hàng thật!"}

## Scene 7 — Vì sao

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python tìm trong thư mục của chương trình trước, rồi mới tới thư viện chuẩn. File trùng tên đứng trước nên được lấy."
- slots: {"board.layout": "flow", "board.title": "Vì sao", "board.kicker": "CỐT LÕI", "board.items": [{"t": "1. thư mục đó", "at": "thư mục của chương trình", "icon": "target", "c": 1}, {"t": "2. thư viện chuẩn", "at": "tới thư viện chuẩn", "icon": "file", "c": 2}, {"t": "trùng: file bạn", "at": "File trùng tên", "icon": "warning", "c": "warn"}]}
- beats: "thư mục của chương trình" → 1. thư mục đó; "tới thư viện chuẩn" → 2. thư viện chuẩn; "File trùng tên" → trùng: file bạn

## Scene 8 — Đổi tên là xong

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đổi random chấm py thành tên khác, như dice game. Cũng đừng đặt file là json hay test, vì dễ trùng module có sẵn."
- slots: {"board.layout": "versus", "board.title": "Đổi tên là xong", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "random.py", "at": "Đổi random chấm py", "icon": "cross", "c": "warn", "l": ["trùng module chuẩn"]}, {"t": "dice_game.py", "at": "như dice game", "icon": "check", "c": "ok", "l": ["tên riêng"]}]}
- beats: "Đổi random chấm py" → random.py; "như dice game" → dice_game.py

## Scene 9 — Thử đoán

- type: board
- duration: 11.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu khác. Cạnh chương trình có file statistics chấm py rỗng, và chương trình viết from statistics import mean. Chạy được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "statistics.py rỗng", "at": "file statistics chấm py rỗng", "icon": "file", "c": 1}, {"t": "from statistics import mean", "at": "viết from statistics", "icon": "plug", "c": 6}, {"t": "Chạy được không?", "at": "Chạy được không", "icon": "question", "c": 6}]}
- beats: "file statistics chấm py rỗng" → statistics.py rỗng; "viết from statistics" → from statistics import mean; "Chạy được không" → Chạy được không?

## Scene 10 — Đáp án thử

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Không. Báo Import Error: không lấy được mean, vì file rỗng của bạn được nạp thay module chuẩn. Đổi tên file là xong."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "file của bạn che", "at": "Import Error", "c": "ok"}]}
- beats: "Import Error" → Không
- sound: sfx__ui__ding-success__v1 @ "Import Error"

## Scene 11 — Bài tiếp

- type: cta
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy đừng đặt tên file trùng thư viện chuẩn. Hai cách import và dòng name bằng main, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Dự án sổ liên lạc"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "Attribute Error" |
| 10 | sfx__ui__ding-success__v1 | "Import Error" |
