---
format: tiktok
lesson: tracks/llm/core/L0-beginner/012-project-ai-study-buddy/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.5s
- transition_in: cut
- layout: câu hỏi lớn trong x 120–888
- camera: drift
- voiceover: "Học với AI thấy hiểu hết, mà sao tắt máy là quên?"
- slots: {"hook.text": "Học với AI: hiểu hết, sao vẫn quên?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Cái bẫy

- type: board
- duration: 9.4s
- transition_in: xfade
- layout: versus, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Đọc một lời giải thích trôi chảy, bạn rất dễ thấy mình đã hiểu. Tắt máy đi, lại không nói lại được. Cảm giác hiểu lúc đó đến từ câu chữ của AI, chưa phải từ đầu bạn."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đang đọc", "icon": "eye", "l": ["Câu chữ trôi chảy", "Thấy hiểu hết"], "c": 1, "at": "Đọc một lời giải thích"}, {"t": "Tắt máy", "icon": "brain", "l": ["Không nói lại được"], "c": "err", "at": "Tắt máy đi"}], "board.kicker": "CÁI BẪY"}
- beats: "Đọc một lời giải thích" → hiện Đang đọc; "Tắt máy đi" → hiện Tắt máy
- sound: sfx__ui__error-buzz__v1 @ "không nói lại được"

## Scene 4 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: mascot giữa, câu chữ dưới
- camera: drift
- voiceover: "Cảm giác hiểu là của màn hình!"
- slots: {"react.pose": "oops", "react.caption": "Hiểu là của *màn hình*!"}

## Scene 5 — Đóng sách rồi kể lại

- type: analogy
- duration: 7.6s
- transition_in: xfade
- layout: nhãn trên, hình dưới, x 120–960; hình được chạm 960 vì không phải chữ cần đọc
- camera: drift
- voiceover: "Muốn nhớ thật thì phải giống như đóng sách rồi kể lại. Lúc kể, bạn phải tự nhớ, tự giải thích. Phần đó thì AI không làm thay bạn được."
- slots: {"analogy.illustration": ["illus__object__closed-book__v1"], "analogy.label": "Đóng sách rồi kể lại", "analogy.kicker": "Giống như"}

## Scene 6 — Đổi vai

- type: board
- duration: 7.2s
- transition_in: xfade
- layout: versus, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Vì vậy, hãy đổi vai. AI là người hỏi và người nghe. Còn bạn mới là người nhớ lại, trả lời, và giải thích bằng lời của mình."
- slots: {"board.layout": "versus", "board.items": [{"t": "AI", "icon": "robot", "l": ["Hỏi", "Lắng nghe"], "c": 2, "at": "AI là người hỏi"}, {"t": "Bạn", "icon": "person", "l": ["Nhớ lại", "Giải thích"], "c": 1, "at": "Còn bạn"}], "board.kicker": "ĐỔI VAI"}
- beats: "AI là người hỏi" → hiện AI; "Còn bạn" → hiện Bạn

## Scene 7 — Để AI hỏi mình

- type: board
- duration: 7.4s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Bạn nhắn thế này: hỏi tôi bốn câu, từng câu một, và chờ tôi trả lời. Nếu tôi sai, chỉ gợi ý một câu, đừng đưa đáp án ngay."
- slots: {"board.layout": "chat", "board.items": [{"t": "Hỏi tôi 4 câu về phần này, từng câu một, và chờ tôi trả lời. Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay.", "who": "you", "mark": "ok", "at": "hỏi tôi bốn câu"}], "board.kicker": "CÂU LỆNH MỘT"}
- beats: "hỏi tôi bốn câu" → hiện Hỏi tôi 4 câu về phần này, từn

## Scene 8 — Dạy lại cho AI

- type: board
- duration: 6.9s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Rồi đổi lại, bạn làm thầy: đóng vai học sinh lớp bốn, nghe tôi giảng, hỏi lại chỗ khó hiểu. Đừng khen, và đừng giảng thay tôi."
- slots: {"board.layout": "chat", "board.items": [{"t": "Đóng vai học sinh lớp 4. Tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu. Đừng khen, đừng giảng thay tôi.", "who": "you", "mark": "ok", "at": "đóng vai học sinh"}], "board.kicker": "CÂU LỆNH HAI"}
- beats: "đóng vai học sinh" → hiện Đóng vai học sinh lớp 4. Tôi s

## Scene 9 — Chặng quyết định

- type: board
- duration: 7.2s
- transition_in: xfade
- layout: flow, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Cuối cùng, dành mười phút đóng chatbot lại, và viết ra những gì bạn nhớ. Chỗ nào không viết được, đó là chỗ còn hổng để học tiếp."
- slots: {"board.layout": "flow", "board.items": [{"t": "Đóng chatbot", "icon": "lock", "at": "đóng chatbot"}, {"t": "Viết từ trí nhớ", "icon": "pencil", "at": "viết ra những gì"}, {"t": "Trống là còn hổng", "icon": "search", "c": "warn", "at": "Chỗ nào không viết được"}], "board.kicker": "CHẶNG QUYẾT ĐỊNH"}
- beats: "đóng chatbot" → hiện Đóng chatbot; "viết ra những gì" → hiện Viết từ trí nhớ; "Chỗ nào không viết được" → hiện Trống là còn hổng

## Scene 10 — Chốt

- type: cta
- duration: 7.8s
- transition_in: xfade
- layout: thẻ bài kế tiếp, tên bài tối đa 2 dòng
- camera: drift
- voiceover: "Vậy học với AI mà quên là vì AI làm hết phần khó. Hãy để nó hỏi, còn bạn trả lời. Bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Học cùng chatbot"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__closed-book__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 3 | sfx__ui__error-buzz__v1 | "không nói lại được" |
