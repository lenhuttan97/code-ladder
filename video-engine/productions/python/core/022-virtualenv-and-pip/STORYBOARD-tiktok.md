---
format: tiktok
lesson: tracks/python/core/L1-junior/022-virtualenv-and-pip/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.9s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn vừa cài thư viện thành công. Chạy lại chương trình, Python vẫn bảo không có module đó. Cài đi đâu rồi?"
- slots: {"hook.text": "Cài rồi mà vẫn báo thiếu?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Môi trường ảo

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Môi trường ảo là một thư mục có Python và chỗ cài package riêng. Mỗi dự án một thư mục, thường tên là .venv."
- slots: {"board.layout": "flow", "board.title": "Môi trường ảo", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "thư mục riêng", "at": "là một thư mục", "icon": "file", "c": 1}, {"t": "Python và package", "at": "chỗ cài package riêng", "icon": "plug", "c": 2}]}
- beats: "là một thư mục" → thư mục riêng; "chỗ cài package riêng" → Python và package

## Scene 4 — Chuyện đã xảy ra

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn cài package khi đang kích hoạt .venv. Mở terminal mới, gõ chạy luôn, Python báo Module Not Found Error. Gói vẫn nằm trong .venv."
- slots: {"board.layout": "chat", "board.title": "Chuyện đã xảy ra", "board.kicker": "DẤU HIỆU", "board.items": [{"t": "pip install (trong .venv)", "at": "Bạn cài package", "who": "you"}, {"t": "terminal mới: python3 app.py", "at": "Mở terminal mới", "who": "you"}, {"t": "ModuleNotFoundError", "at": "Python báo", "who": "ai", "mark": "err"}]}
- beats: "Bạn cài package" → pip install (trong .venv); "Mở terminal mới" → terminal mới: python3 app.py; "Python báo" → ModuleNotFoundError
- sound: sfx__ui__error-buzz__v1 @ "Module Not Found"

## Scene 5 — Đang chạy Python nào

- type: code
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đoạn này so hai thư mục để biết đang đứng trong môi trường ảo không. Chạy ở terminal mới, nó in False. Tức là đang dùng Python của máy."
- slots: {"code.file": "tracks/python/core/L1-junior/022-virtualenv-and-pip/code/where_am_i.py", "code.highlight": "1-4", "code.lang": "python", "code.output": "Trong môi trường ảo: False"}

## Scene 6 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hoá ra đang chạy nhầm Python!"
- slots: {"react.pose": "surprised", "react.caption": "Chạy *nhầm* Python mất rồi!"}

## Scene 7 — Kích hoạt lại

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Kích hoạt chỉ có hiệu lực trong đúng cửa sổ terminal đó. Terminal mới thì kích hoạt lại rồi hãy chạy. Muốn thoát thì gõ deactivate."
- slots: {"board.layout": "flow", "board.title": "Kích hoạt lại", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "chỉ cửa sổ đó", "at": "chỉ có hiệu lực", "icon": "warning", "c": "warn"}, {"t": "kích hoạt lại", "at": "kích hoạt lại", "icon": "check", "c": "ok"}]}
- beats: "chỉ có hiệu lực" → chỉ cửa sổ đó; "kích hoạt lại" → kích hoạt lại

## Scene 8 — Thử đoán

- type: board
- duration: 10.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. Không kích hoạt, bạn gọi thẳng .venv/bin/python để chạy đoạn kiểm tra đó. In True hay False?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": ".venv/bin/python where_am_i.py", "at": "gọi thẳng", "icon": "gear", "c": 1}, {"t": "True hay False?", "at": "In True hay False", "icon": "question", "c": 6}]}
- beats: "gọi thẳng" → .venv/bin/python where_am_i.py; "In True hay False" → True hay False?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "In True. Gọi đúng Python nằm trong .venv thì không cần kích hoạt, package ở đó vẫn thấy. Kích hoạt chỉ để gõ cho gọn."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "True", "s": "không cần kích hoạt", "at": "In True", "c": "ok"}]}
- beats: "In True" → True
- sound: sfx__ui__ding-success__v1 @ "In True"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy báo thiếu module thì xem đang chạy Python nào. Tạo môi trường ảo và requirements, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Quản lý dự án Python bằng uv"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 4 | sfx__ui__error-buzz__v1 | "Module Not Found" |
| 9 | sfx__ui__ding-success__v1 | "In True" |
