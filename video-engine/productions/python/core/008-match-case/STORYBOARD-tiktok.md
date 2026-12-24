---
format: tiktok
lesson: tracks/python/core/L0-beginner/008-match-case/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một thực đơn mười món mà viết chín lần elif thì nhìn hoa cả mắt. Có cách nào gọn hơn không?"
- slots: {"hook.text": "Chín lần elif?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Máy phân loại thư

- type: board
- duration: 9.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là một máy phân loại thư. Mỗi lá thư đi vào, máy đối chiếu địa chỉ với từng ngăn, khớp ngăn nào thì rơi vào ngăn đó rồi thôi. Không lá nào vào hai ngăn."
- slots: {"board.layout": "flow", "board.title": "Máy phân loại thư", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Lá thư đi vào", "at": "lá thư đi vào", "icon": "mail", "c": 1}, {"t": "So với từng ngăn", "at": "đối chiếu địa chỉ", "icon": "search"}, {"t": "Khớp thì rơi vào", "at": "khớp ngăn nào", "icon": "check", "c": "ok"}]}
- beats: "lá thư đi vào" → Lá thư đi vào; "đối chiếu địa chỉ" → So với từng ngăn; "khớp ngăn nào" → Khớp thì rơi vào

## Scene 4 — match và case

- type: board
- duration: 9.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python có match, nghĩa là so khớp. Bạn đưa ra một giá trị, rồi liệt kê từng case, mỗi case là một trường hợp. Nhánh khớp đầu tiên chạy, rồi dừng. Không cần viết gì để dừng."
- slots: {"board.layout": "rows", "board.title": "match và case", "board.kicker": "TRONG PYTHON", "board.items": [{"t": "match: so khớp", "at": "có match", "icon": "search", "c": 1}, {"t": "case: từng trường hợp", "at": "từng case", "icon": "file", "c": 2}, {"t": "Khớp đầu tiên rồi dừng", "at": "Nhánh khớp đầu tiên", "icon": "check", "c": "ok"}]}
- beats: "có match" → match: so khớp; "từng case" → case: từng trường hợp; "Nhánh khớp đầu tiên" → Khớp đầu tiên rồi dừng

## Scene 5 — Không khớp gì thì sao

- type: board
- duration: 7.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn bắt mọi trường hợp còn lại, thêm case gạch dưới ở cuối. Dấu gạch dưới khớp với bất cứ thứ gì, giống nhánh else. Nên đặt nó sau cùng."
- slots: {"board.layout": "flow", "board.title": "Không khớp gì thì sao", "board.kicker": "PHẦN CÒN LẠI", "board.items": [{"t": "case _:", "at": "case gạch dưới", "icon": "pencil"}, {"t": "Khớp mọi thứ", "at": "khớp với bất cứ", "icon": "globe"}, {"t": "Giống else", "at": "giống nhánh else", "icon": "repeat"}]}
- beats: "case gạch dưới" → case _:; "khớp với bất cứ" → Khớp mọi thứ; "giống nhánh else" → Giống else

## Scene 6 — Một cái tên cũng khớp hết

- type: board
- duration: 9.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chỗ dễ sập bẫy: viết case kèm một cái tên, như case other, thì máy không so với biến other đâu. Đặt nó trên các case khác thì Python báo Syntax Error, chưa chạy dòng nào."
- slots: {"board.layout": "chat", "board.title": "Một cái tên cũng khớp hết", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "case other:", "at": "như case other", "who": "you", "mark": "err"}, {"t": "SyntaxError", "at": "Python báo Syntax Error", "who": "ai", "mark": "err"}]}
- beats: "như case other" → case other:; "Python báo Syntax Error" → SyntaxError
- sound: sfx__ui__error-buzz__v1 @ "Syntax Error"

## Scene 7 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một cái tên mà nuốt sạch!"
- slots: {"react.pose": "surprised", "react.caption": "Cái tên *nuốt* hết!"}

## Scene 8 — Khi nào dùng match

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một giá trị so với nhiều hằng số cụ thể thì match gọn hơn. Còn điều kiện phức tạp, nhiều biến cùng lúc, thì cứ dùng if và elif."
- slots: {"board.layout": "versus", "board.title": "Khi nào dùng match", "board.kicker": "CHỌN CÔNG CỤ", "board.items": [{"t": "match", "at": "so với nhiều hằng số", "icon": "check", "c": 1, "l": ["Một giá trị", "nhiều hằng số"]}, {"t": "if / elif", "at": "điều kiện phức tạp", "icon": "gear", "c": 2, "l": ["Điều kiện phức tạp", "nhiều biến"]}]}
- beats: "so với nhiều hằng số" → match; "điều kiện phức tạp" → if / elif

## Scene 9 — Bài tiếp

- type: cta
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy nhiều lựa chọn cố định thì dùng match. Gộp nhiều giá trị và thêm điều kiện cho case, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "match-case"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "Syntax Error" |
