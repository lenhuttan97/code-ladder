---
format: tiktok
lesson: tracks/python/core/L1-junior/018-project-contact-book/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn lưu số điện thoại vào danh bạ, rồi in ra thì mất một chữ số. Không có lỗi nào cả. Chữ số nào biến mất?"
- slots: {"hook.text": "Lưu số mà mất số?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Danh bạ là dict

- type: board
- duration: 8.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Danh bạ lưu bằng dict: tên là khoá, số điện thoại là giá trị. Người dùng tìm theo tên để lấy số. Có tên là lấy được số ngay, không cần dò cả danh sách."
- slots: {"board.layout": "flow", "board.title": "Danh bạ là dict", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "tên là khoá", "at": "tên là khoá", "icon": "key", "c": 1}, {"t": "số là giá trị", "at": "số điện thoại là giá trị", "icon": "file", "c": 2}]}
- beats: "tên là khoá" → tên là khoá; "số điện thoại là giá trị" → số là giá trị

## Scene 4 — Đoạn code

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đoạn code đổi chuỗi số sang int rồi lưu vào dict cho Lan, sau đó in ra. Số bắt đầu bằng không chín không một."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "int(\"0901234567\")", "at": "đổi chuỗi số sang int", "who": "you"}, {"t": "print(contacts[\"Lan\"])", "at": "sau đó in ra", "who": "you"}]}
- beats: "đổi chuỗi số sang int" → int("0901234567"); "sau đó in ra" → print(contacts["Lan"])

## Scene 5 — Máy trả lời

- type: code
- duration: 8.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy lên, số không đứng đầu biến mất. Với số nguyên, số không ở đầu chẳng có nghĩa nên bị bỏ. Dữ liệu đã hỏng ngay lúc lưu, chứ không phải lúc in."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/wrong_int_phone.py", "code.highlight": "1-2", "code.lang": "python", "code.output": "901234567"}
- sound: sfx__ui__ding-success__v1 @ "biến mất"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Số không đứng đầu bị nuốt mất!"
- slots: {"react.pose": "surprised", "react.caption": "Số không *bị nuốt* mất!"}

## Scene 7 — Giữ là chuỗi

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Số điện thoại chỉ để đọc và gọi, không ai cộng trừ nó. Vì vậy hãy lưu nguyên dạng chuỗi. Bỏ lời gọi int đi là đủ."
- slots: {"board.layout": "versus", "board.title": "Giữ là chuỗi", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "int(...)", "at": "cộng trừ nó", "icon": "cross", "c": "warn", "l": ["mất số 0 đầu"]}, {"t": "chuỗi", "at": "lưu nguyên dạng chuỗi", "icon": "check", "c": "ok", "l": ["giữ đủ chữ số"]}]}
- beats: "cộng trừ nó" → int(...); "lưu nguyên dạng chuỗi" → chuỗi

## Scene 8 — Thử đoán

- type: board
- duration: 11.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu khác. Có một mã là chuỗi không không bốn hai. Bạn đổi nó bằng int rồi print. Màn hình hiện gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "int(\"0042\")", "at": "chuỗi không không bốn hai", "icon": "data", "c": 1}, {"t": "print ra gì?", "at": "Màn hình hiện gì", "icon": "question", "c": 6}]}
- beats: "chuỗi không không bốn hai" → int("0042"); "Màn hình hiện gì" → print ra gì?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hiện bốn mươi hai. Hai số không đứng đầu đều bị bỏ, nên mã này cũng phải giữ dạng chuỗi. Đừng đổi nó bằng int."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "42", "s": "mã cũng là chuỗi", "at": "bốn mươi hai", "c": "ok"}]}
- beats: "bốn mươi hai" → 42
- sound: sfx__ui__ding-success__v1 @ "bốn mươi hai"

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy số bắt đầu bằng không thì lưu chuỗi. Cách dựng cả sổ liên lạc và xử lý lỗi, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Đọc ghi file"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "biến mất" |
| 9 | sfx__ui__ding-success__v1 | "bốn mươi hai" |
