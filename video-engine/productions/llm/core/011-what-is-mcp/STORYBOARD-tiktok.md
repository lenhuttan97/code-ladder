---
format: tiktok
lesson: tracks/llm/core/L0-beginner/011-what-is-mcp/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.1s
- transition_in: cut
- layout: câu hỏi lớn trong x 120–888
- camera: drift
- voiceover: "MCP là gì, mà ai làm AI cũng nhắc tới?"
- slots: {"hook.text": "MCP là gì mà ai cũng nhắc?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Vấn đề 12 bộ nối

- type: board
- duration: 7.8s
- transition_in: xfade
- layout: big, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Có ba ứng dụng AI, và bốn dịch vụ: lịch, email, kho file, bảng tính. Nếu mỗi cặp tự nối theo một kiểu riêng, thì cần tới mười hai bộ nối."
- slots: {"board.layout": "big", "board.items": [{"t": "3 × 4", "s": "ứng dụng AI × dịch vụ: lịch, email, file, bảng tính", "c": 1, "at": "ba ứng dụng AI"}, {"t": "12", "s": "bộ nối, nếu mỗi cặp một kiểu", "c": "warn", "at": "mười hai bộ nối"}], "board.kicker": "VẤN ĐỀ"}
- beats: "ba ứng dụng AI" → hiện 3 × 4; "mười hai bộ nối" → hiện 12

## Scene 4 — Ổ cắm điện

- type: analogy
- duration: 7.2s
- transition_in: xfade
- layout: nhãn trên, hình dưới, x 120–960; hình được chạm 960 vì không phải chữ cần đọc
- camera: drift
- voiceover: "Giờ nghĩ tới cái ổ cắm điện. Hãng quạt không cần biết nhà bạn dùng điện của ai, vì hai bên đã thống nhất hình dạng ổ cắm."
- slots: {"analogy.illustration": ["illus__object__power-socket__v1"], "analogy.label": "Chung một hình dạng ổ cắm", "analogy.kicker": "Giống như"}

## Scene 5 — MCP: 7 phần

- type: board
- duration: 7.8s
- transition_in: xfade
- layout: big, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "MCP là một thoả thuận chung như vậy, để nối ứng dụng AI với dữ liệu và công cụ. Mỗi bên làm phần của mình một lần, chỉ còn bảy phần."
- slots: {"board.layout": "big", "board.items": [{"t": "3 + 4", "s": "mỗi bên làm phần của mình một lần", "c": 1, "at": "một lần"}, {"t": "7", "s": "phần, thay vì 12", "c": "ok", "at": "bảy phần"}], "board.kicker": "CÁCH GIẢI"}
- beats: "một lần" → hiện 3 + 4; "bảy phần" → hiện 7
- sound: sfx__ui__ding-success__v1 @ "bảy phần"

## Scene 6 — Ba bên

- type: board
- duration: 8.3s
- transition_in: xfade
- layout: flow, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Một kết nối có ba bên. Ứng dụng AI là nơi bạn trò chuyện. MCP server là chương trình đứng giữa. Dịch vụ thật là nơi giữ lịch, email, và file của bạn."
- slots: {"board.layout": "flow", "board.items": [{"t": "Ứng dụng AI", "s": "nơi bạn trò chuyện", "icon": "chat", "at": "Ứng dụng AI"}, {"t": "MCP server", "s": "chương trình đứng giữa", "icon": "plug", "at": "MCP server"}, {"t": "Dịch vụ thật", "s": "lịch, email, file", "icon": "calendar", "at": "Dịch vụ thật"}], "board.title": "Ba bên trong một kết nối"}
- beats: "Ứng dụng AI" → hiện Ứng dụng AI; "MCP server" → hiện MCP server; "Dịch vụ thật" → hiện Dịch vụ thật

## Scene 7 — Cú lật: chuẩn khác an toàn

- type: board
- duration: 7.4s
- transition_in: xfade
- layout: versus, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Nhưng có chuẩn không có nghĩa là an toàn. Chuẩn chỉ giúp hai bên hiểu nhau. Nó không nói ai viết ra server, hay server đó có tốt không."
- slots: {"board.layout": "versus", "board.items": [{"t": "Chuẩn nói", "icon": "plug", "l": ["Hai bên hiểu nhau"], "c": "ok", "at": "hai bên hiểu nhau"}, {"t": "Chuẩn không nói", "icon": "warning", "l": ["Ai viết server đó", "Server có tốt không"], "c": "err", "at": "ai viết ra server"}], "board.kicker": "CÁI BẪY"}
- beats: "hai bên hiểu nhau" → hiện Chuẩn nói; "ai viết ra server" → hiện Chuẩn không nói
- sound: sfx__ui__error-buzz__v1 @ "không có nghĩa là an toàn"

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: mascot giữa, câu chữ dưới
- camera: drift
- voiceover: "Cắm vừa chưa chắc đã an toàn!"
- slots: {"react.pose": "shrug", "react.caption": "Cắm vừa, *chưa chắc* an toàn!"}

## Scene 9 — Bốn câu hỏi

- type: board
- duration: 8.5s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Nên trước khi bật một kết nối, bạn dành một phút hỏi bốn câu. Ai viết server này? Xin quyền gì? Dữ liệu đi đâu? Và có đọc nội dung của người lạ không?"
- slots: {"board.layout": "rows", "board.items": [{"t": "Ai viết?", "icon": "person", "at": "Ai viết"}, {"t": "Xin quyền gì?", "icon": "key", "at": "Xin quyền gì"}, {"t": "Dữ liệu đi đâu?", "icon": "globe", "at": "Dữ liệu đi đâu"}, {"t": "Có đọc nội dung người lạ?", "icon": "mail", "at": "đọc nội dung của người lạ"}], "board.title": "Bốn câu trước khi bật"}
- beats: "Ai viết" → hiện Ai viết?; "Xin quyền gì" → hiện Xin quyền gì?; "Dữ liệu đi đâu" → hiện Dữ liệu đi đâu?; "đọc nội dung của người lạ" → hiện Có đọc nội dung người lạ?

## Scene 10 — Chốt

- type: cta
- duration: 8.3s
- transition_in: xfade
- layout: thẻ bài kế tiếp, tên bài tối đa 2 dòng
- camera: drift
- voiceover: "Vậy MCP là ổ cắm chung giữa AI và dữ liệu của bạn. Còn cắm cái gì vào, bạn vẫn phải xem kỹ. Bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Học cùng chatbot"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__power-socket__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "bảy phần" |
| 7 | sfx__ui__error-buzz__v1 | "không có nghĩa là an toàn" |
