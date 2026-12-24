---
format: tiktok
lesson: tracks/python/core/L1-junior/014-scope-and-lambda/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.1s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong hàm bạn viết rõ ràng rate bằng chín mươi chín. Gọi hàm xong, in rate ra vẫn là mười. Sao lại vậy?"
- slots: {"hook.text": "Gán rồi mà không đổi?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Biến ở ngoài, hàm ở trong

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chương trình có biến rate nằm ngoài mọi hàm, giá trị là mười. Rồi có một hàm tên change muốn đổi nó thành con số chín mươi chín."
- slots: {"board.layout": "flow", "board.title": "Biến ở ngoài, hàm ở trong", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "rate = 10 ở ngoài", "at": "nằm ngoài mọi hàm", "icon": "file", "c": 1}, {"t": "Một hàm muốn đổi", "at": "muốn đổi nó", "icon": "pencil", "c": 6}]}
- beats: "nằm ngoài mọi hàm" → rate = 10 ở ngoài; "muốn đổi nó" → Một hàm muốn đổi

## Scene 4 — Đoạn code

- type: board
- duration: 8.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Dòng đầu đặt rate bằng mười. Hàm change gán rate bằng chín mươi chín. Sau đó gọi change rồi in rate. Chú ý dòng gán rate thứ hai nằm thụt vào, bên trong hàm."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "rate = 10", "at": "đặt rate bằng mười", "who": "you"}, {"t": "def change(): rate = 99", "at": "Hàm change gán", "who": "you"}, {"t": "change(); print(rate)", "at": "gọi change rồi in", "who": "you"}]}
- beats: "đặt rate bằng mười" → rate = 10; "Hàm change gán" → def change(): rate = 99; "gọi change rồi in" → change(); print(rate)

## Scene 5 — Máy trả lời

- type: code
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy lên, màn hình hiện mười. Con số chín mươi chín không hề lọt ra ngoài hàm, dù hàm đã chạy xong xuôi."
- slots: {"code.file": "video-engine/productions/python/core/014-scope-and-lambda/snippets/rate_short.py", "code.highlight": "3,5", "code.lang": "python", "code.output": "10"}
- sound: sfx__ui__ding-success__v1 @ "hiện mười"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Gán xong mà bên ngoài không hay!"
- slots: {"react.pose": "surprised", "react.caption": "Gán xong, ngoài *không hay*!"}

## Scene 7 — Vì sao

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Gán trong hàm là tạo ra một biến mới, chỉ sống trong hàm đó. Biến rate ở ngoài là một biến khác, không ai đụng tới."
- slots: {"board.layout": "versus", "board.title": "Vì sao", "board.kicker": "CỐT LÕI", "board.items": [{"t": "rate trong hàm", "at": "biến mới", "icon": "lock", "c": 1, "l": ["cục bộ", "hết hàm thì mất"]}, {"t": "rate ở ngoài", "at": "ở ngoài là một biến khác", "icon": "file", "c": 2, "l": ["toàn cục", "vẫn là 10"]}]}
- beats: "biến mới" → rate trong hàm; "ở ngoài là một biến khác" → rate ở ngoài

## Scene 8 — Muốn đổi thật

- type: board
- duration: 9.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn biến ngoài đổi thật mà không dùng global, hàm nên làm gì với giá trị mới?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Muốn đổi thật", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Không dùng global", "at": "không dùng global", "icon": "warning"}, {"t": "Hàm làm gì?", "at": "hàm nên làm gì", "icon": "question", "c": 6}]}
- beats: "không dùng global" → Không dùng global; "hàm nên làm gì" → Hàm làm gì?

## Scene 9 — Đáp án đổi thật

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trả giá trị mới bằng return, rồi ở ngoài gán lại vào rate. Nhìn dòng gán đó là biết ngay ai đã đổi."
- slots: {"board.layout": "big", "board.title": "Đáp án đổi thật", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "return", "s": "rate = change()", "at": "Trả giá trị mới", "c": "ok"}]}
- beats: "Trả giá trị mới" → return
- sound: sfx__ui__ding-success__v1 @ "Trả giá trị mới"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy gán trong hàm không đụng tới biến ngoài. Hàm nhớ giá trị, lambda và closure, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Sắp xếp với key"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "hiện mười" |
| 9 | sfx__ui__ding-success__v1 | "Trả giá trị mới" |
