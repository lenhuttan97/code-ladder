---
format: tiktok
lesson: tracks/python/core/L0-beginner/009-loops/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn chạy chương trình, màn hình cứ in số ba mãi, không chịu dừng. Máy hỏng à?"
- slots: {"hook.text": "Sao chạy mãi không dừng?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Chạy quanh sân

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là chạy vòng quanh sân. Mỗi vòng bạn tự hỏi đã đủ chưa. Chưa đủ thì chạy tiếp một vòng nữa, đủ rồi mới đứng lại."
- slots: {"board.layout": "flow", "board.title": "Chạy quanh sân", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Chạy một vòng", "at": "chạy vòng quanh sân", "icon": "repeat"}, {"t": "Hỏi: đủ chưa?", "at": "tự hỏi đã đủ chưa", "icon": "question"}, {"t": "Đủ thì dừng", "at": "đủ rồi mới đứng lại", "icon": "check", "c": "ok"}]}
- beats: "chạy vòng quanh sân" → Chạy một vòng; "tự hỏi đã đủ chưa" → Hỏi: đủ chưa?; "đủ rồi mới đứng lại" → Đủ thì dừng

## Scene 4 — while

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong Python, while nghĩa là trong khi. Máy kiểm điều kiện, đúng thì chạy khối lệnh, xong quay lại kiểm lần nữa, cho tới khi điều kiện sai."
- slots: {"board.layout": "rows", "board.title": "while", "board.kicker": "TRONG PYTHON", "board.items": [{"t": "while: trong khi", "at": "while nghĩa là", "icon": "clock"}, {"t": "Đúng thì chạy khối", "at": "đúng thì chạy", "icon": "check", "c": "ok"}, {"t": "Quay lại kiểm tiếp", "at": "quay lại kiểm", "icon": "repeat"}, {"t": "Sai thì dừng", "at": "điều kiện sai", "icon": "cross", "c": "warn"}]}
- beats: "while nghĩa là" → while: trong khi; "đúng thì chạy" → Đúng thì chạy khối; "quay lại kiểm" → Quay lại kiểm tiếp; "điều kiện sai" → Sai thì dừng

## Scene 5 — Đếm ngược từ ba

- type: board
- duration: 7.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ví dụ đếm ngược: biến count bắt đầu là ba. Còn lớn hơn không thì in count ra, rồi trừ đi một. Màn hình hiện ba, hai, một rồi dừng."
- slots: {"board.layout": "flow", "board.title": "Đếm ngược từ ba", "board.kicker": "VÍ DỤ CODE", "board.items": [{"t": "count = 3", "at": "count bắt đầu là ba", "icon": "pencil", "c": 6}, {"t": "In rồi trừ 1", "at": "rồi trừ đi một", "icon": "repeat", "c": 1}, {"t": "3, 2, 1", "at": "hiện ba, hai, một", "icon": "check", "c": "ok"}]}
- beats: "count bắt đầu là ba" → count = 3; "rồi trừ đi một" → In rồi trừ 1; "hiện ba, hai, một" → 3, 2, 1

## Scene 6 — Đổi số bắt đầu

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giờ đổi count thành năm, giữ nguyên phần còn lại. Máy in mấy số?"
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Đổi số bắt đầu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "count = 5", "at": "đổi count thành năm", "icon": "pencil", "c": 6}, {"t": "In mấy số?", "at": "in mấy số", "icon": "question", "c": 6}]}
- beats: "đổi count thành năm" → count = 5; "in mấy số" → In mấy số?

## Scene 7 — Đáp án năm số

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Năm số, từ năm xuống một. Trừ tới không thì điều kiện sai, nên vòng dừng và số không không được in ra."
- slots: {"board.layout": "big", "board.title": "Đáp án năm số", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "5 4 3 2 1", "s": "tới 0 thì dừng", "at": "từ năm xuống một", "c": "ok"}]}
- beats: "từ năm xuống một" → 5 4 3 2 1

## Scene 8 — Quên trừ đi

- type: board
- duration: 9.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Nếu quên dòng trừ, count đứng nguyên số ba. Điều kiện lớn hơn không lúc nào cũng đúng, nên máy in số ba hoài. Muốn thoát thì nhấn Control C. Đó là vòng lặp vô hạn."
- slots: {"board.layout": "chat", "board.title": "Quên trừ đi", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "Quên dòng trừ 1", "at": "quên dòng trừ", "who": "you", "mark": "err"}, {"t": "3 3 3 3 …", "at": "in số ba hoài", "who": "ai", "mark": "err"}, {"t": "Ctrl-C để dừng", "at": "nhấn Control C", "who": "you", "mark": "ok"}]}
- beats: "quên dòng trừ" → Quên dòng trừ 1; "in số ba hoài" → 3 3 3 3 …; "nhấn Control C" → Ctrl-C để dừng
- sound: sfx__ui__error-buzz__v1 @ "in số ba hoài"

## Scene 9 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Quên một dòng là chạy mãi!"
- slots: {"react.pose": "oops", "react.caption": "Quên một dòng, chạy *mãi*!"}

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy vòng lặp phải có chỗ làm điều kiện thay đổi. Vòng for, range và lệnh thoát sớm, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Vòng lặp"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__error-buzz__v1 | "in số ba hoài" |
