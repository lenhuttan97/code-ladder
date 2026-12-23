---
format: tiktok
lesson: tracks/llm/core/L0-beginner/008-checking-ai-answers/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.8s
- transition_in: cut
- layout: câu hỏi lớn trong x 120–888
- camera: drift
- voiceover: "Bài báo AI nhắc tới có thật. Vậy đã tin được chưa?"
- slots: {"hook.text": "Nguồn có thật, đã tin được chưa?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Câu trả lời của AI

- type: board
- duration: 8.6s
- transition_in: xfade
- layout: chat, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Giả sử AI viết: có một bài báo tiếng Anh, công bố năm hai nghìn không trăm mười tám. Mô hình trong bài đạt hai mươi tám phẩy bốn điểm khi dịch Anh Pháp."
- slots: {"board.layout": "chat", "board.items": [{"t": "Bài báo \"Attention Is All You Need\", công bố năm 2018. Mô hình đạt 28.4 điểm ở bài dịch Anh–Pháp.", "who": "ai", "at": "AI viết"}], "board.kicker": "TÌNH HUỐNG", "board.note": "28.4 điểm BLEU: thang chấm bản dịch máy"}
- beats: "AI viết" → Bài báo "Attention Is All You Need", công bố năm 2018. Mô hình đạt 28.4 điểm ở bài dịch Anh–Pháp.

## Scene 4 — Câu hỏi một

- type: board
- duration: 8.78s
- transition_in: xfade
- layout: big, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Câu hỏi đầu tiên: nguồn có thật không? Mình tìm đúng tên bài trong ngoặc kép. Có thật, nằm trên một kho bài báo khoa học. Tới đây nhiều người yên tâm, rồi dừng lại luôn."
- slots: {"board.layout": "big", "board.items": [{"t": "1", "s": "Nguồn có thật không?", "c": 2, "at": "nguồn có thật không"}], "board.kicker": "CÂU HỎI MỘT"}
- beats: "nguồn có thật không" → 1

## Scene 5 — Câu hỏi hai

- type: board
- duration: 7.48s
- transition_in: xfade
- layout: big, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Nhưng còn câu hỏi thứ hai: nguồn có nói đúng như vậy không? Mình mở bài ra, đọc phần tóm tắt, rồi so từng con số, từng cái tên."
- slots: {"board.layout": "big", "board.items": [{"t": "2", "s": "Nguồn có nói đúng như vậy không?", "c": 6, "at": "nguồn có nói đúng như vậy không"}], "board.kicker": "CÂU HỎI HAI"}
- beats: "nguồn có nói đúng như vậy không" → 2

## Scene 6 — Kết quả so

- type: board
- duration: 7.32s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Bài gốc đăng năm hai nghìn không trăm mười bảy, AI ghi sai năm. Còn hai mươi tám phẩy bốn điểm là của bài dịch Anh Đức, không phải Anh Pháp."
- slots: {"board.layout": "rows", "board.items": [{"t": "Năm: AI ghi 2018, gốc là 2017", "icon": "cross", "c": "err", "at": "hai nghìn không trăm mười bảy"}, {"t": "28.4 điểm là của Anh–Đức", "s": "Anh–Pháp là 41.8 điểm", "icon": "cross", "c": "err", "at": "bài dịch Anh Đức"}], "board.kicker": "SO VỚI NGUỒN", "board.note": "Nguồn: arxiv.org/abs/1706.03762"}
- beats: "hai nghìn không trăm mười bảy" → Năm: AI ghi 2018, gốc là 2017; "bài dịch Anh Đức" → 28.4 điểm là của Anh–Đức
- sound: sfx__ui__error-buzz__v1 @ "ghi sai năm"

## Scene 7 — Phản ứng

- type: react
- duration: 2.6s
- transition_in: xfade
- layout: mascot giữa, câu chữ dưới
- camera: drift
- voiceover: "Bài thật mà vẫn sai hai chỗ!"
- slots: {"react.pose": "surprised", "react.caption": "Bài thật, vẫn sai *hai chỗ*!"}

## Scene 8 — Cây bút gạch chân

- type: analogy
- duration: 8.12s
- transition_in: xfade
- layout: nhãn trên, hình dưới, x 120–960; hình được chạm 960 vì không phải chữ cần đọc
- camera: drift
- voiceover: "Vậy tra từ đâu cho nhanh? Tưởng tượng bạn cầm cây bút, đọc một lượt, rồi gạch chân con số, tên riêng, và nguồn. Đó là những chỗ AI dễ điền bừa."
- slots: {"analogy.illustration": ["illus__object__red-pen__v1"], "analogy.label": "Gạch chân chỗ dễ sai", "analogy.kicker": "Tưởng tượng"}

## Scene 9 — Ba kết quả

- type: board
- duration: 8.44s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Tra xong, ghi một trong ba kết quả. Khớp thì dùng, và ghi nguồn gốc. Sai thì sửa theo nguồn. Không tìm thấy thì bỏ đi, hoặc ghi rõ là chưa kiểm chứng."
- slots: {"board.layout": "rows", "board.items": [{"t": "Khớp", "s": "dùng, ghi nguồn gốc", "icon": "check", "c": "ok", "at": "Khớp"}, {"t": "Sai", "s": "sửa theo nguồn", "icon": "cross", "c": "err", "at": "Sai"}, {"t": "Không tìm thấy", "s": "bỏ, hoặc ghi là chưa kiểm chứng", "icon": "question", "c": "warn", "at": "Không tìm thấy"}], "board.title": "Ghi một trong ba kết quả"}
- beats: "Khớp" → Khớp; "Sai" → Sai; "Không tìm thấy" → Không tìm thấy

## Scene 10 — Chốt

- type: cta
- duration: 8.24s
- transition_in: xfade
- layout: thẻ bài kế tiếp, tên bài tối đa 2 dòng
- camera: drift
- voiceover: "Vậy nguồn có thật vẫn chưa đủ. Phải mở ra xem nguồn có nói đúng như vậy không. Bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Kiểm tra câu trả lời AI"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__red-pen__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "ghi sai năm" |
