---
format: tiktok
lesson: tracks/python/core/L1-junior/029-project-bank-accounts/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lan không có đồng nào, chuyển cho Minh một trăm nghìn. Chương trình từ chối đàng hoàng. Vậy mà Minh vẫn có thêm một trăm nghìn. Tiền từ đâu ra?"
- slots: {"hook.text": "Từ chối rồi, tiền vẫn vào?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Hai tài khoản mới

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lan và Minh vừa mở tài khoản, số dư cả hai đều bằng không. Lớp Account không cho rút quá số đang có. Mỗi người mới chỉ có tài khoản trống."
- slots: {"board.layout": "rows", "board.title": "Hai tài khoản mới", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "Lan: 0 đồng", "at": "Lan và Minh", "icon": "person", "c": 1}, {"t": "Minh: 0 đồng", "at": "số dư cả hai", "icon": "person", "c": 2}, {"t": "không rút quá số dư", "at": "không cho rút quá", "icon": "lock", "c": "ok"}]}
- beats: "Lan và Minh" → Lan: 0 đồng; "số dư cả hai" → Minh: 0 đồng; "không cho rút quá" → không rút quá số dư

## Scene 4 — Hai việc khi chuyển

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một lần chuyển gồm hai việc: cộng cho người nhận và trừ của người gửi. Đoạn code sắp xem làm đủ cả hai việc đó."
- slots: {"board.layout": "chat", "board.title": "Hai việc khi chuyển", "board.kicker": "CHUYỂN KHOẢN", "board.items": [{"t": "cộng cho Minh", "at": "cộng cho người nhận", "who": "you"}, {"t": "trừ của Lan", "at": "trừ của người gửi", "who": "ai"}]}
- beats: "cộng cho người nhận" → cộng cho Minh; "trừ của người gửi" → trừ của Lan

## Scene 5 — Đoạn code

- type: code
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong try, Minh được gửi một trăm nghìn, rồi Lan mới rút. Lan không đủ tiền nên có ngoại lệ, nhưng Minh đã nhận."
- slots: {"code.file": "video-engine/productions/python/core/029-project-bank-accounts/snippets/short_order.py", "code.highlight": "3-8", "code.lang": "python", "code.output": "Từ chối: Lan chỉ rút được 0\nMinh: 100000"}

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Báo lỗi mà tiền vẫn sinh ra!"
- slots: {"react.pose": "surprised", "react.caption": "Tiền *tự sinh ra*!"}

## Scene 7 — Đoán lịch sử

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ngoại lệ đã được bắt. Vậy trong lịch sử của Lan và của Minh bây giờ, mỗi bên ghi lại những gì? Đoán cả hai bên."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lịch sử", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Lan.history = ?", "at": "lịch sử của Lan", "icon": "question", "c": 1}, {"t": "Minh.history = ?", "at": "của Minh", "icon": "question", "c": 2}]}
- beats: "lịch sử của Lan" → Lan.history = ?; "của Minh" → Minh.history = ?

## Scene 8 — Đáp án lịch sử

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lan chẳng có dòng nào vì rút hỏng. Minh có một dòng gửi một trăm nghìn, không ai gỡ nó đi. Sổ của hai bên lệch nhau."
- slots: {"board.layout": "big", "board.title": "Đáp án lịch sử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "1 dòng", "s": "chỉ Minh có", "at": "Lan chẳng có", "c": "ok"}]}
- beats: "Lan chẳng có" → 1 dòng
- sound: sfx__ui__ding-success__v1 @ "Lan chẳng có"

## Scene 9 — Đổi thứ tự

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cho người gửi rút trước. Rút hỏng thì dừng ngay tại đó, dòng cộng tiền cho Minh không bao giờ chạy và tiền không tự sinh ra."
- slots: {"board.layout": "versus", "board.title": "Đổi thứ tự", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "cộng trước, rút sau", "at": "Cho người gửi rút", "icon": "cross", "c": "err", "l": ["tiền tự sinh"]}, {"t": "rút trước, cộng sau", "at": "Rút hỏng thì dừng", "icon": "check", "c": "ok", "l": ["hỏng thì dừng"]}]}
- beats: "Cho người gửi rút" → cộng trước, rút sau; "Rút hỏng thì dừng" → rút trước, cộng sau

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bước có thể hỏng thì làm trước. Cả dự án ngân hàng có trong bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Comprehension"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__ding-success__v1 | "Lan chẳng có" |
