---
format: tiktok
lesson: tracks/python/core/L1-junior/012-functions/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.5s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Màn hình hiện đúng năm mươi lăm nghìn, vậy mà ngay dòng sau chương trình báo lỗi. Sao lại thế?"
- slots: {"hook.text": "Đúng số mà vẫn lỗi?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Hàm là gì

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hàm là một đoạn code được đặt tên. Viết một lần bằng def, rồi gọi tên kèm cặp ngoặc tròn mỗi khi cần chạy."
- slots: {"board.layout": "flow", "board.title": "Hàm là gì", "board.kicker": "NHẮC NHANH", "board.items": [{"t": "Đặt tên bằng def", "at": "bằng def", "icon": "pencil", "c": 1}, {"t": "Gọi: tên + ( )", "at": "gọi tên kèm", "icon": "repeat", "c": 6}]}
- beats: "bằng def" → Đặt tên bằng def; "gọi tên kèm" → Gọi: tên + ( )

## Scene 4 — Đoạn code gây lỗi

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hàm add tax cộng thêm mười phần trăm rồi print ra. Dòng cuối lấy kết quả đó cộng thêm một nghìn. Nhìn rất hợp lý."
- slots: {"board.layout": "chat", "board.title": "Đoạn code gây lỗi", "board.kicker": "XEM CODE", "board.items": [{"t": "def add_tax(price):", "at": "Hàm add tax", "who": "you"}, {"t": "    print(price + price // 10)", "at": "rồi print ra", "who": "you"}, {"t": "total = add_tax(50000) + 1000", "at": "Dòng cuối", "who": "you"}]}
- beats: "Hàm add tax" → def add_tax(price):; "rồi print ra" →     print(price + price // 10); "Dòng cuối" → total = add_tax(50000) + 1000

## Scene 5 — Máy trả lời

- type: code
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy lên, số năm mươi lăm nghìn hiện ra. Ngay sau đó là Type Error: None cộng số nguyên không được. None nghĩa là không có gì."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/broken_no_return.py", "code.highlight": "2,5", "code.lang": "python", "code.output": "55000\nTypeError: unsupported operand type(s) for +: 'NoneType' and 'int'"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "In ra rồi mà vẫn tay trắng!"
- slots: {"react.pose": "surprised", "react.caption": "In rồi mà *tay trắng*!"}

## Scene 7 — print khác return

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "print chỉ hiện chữ cho người xem. return mới đưa giá trị về đúng chỗ gọi. Không có return thì chỗ gọi nhận None."
- slots: {"board.layout": "versus", "board.title": "print khác return", "board.kicker": "CỐT LÕI", "board.items": [{"t": "print", "at": "print chỉ hiện", "icon": "eye", "c": 1, "l": ["hiện lên màn hình", "không trả lại gì"]}, {"t": "return", "at": "return mới đưa", "icon": "key", "c": 2, "l": ["đưa về chỗ gọi", "dùng tiếp được"]}]}
- beats: "print chỉ hiện" → print; "return mới đưa" → return

## Scene 8 — Sửa một chữ

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đổi print trong hàm thành return. Khi đó total nhận đúng con số, cộng thêm một nghìn thành năm mươi sáu nghìn. Muốn xem số đó thì in total ở ngoài hàm."
- slots: {"board.layout": "flow", "board.title": "Sửa một chữ", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "print → return", "at": "thành return", "icon": "pencil", "c": 2}, {"t": "total = 56000", "at": "năm mươi sáu nghìn", "icon": "check", "c": "ok"}]}
- beats: "thành return" → print → return; "năm mươi sáu nghìn" → total = 56000
- sound: sfx__ui__ding-success__v1 @ "năm mươi sáu nghìn"

## Scene 9 — Thử đổi giá

- type: board
- duration: 8.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một lượt. Hàm đã sửa, giờ gọi add tax một trăm nghìn rồi cộng một nghìn. total bằng bao nhiêu?"
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Thử đổi giá", "board.kicker": "THỬ NGAY", "board.items": [{"t": "add_tax(100000) + 1000", "at": "gọi add tax", "icon": "data", "c": 1}, {"t": "total = ?", "at": "total bằng bao nhiêu", "icon": "question", "c": 6}]}
- beats: "gọi add tax" → add_tax(100000) + 1000; "total bằng bao nhiêu" → total = ?

## Scene 10 — Đáp án đổi giá

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một trăm mười một nghìn. Hàm trả về một trăm mười nghìn, rồi phép cộng bên ngoài mới chạy. Phép cộng không nằm trong hàm."
- slots: {"board.layout": "big", "board.title": "Đáp án đổi giá", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "111000", "s": "110000 + 1000", "at": "Một trăm mười một nghìn", "c": "ok"}]}
- beats: "Một trăm mười một nghìn" → 111000

## Scene 11 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy muốn dùng lại kết quả thì hàm phải return. Tham số mặc định và cái bẫy list, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Tuple, dict và set"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "Type Error" |
| 8 | sfx__ui__ding-success__v1 | "năm mươi sáu nghìn" |
