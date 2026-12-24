---
format: tiktok
lesson: tracks/python/core/L1-junior/026-debugging/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.6s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn thêm int vào, chương trình hết báo lỗi. Nhưng món giá mười hai, mua ba cái, lại ra hơn ba trăm tỷ. Sao vậy?"
- slots: {"hook.text": "Hết lỗi, mà tổng sai?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Dữ liệu đầu vào

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Món hàng có giá mười hai, còn số lượng là chữ ba, nằm trong dấu nháy. Code nhân hai thứ rồi cộng dồn, và báo Type Error."
- slots: {"board.layout": "rows", "board.title": "Dữ liệu đầu vào", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "price: 12", "at": "giá mười hai", "icon": "money", "c": 1}, {"t": "qty: \"3\"", "at": "chữ ba", "icon": "pencil", "c": 2}, {"t": "TypeError", "at": "báo Type Error", "icon": "warning", "c": 6}]}
- beats: "giá mười hai" → price: 12; "chữ ba" → qty: "3"; "báo Type Error" → TypeError

## Scene 4 — Sửa cho hết đỏ

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Người sửa bọc int quanh cả phép nhân, ngay tại dòng bị báo lỗi. Chạy lại thì dòng đỏ biến mất. Chưa ai xem kiểu của qty."
- slots: {"board.layout": "flow", "board.title": "Sửa cho hết đỏ", "board.kicker": "CÁCH SỬA VỘI", "board.items": [{"t": "bọc int(...)", "at": "bọc int quanh", "icon": "gear", "c": 1}, {"t": "hết báo lỗi", "at": "dòng đỏ biến mất", "icon": "check", "c": 2}]}
- beats: "bọc int quanh" → bọc int(...); "dòng đỏ biến mất" → hết báo lỗi

## Scene 5 — Kết quả in ra

- type: code
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Không còn lỗi nào, chương trình chỉ in ra một dãy toàn chữ số ba, dài mười hai số. Đáng ra phải là ba mươi sáu."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/wrong_patch.py", "code.highlight": "4,8", "code.lang": "python", "code.output": "333333333333"}

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hết lỗi không có nghĩa là đúng!"
- slots: {"react.pose": "surprised", "react.caption": "Hết lỗi *chưa chắc* đúng!"}

## Scene 7 — Đoán vì sao

- type: board
- duration: 10.7s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Phép nhân giữa số mười hai và chữ ba đã không báo lỗi gì. Theo bạn nó tạo ra cái gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "12 * \"3\"", "at": "số mười hai và chữ ba", "icon": "question", "c": 1}, {"t": "Ra cái gì?", "at": "tạo ra cái gì", "icon": "question", "c": 6}]}
- beats: "số mười hai và chữ ba" → 12 * "3"; "tạo ra cái gì" → Ra cái gì?

## Scene 8 — Đáp án phép nhân

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Số nhân chuỗi là lặp chuỗi. Chữ ba lặp mười hai lần, rồi int đổi cả dãy đó thành số. Python làm đúng như được bảo."
- slots: {"board.layout": "big", "board.title": "Đáp án phép nhân", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Lặp chuỗi", "s": "12 chữ số 3", "at": "Số nhân chuỗi", "c": "ok"}]}
- beats: "Số nhân chuỗi" → Lặp chuỗi
- sound: sfx__ui__ding-success__v1 @ "Số nhân chuỗi"

## Scene 9 — Sửa nguyên nhân

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hãy đổi số lượng sang số trước khi nhân, tốt nhất ngay lúc đọc dữ liệu vào. Khi đó ra đúng ba mươi sáu."
- slots: {"board.layout": "versus", "board.title": "Sửa nguyên nhân", "board.kicker": "CÁCH ĐÚNG", "board.items": [{"t": "int(a * b)", "at": "Hãy đổi số lượng", "icon": "cross", "c": "err", "l": ["che triệu chứng"]}, {"t": "a * int(qty)", "at": "Khi đó ra đúng", "icon": "check", "c": "ok", "l": ["ra 36"]}]}
- beats: "Hãy đổi số lượng" → int(a * b); "Khi đó ra đúng" → a * int(qty)

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Sửa nguyên nhân, đừng chỉ sửa chỗ báo lỗi. Quy trình debug từng bước có trong bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Lớp và đối tượng"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__ding-success__v1 | "Số nhân chuỗi" |
