---
format: tiktok
lesson: tracks/python/core/L0-beginner/006-input-and-cast/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.3s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chương trình hỏi tuổi, bạn gõ số hai mươi. Cộng thêm một thì ra mấy?"
- slots: {"hook.text": "20 + 1 = ?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Máy hỏi, bạn trả lời

- type: board
- duration: 8.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lệnh input làm chương trình đứng lại chờ bạn gõ một dòng. Bạn gõ xong, nhấn Enter, máy cầm lấy dòng đó và chạy tiếp. Câu trong ngoặc là lời hỏi hiện lên màn hình."
- slots: {"board.layout": "flow", "board.title": "Máy hỏi, bạn trả lời", "board.kicker": "LÀM QUEN", "board.items": [{"t": "input(\"Tuổi: \")", "at": "Lệnh input", "icon": "chat"}, {"t": "Bạn gõ một dòng", "at": "chờ bạn gõ", "icon": "pencil"}, {"t": "Nhấn Enter", "at": "nhấn Enter", "icon": "key"}, {"t": "Máy chạy tiếp", "at": "chạy tiếp", "icon": "repeat"}]}
- beats: "Lệnh input" → input("Tuổi: "); "chờ bạn gõ" → Bạn gõ một dòng; "nhấn Enter" → Nhấn Enter; "chạy tiếp" → Máy chạy tiếp

## Scene 4 — Quầy lễ tân

- type: board
- duration: 9.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như quầy lễ tân ghi mọi thứ bạn nói vào sổ bằng chữ. Bạn đọc số tuổi, họ cũng viết nó xuống như một đoạn chữ. Con số trên giấy khi đó chỉ là chữ viết."
- slots: {"board.layout": "versus", "board.title": "Quầy lễ tân", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Bạn nói số", "at": "Bạn đọc số tuổi", "icon": "person", "c": 1, "l": ["hai mươi"]}, {"t": "Sổ ghi chữ", "at": "viết nó xuống", "icon": "file", "c": 3, "l": ["\"20\""]}]}
- beats: "Bạn đọc số tuổi" → Bạn nói số; "viết nó xuống" → Sổ ghi chữ

## Scene 5 — Cộng thử

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vì vậy khi lấy tuổi vừa gõ cộng với một, máy không ra hai mươi mốt. Nó báo Type Error, vì một bên là chữ."
- slots: {"board.layout": "chat", "board.title": "Cộng thử", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "age + 1", "at": "lấy tuổi vừa gõ", "who": "you"}, {"t": "TypeError", "at": "Nó báo Type Error", "who": "ai", "mark": "err"}]}
- beats: "lấy tuổi vừa gõ" → age + 1; "Nó báo Type Error" → TypeError
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Gõ số mà máy nhận thành chữ!"
- slots: {"react.pose": "surprised", "react.caption": "Gõ số, máy nhận *chữ*!"}

## Scene 7 — Đổi chữ ra số

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn tính thì đổi chữ ra số trước. Bọc lệnh int ngay quanh input, lúc đó age là số hai mươi thật, cộng một ra hai mươi mốt. Còn tên người thì vốn là chữ, nên để nguyên như cũ, không cần bọc int làm gì cả."
- slots: {"board.layout": "flow", "board.title": "Đổi chữ ra số", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "int(input(...))", "at": "Bọc lệnh int", "icon": "repeat"}, {"t": "age là số 20", "at": "age là số", "icon": "data", "c": 1}, {"t": "Cộng 1: 21", "at": "cộng một ra", "icon": "check", "c": "ok"}]}
- beats: "Bọc lệnh int" → int(input(...)); "age là số" → age là số 20; "cộng một ra" → Cộng 1: 21

## Scene 8 — Quên cả hai

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Còn nếu hỏi hai số, gõ bốn rồi năm mà quên int cả hai? Không lỗi nào cả, máy in bốn mươi lăm vì hai chữ được nối lại."
- slots: {"board.layout": "chat", "board.title": "Quên cả hai", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "4 rồi 5, không int", "at": "gõ bốn rồi năm", "who": "you"}, {"t": "45", "at": "máy in bốn mươi lăm", "who": "ai", "mark": "err"}]}
- beats: "gõ bốn rồi năm" → 4 rồi 5, không int; "máy in bốn mươi lăm" → 45

## Scene 9 — Bài tiếp

- type: cta
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy thứ bạn gõ vào luôn là chữ, muốn tính phải đổi ra số. Số có phần lẻ thì đổi cách nào, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Nhập dữ liệu và ép kiểu"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "Type Error" |
