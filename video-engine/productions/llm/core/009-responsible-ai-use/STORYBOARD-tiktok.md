---
format: tiktok
lesson: tracks/llm/core/L0-beginner/009-responsible-ai-use/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 3.96s
- transition_in: cut
- layout: câu hỏi lớn trong x 120–888
- camera: drift
- voiceover: "Dán bảng điểm cả lớp vào AI, xoá tên là an toàn chưa?"
- slots: {"hook.text": "Xoá tên rồi là an toàn chưa?"}

## Scene 2 — Intro kênh

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Bấm gửi là gì

- type: board
- duration: 8.88s
- transition_in: xfade
- layout: flow, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Khi bấm gửi, nội dung rời khỏi máy bạn, tới máy chủ của nhà cung cấp. Tuỳ công cụ và cài đặt, nó có thể được lưu lại, hoặc dùng để cải thiện dịch vụ."
- slots: {"board.layout": "flow", "board.items": [{"t": "Máy của bạn", "icon": "phone", "at": "rời khỏi máy"}, {"t": "Máy chủ", "s": "của nhà cung cấp", "icon": "globe", "at": "máy chủ"}, {"t": "Có thể bị lưu lại", "s": "tuỳ công cụ và cài đặt", "icon": "data", "c": "warn", "at": "lưu lại"}], "board.kicker": "CHUYỆN GÌ XẢY RA"}
- beats: "rời khỏi máy" → Máy của bạn; "máy chủ" → Máy chủ; "lưu lại" → Có thể bị lưu lại

## Scene 4 — Đèn giao thông

- type: analogy
- duration: 6.92s
- transition_in: xfade
- layout: nhãn trên, hình dưới, x 120–960; hình được chạm 960 vì không phải chữ cần đọc
- camera: drift
- voiceover: "Nên trước khi gửi, hãy phân loại giống như đèn giao thông. Xanh thì đưa được. Vàng thì xoá bớt rồi mới đưa. Đỏ thì không đưa."
- slots: {"analogy.illustration": ["illus__object__traffic-light__v1"], "analogy.label": "Xanh, vàng, đỏ", "analogy.kicker": "Giống như"}

## Scene 5 — Ba màu

- type: board
- duration: 10.2s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Xanh là thứ đã công khai, như bài báo công khai. Vàng là bảng điểm có tên, email của khách. Đỏ là mật khẩu, số căn cước, hồ sơ bệnh của người khác, tài liệu mật của công ty."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xanh: bài báo công khai", "icon": "check", "c": "ok", "at": "bài báo công khai"}, {"t": "Vàng: bảng điểm có tên", "icon": "warning", "c": "warn", "at": "bảng điểm có tên"}, {"t": "Đỏ: mật khẩu, hồ sơ bệnh", "icon": "lock", "c": "err", "at": "mật khẩu"}], "board.title": "Thông tin nào đèn nào?"}
- beats: "bài báo công khai" → Xanh: bài báo công khai; "bảng điểm có tên" → Vàng: bảng điểm có tên; "mật khẩu" → Đỏ: mật khẩu, hồ sơ bệnh

## Scene 6 — Xử lý đèn vàng

- type: board
- duration: 8.3s
- transition_in: xfade
- layout: rows, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Đèn vàng có hai cách xử lý. Bỏ những cột không cần, như số điện thoại, địa chỉ. Thay tên bằng ký hiệu, như học sinh một, học sinh hai."
- slots: {"board.layout": "rows", "board.items": [{"t": "Bỏ cột không cần", "s": "số điện thoại, địa chỉ", "icon": "trash", "at": "Bỏ những cột không cần"}, {"t": "Thay tên bằng ký hiệu", "s": "HS1, HS2, Khách A", "icon": "key", "at": "Thay tên bằng ký hiệu"}], "board.kicker": "ĐÈN VÀNG"}
- beats: "Bỏ những cột không cần" → Bỏ cột không cần; "Thay tên bằng ký hiệu" → Thay tên bằng ký hiệu

## Scene 7 — Cú lật: không tên vẫn lộ

- type: board
- duration: 7.5s
- transition_in: xfade
- layout: cards, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Nhưng xoá tên chưa chắc đã đủ. Thử đọc câu này: nữ hiệu trưởng duy nhất của trường X. Không có tên, mà ai cũng biết đó là ai."
- slots: {"board.layout": "cards", "board.kicker": "CÁI BẪY", "board.title": "Không tên vẫn lộ", "board.items": [{"t": "“Nữ hiệu trưởng duy nhất của trường X”", "icon": "chat", "c": "warn", "at": "nữ hiệu trưởng duy nhất"}, {"t": "Không có tên", "s": "ai cũng biết đó là ai", "icon": "eye", "c": "err", "at": "Không có tên"}]}
- beats: "nữ hiệu trưởng duy nhất" → “Nữ hiệu trưởng duy nhất của trường X”; "Không có tên" → Không có tên
- sound: sfx__ui__error-buzz__v1 @ "ai cũng biết"

## Scene 8 — Phản ứng

- type: react
- duration: 1.94s
- transition_in: xfade
- layout: mascot giữa, câu chữ dưới
- camera: drift
- voiceover: "Không tên mà vẫn lộ!"
- slots: {"react.pose": "surprised", "react.caption": "Không tên mà *vẫn lộ*!"}

## Scene 9 — Quy tắc

- type: board
- duration: 8.66s
- transition_in: xfade
- layout: big, cột x 120–960, y 240–1380
- camera: drift
- voiceover: "Ghép nghề nghiệp, nơi ở, và ngày tháng lại, người khác vẫn đoán ra được. Nên hãy bỏ mọi chi tiết mà việc này không cần, không riêng gì cái tên."
- slots: {"board.layout": "big", "board.items": [{"t": "Bỏ bớt", "s": "mọi chi tiết mà việc này không cần", "c": 6, "at": "bỏ mọi chi tiết"}], "board.kicker": "CÁCH SỬA"}
- beats: "bỏ mọi chi tiết" → Bỏ bớt

## Scene 10 — Chốt

- type: cta
- duration: 9.48s
- transition_in: xfade
- layout: thẻ bài kế tiếp, tên bài tối đa 2 dòng
- camera: drift
- voiceover: "Vậy xoá tên thôi chưa chắc an toàn. AI cần biết chuyện gì xảy ra, không cần biết xảy ra với ai. Bản đầy đủ ở mô tả và bình luận nhé!"
- slots: {"cta.next_lesson": "Dùng AI có trách nhiệm"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__traffic-light__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__error-buzz__v1 | "ai cũng biết" |
