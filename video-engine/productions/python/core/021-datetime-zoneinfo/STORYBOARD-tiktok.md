---
format: tiktok
lesson: tracks/python/core/L1-junior/021-datetime-zoneinfo/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Họp chín giờ sáng Việt Nam. Bạn viết code đổi sang giờ Tokyo, máy vẫn báo chín giờ. Đồng nghiệp sẽ vào họp muộn hai tiếng."
- slots: {"hook.text": "Đổi múi giờ mà giờ y nguyên?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Múi giờ

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chín giờ ở Hà Nội và chín giờ ở Tokyo là hai thời điểm khác nhau. Module zoneinfo cho giờ biết nó thuộc nơi nào."
- slots: {"board.layout": "flow", "board.title": "Múi giờ", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "9h HN ≠ 9h Tokyo", "at": "hai thời điểm khác nhau", "icon": "warning", "c": "warn"}, {"t": "zoneinfo: ghi nơi", "at": "Module zoneinfo", "icon": "key", "c": 1}]}
- beats: "hai thời điểm khác nhau" → 9h HN ≠ 9h Tokyo; "Module zoneinfo" → zoneinfo: ghi nơi

## Scene 4 — Đoạn code

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "start là chín giờ Việt Nam. Dòng in đầu gọi replace với múi giờ Tokyo. Dòng in sau gọi astimezone với Tokyo. Cả hai đều in giờ và phút."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "start.replace(tzinfo=tokyo)", "at": "gọi replace với", "who": "you"}, {"t": "start.astimezone(tokyo)", "at": "gọi astimezone với", "who": "you"}]}
- beats: "gọi replace với" → start.replace(tzinfo=tokyo); "gọi astimezone với" → start.astimezone(tokyo)

## Scene 5 — Máy trả lời

- type: code
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "replace in chín giờ, astimezone in mười một giờ. replace chỉ dán nhãn khác lên cùng con số, không hề đổi giờ. Chương trình không báo lỗi."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/wrong_replace_zone.py", "code.highlight": "4-7", "code.lang": "python", "code.output": "09:00\n11:00"}
- sound: sfx__ui__error-buzz__v1 @ "dán nhãn"

## Scene 6 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đổi nhãn đâu phải đổi giờ!"
- slots: {"react.pose": "surprised", "react.caption": "Đổi *nhãn* đâu phải đổi giờ!"}

## Scene 7 — Dùng astimezone

- type: board
- duration: 7.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Giờ đã có múi giờ thì đổi bằng astimezone. Nó giữ nguyên thời điểm, chỉ đọc đồng hồ theo nơi khác. Con số giờ thay đổi theo."
- slots: {"board.layout": "versus", "board.title": "Dùng astimezone", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "replace", "at": "Giờ đã có múi giờ", "icon": "warning", "c": "warn", "l": ["giữ số, sai lúc"]}, {"t": "astimezone", "at": "đổi bằng astimezone", "icon": "check", "c": "ok", "l": ["đúng lúc, đổi số"]}]}
- beats: "Giờ đã có múi giờ" → replace; "đổi bằng astimezone" → astimezone

## Scene 8 — Thử đoán

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. Gọi lúc hai mươi ba giờ ngày một tháng sáu ở Việt Nam, đổi sang Tokyo bằng astimezone. Giờ và ngày ra sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "23:00 ngày 1/6, VN", "at": "hai mươi ba giờ", "icon": "data", "c": 1}, {"t": "Tokyo: giờ? ngày?", "at": "Giờ và ngày", "icon": "question", "c": 6}]}
- beats: "hai mươi ba giờ" → 23:00 ngày 1/6, VN; "Giờ và ngày" → Tokyo: giờ? ngày?

## Scene 9 — Đáp án thử

- type: board
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Một giờ sáng ngày hai tháng sáu. Cộng hai tiếng là qua nửa đêm, astimezone tự sang ngày mới giúp bạn, không phải tính tay."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "01:00", "s": "ngày 2/6", "at": "Một giờ", "c": "ok"}]}
- beats: "Một giờ" → 01:00
- sound: sfx__ui__ding-success__v1 @ "Một giờ"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy đổi múi giờ thì gọi astimezone. Đọc chuỗi ngày và giờ UTC, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Môi trường ảo venv và cài package bằng pip"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "dán nhãn" |
| 9 | sfx__ui__ding-success__v1 | "Một giờ" |
