---
format: tiktok
lesson: tracks/python/core/L1-junior/000-what-is-python/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.6s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vòng lặp viết bằng Python chạy rất chậm. Vậy mà cả ngành trí tuệ nhân tạo lại chọn đúng nó. Chẳng lẽ họ chọn nhầm?"
- slots: {"hook.text": "Chậm mà AI vẫn chọn?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Hai chuyện trái ngược

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một bên, huấn luyện mô hình AI cần lượng tính toán khổng lồ. Bên kia, vòng lặp thuần Python thì ì ạch. Hai chuyện đó đặt cạnh nhau nghe rất chỏi."
- slots: {"board.layout": "versus", "board.title": "Hai chuyện trái ngược", "board.kicker": "NGHỊCH LÝ", "board.items": [{"t": "AI", "at": "huấn luyện mô hình", "icon": "robot", "c": 1, "l": ["tính toán khổng lồ"]}, {"t": "Python", "at": "vòng lặp thuần", "icon": "clock", "c": "warn", "l": ["vòng lặp chậm"]}]}
- beats: "huấn luyện mô hình" → AI; "vòng lặp thuần" → Python

## Scene 4 — Đo thử

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Cộng năm triệu số: vòng lặp Python lâu hơn khoảng mười lần so với hàm sum có sẵn, viết bằng C. Cả hai cách ra cùng một tổng."
- slots: {"board.layout": "bars", "board.title": "Đo thử", "board.kicker": "TRÊN MÁY VIẾT BÀI", "board.items": [{"t": "Vòng lặp Python", "at": "vòng lặp Python lâu hơn", "c": "warn", "v": 100}, {"t": "sum(), viết bằng C", "at": "hàm sum", "c": "ok", "v": 10}], "board.note": "Thời gian chạy, số đo trên một máy"}
- beats: "vòng lặp Python lâu hơn" → Vòng lặp Python; "hàm sum" → sum(), viết bằng C

## Scene 5 — Nhạc trưởng và dàn nhạc

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như nhạc trưởng với dàn nhạc. Nhạc trưởng chẳng chơi nhạc cụ nào, chỉ ra hiệu. Trong câu chuyện này, Python đứng đúng ở chỗ đó."
- slots: {"board.layout": "flow", "board.title": "Nhạc trưởng và dàn nhạc", "board.kicker": "HÌNH DUNG", "board.items": [{"t": "Nhạc trưởng", "s": "Python", "at": "Giống như nhạc trưởng", "icon": "person"}, {"t": "Không chơi nhạc cụ", "at": "chẳng chơi nhạc cụ nào", "icon": "gear"}, {"t": "Chỉ ra hiệu", "at": "chỉ ra hiệu", "icon": "chat", "c": "ok"}]}
- beats: "Giống như nhạc trưởng" → Nhạc trưởng; "chẳng chơi nhạc cụ nào" → Không chơi nhạc cụ; "chỉ ra hiệu" → Chỉ ra hiệu

## Scene 6 — Ai làm phần nặng

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Còn người chơi đàn là những thư viện viết bằng C hoặc C cộng cộng. Chúng chạy trên CPU, hoặc trên GPU, chip tính rất nhiều phép cùng lúc."
- slots: {"board.layout": "flow", "board.title": "Ai làm phần nặng", "board.kicker": "DÀN NHẠC", "board.items": [{"t": "Thư viện C, C++", "at": "người chơi đàn", "icon": "book"}, {"t": "CPU", "at": "trên CPU", "icon": "chip"}, {"t": "GPU", "s": "nhiều phép cùng lúc", "at": "hoặc trên GPU", "icon": "chip", "c": "ok"}]}
- beats: "người chơi đàn" → Thư viện C, C++; "trên CPU" → CPU; "hoặc trên GPU" → GPU

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chỗ chậm chỉ làm việc nhẹ thôi!"
- slots: {"react.pose": "point", "react.caption": "Chỗ chậm làm *việc nhẹ*!"}

## Scene 8 — Đoán vòng lặp tự viết

- type: board
- duration: 10.9s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giờ bạn tự viết vòng lặp Python, nhân từng cặp số trong hai bảng rất lớn. Dàn nhạc có giúp được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vòng lặp tự viết", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "vòng lặp tự viết", "at": "tự viết vòng lặp", "icon": "pencil", "c": 1}, {"t": "hai bảng rất lớn", "at": "hai bảng rất lớn", "icon": "data", "c": 2}, {"t": "có được giúp?", "at": "có giúp được không", "icon": "question", "c": 6}]}
- beats: "tự viết vòng lặp" → vòng lặp tự viết; "hai bảng rất lớn" → hai bảng rất lớn; "có giúp được không" → có được giúp?

## Scene 9 — Đáp án vòng lặp

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Không. Lúc đó nhạc trưởng đang tự chơi từng nốt. Dàn nhạc ngồi không. Muốn nhanh thì gọi thư viện nhân cả bảng một lần."
- slots: {"board.layout": "big", "board.title": "Đáp án vòng lặp", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "phải gọi thư viện", "at": "Không. Lúc đó", "c": "ok"}]}
- beats: "Không. Lúc đó" → Không
- sound: sfx__ui__ding-success__v1 @ "Không. Lúc đó"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python nhận phần ra lệnh, phần tính nặng giao cho thư viện. Câu chuyện đầy đủ có ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Cài Python và chạy chương trình đầu tiên"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 9 | sfx__ui__ding-success__v1 | "Không. Lúc đó" |
