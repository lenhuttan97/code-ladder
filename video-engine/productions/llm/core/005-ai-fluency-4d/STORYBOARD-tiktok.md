---
format: tiktok
lesson: tracks/llm/core/L0-beginner/005-ai-fluency-4d/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: vì sao cùng một AI mà người dùng hay, người dùng dở -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 3.74s
- transition_in: cut
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Viết prompt giỏi mới chỉ là một phần tư của việc dùng AI giỏi!
- slots: {"hook.text": "Giỏi viết prompt đã là giỏi AI chưa?"}

## Scene 2 — Intro

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Analogy

- type: analogy
- duration: 8.02s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Trước khi ký tên vào một tờ giấy, bạn đọc kỹ rồi mới ký. Dùng AI cũng vậy, có bốn câu cần hỏi mình. Prompt chỉ nằm trong một câu thôi.
- slots: {"analogy.illustration": ["illus__object__sign-paper__v1"], "analogy.label": "Bốn câu trước khi ký tên", "analogy.kicker": "Giống như là"}

## Scene 4 — Hai câu trước khi có kết quả

- type: board
- duration: 7.04s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Câu một: việc nào của mình, việc nào của AI? Câu hai: mình nói với nó đã đủ chưa? Viết prompt chính là câu hai này đó.
- slots: {"board.layout": "rows", "board.items": [{"t": "Việc nào của ai?", "at": "Câu một", "icon": "people", "c": 1, "s": "Delegation: phân việc"}, {"t": "Nói với nó đủ chưa?", "at": "Câu hai", "icon": "chat", "c": 2, "s": "Description: mô tả"}], "board.title": "Hai câu trước khi có kết quả", "board.kicker": "BỐN CÂU HỎI"}
- beats: "Câu một" → Việc nào của ai?; "Câu hai" → Nói với nó đủ chưa?

## Scene 5 — Hai câu sau khi có kết quả

- type: board
- duration: 8.84s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Câu ba: kết quả này có dùng được không? Câu bốn: mình có dám đứng tên không? Hai câu này hay bị bỏ qua nhất, vì đọc thấy trơn tru là gửi luôn.
- slots: {"board.layout": "rows", "board.items": [{"t": "Dùng được không?", "at": "Câu ba", "icon": "search", "c": 3, "s": "Discernment: đánh giá"}, {"t": "Dám đứng tên không?", "at": "Câu bốn", "icon": "pencil", "c": 5, "s": "Diligence: có trách nhiệm"}], "board.title": "Hai câu sau khi có kết quả", "board.kicker": "BỐN CÂU HỎI"}
- beats: "Câu ba" → Dùng được không?; "Câu bốn" → Dám đứng tên không?

## Scene 6 — Thư xin nghỉ học

- type: board
- duration: 9.62s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Ví dụ Code Ladder nhờ AI viết thư xin nghỉ học. Prompt rất rõ: gửi ai, lý do gì, dưới một trăm chữ. Thư hay lắm, nhưng AI tự thêm câu: em bị sốt cao.
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết thư xin nghỉ học, lịch sự, dưới 100 chữ.", "at": "Prompt rất rõ", "who": "you"}, {"t": "…Dạ thưa cô, vì em bị sốt cao nên…", "at": "Thư hay lắm", "who": "ai", "mark": "err"}], "board.title": "Thư xin nghỉ học", "board.kicker": "VÍ DỤ"}
- beats: "Prompt rất rõ" → Viết thư xin nghỉ học, lịch sự, dưới 100 chữ.; "Thư hay lắm" → …Dạ thưa cô, vì em bị sốt cao nên…

## Scene 7 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Ơ, mình có sốt đâu!
- slots: {"react.pose": "surprised", "react.caption": "Mình có *sốt* đâu!"}

## Scene 8 — Prompt rõ mà vẫn hỏng

- type: board
- duration: 7.2s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Prompt hay cỡ nào cũng không chặn được chi tiết đó. Phải có người đọc kỹ để thấy nó, rồi xoá đi, vì người ký tên dưới thư là bạn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Chỉ lo prompt", "at": "Prompt hay cỡ nào", "icon": "cross", "c": "err", "l": ["Thư hay, chi tiết bịa", "Vẫn gửi đi"]}, {"t": "Hỏi đủ bốn câu", "at": "đọc kỹ", "icon": "check", "c": "ok", "l": ["Đọc kỹ, thấy chỗ bịa", "Xoá rồi mới ký"]}], "board.title": "Prompt rõ mà vẫn hỏng", "board.kicker": "CÚ LẬT"}
- beats: "Prompt hay cỡ nào" → Chỉ lo prompt; "đọc kỹ" → Hỏi đủ bốn câu

## Scene 9 — Bốn câu hỏi mỗi lần dùng AI

- type: board
- duration: 7.76s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Lần tới, bạn hỏi mình đủ bốn câu. Việc của ai? Nói đủ chưa? Dùng được không? Dám đứng tên không? Câu nào bạn hay quên nhất, thì tập câu đó trước.
- slots: {"board.layout": "rows", "board.items": [{"t": "Việc của ai?", "at": "Việc của ai", "icon": "people", "c": 1}, {"t": "Nói đủ chưa?", "at": "Nói đủ chưa", "icon": "chat", "c": 2}, {"t": "Dùng được không?", "at": "Dùng được không", "icon": "search", "c": 3}, {"t": "Dám đứng tên không?", "at": "Dám đứng tên không", "icon": "pencil", "c": 5}], "board.title": "Bốn câu hỏi mỗi lần dùng AI", "board.kicker": "NHỚ NHANH", "board.note": "Theo AI Fluency: R. Dakan, J. Feller, Anthropic · CC BY-NC-SA 4.0 · đã viết lại"}
- beats: "Việc của ai" → Việc của ai?; "Nói đủ chưa" → Nói đủ chưa?; "Dùng được không" → Dùng được không?; "Dám đứng tên không" → Dám đứng tên không?

## Scene 10 — Cta

- type: cta
- duration: 7.76s
- transition_in: xfade
- layout: vùng an toàn 9:16, nội dung trong x 120–888, y 288–1248
- camera: drift
- voiceover: Có một phiếu tự chấm rất ngắn, giúp bạn biết mình yếu câu nào. Bản đầy đủ có trong mô tả và bình luận nhé.
- slots: {"cta.next_lesson": "Khung 4D: dùng AI thành thạo"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
