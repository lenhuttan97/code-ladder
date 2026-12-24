---
format: tiktok
lesson: tracks/python/core/L0-beginner/001-install-and-run/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.1s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python có phải được đặt tên theo con rắn không?"
- slots: {"hook.text": "Python là tên con rắn?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Logo dễ gây nhầm

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Nghe tên là nhiều người nghĩ tới rắn. Nhưng trong máy tính, Python là một ngôn ngữ lập trình, tức là cách viết lệnh để máy làm theo."
- slots: {"board.layout": "versus", "board.title": "Python là gì?", "board.kicker": "DỄ NHẦM", "board.items": [{"t": "Con rắn?", "at": "tới rắn", "icon": "question", "c": 5, "l": ["Nghe tên", "dễ nghĩ tới rắn"]}, {"t": "Ngôn ngữ", "at": "ngôn ngữ lập trình", "icon": "file", "c": 1, "l": ["Cách viết lệnh", "cho máy làm theo"]}]}
- beats: "tới rắn" → Con rắn?; "ngôn ngữ lập trình" → Ngôn ngữ

## Scene 4 — Công thức và đầu bếp

- type: board
- duration: 9.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là bạn viết công thức nấu ăn ra giấy, rồi đầu bếp đọc và làm theo. Tờ giấy là file chứa code của bạn. Đầu bếp là trình thông dịch, chương trình chạy code."
- slots: {"board.layout": "flow", "board.title": "Giống như một bếp ăn", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Công thức", "s": "bạn viết ra", "at": "công thức nấu ăn", "icon": "file"}, {"t": "Đầu bếp", "s": "trình thông dịch", "at": "rồi đầu bếp", "icon": "person"}, {"t": "Món ăn", "s": "kết quả", "at": "làm theo", "icon": "check", "c": "ok"}]}
- beats: "công thức nấu ăn" → Công thức; "rồi đầu bếp" → Đầu bếp; "làm theo" → Món ăn

## Scene 5 — Python là gì

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python được gọi là ngôn ngữ bậc cao, nghĩa là gần với cách người nói. Nó đa mục đích, làm được nhiều loại việc, và khá dễ đọc."
- slots: {"board.layout": "cards", "board.title": "Ngôn ngữ kiểu gì?", "board.kicker": "TÓM GỌN", "board.items": [{"t": "Bậc cao", "s": "gần cách người nói", "at": "bậc cao", "icon": "person"}, {"t": "Đa mục đích", "s": "nhiều loại việc", "at": "đa mục đích", "icon": "globe"}, {"t": "Dễ đọc", "s": "nhìn là đoán được", "at": "dễ đọc", "icon": "eye"}]}
- beats: "bậc cao" → Bậc cao; "đa mục đích" → Đa mục đích; "dễ đọc" → Dễ đọc

## Scene 6 — Người viết ra nó

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Người viết ra Python là Guido van Rossum. Cuối năm một nghìn chín trăm tám mươi chín, ở Hà Lan, ông tranh thủ kỳ nghỉ Giáng sinh để bắt đầu, vì cần một cách làm việc đỡ dài dòng hơn."
- slots: {"board.layout": "flow", "board.title": "Ai viết ra Python?", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "Guido van Rossum", "s": "người viết Python", "at": "Guido van Rossum", "icon": "person"}, {"t": "Hà Lan, 1989", "at": "ở Hà Lan", "icon": "calendar"}, {"t": "Kỳ nghỉ Giáng sinh", "s": "bắt đầu viết", "at": "kỳ nghỉ Giáng sinh", "icon": "bulb"}]}
- beats: "Guido van Rossum" → Guido van Rossum; "ở Hà Lan" → Hà Lan, 1989; "kỳ nghỉ Giáng sinh" → Kỳ nghỉ Giáng sinh

## Scene 7 — Cái tên từ đâu

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Còn cái tên? Ông không lấy từ con vật nào, mà lấy từ một nhóm hài tên là Monty Python. Chẳng liên quan gì đến rắn."
- slots: {"board.layout": "cards", "board.title": "Tên lấy từ đâu?", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "Con rắn?", "s": "không phải", "at": "con vật nào", "icon": "cross", "c": "err"}, {"t": "Monty Python", "s": "nhóm hài", "at": "Monty Python", "icon": "people", "c": "ok"}]}
- beats: "con vật nào" → Con rắn?; "Monty Python" → Monty Python

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hoá ra là tên một nhóm hài!"
- slots: {"react.pose": "surprised", "react.caption": "Tên một *nhóm hài*!"}

## Scene 9 — Vì sao chọn tên đó

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Theo trang hỏi đáp chính thức, ông muốn một cái tên ngắn, dễ nhớ, và hơi bí ẩn. Tên của nhóm hài đó hợp cả ba điều ông cần."
- slots: {"board.layout": "cards", "board.title": "Ông muốn gì ở cái tên?", "board.kicker": "LÝ DO", "board.items": [{"t": "Ngắn", "at": "tên ngắn", "icon": "check", "c": "ok"}, {"t": "Dễ nhớ", "at": "dễ nhớ", "icon": "brain", "c": "ok"}, {"t": "Hơi bí ẩn", "at": "bí ẩn", "icon": "eye", "c": "ok"}], "board.note": "Nguồn: docs.python.org, FAQ"}
- beats: "tên ngắn" → Ngắn; "dễ nhớ" → Dễ nhớ; "bí ẩn" → Hơi bí ẩn

## Scene 10 — Chốt

- type: cta
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy Python không đặt theo con rắn, mà theo một nhóm hài. Muốn biết cài và chạy ra sao, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Python là gì và cài thế nào"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
