---
format: tiktok
lesson: tracks/python/core/L1-junior/016-exceptions/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.9s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hàm tính trung bình của tám và mười lại trả về số không. Không một dòng lỗi nào hiện ra. Vì đâu?"
- slots: {"hook.text": "Trung bình bằng 0?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Bắt lỗi để chạy tiếp

- type: board
- duration: 6.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Python có try và except để bắt lỗi, cho chương trình chạy tiếp thay vì dừng hẳn. Nhưng bắt sai cách thì rất hại."
- slots: {"board.layout": "flow", "board.title": "Bắt lỗi để chạy tiếp", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "try / except", "at": "có try và except", "icon": "shield", "c": 1}, {"t": "bắt sai cách: hại", "at": "bắt sai cách", "icon": "warning", "c": "warn"}]}
- beats: "có try và except" → try / except; "bắt sai cách" → bắt sai cách: hại

## Scene 4 — Đoạn code

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Hàm average nhận scores, trả về tổng chia cho len của score. Phía dưới là except không ghi loại lỗi, trả về không."
- slots: {"board.layout": "chat", "board.title": "Đoạn code", "board.kicker": "XEM CODE", "board.items": [{"t": "return sum(scores) / len(score)", "at": "tổng chia cho len", "who": "you"}, {"t": "except: return 0", "at": "except không ghi loại", "who": "you"}]}
- beats: "tổng chia cho len" → return sum(scores) / len(score); "except không ghi loại" → except: return 0

## Scene 5 — Máy trả lời

- type: code
- duration: 6.6s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Chữ score thiếu mất chữ s, Python báo lỗi tên, nhưng except trống nuốt luôn và trả về không. Không ai biết hàm đã hỏng."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/wrong_bare_except.py", "code.highlight": "3-5", "code.lang": "python", "code.output": "0"}
- sound: sfx__ui__error-buzz__v1 @ "Python báo lỗi tên"

## Scene 6 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Lỗi gõ sai bị giấu sạch trơn!"
- slots: {"react.pose": "surprised", "react.caption": "Lỗi gõ sai *bị giấu* sạch!"}

## Scene 7 — Ghi đúng loại lỗi

- type: board
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Đừng viết except trống. Ghi đúng loại lỗi bạn đoán trước, như Zero Division Error, thì lỗi gõ sai sẽ hiện ra ngay."
- slots: {"board.layout": "versus", "board.title": "Ghi đúng loại lỗi", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "except:", "at": "Đừng viết except trống", "icon": "cross", "c": "warn", "l": ["bắt tất cả", "kể cả gõ sai"]}, {"t": "except đúng loại", "at": "Ghi đúng loại", "icon": "check", "c": "ok", "l": ["đúng loại đoán trước", "lỗi khác hiện ra"]}]}
- beats: "Đừng viết except trống" → except:; "Ghi đúng loại" → except đúng loại

## Scene 8 — Thử đoán

- type: board
- duration: 10.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Thử một câu. int của chữ abc, và except chỉ ghi Type Error. Lỗi này có bị bắt không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thử đoán", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "int(\"abc\")", "at": "int của chữ abc", "icon": "data", "c": 1}, {"t": "except TypeError", "at": "chỉ ghi Type Error", "icon": "shield", "c": 6}, {"t": "Có bắt không?", "at": "có bị bắt không", "icon": "question", "c": 6}]}
- beats: "int của chữ abc" → int("abc"); "chỉ ghi Type Error" → except TypeError; "có bị bắt không" → Có bắt không?

## Scene 9 — Đáp án thử

- type: board
- duration: 8.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Không bắt được. int của abc là sai giá trị, báo Value Error, nên chương trình vẫn dừng. Đọc dòng cuối của lỗi để biết tên, rồi mới viết except cho đúng."
- slots: {"board.layout": "big", "board.title": "Đáp án thử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "đó là ValueError", "at": "Không bắt được", "c": "ok"}]}
- beats: "Không bắt được" → Không
- sound: sfx__ui__ding-success__v1 @ "Không bắt được"

## Scene 10 — Bài tiếp

- type: cta
- duration: 6.1s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: "Vậy đừng nuốt mọi lỗi. else, finally, raise và lỗi tự đặt tên, bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Module và thư viện chuẩn"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__error-buzz__v1 | "Python báo lỗi tên" |
| 9 | sfx__ui__ding-success__v1 | "Không bắt được" |
