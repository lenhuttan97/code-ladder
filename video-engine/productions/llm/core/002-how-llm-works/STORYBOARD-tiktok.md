---
format: tiktok
lesson: tracks/llm/core/L0-beginner/002-how-llm-works/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: AI viết từng chữ ra sao, không soạn sẵn cả câu -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 3.8s
- transition_in: cut
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: AI chưa hề biết câu trả lời của nó sẽ kết thúc thế nào!
- slots: {"hook.text": "AI không biết câu sẽ kết thúc ra sao"}

## Scene 2 — Intro

- type: intro
- duration: 1.5s
- transition_in: intro
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- slots: {"intro.mode": "short"}

## Scene 3 — Analogy

- type: analogy
- duration: 8.24s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Giống như bàn phím điện thoại vậy đó. Bạn gõ hôm nay trời, nó gợi ý chữ tiếp theo. AI cũng đoán chữ tiếp theo, nhưng giỏi hơn rất nhiều.
- slots: {"analogy.illustration": ["illus__object__keyboard-suggest__v1"], "analogy.label": "Đoán chữ tiếp theo", "analogy.kicker": "Giống như là"}

## Scene 4 — Token: một mẩu chữ

- type: board
- duration: 9.2s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Trước hết, nó cắt câu thành những mẩu nhỏ, gọi là token. Từ hay gặp thì để nguyên. Từ hiếm thì cắt ra. Như từ unwatched trong tiếng Anh có thể thành ba mẩu.
- slots: {"board.layout": "rows", "board.items": [{"t": "Từ hay gặp", "s": "để nguyên", "at": "Từ hay gặp", "icon": "check", "c": 1}, {"t": "Từ hiếm", "s": "cắt thành nhiều mẩu", "at": "Từ hiếm", "icon": "pencil", "c": 2}, {"t": "un + watch + ed", "s": "một từ, ba mẩu", "at": "unwatched", "icon": "file", "c": 3}], "board.title": "Token: một mẩu chữ", "board.kicker": "BƯỚC ĐẦU"}
- beats: "Từ hay gặp" → Từ hay gặp; "Từ hiếm" → Từ hiếm; "unwatched" → un + watch + ed

## Scene 5 — Vòng lặp bốn bước

- type: board
- duration: 9.44s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Rồi nó chạy một vòng bốn bước. Đọc hết những gì đang có. Tính điểm cho từng token có thể đứng tiếp. Chọn một token. Gắn vào cuối câu, và quay lại từ đầu.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc hết", "at": "Đọc hết", "icon": "eye"}, {"t": "Tính xác suất", "at": "Tính điểm", "icon": "data"}, {"t": "Chọn một token", "at": "Chọn một token", "icon": "target"}, {"t": "Gắn vào cuối", "at": "Gắn vào cuối", "icon": "pencil"}], "board.title": "Vòng lặp bốn bước", "board.loop": true, "board.kicker": "BÊN TRONG AI"}
- beats: "Đọc hết" → Đọc hết; "Tính điểm" → Tính xác suất; "Chọn một token" → Chọn một token; "Gắn vào cuối" → Gắn vào cuối

## Scene 6 — Mỗi vòng thêm một chữ

- type: board
- duration: 8.64s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Xem thử nhé. Câu đang có là: Hôm nay trời rất. Nó chọn chữ nóng. Câu mới thành: Hôm nay trời rất nóng. Rồi nó đọc lại cả câu này, và đoán tiếp.
- slots: {"board.layout": "rows", "board.items": [{"t": "Hôm nay trời rất ___", "at": "Hôm nay trời rất"}, {"t": "…trời rất nóng ___", "at": "Hôm nay trời rất nóng"}, {"t": "…rất nóng, nên ___", "at": "đoán tiếp"}], "board.title": "Mỗi vòng thêm một chữ", "board.kicker": "CHẠY THỬ"}
- beats: "Hôm nay trời rất" → Hôm nay trời rất ___; "Hôm nay trời rất nóng" → …trời rất nóng ___; "đoán tiếp" → …rất nóng, nên ___

## Scene 7 — Soạn sẵn hay viết dần?

- type: board
- duration: 7.66s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Nhìn nó gõ, bạn dễ tưởng nó soạn xong trong đầu rồi. Thật ra không có bản nháp nào hết. Chữ vừa viết ra quyết định luôn chữ tiếp theo.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "soạn xong trong đầu", "l": ["Soạn sẵn cả câu", "Rồi gõ ra cho mình xem"], "c": "err", "icon": "cross"}, {"t": "Thực ra", "at": "Chữ vừa viết", "l": ["Viết từng token", "Chữ trước dẫn chữ sau"], "c": "ok", "icon": "check"}], "board.title": "Soạn sẵn hay viết dần?", "board.kicker": "CÚ LẬT"}
- beats: "soạn xong trong đầu" → Hay nghĩ; "Chữ vừa viết" → Thực ra

## Scene 8 — React

- type: react
- duration: 2.5s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Ủa, viết tới đâu hay tới đó á?
- slots: {"react.pose": "surprised", "react.caption": "Viết tới đâu *hay tới đó*?"}

## Scene 9 — Mang về ba ý

- type: board
- duration: 10.04s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: Ba ý mang về. Token là một mẩu chữ. AI viết bằng cách đoán token kế tiếp, lặp đi lặp lại. Và câu trả lời là bản vừa viết ra, không phải bản lấy từ trong kho.
- slots: {"board.layout": "rows", "board.items": [{"t": "Token = một mẩu chữ", "at": "Token là"}, {"t": "Đoán, gắn, lặp lại", "at": "AI viết bằng cách"}, {"t": "Không lấy sẵn từ kho", "at": "bản vừa viết ra"}], "board.title": "Mang về ba ý", "board.kicker": "TÓM TẮT"}
- beats: "Token là" → Token = một mẩu chữ; "AI viết bằng cách" → Đoán, gắn, lặp lại; "bản vừa viết ra" → Không lấy sẵn từ kho

## Scene 10 — Cta

- type: cta
- duration: 9.06s
- transition_in: xfade
- layout: nội dung trong x 120–960, y 240–1380 (rộng hơn vùng an toàn 9:16: cần chỗ cho chữ to)
- camera: drift
- voiceover: AI học được chuyện đó từ đâu, và vì sao bạn sửa lỗi cho nó mà hôm sau nó vẫn sai? Bản đầy đủ có trong mô tả và bình luận nhé.
- slots: {"cta.next_lesson": "LLM chạy thế nào"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
