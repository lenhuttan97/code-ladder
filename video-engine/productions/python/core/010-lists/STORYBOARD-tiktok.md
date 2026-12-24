---
format: tiktok
lesson: tracks/python/core/L0-beginner/010-lists/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 4.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn chỉ sửa biến b, vậy mà biến a cũng đổi theo. Ai đụng vào a vậy?"
- slots: {"hook.text": "Sửa b mà a đổi?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Một tủ hai nhãn

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giống như là một cái tủ được dán hai nhãn tên. Gọi tủ bằng nhãn nào cũng là mở đúng cái tủ đó. Bỏ thêm đồ vào thì nhãn kia cũng thấy."
- slots: {"board.layout": "flow", "board.title": "Một tủ hai nhãn", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Một cái tủ", "at": "một cái tủ", "icon": "shield", "c": 1}, {"t": "Hai nhãn tên", "at": "hai nhãn tên", "icon": "pencil", "c": 6}, {"t": "Cả hai cùng thấy", "at": "Bỏ thêm đồ", "icon": "eye", "c": "warn"}]}
- beats: "một cái tủ" → Một cái tủ; "hai nhãn tên" → Hai nhãn tên; "Bỏ thêm đồ" → Cả hai cùng thấy

## Scene 4 — List là gì

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Trong Python, cái tủ đó là list, một dãy nhiều giá trị có thứ tự, viết trong ngoặc vuông, cách nhau bằng dấu phẩy. List thêm bớt được sau khi tạo."
- slots: {"board.layout": "rows", "board.title": "List là gì", "board.kicker": "TRONG PYTHON", "board.items": [{"t": "List: dãy giá trị", "at": "là list", "icon": "data", "c": 1}, {"t": "Viết trong ngoặc vuông", "at": "ngoặc vuông", "icon": "pencil"}, {"t": "Thêm bớt được", "at": "thêm bớt được", "icon": "check", "c": "ok"}]}
- beats: "là list" → List: dãy giá trị; "ngoặc vuông" → Viết trong ngoặc vuông; "thêm bớt được" → Thêm bớt được

## Scene 5 — b = a làm gì

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Viết b bằng a, máy không chép tủ ra. Nó chỉ dán thêm nhãn b lên tủ cũ. Nên khi thêm số ba qua b, in a ra cũng thấy số ba."
- slots: {"board.layout": "chat", "board.title": "b = a làm gì", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "b = a", "at": "Viết b bằng a", "who": "you"}, {"t": "b.append(3)", "at": "thêm số ba qua b", "who": "you"}, {"t": "a cũng có 3", "at": "cũng thấy số ba", "who": "ai", "mark": "err"}]}
- beats: "Viết b bằng a" → b = a; "thêm số ba qua b" → b.append(3); "cũng thấy số ba" → a cũng có 3
- sound: sfx__ui__error-buzz__v1 @ "cũng thấy số ba"

## Scene 6 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hoá ra chỉ có đúng một cái tủ!"
- slots: {"react.pose": "surprised", "react.caption": "Chỉ có *một* cái tủ!"}

## Scene 7 — Muốn tủ riêng

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn hai cái tủ thật sự, hãy sao chép bằng a, ngoặc vuông, dấu hai chấm. Máy tạo list mới có đồ y hệt, sửa bản mới thì a không đổi."
- slots: {"board.layout": "flow", "board.title": "Muốn tủ riêng", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "c = a[:]", "at": "sao chép bằng a", "icon": "repeat"}, {"t": "List mới y hệt", "at": "tạo list mới", "icon": "data", "c": 1}, {"t": "a giữ nguyên", "at": "a không đổi", "icon": "check", "c": "ok"}]}
- beats: "sao chép bằng a" → c = a[:]; "tạo list mới" → List mới y hệt; "a không đổi" → a giữ nguyên

## Scene 8 — Thử bản sao

- type: board
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "a là list một, hai. c sao chép từ a, rồi append ba vào c. a là gì?"
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Thử bản sao", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "c = a[:]", "at": "c sao chép từ a", "icon": "repeat"}, {"t": "c.append(3)", "at": "append ba vào c", "icon": "pencil"}, {"t": "a = ?", "at": "a là gì", "icon": "question", "c": 6}]}
- beats: "c sao chép từ a" → c = a[:]; "append ba vào c" → c.append(3); "a là gì" → a = ?

## Scene 9 — Đáp án bản sao

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "a vẫn là một, hai. Chỉ c có thêm số ba, vì phép cắt đã tạo một list mới, riêng cho mình c."
- slots: {"board.layout": "big", "board.title": "Đáp án bản sao", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "[1, 2]", "s": "c mới là [1, 2, 3]", "at": "a vẫn là", "c": "ok"}]}
- beats: "a vẫn là" → [1, 2]

## Scene 10 — Bài tiếp

- type: cta
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy gán list chỉ là thêm nhãn, muốn riêng thì phải sao chép. Thêm, xoá và duyệt list, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "List"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "cũng thấy số ba" |
