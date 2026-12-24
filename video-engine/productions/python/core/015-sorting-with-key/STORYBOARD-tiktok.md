---
format: tiktok
lesson: tracks/python/core/L1-junior/015-sorting-with-key/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Bạn xếp ba độ tuổi là mười, chín và hai. Python đưa số mười lên đứng đầu. Máy đếm sai sao?"
- slots: {"hook.text": "10 đứng trước 2?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Tuổi từ bàn phím

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Tuổi nhập từ bàn phím hay đọc từ file đều tới dưới dạng chuỗi, tức là chữ, dù trên màn hình nhìn y như số."
- slots: {"board.layout": "flow", "board.title": "Tuổi từ bàn phím", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "input(), file", "at": "nhập từ bàn phím", "icon": "file", "c": 1}, {"t": "đều là chuỗi", "at": "dạng chuỗi", "icon": "warning", "c": "warn"}]}
- beats: "nhập từ bàn phím" → input(), file; "dạng chuỗi" → đều là chuỗi

## Scene 4 — Đoạn code

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đoạn code có list ages gồm ba chuỗi mười, chín, hai. Dòng in gọi sorted trên list đó. Không có dòng nào đổi chuỗi thành số."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "ages = [\"10\", \"9\", \"2\"]", "at": "list ages gồm", "who": "you"}, {"t": "print(sorted(ages))", "at": "gọi sorted", "who": "you"}]}
- beats: "list ages gồm" → ages = ["10", "9", "2"]; "gọi sorted" → print(sorted(ages))

## Scene 5 — Máy trả lời

- type: code
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chạy lên, ra mười, rồi hai, rồi chín. Python so chuỗi theo từng ký tự, mà ký tự một đứng trước ký tự hai."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/wrong_text_numbers.py", "code.highlight": "1-2", "code.lang": "python", "code.output": "['10', '2', '9']"}
- sound: sfx__ui__ding-success__v1 @ "rồi chín"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "So từng chữ chứ đâu so số!"
- slots: {"react.pose": "surprised", "react.caption": "So *từng chữ*, đâu so số!"}

## Scene 7 — Hai cách so

- type: board
- duration: 6.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Muốn so theo giá trị số, đưa hàm int vào tham số key. Python so các số, còn phần tử trong kết quả vẫn là chuỗi."
- slots: {"board.layout": "versus", "board.title": "Hai cách so", "board.kicker": "CỐT LÕI", "board.items": [{"t": "sorted(ages)", "at": "so theo giá trị số", "icon": "cross", "c": "warn", "l": ["so từng ký tự", "10 trước 2"]}, {"t": "key=int", "at": "đưa hàm int", "icon": "check", "c": "ok", "l": ["so theo số", "2 trước 10"]}]}
- beats: "so theo giá trị số" → sorted(ages); "đưa hàm int" → key=int

## Scene 8 — Thử thêm

- type: board
- duration: 10.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu: xếp ba chuỗi một trăm, hai mươi và ba, không dùng key. Chuỗi nào đứng đầu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử thêm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[\"100\", \"20\", \"3\"]", "at": "xếp ba chuỗi", "icon": "data", "c": 1}, {"t": "Chuỗi nào đầu?", "at": "Chuỗi nào đứng đầu", "icon": "question", "c": 6}]}
- beats: "xếp ba chuỗi" → ["100", "20", "3"]; "Chuỗi nào đứng đầu" → Chuỗi nào đầu?

## Scene 9 — Đáp án thêm

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chuỗi một trăm đứng đầu, vì nó bắt đầu bằng ký tự một, đứng trước hai và ba. Giá trị lớn nhỏ không được xét."
- slots: {"board.layout": "big", "board.title": "Đáp án thêm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "\"100\"", "s": "so ký tự đầu", "at": "một trăm đứng đầu", "c": "ok"}]}
- beats: "một trăm đứng đầu" → "100"
- sound: sfx__ui__ding-success__v1 @ "một trăm đứng đầu"

## Scene 10 — Bài tiếp

- type: cta
- duration: 8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy số ở dạng chữ thì thêm key bằng int. Xếp theo điểm, nhiều tiêu chí và sắp xếp ổn định, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Xử lý lỗi với try"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "rồi chín" |
| 9 | sfx__ui__ding-success__v1 | "một trăm đứng đầu" |
