---
format: tiktok
lesson: tracks/python/core/L1-junior/019-file-io/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.9s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Danh sách đi chợ có sữa và bánh. Bạn ghi cả hai vào file, mở ra chỉ còn mỗi bánh. Sữa đâu?"
- slots: {"hook.text": "Ghi hai món, còn một?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Ghi ra file

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Biến mất khi chương trình tắt, nên muốn giữ dữ liệu thì ghi ra file. Lệnh open mở file, còn write ghi chuỗi vào đó."
- slots: {"board.layout": "flow", "board.title": "Ghi ra file", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "open: mở file", "at": "Lệnh open mở file", "icon": "file", "c": 1}, {"t": "write: ghi chuỗi", "at": "write ghi chuỗi", "icon": "pencil", "c": 6}]}
- beats: "Lệnh open mở file" → open: mở file; "write ghi chuỗi" → write: ghi chuỗi

## Scene 4 — Đoạn code

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vòng lặp đi qua sữa rồi bánh. Mỗi vòng mở file shopping bằng chế độ w rồi ghi một món. Cuối cùng đọc lại cả file."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "for item in [\"sữa\", \"bánh\"]", "at": "đi qua sữa rồi bánh", "who": "you"}, {"t": "open(..., \"w\") trong vòng", "at": "mở file shopping", "who": "you"}]}
- beats: "đi qua sữa rồi bánh" → for item in ["sữa", "bánh"]; "mở file shopping" → open(..., "w") trong vòng

## Scene 5 — Máy trả lời

- type: code
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chỉ còn bánh. Mỗi lần mở bằng w là file bị xoá sạch, nên lần mở thứ hai cuốn mất sữa. Chương trình không báo gì."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/wrong_mode_w.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "bánh"}
- sound: sfx__ui__error-buzz__v1 @ "xoá sạch"

## Scene 6 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chế độ w quét sạch bách!"
- slots: {"react.pose": "surprised", "react.caption": "Chữ w *quét sạch* file!"}

## Scene 7 — Ghi thêm

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn giữ cái cũ thì mở bằng a, viết tắt của ghi thêm vào cuối. Hoặc mở w một lần rồi đặt vòng lặp bên trong."
- slots: {"board.layout": "versus", "board.title": "Ghi thêm", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "\"w\"", "at": "Muốn giữ cái cũ", "icon": "warning", "c": "warn", "l": ["mở lại là mất"]}, {"t": "\"a\"", "at": "mở bằng a", "icon": "check", "c": "ok", "l": ["ghi tiếp vào cuối"]}]}
- beats: "Muốn giữ cái cũ" → "w"; "mở bằng a" → "a"

## Scene 8 — Thử đoán

- type: board
- duration: 11.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. File đang có sẵn chữ sữa. Bạn mở nó bằng w, không ghi gì, rồi đóng lại. Trong file còn gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "file có: sữa", "at": "có sẵn chữ sữa", "icon": "file", "c": 1}, {"t": "mở \"w\", không ghi", "at": "mở nó bằng w", "icon": "question", "c": 6}]}
- beats: "có sẵn chữ sữa" → file có: sữa; "mở nó bằng w" → mở "w", không ghi

## Scene 9 — Đáp án thử

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trống trơn. Việc xoá xảy ra ngay lúc mở bằng w, không đợi tới khi bạn gọi write. Mở nhầm một lần là mất."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Trống", "s": "xoá ngay khi mở", "at": "Trống trơn", "c": "ok"}]}
- beats: "Trống trơn" → Trống
- sound: sfx__ui__ding-success__v1 @ "Trống trơn"

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy muốn giữ dữ liệu cũ thì đừng mở bằng w. Cách đọc file và ghép đường dẫn, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "CSV và JSON"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "xoá sạch" |
| 9 | sfx__ui__ding-success__v1 | "Trống trơn" |
