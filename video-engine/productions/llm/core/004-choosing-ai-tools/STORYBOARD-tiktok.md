---
format: tiktok
lesson: tracks/llm/core/L0-beginner/004-choosing-ai-tools/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: khi nào bật Suy nghĩ, khi nào bật Tìm web -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 3.94s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Bật chế độ Suy nghĩ lên, AI vẫn không biết giá vàng hôm nay!
- slots: {"hook.text": "Nút “Suy nghĩ” hay nút “Tìm web”?"}

## Scene 2 — Intro

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Nút nào dùng lúc nào?

- type: board
- duration: 7.64s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Ứng dụng AI hay có hai nút này: Suy nghĩ, và Tìm web. Nhiều bạn bấm đại một nút, rồi ngồi chờ rất lâu mà vẫn nhận tin cũ.
- slots: {"board.layout": "cards", "board.items": [{"t": "Suy nghĩ", "at": "Suy nghĩ", "icon": "brain"}, {"t": "Tìm web", "at": "Tìm web", "icon": "globe"}, {"t": "Bấm đại", "at": "bấm đại", "icon": "warning", "c": "warn", "s": "chờ lâu, vẫn nhận tin cũ"}], "board.title": "Nút nào dùng lúc nào?", "board.kicker": "HAI CÁI NÚT"}
- beats: "Suy nghĩ" → Suy nghĩ; "Tìm web" → Tìm web; "bấm đại" → Bấm đại

## Scene 4 — Viết nháp trước khi trả lời

- type: board
- duration: 6.62s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Bật Suy nghĩ, nó viết một phần nháp trước: chia nhỏ bài toán, thử vài hướng, rồi mới trả lời. Vì vậy bạn phải chờ lâu hơn.
- slots: {"board.layout": "flow", "board.items": [{"t": "Chia nhỏ", "at": "chia nhỏ", "icon": "file", "s": "bài toán lớn"}, {"t": "Thử vài hướng", "at": "thử vài hướng", "icon": "repeat", "s": "viết ra nháp"}, {"t": "Trả lời", "at": "mới trả lời", "icon": "chat", "s": "sau khi nháp xong"}], "board.title": "Viết nháp trước khi trả lời", "board.kicker": "NÚT SUY NGHĨ"}
- beats: "chia nhỏ" → Chia nhỏ; "thử vài hướng" → Thử vài hướng; "mới trả lời" → Trả lời

## Scene 5 — Khi nào nên bật?

- type: board
- duration: 8.18s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Nó hợp với việc nhiều bước, nhiều điều kiện, như xếp thời khoá biểu cho năm giáo viên. Còn dịch một đoạn, viết lại một câu, thì cứ để chế độ nhanh.
- slots: {"board.layout": "versus", "board.items": [{"t": "Bật Suy nghĩ", "at": "việc nhiều bước", "icon": "brain", "c": 3, "l": ["Xếp thời khoá biểu", "Việc nhiều điều kiện"]}, {"t": "Để chế độ nhanh", "at": "dịch một đoạn", "icon": "clock", "c": 1, "l": ["Dịch một đoạn", "Viết lại một câu"]}], "board.title": "Khi nào nên bật?", "board.kicker": "NÚT SUY NGHĨ"}
- beats: "việc nhiều bước" → Bật Suy nghĩ; "dịch một đoạn" → Để chế độ nhanh

## Scene 6 — Nghĩ lâu không thêm tin mới

- type: board
- duration: 6.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Nhưng nghĩ lâu hơn không làm nó biết thêm chuyện gì mới. Hỏi giá vàng hôm nay, nó nháp cả trang giấy cũng vẫn không biết.
- slots: {"board.layout": "big", "board.items": [{"t": "Nghĩ lâu", "at": "nghĩ lâu hơn", "icon": "brain", "c": 3, "s": "sắp xếp điều đã biết"}, {"t": "0 tin mới", "at": "vẫn không biết", "icon": "cross", "c": "err", "s": "giá hôm nay vẫn không biết"}], "board.title": "Nghĩ lâu không thêm tin mới", "board.kicker": "CÚ LẬT"}
- beats: "nghĩ lâu hơn" → Nghĩ lâu; "vẫn không biết" → 0 tin mới
- sound: sfx__ui__error-buzz__v1 @ "vẫn không biết"

## Scene 7 — React

- type: react
- duration: 2.54s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Ủa, vậy nút kia để làm gì?
- slots: {"react.pose": "thinking", "react.caption": "Vậy *nút kia* để làm gì?"}

## Scene 8 — Đưa trang mới cho nó đọc

- type: board
- duration: 9.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Muốn tin mới thì bật Tìm web. Ứng dụng đi tìm vài trang, đưa cho nó đọc rồi mới trả lời. Trang tìm được cũng có thể sai, nên bạn mở nguồn ra xem ngày đăng nhé.
- slots: {"board.layout": "flow", "board.items": [{"t": "Tìm trang", "at": "đi tìm vài trang", "icon": "search", "s": "trên web"}, {"t": "Đưa cho AI đọc", "at": "đưa cho nó đọc", "icon": "eye", "s": "thêm thông tin thật"}, {"t": "Bạn mở nguồn", "at": "mở nguồn ra", "icon": "check", "c": "ok", "s": "xem ngày đăng"}], "board.title": "Đưa trang mới cho nó đọc", "board.kicker": "NÚT TÌM WEB"}
- beats: "đi tìm vài trang" → Tìm trang; "đưa cho nó đọc" → Đưa cho AI đọc; "mở nguồn ra" → Bạn mở nguồn

## Scene 9 — Hai câu để chọn nút

- type: board
- duration: 7.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Nhớ hai câu này. Cần tin mới không? Có thì bật Tìm web. Việc có nhiều bước ràng buộc nhau không? Có thì bật Suy nghĩ. Không cả hai thì khỏi bật gì.
- slots: {"board.layout": "rows", "board.items": [{"t": "Cần tin mới?", "at": "Cần tin mới", "icon": "globe", "c": 1, "s": "bật Tìm web"}, {"t": "Nhiều bước ràng buộc?", "at": "nhiều bước ràng buộc", "icon": "brain", "c": 3, "s": "bật Suy nghĩ"}, {"t": "Không cả hai?", "at": "Không cả hai", "icon": "check", "c": "ok", "s": "để chế độ nhanh"}], "board.title": "Hai câu để chọn nút", "board.kicker": "NHỚ NHANH"}
- beats: "Cần tin mới" → Cần tin mới?; "nhiều bước ràng buộc" → Nhiều bước ràng buộc?; "Không cả hai" → Không cả hai?

## Scene 10 — Cta

- type: cta
- duration: 8.54s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Còn một câu phải hỏi trước cả hai câu đó, vì sai là không rút lại được. Bản đầy đủ có trong mô tả và bình luận nhé.
- slots: {"cta.next_lesson": "Chọn công cụ AI thế nào?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
