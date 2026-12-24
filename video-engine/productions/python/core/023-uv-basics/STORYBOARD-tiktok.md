---
format: tiktok
lesson: tracks/python/core/L1-junior/023-uv-basics/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn thêm httpx bằng uv, lệnh chạy êm. Gõ python3 chấm main, Python lại báo không có httpx. Gói đâu rồi?"
- slots: {"hook.text": "Đã thêm mà vẫn báo thiếu?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — uv là gì

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "uv là công cụ quản lý dự án Python. Một lệnh uv add vừa cài package vừa ghi lại vào danh sách của dự án."
- slots: {"board.layout": "flow", "board.title": "uv là gì", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "uv: quản lý dự án", "at": "công cụ quản lý", "icon": "gear", "c": 1}, {"t": "uv add: cài và ghi", "at": "Một lệnh uv add", "icon": "plug", "c": 2}]}
- beats: "công cụ quản lý" → uv: quản lý dự án; "Một lệnh uv add" → uv add: cài và ghi

## Scene 4 — Chuyện đã xảy ra

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong thư mục dự án, bạn gõ uv add httpx. Sau đó chạy bằng python3 main chấm py. Kết quả là Module Not Found Error."
- slots: {"board.layout": "chat", "board.title": "Chuyện đã xảy ra", "board.kicker": "DẤU HIỆU", "board.items": [{"t": "uv add httpx", "at": "bạn gõ uv add", "who": "you"}, {"t": "python3 main.py", "at": "chạy bằng python3", "who": "you"}, {"t": "ModuleNotFoundError", "at": "Kết quả là", "who": "ai", "mark": "err"}]}
- beats: "bạn gõ uv add" → uv add httpx; "chạy bằng python3" → python3 main.py; "Kết quả là" → ModuleNotFoundError
- sound: sfx__ui__error-buzz__v1 @ "Module Not Found"

## Scene 5 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cài một nơi, chạy một nẻo!"
- slots: {"react.pose": "surprised", "react.caption": "Cài *một nơi*, chạy *một nẻo*!"}

## Scene 6 — Vì sao

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "python3 là Python của máy. Còn httpx nằm trong môi trường .venv của dự án, nên Python của máy không nhìn thấy nó. Gói vẫn còn đó, chỉ là chạy sai chỗ."
- slots: {"board.layout": "flow", "board.title": "Vì sao", "board.kicker": "CỐT LÕI", "board.items": [{"t": "python3: của máy", "at": "Python của máy", "icon": "warning", "c": "warn"}, {"t": "httpx: trong .venv", "at": "nằm trong môi trường", "icon": "file", "c": 1}]}
- beats: "Python của máy" → python3: của máy; "nằm trong môi trường" → httpx: trong .venv

## Scene 7 — Dùng uv run

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy bằng uv run main chấm py. uv tự chọn đúng môi trường của dự án, bạn không cần kích hoạt gì. Đây là lệnh thay cho python3."
- slots: {"board.layout": "versus", "board.title": "Dùng uv run", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "python3 main.py", "at": "Chạy bằng uv run", "icon": "cross", "c": "warn", "l": ["Python của máy"]}, {"t": "uv run main.py", "at": "uv tự chọn", "icon": "check", "c": "ok", "l": ["Python của dự án"]}]}
- beats: "Chạy bằng uv run" → python3 main.py; "uv tự chọn" → uv run main.py

## Scene 8 — Thử đoán

- type: board
- duration: 11.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. Bạn lỡ xoá cả thư mục .venv của dự án, rồi gõ uv run main chấm py. Chạy được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "xoá .venv", "at": "lỡ xoá cả thư mục", "icon": "trash", "c": 1}, {"t": "uv run main.py", "at": "rồi gõ uv run", "icon": "gear", "c": 6}, {"t": "Chạy được không?", "at": "Chạy được không", "icon": "question", "c": 6}]}
- beats: "lỡ xoá cả thư mục" → xoá .venv; "rồi gõ uv run" → uv run main.py; "Chạy được không" → Chạy được không?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Được. uv tạo lại .venv theo file khoá rồi mới chạy, code của bạn không mất gì. Bạn cũng không phải uv add lại từng gói."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Được", "s": "uv tạo lại .venv", "at": "Được", "c": "ok"}]}
- beats: "Được" → Được
- sound: sfx__ui__ding-success__v1 @ "Được"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy đã dùng uv thì chạy bằng uv run. Cách tạo dự án và file uv.lock, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Mini-project: báo cáo chi tiêu theo tháng"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 4 | sfx__ui__error-buzz__v1 | "Module Not Found" |
| 9 | sfx__ui__ding-success__v1 | "Được" |
