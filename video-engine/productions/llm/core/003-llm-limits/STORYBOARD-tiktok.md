---
format: tiktok
lesson: tracks/llm/core/L0-beginner/003-llm-limits/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: vì sao AI bịa mà giọng vẫn chắc -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 4.22s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: AI kể tên một cuốn sách không hề có, mà giọng vẫn chắc nịch!
- slots: {"hook.text": "Sách không có thật, sao AI kể như thật?"}

## Scene 2 — Intro

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Nhờ AI tìm sách

- type: board
- duration: 8.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Ví dụ, bạn nhờ nó giới thiệu một cuốn sách nuôi mèo. Nó đưa đủ tên sách, tên tác giả, cả số trang. Bạn đi tìm thì không có cuốn nào như vậy.
- slots: {"board.layout": "chat", "board.items": [{"t": "Giới thiệu mình một cuốn sách nuôi mèo với!", "at": "giới thiệu", "who": "you"}, {"t": "Có ngay! Tên sách, tác giả, số trang đây…", "at": "đưa đủ tên sách", "who": "ai", "mark": "err"}], "board.title": "Nhờ AI tìm sách", "board.kicker": "VÍ DỤ"}
- beats: "giới thiệu" → Giới thiệu mình một cuốn sách nuôi mèo với!; "đưa đủ tên sách" → Có ngay! Tên sách, tác giả, số trang đây…

## Scene 4 — Thiếu mất một bước

- type: board
- duration: 9.42s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Chuyện này gọi là hallucination, tức là bịa mà nghe như thật. AI viết bằng cách chọn mẩu chữ hợp với câu đang viết. Không có bước nào hỏi: điều này có thật không?
- slots: {"board.layout": "flow", "board.items": [{"t": "Câu đang viết", "icon": "eye"}, {"t": "Chọn chữ hợp", "at": "chọn mẩu chữ", "icon": "target", "s": "nghe xuôi tai là được"}, {"t": "Có thật không?", "at": "Không có bước nào", "icon": "question", "c": "err", "s": "không có bước này"}], "board.title": "Thiếu mất một bước", "board.kicker": "VÌ SAO"}
- beats: "chọn mẩu chữ" → Chọn chữ hợp; "Không có bước nào" → Có thật không?
- sound: sfx__ui__error-buzz__v1 @ "Không có bước nào"

## Scene 5 — Ghép theo khuôn quen

- type: board
- duration: 8.14s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Thiếu thông tin thì nó vẫn phải chọn một chữ. Mà tên tác giả, tên tạp chí, số trang đều có khuôn quen. Nó ghép theo khuôn, nên nhìn y như thật.
- slots: {"board.layout": "cards", "board.items": [{"t": "Tên tác giả", "at": "tên tác giả", "icon": "person"}, {"t": "Tên tạp chí", "at": "tên tạp chí", "icon": "book"}, {"t": "Số trang", "at": "số trang", "icon": "file"}], "board.title": "Ghép theo khuôn quen", "board.kicker": "CÁI KHUÔN"}
- beats: "tên tác giả" → Tên tác giả; "tên tạp chí" → Tên tạp chí; "số trang" → Số trang

## Scene 6 — Analogy

- type: analogy
- duration: 6.56s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Đã sai một chữ, chữ sau lại dựa vào chỗ sai đó. Giống như quả cầu tuyết lăn xuống dốc, càng lăn càng to.
- slots: {"analogy.illustration": ["illus__object__snowball__v1"], "analogy.label": "Sai nhỏ lăn thành sai to", "analogy.kicker": "Giống như là"}

## Scene 7 — Hỏi lại cho chắc?

- type: board
- duration: 8.38s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Vậy hỏi lại lần nữa cho chắc nhé? Không ăn thua đâu. Nó chỉ chạy lại đúng vòng đó, vẫn thiếu thông tin như cũ. Câu mới khác đi, chứ chưa chắc đúng hơn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "Vậy hỏi lại", "icon": "repeat", "c": "err", "l": ["Hỏi lại là nó tự sửa"]}, {"t": "Thực ra", "at": "chạy lại đúng vòng", "icon": "warning", "c": "warn", "l": ["Vẫn thiếu thông tin", "Khác đi, chưa chắc đúng"]}], "board.title": "Hỏi lại cho chắc?", "board.kicker": "CÚ LẬT"}
- beats: "Vậy hỏi lại" → Hay nghĩ; "chạy lại đúng vòng" → Thực ra

## Scene 8 — React

- type: react
- duration: 2.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Ơ, vậy phải làm sao?
- slots: {"react.pose": "shrug", "react.caption": "Vậy *làm sao* đây?"}

## Scene 9 — Ba việc nên làm

- type: board
- duration: 8.48s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Làm ba việc này nhé. Dặn nó: không đủ thông tin thì cứ nói không biết. Đưa tài liệu thật cho nó đọc. Rồi tự tra lại tên riêng, con số, trích dẫn.
- slots: {"board.layout": "rows", "board.items": [{"t": "Cho phép nó nói “không biết”", "at": "Dặn nó", "icon": "chat"}, {"t": "Đưa tài liệu thật", "at": "Đưa tài liệu", "icon": "file"}, {"t": "Tự tra tên, số, trích dẫn", "at": "tự tra lại", "icon": "search"}], "board.title": "Ba việc nên làm", "board.kicker": "LÀM THẾ NÀY"}
- beats: "Dặn nó" → Cho phép nó nói “không biết”; "Đưa tài liệu" → Đưa tài liệu thật; "tự tra lại" → Tự tra tên, số, trích dẫn

## Scene 10 — Cta

- type: cta
- duration: 7.96s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: AI còn ba giới hạn khác nữa, mỗi cái có một cách xử lý riêng. Bản đầy đủ có trong mô tả và bình luận nhé.
- slots: {"cta.next_lesson": "Bốn giới hạn của AI"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
