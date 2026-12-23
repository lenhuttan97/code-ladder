---
format: tiktok
lesson: tracks/llm/core/L0-beginner/001-what-is-generative-ai/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: AI có luôn chọn đáp án có khả năng cao nhất không -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 4.24s
- transition_in: cut
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: AI luôn chọn đáp án có khả năng đúng cao nhất? Sai rồi nhé!
- slots: {"hook.text": "AI luôn chọn đáp án cao nhất?"}

## Scene 2 — Intro

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Viết tiếp câu này

- type: board
- duration: 9.08s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Ví dụ, bạn viết: Hôm nay trời rất. Rồi nhờ AI viết tiếp. Nó không nghĩ ra chữ kế tiếp như bạn đâu. Nó chấm điểm cho từng chữ có thể đứng ở đó.
- slots: {"board.layout": "chat", "board.items": [{"t": "Hôm nay trời rất ___", "at": "Hôm nay trời rất", "who": "you"}, {"t": "Để mình chấm điểm từng chữ đã…", "at": "Nó chấm điểm", "who": "ai"}], "board.title": "Viết tiếp câu này", "board.kicker": "VÍ DỤ"}
- beats: "Hôm nay trời rất" → Hôm nay trời rất ___; "Nó chấm điểm" → Để mình chấm điểm từng chữ đã…

## Scene 4 — Hôm nay trời rất ___

- type: board
- duration: 9.24s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Chữ đẹp, bốn mươi lăm phần trăm. Chữ nóng, hai mươi lăm. Chữ lạnh, hai mươi. Chữ mưa, tám. Còn chữ bàn, hai phần trăm thôi. Mấy con số này gọi là xác suất.
- slots: {"board.layout": "bars", "board.items": [{"t": "đẹp", "at": "đẹp, bốn mươi lăm", "v": 45}, {"t": "nóng", "at": "nóng, hai mươi lăm", "v": 25}, {"t": "lạnh", "at": "lạnh, hai mươi", "v": 20}, {"t": "mưa", "at": "mưa, tám", "v": 8}, {"t": "bàn", "at": "bàn, hai", "v": 2}], "board.title": "Hôm nay trời rất ___", "board.note": "số minh hoạ", "board.kicker": "XÁC SUẤT"}
- beats: "đẹp, bốn mươi lăm" → đẹp; "nóng, hai mươi lăm" → nóng; "lạnh, hai mươi" → lạnh; "mưa, tám" → mưa; "bàn, hai" → bàn

## Scene 5 — Hai cách chọn chữ

- type: board
- duration: 9.9s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Có điểm rồi thì chọn sao? Cách một: luôn lấy số cao nhất, lần nào cũng ra chữ đẹp. Cách hai: bốc thăm theo điểm. Chữ đẹp dễ trúng nhất, nhưng chữ nóng, chữ lạnh vẫn có cửa.
- slots: {"board.layout": "versus", "board.items": [{"t": "Lấy cao nhất", "at": "Cách một", "l": ["Lần nào cũng “đẹp”", "Ổn định, dễ đoán"], "icon": "target"}, {"t": "Bốc thăm", "at": "Cách hai", "l": ["“đẹp” dễ trúng nhất", "“nóng”, “lạnh” vẫn có cửa"], "icon": "repeat"}], "board.title": "Hai cách chọn chữ"}
- beats: "Cách một" → Lấy cao nhất; "Cách hai" → Bốc thăm

## Scene 6 — Một câu hỏi, hai câu trả lời

- type: board
- duration: 6.72s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Vì vậy, hỏi cùng một câu hai lần, bạn có thể nhận hai câu trả lời khác nhau. Lần sau nó bốc trúng chữ khác, vậy thôi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Hôm nay trời rất đẹp.", "at": "hỏi cùng một câu", "who": "ai"}, {"t": "Hôm nay trời rất nóng.", "at": "hai câu trả lời", "who": "ai", "c": 5}], "board.title": "Một câu hỏi, hai câu trả lời", "board.kicker": "VÌ THẾ"}
- beats: "hỏi cùng một câu" → Hôm nay trời rất đẹp.; "hai câu trả lời" → Hôm nay trời rất nóng.

## Scene 7 — big

- type: board
- duration: 8.84s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Điểm cao thì có chắc đúng không? Không đâu. Đó là mức mô hình tự ước lượng, từ những gì nó đã học. Nó tự tin chín mươi chín phần trăm mà vẫn sai được như thường.
- slots: {"board.layout": "big", "board.items": [{"t": "99%", "s": "mô hình tự tin", "c": 6}, {"t": "SAI", "s": "vẫn có thể", "at": "vẫn sai được", "c": "err"}], "board.kicker": "CÁI BẪY"}
- beats: "vẫn sai được" → SAI
- sound: sfx__ui__error-buzz__v1 @ "vẫn sai được"

## Scene 8 — React

- type: react
- duration: 2.32s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Ơ, tự tin vậy mà sai á?
- slots: {"react.pose": "surprised", "react.caption": "Tự tin mà vẫn *sai*?"}

## Scene 9 — Nhớ ba điều

- type: board
- duration: 8.02s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Nhớ ba điều này nhé. AI chấm xác suất, rồi mới chọn. Chọn cao nhất hay bốc thăm là tùy cài đặt. Và xác suất cao không phải là sự thật.
- slots: {"board.layout": "rows", "board.items": [{"t": "Chấm xác suất rồi mới chọn", "at": "AI chấm xác suất"}, {"t": "Cao nhất, hoặc bốc thăm", "at": "Chọn cao nhất"}, {"t": "Xác suất cao ≠ sự thật", "at": "xác suất cao", "c": "err"}], "board.title": "Nhớ ba điều", "board.kicker": "TÓM TẮT"}
- beats: "AI chấm xác suất" → Chấm xác suất rồi mới chọn; "Chọn cao nhất" → Cao nhất, hoặc bốc thăm; "xác suất cao" → Xác suất cao ≠ sự thật

## Scene 10 — Cta

- type: cta
- duration: 8.84s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Vậy AI tạo sinh khác AI lọc thư rác ở chỗ nào, và vì sao nó bùng nổ? Bản đầy đủ có trong mô tả và bình luận nhé.
- slots: {"cta.next_lesson": "AI tạo sinh là gì"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
