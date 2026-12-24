---
format: tiktok
lesson: tracks/python/core/L0-beginner/007-conditionals/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.3s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chín điểm mà máy chỉ xếp loại Đạt. Máy không hỏng. Vậy sai ở đâu?"
- slots: {"hook.text": "9 điểm mà chỉ Đạt?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Bảo vệ soát vé

- type: board
- duration: 8.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là một dãy cửa có bảo vệ soát vé. Bạn đi từ cửa đầu tiên, cửa nào cho vào trước thì bạn vào đó, và không đi tiếp tới các cửa sau nữa."
- slots: {"board.layout": "flow", "board.title": "Bảo vệ soát vé", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Cửa một", "at": "cửa đầu tiên", "icon": "shield", "c": 1}, {"t": "Ai cho vào trước", "at": "cho vào trước", "icon": "key", "c": 2}, {"t": "Không đi tiếp", "at": "không đi tiếp", "icon": "cross", "c": "warn"}]}
- beats: "cửa đầu tiên" → Cửa một; "cho vào trước" → Ai cho vào trước; "không đi tiếp" → Không đi tiếp

## Scene 4 — if, elif, else

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong Python, cửa đầu là if, nghĩa là nếu. Các cửa giữa là elif, nghĩa là nếu không thì nếu. Cửa cuối là else, cho mọi người còn lại."
- slots: {"board.layout": "rows", "board.title": "if, elif, else", "board.kicker": "TRONG PYTHON", "board.items": [{"t": "if: nếu", "at": "cửa đầu là if", "icon": "question", "c": 1}, {"t": "elif: còn nếu", "at": "giữa là elif", "icon": "question", "c": 2}, {"t": "else: còn lại", "at": "cuối là else", "icon": "check", "c": 3}]}
- beats: "cửa đầu là if" → if: nếu; "giữa là elif" → elif: còn nếu; "cuối là else" → else: còn lại

## Scene 5 — Máy xét từ trên xuống

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Máy xét từ trên xuống dưới. Gặp điều kiện đúng đầu tiên là làm việc ở nhánh đó, rồi bỏ qua toàn bộ các nhánh bên dưới, kể cả nhánh đúng hơn."
- slots: {"board.layout": "flow", "board.title": "Máy xét từ trên xuống", "board.kicker": "QUY TẮC", "board.items": [{"t": "Xét từ trên", "at": "từ trên xuống", "icon": "search"}, {"t": "Đúng đầu tiên: làm", "at": "đúng đầu tiên", "icon": "check", "c": "ok"}, {"t": "Bỏ qua phần dưới", "at": "bỏ qua toàn bộ", "icon": "cross", "c": "warn"}]}
- beats: "từ trên xuống" → Xét từ trên; "đúng đầu tiên" → Đúng đầu tiên: làm; "bỏ qua toàn bộ" → Bỏ qua phần dưới

## Scene 6 — Cửa rộng đặt trước

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy nếu cửa đầu hỏi từ năm điểm trở lên, bạn được chín cũng lọt ngay cửa đó và nhận chữ Đạt. Cửa Giỏi nằm dưới không bao giờ được hỏi tới."
- slots: {"board.layout": "chat", "board.title": "Cửa rộng đặt trước", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "score >= 5 đặt đầu", "at": "từ năm điểm trở lên", "who": "you", "mark": "err"}, {"t": "9 điểm: Đạt", "at": "nhận chữ Đạt", "who": "ai", "mark": "err"}]}
- beats: "từ năm điểm trở lên" → score >= 5 đặt đầu; "nhận chữ Đạt" → 9 điểm: Đạt
- sound: sfx__ui__error-buzz__v1 @ "nhận chữ Đạt"

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chín điểm mà bị cửa rộng chặn!"
- slots: {"react.pose": "shrug", "react.caption": "Cửa rộng *chặn* mất rồi!"}

## Scene 8 — Xếp lại thứ tự

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cách sửa là đặt điều kiện hẹp nhất lên đầu. Từ tám điểm trước, rồi sáu rưỡi, rồi năm. Khi đó chín điểm gặp đúng cửa Giỏi đầu tiên, bảy điểm thì vào cửa Khá. Ai thấp hơn mới đi xuống cửa dưới."
- slots: {"board.layout": "flow", "board.title": "Xếp lại thứ tự", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "Từ 8: Giỏi", "at": "Từ tám điểm", "icon": "check", "c": 1}, {"t": "Từ 6.5: Khá", "at": "sáu rưỡi", "icon": "check", "c": 2}, {"t": "Từ 5: Đạt", "at": "rồi năm", "icon": "check", "c": 3}]}
- beats: "Từ tám điểm" → Từ 8: Giỏi; "sáu rưỡi" → Từ 6.5: Khá; "rồi năm" → Từ 5: Đạt

## Scene 9 — Bài tiếp

- type: cta
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy thứ tự quyết định kết quả: hẹp đặt trên, rộng đặt dưới. Thụt lề và lỗi hay gặp khi viết if, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Rẽ nhánh với if"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "nhận chữ Đạt" |
