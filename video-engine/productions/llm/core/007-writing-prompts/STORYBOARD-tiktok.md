---
format: tiktok
lesson: tracks/llm/core/L0-beginner/007-writing-prompts/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.56s
- transition_in: cut
- layout: câu hỏi lớn trong x 120–888
- camera: drift
- voiceover: "Vì sao hỏi AI một câu, nó lại trả lời chung chung?"
- slots: {"hook.text": "Vì sao AI trả lời chung chung?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Câu hỏi quá ngắn

- type: board
- duration: 8.22s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Mình nhắn: lập kế hoạch học Python, một ngôn ngữ lập trình. AI đưa ra mười hai tuần, mỗi ngày ba giờ. Mà mình chỉ rảnh ba mươi phút."
- slots: {"board.layout": "chat", "board.items": [{"t": "Lập kế hoạch học Python.", "who": "you", "at": "lập kế hoạch"}, {"t": "Kế hoạch 12 tuần, mỗi ngày 3 giờ, có cả học máy.", "who": "ai", "mark": "err", "at": "mười hai tuần"}], "board.kicker": "TÌNH HUỐNG"}
- beats: "lập kế hoạch" → Lập kế hoạch học Python.; "mười hai tuần" → Kế hoạch 12 tuần, mỗi ngày 3 giờ, có cả học máy.
- sound: sfx__ui__error-buzz__v1 @ "ba mươi phút"

## Scene 4 — AI đã đoán

- type: board
- duration: 8.08s
- transition_in: xfade
- layout: cards, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "AI chỉ biết những chữ bạn gửi. Chỗ nào bỏ trống, nó điền điều phổ biến nhất. Ở đây nó phải đoán trình độ, thời gian, và mục đích của mình."
- slots: {"board.layout": "cards", "board.items": [{"t": "Trình độ", "icon": "book", "s": "đã biết lập trình chưa?", "at": "trình độ"}, {"t": "Thời gian", "icon": "clock", "s": "mỗi ngày rảnh bao lâu?", "at": "thời gian"}, {"t": "Mục đích", "icon": "target", "s": "học để làm gì?", "at": "mục đích"}], "board.kicker": "VÌ SAO", "board.title": "AI đã phải đoán gì?"}
- beats: "trình độ" → Trình độ; "thời gian" → Thời gian; "mục đích" → Mục đích

## Scene 5 — Người mới vào làm

- type: analogy
- duration: 7.08s
- transition_in: xfade
- layout: nhãn trên, hình dưới, x 120–960; hình được chạm 960 vì không phải chữ cần đọc
- camera: drift
- voiceover: "Giống như bạn giao việc cho một người rất giỏi, vừa vào làm sáng nay. Họ làm được, nhưng chưa biết gì về bạn. Bạn sẽ dặn gì?"
- slots: {"analogy.illustration": ["illus__object__new-colleague__v1"], "analogy.label": "Giỏi, nhưng mới vào sáng nay", "analogy.kicker": "Giống như"}

## Scene 6 — Cú lật: chuyên gia

- type: board
- duration: 6.82s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Nhiều người thêm câu: bạn là chuyên gia hàng đầu. Câu đó đổi giọng văn và góc nhìn, nhưng thông tin còn thiếu thì vẫn thiếu."
- slots: {"board.layout": "chat", "board.items": [{"t": "Bạn là chuyên gia hàng đầu. Lập kế hoạch học Python.", "who": "you", "at": "bạn là chuyên gia"}, {"t": "Giọng nghe chuyên gia hơn. Trình độ, thời gian, mục đích: vẫn phải đoán.", "who": "ai", "mark": "err", "at": "đổi giọng văn"}], "board.kicker": "CÁI BẪY"}
- beats: "bạn là chuyên gia" → Bạn là chuyên gia hàng đầu. Lập kế hoạch học Python.; "đổi giọng văn" → Giọng nghe chuyên gia hơn. Trình độ, thời gian, mục đích: vẫn phải đoán.

## Scene 7 — Phản ứng

- type: react
- duration: 2.06s
- transition_in: xfade
- layout: mascot giữa, câu chữ dưới
- camera: drift
- voiceover: "Chuyên gia mà vẫn phải đoán!"
- slots: {"react.pose": "shrug", "react.caption": "Chuyên gia mà vẫn phải *đoán*!"}

## Scene 8 — Ba phần

- type: board
- duration: 7.8s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Bạn cần thêm ba phần. Mục tiêu: làm việc gì. Bối cảnh: cho ai, vì sao, có thông tin gì. Đầu ra: dài bao nhiêu, trình bày thế nào."
- slots: {"board.layout": "rows", "board.items": [{"t": "Mục tiêu", "s": "làm việc gì?", "icon": "target", "at": "Mục tiêu"}, {"t": "Bối cảnh", "s": "cho ai, vì sao, có thông tin gì?", "icon": "people", "at": "Bối cảnh"}, {"t": "Đầu ra", "s": "dài bao nhiêu, trình bày thế nào?", "icon": "file", "at": "Đầu ra"}], "board.title": "Ba phần của một prompt"}
- beats: "Mục tiêu" → Mục tiêu; "Bối cảnh" → Bối cảnh; "Đầu ra" → Đầu ra

## Scene 9 — Viết lại

- type: board
- duration: 8s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Viết lại nhé: mình học lớp mười, chưa biết lập trình, mỗi ngày rảnh ba mươi phút. Sau một tháng muốn tự viết trò đoán số. Trình bày thành bảng bốn dòng."
- slots: {"board.layout": "chat", "board.items": [{"t": "Lập kế hoạch học Python. Tôi học lớp 10, chưa biết lập trình, mỗi ngày rảnh 30 phút.", "who": "you", "at": "mình học lớp mười"}, {"t": "Sau một tháng muốn tự viết trò đoán số. Trình bày thành bảng 4 dòng, mỗi dòng một tuần.", "who": "you", "mark": "ok", "at": "Sau một tháng"}], "board.kicker": "VIẾT LẠI"}
- beats: "mình học lớp mười" → Lập kế hoạch học Python. Tôi học lớp 10, chưa biết lập trình, mỗi ngày rảnh 30 phút.; "Sau một tháng" → Sau một tháng muốn tự viết trò đoán số. Trình bày thành bảng 4 dòng, mỗi dòng một tuần.
- sound: sfx__ui__ding-success__v1 @ "bảng bốn dòng"

## Scene 10 — Mẹo thử

- type: board
- duration: 6.68s
- transition_in: xfade
- layout: flow, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Mẹo nhỏ trước khi gửi: đưa cho một người không biết chuyện đọc thử. Họ phải hỏi lại điều gì, thì AI cũng đang thiếu đúng điều đó."
- slots: {"board.layout": "flow", "board.items": [{"t": "Đưa người khác đọc", "s": "người không biết chuyện", "icon": "person", "at": "đưa cho một người"}, {"t": "Họ hỏi lại gì?", "icon": "question", "at": "Họ phải hỏi lại"}, {"t": "Thêm đúng điều đó", "icon": "pencil", "at": "AI cũng đang thiếu"}], "board.kicker": "MẸO NHỎ"}
- beats: "đưa cho một người" → Đưa người khác đọc; "Họ phải hỏi lại" → Họ hỏi lại gì?; "AI cũng đang thiếu" → Thêm đúng điều đó

## Scene 11 — Chốt

- type: cta
- duration: 9.4s
- transition_in: xfade
- layout: thẻ bài kế tiếp, tên bài tối đa 2 dòng
- camera: drift
- voiceover: "Vậy AI trả lời chung chung vì nó đang phải đoán. Hãy cho nó mục tiêu, bối cảnh, và đầu ra. Bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Viết prompt đúng ý"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__new-colleague__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 3 | sfx__ui__error-buzz__v1 | "ba mươi phút" |
| 9 | sfx__ui__ding-success__v1 | "bảng bốn dòng" |
