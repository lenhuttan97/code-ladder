---
format: tiktok
lesson: tracks/python/core/L0-beginner/011-project-number-guess/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Máy bảo nó đã nghĩ ra một số bí mật. Nhưng máy làm gì biết nghĩ. Số đó từ đâu ra?"
- slots: {"hook.text": "Máy nghĩ số kiểu gì?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Trò đoán lớn hơn nhỏ hơn

- type: board
- duration: 8.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là trò đoán số giữa hai người bạn. Một người giấu một con số, người kia đoán, và cứ được nhắc là lớn hơn hay nhỏ hơn cho tới khi trúng."
- slots: {"board.layout": "flow", "board.title": "Trò đoán lớn hơn nhỏ hơn", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Giấu một số", "at": "giấu một con số", "icon": "lock", "c": 1}, {"t": "Đoán", "at": "người kia đoán", "icon": "question"}, {"t": "Nhắc lớn hay nhỏ", "at": "lớn hơn hay nhỏ hơn", "icon": "repeat"}]}
- beats: "giấu một con số" → Giấu một số; "người kia đoán" → Đoán; "lớn hơn hay nhỏ hơn" → Nhắc lớn hay nhỏ

## Scene 4 — Module random

- type: board
- duration: 8.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong Python, người giấu số là module random, một file code có sẵn. Bạn nạp nó vào, rồi gọi randint để lấy một số nguyên từ một đến một trăm, tính cả hai đầu."
- slots: {"board.layout": "rows", "board.title": "Module random", "board.kicker": "TRONG PYTHON", "board.items": [{"t": "module random", "at": "là module random", "icon": "plug"}, {"t": "import random: nạp", "at": "Bạn nạp nó", "icon": "file"}, {"t": "randint(1, 100)", "at": "gọi randint", "icon": "data", "c": 1}, {"t": "Tính cả 1 và 100", "at": "tính cả hai đầu", "icon": "check", "c": "ok"}]}
- beats: "là module random" → module random; "Bạn nạp nó" → import random: nạp; "gọi randint" → randint(1, 100); "tính cả hai đầu" → Tính cả 1 và 100

## Scene 5 — Seed là gì

- type: board
- duration: 9.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Số đó tính ra từ một hạt giống, gọi là seed. Cho cùng một hạt giống, máy ra đúng cùng một số. Với hạt giống hai nghìn không trăm hai mươi sáu, lần nào cũng ra mười sáu."
- slots: {"board.layout": "chat", "board.title": "Seed là gì", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "random.seed(2026)", "at": "gọi là seed", "who": "you"}, {"t": "Lần nào cũng 16", "at": "lần nào cũng ra mười sáu", "who": "ai", "mark": "ok"}]}
- beats: "gọi là seed" → random.seed(2026); "lần nào cũng ra mười sáu" → Lần nào cũng 16
- sound: sfx__ui__ding-success__v1 @ "ra mười sáu"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ngẫu nhiên mà lại lặp y hệt!"
- slots: {"react.pose": "surprised", "react.caption": "Ngẫu nhiên mà *lặp lại*!"}

## Scene 7 — Chơi thật thì sao

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn kiểm tra chương trình thì đặt hạt giống cố định để biết trước đáp án. Còn chơi thật thì xoá dòng đó đi, mỗi ván máy sẽ lấy số khác."
- slots: {"board.layout": "versus", "board.title": "Chơi thật thì sao", "board.kicker": "CÁCH DÙNG", "board.items": [{"t": "Để kiểm tra", "at": "Muốn kiểm tra", "icon": "search", "c": 1, "l": ["Giữ dòng seed", "biết trước đáp án"]}, {"t": "Để chơi", "at": "chơi thật", "icon": "heart", "c": 2, "l": ["Xoá dòng seed", "mỗi ván số khác"]}]}
- beats: "Muốn kiểm tra" → Để kiểm tra; "chơi thật" → Để chơi

## Scene 8 — Đoán câu gợi ý

- type: board
- duration: 8.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một lượt. Số bí mật là mười sáu, bạn gõ năm mươi. Máy nói lớn hơn hay nhỏ hơn?"
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Đoán câu gợi ý", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Số bí mật: 16", "at": "là mười sáu", "icon": "lock", "c": 1}, {"t": "Bạn gõ: 50", "at": "bạn gõ năm mươi", "icon": "pencil", "c": 1}, {"t": "Máy nói gì?", "at": "Máy nói", "icon": "question", "c": 6}]}
- beats: "là mười sáu" → Số bí mật: 16; "bạn gõ năm mươi" → Bạn gõ: 50; "Máy nói" → Máy nói gì?

## Scene 9 — Đáp án gợi ý

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Số bí mật nhỏ hơn. Máy nói về số cần tìm, mà mười sáu thì nằm dưới số năm mươi bạn vừa gõ."
- slots: {"board.layout": "big", "board.title": "Đáp án gợi ý", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Nhỏ hơn", "s": "16 < 50", "at": "Số bí mật nhỏ hơn", "c": "ok"}]}
- beats: "Số bí mật nhỏ hơn" → Nhỏ hơn

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy số bí mật đến từ module random, còn seed làm nó lặp lại. Ráp cả trò chơi, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Trò chơi đoán số"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "ra mười sáu" |
