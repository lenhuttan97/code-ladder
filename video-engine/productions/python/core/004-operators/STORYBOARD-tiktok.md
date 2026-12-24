---
format: tiktok
lesson: tracks/python/core/L0-beginner/004-operators/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.5s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bảy chia hai ra ba chấm năm, hay ra ba? Python có cả hai dấu chia."
- slots: {"hook.text": "7 / 2 hay 7 // 2?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Chia bánh cho hai người

- type: board
- duration: 9.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là chia bảy chiếc bánh cho hai người. Mỗi người được ba chiếc nguyên, còn dư một chiếc. Đó là một cách chia rất đời thường. Python cũng chia được theo đúng kiểu này."
- slots: {"board.layout": "flow", "board.title": "Chia bánh cho hai người", "board.kicker": "VÍ DỤ", "board.items": [{"t": "7 chiếc bánh", "at": "chia bảy chiếc bánh", "icon": "data", "c": 1}, {"t": "Mỗi người 3", "at": "Mỗi người được ba", "icon": "people", "c": 1}, {"t": "Dư 1", "at": "còn dư một", "icon": "warning", "c": "warn"}]}
- beats: "chia bảy chiếc bánh" → 7 chiếc bánh; "Mỗi người được ba" → Mỗi người 3; "còn dư một" → Dư 1

## Scene 4 — Hai dấu chia

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python có hai dấu chia. Một gạch chéo cho kết quả thật, bảy chia hai ra ba chấm năm. Hai gạch chéo chỉ lấy phần nguyên, ra ba. Cùng hai con số, chọn dấu nào thì ra kết quả đó."
- slots: {"board.layout": "versus", "board.title": "Hai dấu chia", "board.kicker": "KHÁC NHAU", "board.items": [{"t": "/", "at": "Một gạch chéo", "icon": "pencil", "c": 2, "l": ["Chia ra số thập phân", "7 / 2 = 3.5"]}, {"t": "//", "at": "Hai gạch chéo", "icon": "pencil", "c": 3, "l": ["Lấy phần nguyên", "7 // 2 = 3"]}]}
- beats: "Một gạch chéo" → /; "Hai gạch chéo" → //

## Scene 5 — Phần dư ở đâu

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Còn chiếc bánh dư thì có dấu phần trăm lo. Nó lấy phần dư của phép chia, bảy phần trăm hai ra một. Không liên quan gì tới phần trăm ở cửa hàng. Vì bảy bằng hai nhân ba, cộng một."
- slots: {"board.layout": "flow", "board.title": "Phần dư ở đâu", "board.kicker": "THÊM MỘT DẤU", "board.items": [{"t": "Dấu %", "at": "dấu phần trăm", "icon": "search"}, {"t": "Lấy phần dư", "at": "lấy phần dư", "icon": "data"}, {"t": "7 % 2 = 1", "at": "hai ra một", "icon": "check", "c": "ok"}]}
- beats: "dấu phần trăm" → Dấu %; "lấy phần dư" → Lấy phần dư; "hai ra một" → 7 % 2 = 1

## Scene 6 — Dấu chia luôn ra float

- type: board
- duration: 7.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một chỗ hay bất ngờ: bốn chia hai bằng một gạch chéo không ra hai, mà ra hai chấm không. Dấu chia này lúc nào cũng cho số thập phân."
- slots: {"board.layout": "big", "board.title": "Dấu chia luôn ra float", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "2.0", "s": "4 / 2, luôn là số thập phân", "at": "ra hai chấm không", "c": "warn"}]}
- beats: "ra hai chấm không" → 2.0

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chia hết rồi mà vẫn có đuôi!"
- slots: {"react.pose": "surprised", "react.caption": "Chia hết vẫn có *đuôi*!"}

## Scene 8 — Một dấu bằng hay hai

- type: board
- duration: 9.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Còn một cặp dễ lẫn. Một dấu bằng là đặt giá trị vào tên. Hai dấu bằng liền nhau là hỏi xem hai bên có bằng nhau không. Nhầm hai dấu này là máy hiểu sai ý bạn."
- slots: {"board.layout": "versus", "board.title": "Một dấu bằng hay hai", "board.kicker": "ĐỪNG NHẦM", "board.items": [{"t": "=", "at": "Một dấu bằng", "icon": "pencil", "c": 6, "l": ["Đặt vào tên"]}, {"t": "==", "at": "Hai dấu bằng", "icon": "question", "c": 2, "l": ["Hỏi có bằng không", "trả lời đúng hoặc sai"]}]}
- beats: "Một dấu bằng" → =; "Hai dấu bằng" → ==

## Scene 9 — Bài tiếp

- type: cta
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy một gạch chia ra số thập phân, hai gạch lấy phần nguyên. So sánh và ghép điều kiện, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Toán tử"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
