---
format: tiktok
lesson: tracks/llm/core/L0-beginner/010-what-is-ai-agent/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.18s
- transition_in: cut
- layout: câu hỏi lớn trong x 120–888
- camera: drift
- voiceover: "AI agent khác chatbot ở chỗ nào?"
- slots: {"hook.text": "AI agent khác chatbot chỗ nào?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Chatbot trả lời

- type: board
- duration: 8.04s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Bạn nhờ chatbot tìm quán ăn chay còn chỗ tối nay. Nó gợi ý vài quán, rồi khuyên bạn gọi điện hỏi. Gọi điện, đặt bàn, bạn tự làm hết."
- slots: {"board.layout": "chat", "board.items": [{"t": "Tìm quán ăn chay gần nhà, còn chỗ tối nay.", "who": "you", "at": "tìm quán ăn chay"}, {"t": "Gợi ý vài quán. Bạn gọi điện hỏi chỗ nhé.", "who": "ai", "at": "gợi ý vài quán"}], "board.kicker": "CHATBOT"}
- beats: "tìm quán ăn chay" → Tìm quán ăn chay gần nhà, còn chỗ tối nay.; "gợi ý vài quán" → Gợi ý vài quán. Bạn gọi điện hỏi chỗ nhé.

## Scene 4 — Nhờ người đi tìm quán

- type: analogy
- duration: 6.8s
- transition_in: xfade
- layout: nhãn trên, hình dưới, x 120–960; hình được chạm 960 vì không phải chữ cần đọc
- camera: drift
- voiceover: "Còn agent thì giống như nhờ một người đi tìm giúp. Quán đầu kín chỗ, nó tự chuyển sang quán thứ hai. Nó tự chọn bước tiếp theo."
- slots: {"analogy.illustration": ["illus__object__restaurant-search__v1"], "analogy.label": "Kín chỗ thì tự tìm quán khác", "analogy.kicker": "Giống như"}

## Scene 5 — Vòng nghĩ làm xem

- type: board
- duration: 9.4s
- transition_in: xfade
- layout: flow, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Agent chạy theo một vòng. Nghĩ xem bước tiếp theo là gì. Làm, tức là dùng công cụ, như tìm web, đọc lịch. Xem kết quả thật, rồi lặp lại, cho tới khi xong việc."
- slots: {"board.layout": "flow", "board.items": [{"t": "Nghĩ", "s": "bước tiếp theo là gì?", "icon": "brain", "at": "Nghĩ"}, {"t": "Làm", "s": "gọi một công cụ", "icon": "gear", "at": "Làm"}, {"t": "Xem", "s": "đọc kết quả thật", "icon": "eye", "at": "Xem"}], "board.title": "Vòng lặp của agent", "board.loop": true}
- beats: "Nghĩ" → Nghĩ; "Làm" → Làm; "Xem" → Xem

## Scene 6 — Lỗi thành việc thật

- type: board
- duration: 7.18s
- transition_in: xfade
- layout: versus, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Vì nó tự làm, lỗi cũng thành việc thật. Chatbot viết sai ngày, bạn sửa một chữ. Agent đặt vé sai ngày, bạn mất tiền thật."
- slots: {"board.layout": "versus", "board.items": [{"t": "Chatbot sai ngày", "icon": "chat", "l": ["Bạn sửa một chữ"], "c": 1, "at": "Chatbot viết sai ngày"}, {"t": "Agent sai ngày", "icon": "calendar", "l": ["Vé đã đặt", "Bạn mất tiền"], "c": "err", "at": "Agent đặt vé sai ngày"}], "board.kicker": "VÌ SAO CẨN THẬN"}
- beats: "Chatbot viết sai ngày" → Chatbot sai ngày; "Agent đặt vé sai ngày" → Agent sai ngày
- sound: sfx__ui__error-buzz__v1 @ "mất tiền"

## Scene 7 — Cú lật: đã xong

- type: board
- duration: 8.32s
- transition_in: xfade
- layout: cards, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Có một cái bẫy: agent báo đã gửi thành công. Câu đó cũng là chữ do AI viết ra. Muốn chắc, hãy tự mở hộp thư đã gửi ra xem có thư đó không."
- slots: {"board.layout": "cards", "board.kicker": "CÁI BẪY", "board.title": "Báo xong chưa chắc xong", "board.items": [{"t": "“Đã gửi thành công!”", "s": "chữ do AI viết ra", "icon": "robot", "c": "err", "at": "đã gửi thành công"}, {"t": "Mở hộp thư đã gửi", "s": "có thư đó không?", "icon": "mail", "c": "ok", "at": "hộp thư đã gửi ra"}]}
- beats: "đã gửi thành công" → “Đã gửi thành công!”; "hộp thư đã gửi ra" → Mở hộp thư đã gửi

## Scene 8 — Phản ứng

- type: react
- duration: 2.3s
- transition_in: xfade
- layout: mascot giữa, câu chữ dưới
- camera: drift
- voiceover: "Báo xong chưa chắc đã xong!"
- slots: {"react.pose": "surprised", "react.caption": "Báo xong *chưa chắc* đã xong!"}

## Scene 9 — Bước cần duyệt

- type: board
- duration: 9.24s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Với mỗi việc, hỏi hai câu: có rút lại được không, có đụng tới người khác hay tới tiền không? Tìm web thì cứ để nó làm. Gửi email, trả tiền thì phải duyệt trước."
- slots: {"board.layout": "rows", "board.items": [{"t": "Rút lại được không?", "s": "gửi email, trả tiền: không", "icon": "repeat", "at": "rút lại được không"}, {"t": "Đụng tới người khác, tới tiền?", "icon": "money", "at": "đụng tới người khác"}, {"t": "Duyệt trước khi nó làm", "icon": "check", "c": "ok", "at": "duyệt trước"}], "board.title": "Bước nào cần bạn duyệt?"}
- beats: "rút lại được không" → Rút lại được không?; "đụng tới người khác" → Đụng tới người khác, tới tiền?; "duyệt trước" → Duyệt trước khi nó làm

## Scene 10 — Chốt

- type: cta
- duration: 9.82s
- transition_in: xfade
- layout: thẻ bài kế tiếp, tên bài tối đa 2 dòng
- camera: drift
- voiceover: "Vậy chatbot thì trả lời, còn agent tự chọn bước và tự làm. Nên việc khó rút lại thì bạn duyệt trước. Bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "AI agent là gì?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__restaurant-search__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "mất tiền" |
