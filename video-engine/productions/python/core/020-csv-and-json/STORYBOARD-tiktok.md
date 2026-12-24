---
format: tiktok
lesson: tracks/python/core/L1-junior/020-csv-and-json/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.4s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bút bán hai cái, vở bán mười cái. Cộng lại ra hai trăm mười, còn món bán nhiều nhất lại là hai. Vì sao?"
- slots: {"hook.text": "2 + 10 = 210?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Đọc file CSV

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "CSV là bảng viết bằng chữ, các cột cách nhau bởi dấu phẩy. Module csv đọc mỗi dòng thành một dict theo tên cột. Dòng đầu là tên cột."
- slots: {"board.layout": "flow", "board.title": "Đọc file CSV", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "dấu phẩy chia cột", "at": "các cột cách nhau", "icon": "data", "c": 1}, {"t": "mỗi dòng: một dict", "at": "mỗi dòng thành một dict", "icon": "file", "c": 2}]}
- beats: "các cột cách nhau" → dấu phẩy chia cột; "mỗi dòng thành một dict" → mỗi dòng: một dict

## Scene 4 — Đoạn code

- type: board
- duration: 7.3s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đoạn code gom cột qty của hai dòng vào một list, rồi cộng hai phần tử và in số lớn nhất. Dữ liệu chỉ có bút và vở."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "quantities.append(row[\"qty\"])", "at": "gom cột qty", "who": "you"}, {"t": "quantities[0] + quantities[1]", "at": "rồi cộng hai phần tử", "who": "you"}]}
- beats: "gom cột qty" → quantities.append(row["qty"]); "rồi cộng hai phần tử" → quantities[0] + quantities[1]

## Scene 5 — Máy trả lời

- type: code
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ra hai trăm mười và hai. Mọi ô CSV đọc ra đều là chuỗi, nên cộng thành nối chữ. Không có lỗi nào."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/wrong_csv_text.py", "code.highlight": "4-8", "code.lang": "python", "code.output": "210\n2"}
- sound: sfx__ui__error-buzz__v1 @ "đều là chuỗi"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Toán lớp một mà máy tính sai!"
- slots: {"react.pose": "surprised", "react.caption": "Số hoá ra toàn *là chữ*!"}

## Scene 7 — Đổi ngay khi đọc

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bọc int quanh ô qty ngay lúc đọc. Từ đó cộng ra mười hai, và số lớn nhất là mười. Dữ liệu trong file giữ nguyên."
- slots: {"board.layout": "versus", "board.title": "Đổi ngay khi đọc", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "row[\"qty\"]", "at": "Bọc int quanh", "icon": "warning", "c": "warn", "l": ["là chuỗi"]}, {"t": "int(row[\"qty\"])", "at": "ô qty ngay lúc đọc", "icon": "check", "c": "ok", "l": ["là số"]}]}
- beats: "Bọc int quanh" → row["qty"]; "ô qty ngay lúc đọc" → int(row["qty"])

## Scene 8 — Thử đoán

- type: board
- duration: 11.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu cùng kiểu. Cột số lượng có chuỗi chín và chuỗi mười. Chưa đổi sang số mà gọi max thì ra cái nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[\"9\", \"10\"]", "at": "chuỗi chín và chuỗi mười", "icon": "data", "c": 1}, {"t": "max ra gì?", "at": "gọi max", "icon": "question", "c": 6}]}
- beats: "chuỗi chín và chuỗi mười" → ["9", "10"]; "gọi max" → max ra gì?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Ra chín. So chuỗi là so từng ký tự từ trái sang, và chữ chín đứng sau chữ một. Đổi sang int là ra mười."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "\"9\"", "s": "so từng ký tự", "at": "Ra chín", "c": "ok"}]}
- beats: "Ra chín" → "9"
- sound: sfx__ui__ding-success__v1 @ "Ra chín"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy đọc CSV xong thì đổi kiểu ngay. JSON giữ được số ra sao, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Ngày giờ và múi giờ"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "đều là chuỗi" |
| 9 | sfx__ui__ding-success__v1 | "Ra chín" |
