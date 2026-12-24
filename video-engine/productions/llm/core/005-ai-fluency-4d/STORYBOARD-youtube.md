---
format: youtube
lesson: tracks/llm/core/L0-beginner/005-ai-fluency-4d/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: bốn năng lực 4D, ba cách làm việc với AI, phiếu tự chấm -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 6.5s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai người dùng cùng một AI. Một người xong việc trong một buổi, người kia sửa tới sửa lui rồi bỏ. Khác nhau ở chỗ nào?
- slots: {"hook.text": "Cùng một AI, sao người hay người dở?"}

## Scene 2 — Title

- type: title
- duration: 10.38s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Khác ở cách dùng. Xem xong video này, bạn sẽ có bốn câu hỏi để hỏi mình mỗi lần mở AI, biết ba cách làm việc với nó, và có một phiếu tự chấm, để biết mình đang yếu ở câu nào.
- slots: {"title.kicker": "LLM #005", "title.title": "Khung 4D: dùng AI thành thạo", "title.sub": "Bốn câu hỏi → Ba cách làm → Phiếu tự chấm"}

## Scene 3 — Intro

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Analogy

- type: analogy
- duration: 11.92s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có thể hình dung lúc bạn sắp ký tên vào một tờ giấy. Bạn không ký bừa. Bạn xem việc này có phải của mình không, giấy ghi đủ chưa, có chỗ nào sai không, rồi mới dám ký. Dùng AI cũng cần bốn câu hỏi như vậy.
- slots: {"analogy.illustration": ["illus__object__sign-paper__v1"], "analogy.label": "Bốn câu trước khi ký tên", "analogy.kicker": "Tương tự như"}

## Scene 5 — 4D: bốn năng lực

- type: board
- duration: 12.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Khung này tên là bốn D, vì bốn năng lực trong tiếng Anh đều bắt đầu bằng chữ D. Delegation là phân việc. Description là mô tả. Discernment là đánh giá. Và Diligence là làm có trách nhiệm. Mình đi từng cái một nhé.
- slots: {"board.layout": "cards", "board.items": [{"t": "Delegation", "at": "Delegation", "icon": "people", "c": 1, "s": "phân việc"}, {"t": "Description", "at": "Description", "icon": "chat", "c": 2, "s": "mô tả"}, {"t": "Discernment", "at": "Discernment", "icon": "search", "c": 3, "s": "đánh giá"}, {"t": "Diligence", "at": "Diligence", "icon": "pencil", "c": 5, "s": "có trách nhiệm"}], "board.title": "4D: bốn năng lực", "board.kicker": "PHẦN 1", "board.note": "Theo AI Fluency: R. Dakan, J. Feller, Anthropic · CC BY-NC-SA 4.0 · đã viết lại"}
- beats: "Delegation" → Delegation; "Description" → Description; "Discernment" → Discernment; "Diligence" → Diligence

## Scene 6 — Delegation: việc nào của ai?

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chữ D thứ nhất, phân việc: việc nào của mình, việc nào của AI? Làm tốt là biết mục tiêu trước khi mở chatbot. Ví dụ thư xin nghỉ học: AI viết nháp, còn lý do nghỉ và quyết định gửi hay không là của bạn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Phần của AI", "at": "việc nào của AI", "icon": "robot", "c": 2, "l": ["Viết bản nháp"]}, {"t": "Phần của bạn", "at": "lý do nghỉ", "icon": "person", "c": 1, "l": ["Lý do nghỉ", "Quyết định gửi"]}], "board.title": "Delegation: việc nào của ai?", "board.kicker": "CHỮ D THỨ NHẤT"}
- beats: "việc nào của AI" → Phần của AI; "lý do nghỉ" → Phần của bạn

## Scene 7 — Description: nói với nó thế nào?

- type: board
- duration: 10.72s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chữ D thứ hai, mô tả: mình nói với AI thế nào? Vẫn lá thư đó, bạn nêu người nhận là ai, lý do nghỉ, giọng lịch sự, và dài dưới một trăm chữ. Đọc xong là nó biết phải ra kết quả gì.
- slots: {"board.layout": "rows", "board.items": [{"t": "Gửi cho ai", "at": "người nhận", "icon": "person"}, {"t": "Vì lý do gì", "at": "lý do nghỉ", "icon": "question"}, {"t": "Giọng thế nào", "at": "giọng lịch sự", "icon": "chat", "s": "lịch sự"}, {"t": "Dài bao nhiêu", "at": "dài dưới", "icon": "file", "s": "dưới 100 chữ"}], "board.title": "Description: nói với nó thế nào?", "board.kicker": "CHỮ D THỨ HAI"}
- beats: "người nhận" → Gửi cho ai; "lý do nghỉ" → Vì lý do gì; "giọng lịch sự" → Giọng thế nào; "dài dưới" → Dài bao nhiêu

## Scene 8 — Discernment: dùng được không?

- type: board
- duration: 10.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chữ D thứ ba, đánh giá: kết quả này dùng được không? Thư viết ra nghe rất hay. Nhưng đọc kỹ thì thấy nó tự thêm một câu: em bị sốt cao. Bạn đâu có sốt, và bạn cũng chưa từng nói với nó như vậy.
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết thư xin nghỉ học, lý do: về quê ăn giỗ.", "at": "kết quả này", "who": "you"}, {"t": "…Dạ thưa cô, vì em bị sốt cao nên…", "at": "em bị sốt cao", "who": "ai", "mark": "err"}], "board.title": "Discernment: dùng được không?", "board.kicker": "CHỮ D THỨ BA"}
- beats: "kết quả này" → Viết thư xin nghỉ học, lý do: về quê ăn giỗ.; "em bị sốt cao" → …Dạ thưa cô, vì em bị sốt cao nên…
- sound: sfx__ui__error-buzz__v1 @ "sốt cao"

## Scene 9 — Diligence: dám đứng tên không?

- type: board
- duration: 10.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chữ D cuối, có trách nhiệm: mình có dám đứng tên không? Bạn xoá câu sốt cao đi, vì người ký dưới thư là bạn, đâu phải AI. Và khi người khác cần biết, bạn nói thật là AI đã giúp phần nào.
- slots: {"board.layout": "flow", "board.items": [{"t": "Xoá chi tiết bịa", "at": "xoá câu sốt cao", "icon": "trash", "s": "trước khi gửi"}, {"t": "Bạn ký tên", "at": "người ký", "icon": "pencil", "s": "bạn chịu trách nhiệm"}, {"t": "Nói thật", "at": "nói thật", "icon": "chat", "c": "ok", "s": "AI đã giúp phần nào"}], "board.title": "Diligence: dám đứng tên không?", "board.kicker": "CHỮ D THỨ TƯ"}
- beats: "xoá câu sốt cao" → Xoá chi tiết bịa; "người ký" → Bạn ký tên; "nói thật" → Nói thật

## Scene 10 — React

- type: react
- duration: 2.48s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Suýt nữa cô gọi điện hỏi thăm!
- slots: {"react.pose": "oops", "react.caption": "Suýt bị *hỏi thăm*!"}

## Scene 11 — Lá thư, từ đầu tới cuối

- type: board
- duration: 15.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem trọn lá thư cho rõ. Bạn nhắn: viết thư xin nghỉ học thứ sáu, gửi cô chủ nhiệm, lý do là về quê ăn giỗ, lịch sự, dưới một trăm chữ. Nó viết: em bị sốt cao và phải về quê. Bạn đọc, xoá chữ sốt cao, rồi mới gửi. Bốn chữ D nằm hết trong vài phút đó.
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết thư xin nghỉ học thứ Sáu, gửi cô chủ nhiệm, lý do về quê ăn giỗ, lịch sự, dưới 100 chữ.", "at": "viết thư xin nghỉ", "who": "you"}, {"t": "Thưa cô, em bị sốt cao và phải về quê…", "at": "em bị sốt cao", "who": "ai", "mark": "err"}, {"t": "(xoá “bị sốt cao”, đọc lại, rồi gửi)", "at": "xoá chữ sốt cao", "who": "you", "mark": "ok"}], "board.title": "Lá thư, từ đầu tới cuối", "board.kicker": "XEM THẬT", "board.note": "ví dụ minh hoạ"}
- beats: "viết thư xin nghỉ" → Viết thư xin nghỉ học thứ Sáu, gửi cô chủ nhiệm, lý do về quê ăn giỗ, lịch sự, dưới 100 chữ.; "em bị sốt cao" → Thưa cô, em bị sốt cao và phải về quê…; "xoá chữ sốt cao" → (xoá “bị sốt cao”, đọc lại, rồi gửi)

## Scene 12 — Mô tả ba thứ, không phải một

- type: board
- duration: 14s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mô tả thì có ba thứ để nói, mà nhiều người chỉ nói một. Kết quả: thư dưới một trăm chữ. Cách làm: đọc ghi chú của tôi trước, rồi mới viết. Và cách cư xử: thiếu thông tin thì hỏi tôi, đừng tự thêm. Có câu cuối này thì chuyện sốt cao đã khó xảy ra hơn.
- slots: {"board.layout": "cards", "board.items": [{"t": "Kết quả", "at": "Kết quả:", "icon": "file", "c": 1, "s": "thư dưới 100 chữ"}, {"t": "Cách làm", "at": "Cách làm:", "icon": "gear", "c": 2, "s": "đọc ghi chú trước, rồi viết"}, {"t": "Cách cư xử", "at": "cách cư xử", "icon": "chat", "c": 5, "s": "thiếu thì hỏi, đừng tự thêm"}], "board.title": "Mô tả ba thứ, không phải một", "board.kicker": "ĐÀO SÂU"}
- beats: "Kết quả:" → Kết quả; "Cách làm:" → Cách làm; "cách cư xử" → Cách cư xử

## Scene 13 — Mỗi việc thuộc chữ D nào?

- type: board
- duration: 18.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ghép thử bốn việc. Một, ghi cuối báo cáo: dàn ý có AI hỗ trợ. Hai, tự chọn số liệu, để AI viết lời dẫn. Ba, nhận ra bản dịch sai nghĩa một câu. Bốn, dặn AI: gợi ý cho tôi, đừng đưa đáp án ngay. Mỗi việc là chữ D nào?
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Ghi “dàn ý có AI hỗ trợ”", "at": "Một, ghi", "icon": "pencil", "c": 1}, {"t": "Tự chọn số liệu, AI viết lời dẫn", "at": "Hai, tự", "icon": "data", "c": 2}, {"t": "Nhận ra bản dịch sai một câu", "at": "Ba, nhận", "icon": "search", "c": 3}, {"t": "Dặn “gợi ý, đừng đưa đáp án”", "at": "Bốn, dặn", "icon": "chat", "c": 5}], "board.title": "Mỗi việc thuộc chữ D nào?", "board.kicker": "CÙNG LÀM"}
- beats: "Một, ghi" → Ghi “dàn ý có AI hỗ trợ”; "Hai, tự" → Tự chọn số liệu, AI viết lời dẫn; "Ba, nhận" → Nhận ra bản dịch sai một câu; "Bốn, dặn" → Dặn “gợi ý, đừng đưa đáp án”

## Scene 14 — Trách nhiệm, phân việc, đánh giá, mô tả

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ghi rõ có AI giúp là trách nhiệm. Tự giữ phần số liệu là phân việc. Nhận ra câu sai là đánh giá. Còn dặn nó cư xử thế nào là mô tả. Hay nhầm nhất là hai chữ cuối: đánh giá là nhìn ra lỗi, trách nhiệm là làm gì với cái lỗi mình đã thấy.
- slots: {"board.layout": "rows", "board.items": [{"t": "Ghi có AI giúp: trách nhiệm", "at": "là trách nhiệm", "icon": "check", "c": 1}, {"t": "Giữ phần số liệu: phân việc", "at": "là phân việc", "icon": "check", "c": 2}, {"t": "Nhận ra câu sai: đánh giá", "at": "là đánh giá", "icon": "check", "c": 3}, {"t": "Dặn cách cư xử: mô tả", "at": "là mô tả", "icon": "check", "c": 5}], "board.title": "Trách nhiệm, phân việc, đánh giá, mô tả", "board.kicker": "ĐÁP ÁN"}
- beats: "là trách nhiệm" → Ghi có AI giúp: trách nhiệm; "là phân việc" → Giữ phần số liệu: phân việc; "là đánh giá" → Nhận ra câu sai: đánh giá; "là mô tả" → Dặn cách cư xử: mô tả

## Scene 15 — Nhìn ra lỗi, rồi sao nữa?

- type: board
- duration: 13.38s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Một ca cho thấy hai chữ này khác nhau. Có bạn nhờ AI viết lời giới thiệu bản thân. Đọc lại, bạn ấy thấy nó thêm một giải thưởng không có thật. Nhìn ra lỗi, vậy đánh giá là hai điểm. Nhưng bạn ấy để nguyên cho đẹp rồi nộp. Trách nhiệm: không điểm.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đánh giá: 2 điểm", "at": "Đọc lại", "icon": "eye", "c": "ok", "l": ["Đọc kỹ", "Thấy giải thưởng không có thật"]}, {"t": "Trách nhiệm: 0", "at": "để nguyên", "icon": "warning", "c": "err", "l": ["Biết là sai", "Vẫn nộp “cho đẹp”"]}], "board.title": "Nhìn ra lỗi, rồi sao nữa?", "board.kicker": "DỄ NHẦM"}
- beats: "Đọc lại" → Đánh giá: 2 điểm; "để nguyên" → Trách nhiệm: 0

## Scene 16 — Không phải bốn bước một lần

- type: board
- duration: 11.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bốn chữ D này không phải bốn bước làm một lượt là xong. Đọc kết quả thấy lạc đề, bạn quay lại mô tả rõ hơn. Mô tả mãi không rõ, có khi vì bạn chưa biết mình muốn gì, và phải quay về mục tiêu ban đầu.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đánh giá", "at": "thấy lạc đề", "icon": "search", "s": "thấy lạc đề"}, {"t": "Mô tả lại", "at": "mô tả rõ hơn", "icon": "chat", "s": "nói rõ hơn"}, {"t": "Về mục tiêu", "at": "quay về mục tiêu", "icon": "target", "s": "mình muốn gì?"}], "board.title": "Không phải bốn bước một lần", "board.kicker": "PHẦN 1", "board.loop": true}
- beats: "thấy lạc đề" → Đánh giá; "mô tả rõ hơn" → Mô tả lại; "quay về mục tiêu" → Về mục tiêu

## Scene 17 — Nói thiếu một câu, sửa mười phút

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thấy rõ nhất là ở chữ mô tả. Bạn viết: tóm tắt bài này. Không nói cho ai đọc. Nó trả về một đoạn lẫn lộn, bạn ngồi đoán chỗ nào thừa, chỗ nào thiếu. Thêm một câu: tóm tắt cho mẹ tôi, ba ý, không dùng từ chuyên môn. Lúc đọc lại, bạn biết ngay phải soi cái gì.
- slots: {"board.layout": "versus", "board.items": [{"t": "Mô tả sơ sài", "at": "tóm tắt bài này", "icon": "cross", "c": "err", "l": ["“Tóm tắt bài này”", "Phải tự đoán thừa, thiếu"]}, {"t": "Mô tả rõ", "at": "cho mẹ tôi", "icon": "check", "c": "ok", "l": ["“Cho mẹ tôi, ba ý, từ dễ hiểu”", "Biết phải soi chỗ nào"]}], "board.title": "Nói thiếu một câu, sửa mười phút", "board.kicker": "VÍ DỤ"}
- beats: "tóm tắt bài này" → Mô tả sơ sài; "cho mẹ tôi" → Mô tả rõ

## Scene 18 — React

- type: react
- duration: 2.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mười phút sửa, mười giây dặn!
- slots: {"react.pose": "happy", "react.caption": "Dặn *mười giây* thôi!"}

## Scene 19 — Giỏi prompt là đủ?

- type: board
- duration: 11.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều người nghĩ viết prompt giỏi là dùng AI giỏi. Prompt chỉ thuộc chữ mô tả, tức là một trong bốn. Một prompt rất hay, cho một việc không nên giao, thì kết quả vẫn hỏng. Phải nhìn đủ cả bốn câu.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "viết prompt giỏi", "icon": "cross", "c": "err", "l": ["Prompt hay là đủ"]}, {"t": "Thực ra", "at": "một trong bốn", "icon": "check", "c": "ok", "l": ["Prompt là 1 trong 4", "Giao nhầm việc vẫn hỏng"]}], "board.title": "Giỏi prompt là đủ?", "board.kicker": "HIỂU LẦM"}
- beats: "viết prompt giỏi" → Hay nghĩ; "một trong bốn" → Thực ra

## Scene 20 — Ba cách làm việc với AI

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần hai: có ba cách làm việc với AI. Automation: bạn ra lệnh cụ thể, nó làm, như dịch một đoạn văn. Augmentation: hai bên bàn qua bàn lại, như cùng chọn đề tài. Agency: bạn dặn trước, rồi nó tự lo các việc về sau.
- slots: {"board.layout": "cards", "board.items": [{"t": "Automation", "at": "Automation", "icon": "gear", "c": 1, "s": "bạn ra lệnh, nó làm"}, {"t": "Augmentation", "at": "Augmentation", "icon": "people", "c": 2, "s": "cùng nhau bàn qua lại"}, {"t": "Agency", "at": "Agency", "icon": "robot", "c": 5, "s": "dặn trước, nó tự lo sau"}], "board.title": "Ba cách làm việc với AI", "board.kicker": "PHẦN 2"}
- beats: "Automation" → Automation; "Augmentation" → Augmentation; "Agency" → Agency

## Scene 21 — Bạn có mặt lúc nào?

- type: board
- duration: 13.36s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ba tên hơi khó nhớ, nên bạn chỉ cần hỏi: mình có mặt lúc nào? Có mặt ở đầu và ở cuối, là automation. Có mặt suốt, là augmentation. Chuẩn bị trước rồi đi vắng, như trợ lý trả lời khách ban đêm, là agency.
- slots: {"board.layout": "rows", "board.items": [{"t": "Đầu và cuối", "at": "ở đầu và ở cuối", "icon": "clock", "c": 1, "s": "automation: nhờ dịch một đoạn"}, {"t": "Có mặt suốt", "at": "Có mặt suốt", "icon": "eye", "c": 2, "s": "augmentation: cùng chọn đề tài"}, {"t": "Dặn trước rồi đi vắng", "at": "đi vắng", "icon": "home", "c": 5, "s": "agency: trợ lý trả lời ban đêm"}], "board.title": "Bạn có mặt lúc nào?", "board.kicker": "PHẦN 2"}
- beats: "ở đầu và ở cuối" → Đầu và cuối; "Có mặt suốt" → Có mặt suốt; "đi vắng" → Dặn trước rồi đi vắng

## Scene 22 — Một việc, đi qua cả ba cách

- type: board
- duration: 13.14s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Một việc cũng có thể đi qua cả ba cách. Trang bán bánh của bạn chẳng hạn. Bàn với nó để chọn giọng nói chuyện với khách: đó là cùng làm. Nhờ nó dịch thực đơn sang tiếng Anh: giao việc cụ thể. Rồi cài nó trả lời khách ban đêm: dặn trước rồi đi ngủ.
- slots: {"board.layout": "rows", "board.items": [{"t": "Bàn để chọn giọng nói chuyện", "at": "Bàn với nó", "icon": "people", "c": 2, "s": "augmentation: có mặt suốt"}, {"t": "Dịch thực đơn", "at": "dịch thực đơn", "icon": "book", "c": 1, "s": "automation: đầu và cuối"}, {"t": "Trả lời khách ban đêm", "at": "cài nó trả lời", "icon": "clock", "c": 5, "s": "agency: chuẩn bị trước"}], "board.title": "Một việc, đi qua cả ba cách", "board.kicker": "VÍ DỤ"}
- beats: "Bàn với nó" → Bàn để chọn giọng nói chuyện; "dịch thực đơn" → Dịch thực đơn; "cài nó trả lời" → Trả lời khách ban đêm

## Scene 23 — Càng vắng mặt càng phải lo kỹ

- type: board
- duration: 12.56s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy cách thứ ba đỡ việc nhất, có phải tốt nhất không? Chưa chắc. Bạn vắng mặt, nên một lỗi có thể lặp lại nhiều lần rồi mới có người thấy. Không cách nào cao cấp hơn cách nào, bạn chọn theo việc và theo mức mình kiểm soát được.
- slots: {"board.layout": "versus", "board.items": [{"t": "Agency đỡ việc", "at": "đỡ việc nhất", "icon": "robot", "c": 5, "l": ["Nó làm khi bạn đi vắng"]}, {"t": "Nhưng lỗi lặp lại", "at": "lặp lại nhiều lần", "icon": "repeat", "c": "warn", "l": ["Không ai thấy ngay", "Phải nghĩ kỹ giới hạn"]}], "board.title": "Càng vắng mặt càng phải lo kỹ", "board.kicker": "PHẦN 2"}
- beats: "đỡ việc nhất" → Agency đỡ việc; "lặp lại nhiều lần" → Nhưng lỗi lặp lại

## Scene 24 — Một lỗi, ba mươi khách

- type: board
- duration: 13.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Lặp lại là lặp thế nào? Bạn ghi nhầm giờ đóng cửa: chín giờ thành mười giờ. Dịch một câu sai thì bạn thấy ngay. Còn trợ lý trực đêm thì nói mười giờ với khách thứ nhất, thứ hai, tới khách thứ ba mươi. Sáng ra bạn mới biết, vì có người đứng trước cửa đã khoá.
- slots: {"board.layout": "flow", "board.items": [{"t": "Ghi nhầm giờ", "at": "ghi nhầm giờ", "icon": "clock", "c": "warn", "s": "9 giờ thành 10 giờ"}, {"t": "Khách 1, 2, 3…", "at": "khách thứ nhất", "icon": "chat", "c": 2, "s": "đều nghe “10 giờ”"}, {"t": "Khách 30", "at": "thứ ba mươi", "icon": "people", "c": "err", "s": "vẫn “10 giờ”"}, {"t": "Sáng mới biết", "at": "Sáng ra", "icon": "eye", "c": 5}], "board.title": "Một lỗi, ba mươi khách", "board.kicker": "VÍ DỤ", "board.note": "ví dụ minh hoạ"}
- beats: "ghi nhầm giờ" → Ghi nhầm giờ; "khách thứ nhất" → Khách 1, 2, 3…; "thứ ba mươi" → Khách 30; "Sáng ra" → Sáng mới biết

## Scene 25 — Dặn gì trước khi đi ngủ?

- type: board
- duration: 13.16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy trước khi để nó trực đêm, bạn dặn gì? Được làm gì: trả lời giờ mở cửa, giá bánh. Không được làm gì: hứa giảm giá, nhận huỷ đơn. Gặp chuyện lạ thì sao: xin số điện thoại, hẹn sáng mai. Và sáng dậy, bạn đọc lại các tin nó đã trả lời.
- slots: {"board.layout": "rows", "board.items": [{"t": "Được làm", "at": "Được làm gì", "icon": "check", "c": "ok", "s": "giờ mở cửa, giá bánh"}, {"t": "Không được làm", "at": "Không được làm", "icon": "cross", "c": "err", "s": "hứa giảm giá, nhận huỷ đơn"}, {"t": "Gặp chuyện lạ", "at": "Gặp chuyện lạ", "icon": "question", "c": 5, "s": "xin số, hẹn sáng mai"}, {"t": "Sáng đọc lại", "at": "sáng dậy", "icon": "eye", "c": 1, "s": "xem nó đã trả lời gì"}], "board.title": "Dặn gì trước khi đi ngủ?", "board.kicker": "LÀM MẪU"}
- beats: "Được làm gì" → Được làm; "Không được làm" → Không được làm; "Gặp chuyện lạ" → Gặp chuyện lạ; "sáng dậy" → Sáng đọc lại

## Scene 26 — React

- type: react
- duration: 2.06s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đừng có hứa giảm giá nha!
- slots: {"react.pose": "oops", "react.caption": "*Đừng hứa* giảm giá!"}

## Scene 27 — Ba việc, cách nào?

- type: board
- duration: 13.96s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử ghép nhanh nhé. Việc một, nhờ sửa chính tả một đoạn văn. Việc hai, cùng AI tranh luận để chọn tên câu lạc bộ. Việc ba, cài trợ lý trả lời tin nhắn bán hàng lúc nửa đêm. Mỗi việc thuộc cách nào?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Sửa chính tả một đoạn văn", "at": "Việc một", "icon": "pencil", "c": 1}, {"t": "Tranh luận chọn tên câu lạc bộ", "at": "Việc hai", "icon": "people", "c": 2}, {"t": "Trợ lý trả lời khách ban đêm", "at": "Việc ba", "icon": "robot", "c": 5}], "board.title": "Ba việc, cách nào?", "board.kicker": "CÙNG LÀM"}
- beats: "Việc một" → Sửa chính tả một đoạn văn; "Việc hai" → Tranh luận chọn tên câu lạc bộ; "Việc ba" → Trợ lý trả lời khách ban đêm

## Scene 28 — Đáp án: xem bạn có mặt lúc nào

- type: board
- duration: 11.44s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Sửa chính tả là automation, vì bạn đưa vào rồi nhận về. Chọn tên câu lạc bộ là augmentation, vì bạn bàn với nó suốt. Trợ lý nửa đêm là agency, vì lúc nó làm việc thì bạn đang ngủ ngon rồi.
- slots: {"board.layout": "rows", "board.items": [{"t": "Automation", "at": "là automation", "icon": "pencil", "c": 1, "s": "đưa vào rồi nhận về"}, {"t": "Augmentation", "at": "là augmentation", "icon": "people", "c": 2, "s": "bàn với nó suốt"}, {"t": "Agency", "at": "là agency", "icon": "robot", "c": 5, "s": "nó làm lúc bạn ngủ"}], "board.title": "Đáp án: xem bạn có mặt lúc nào", "board.kicker": "ĐÁP ÁN"}
- beats: "là automation" → Automation; "là augmentation" → Augmentation; "là agency" → Agency

## Scene 29 — Phiếu tự chấm 4D

- type: board
- duration: 12.96s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần ba: phiếu tự chấm. Sau một lần dùng AI, mỗi dòng bạn cho không, một, hoặc hai điểm. Mình có nói được mục tiêu trong một câu không? Có cho nó biết bối cảnh không? Có tìm ra chỗ cần sửa không? Có kiểm tra xong mới dùng không?
- slots: {"board.layout": "rows", "board.items": [{"t": "Nói được mục tiêu trong một câu", "at": "nói được mục tiêu", "icon": "target", "c": 1, "s": "Delegation"}, {"t": "Cho nó biết bối cảnh, kết quả cần", "at": "biết bối cảnh", "icon": "chat", "c": 2, "s": "Description"}, {"t": "Tìm ra ít nhất một chỗ cần sửa", "at": "tìm ra chỗ", "icon": "search", "c": 3, "s": "Discernment"}, {"t": "Kiểm tra xong mới dùng", "at": "kiểm tra xong", "icon": "check", "c": 5, "s": "Diligence"}], "board.title": "Phiếu tự chấm 4D", "board.kicker": "PHẦN 3", "board.note": "0: không làm · 1: làm một phần · 2: làm rõ ràng"}
- beats: "nói được mục tiêu" → Nói được mục tiêu trong một câu; "biết bối cảnh" → Cho nó biết bối cảnh, kết quả cần; "tìm ra chỗ" → Tìm ra ít nhất một chỗ cần sửa; "kiểm tra xong" → Kiểm tra xong mới dùng

## Scene 30 — 0, 1 hay 2 điểm?

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chấm sao cho khỏi phân vân? Không điểm là bạn không hề làm. Một điểm là có làm, nhưng chỉ một phần. Hai điểm là làm rõ ràng, kể lại được mình đã làm gì. Ví dụ dòng đánh giá: có đọc lướt qua thì một điểm, có dò từng con số thì hai điểm.
- slots: {"board.layout": "cards", "board.items": [{"t": "0", "at": "Không điểm", "icon": "cross", "c": "err", "s": "không làm"}, {"t": "1", "at": "Một điểm", "icon": "eye", "c": "warn", "s": "làm một phần: đọc lướt"}, {"t": "2", "at": "Hai điểm", "icon": "check", "c": "ok", "s": "làm rõ ràng: dò từng số"}], "board.title": "0, 1 hay 2 điểm?", "board.kicker": "CÁCH CHẤM"}
- beats: "Không điểm" → 0; "Một điểm" → 1; "Hai điểm" → 2

## Scene 31 — Đừng cộng tổng điểm

- type: board
- duration: 11.56s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chấm xong, bạn đừng cộng tổng làm gì. Hãy tìm dòng thấp nhất. Một chỗ yếu là các chỗ sau phải gánh, như mô tả sơ sài thì phải sửa kết quả rất nhiều. Lần sau, bạn chỉ cần tập đúng dòng đó thôi.
- slots: {"board.layout": "big", "board.items": [{"t": "Tổng điểm", "at": "cộng tổng", "icon": "cross", "c": 1, "s": "không cần quan tâm"}, {"t": "Thấp nhất", "at": "dòng thấp nhất", "icon": "target", "c": 6, "s": "là việc cần tập lần sau"}], "board.title": "Đừng cộng tổng điểm", "board.kicker": "PHẦN 3"}
- beats: "cộng tổng" → Tổng điểm; "dòng thấp nhất" → Thấp nhất

## Scene 32 — 2, 2, 0, 2: luyện gì?

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đọc thử một phiếu nhé. Phân việc hai, mô tả hai, đánh giá không, trách nhiệm hai. Cộng lại sáu trên tám, trông rất ổn. Vậy bạn này cần luyện gì không, và con số sáu trên tám đang giấu điều gì?
- hold: 4s
- slots: {"board.layout": "cards", "board.items": [{"t": "Phân việc: 2", "at": "Phân việc hai", "icon": "check", "c": "ok"}, {"t": "Mô tả: 2", "at": "mô tả hai", "icon": "check", "c": "ok"}, {"t": "Đánh giá: 0", "at": "đánh giá không", "icon": "question", "c": "err"}, {"t": "Trách nhiệm: 2", "at": "trách nhiệm hai", "icon": "check", "c": "ok"}], "board.title": "2, 2, 0, 2: luyện gì?", "board.kicker": "CÙNG LÀM"}
- beats: "Phân việc hai" → Phân việc: 2; "mô tả hai" → Mô tả: 2; "đánh giá không" → Đánh giá: 0; "trách nhiệm hai" → Trách nhiệm: 2

## Scene 33 — 6/8 mà chưa hề kiểm tra

- type: board
- duration: 12.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn này cần luyện đánh giá. Con số sáu trên tám giấu mất một chuyện: bạn ấy chưa hề đọc kỹ kết quả. Trách nhiệm hai điểm cũng nên xem lại, vì khó mà đứng tên cho một thứ mình chưa soi. Vậy nên nhìn từng dòng, đừng nhìn tổng.
- slots: {"board.layout": "big", "board.items": [{"t": "6/8", "at": "sáu trên tám", "icon": "scale", "c": "warn", "s": "trông rất ổn"}, {"t": "0", "at": "chưa hề đọc kỹ", "icon": "eye", "c": "err", "s": "dòng đánh giá"}], "board.title": "6/8 mà chưa hề kiểm tra", "board.kicker": "ĐÁP ÁN"}
- beats: "sáu trên tám" → 6/8; "chưa hề đọc kỹ" → 0

## Scene 34 — React

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dòng thấp nhất của bạn là dòng nào?
- slots: {"react.pose": "thinking", "react.caption": "*Dòng thấp nhất* của bạn?"}

## Scene 35 — Bài thuyết trình về rác

- type: board
- duration: 13.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử chấm một ca nhé. Code Ladder cần thuyết trình mười phút về phân loại rác, và gõ đúng một câu: viết bài thuyết trình về rác. Nhờ sửa giọng văn hai lần, rồi in ra đọc. Trong bài có câu: tám mươi phần trăm rác ở Việt Nam được tái chế.
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết bài thuyết trình về rác", "at": "gõ đúng một câu", "who": "you"}, {"t": "Viết lại cho tự nhiên hơn (2 lần)", "at": "sửa giọng văn", "who": "you"}, {"t": "…80% rác ở Việt Nam được tái chế…", "at": "tám mươi phần trăm", "who": "ai", "mark": "err"}], "board.title": "Bài thuyết trình về rác", "board.kicker": "VÍ DỤ", "board.note": "tình huống minh hoạ, con số 80% chưa hề được kiểm chứng"}
- beats: "gõ đúng một câu" → Viết bài thuyết trình về rác; "sửa giọng văn" → Viết lại cho tự nhiên hơn (2 lần); "tám mươi phần trăm" → …80% rác ở Việt Nam được tái chế…

## Scene 36 — Chấm từng dòng

- type: board
- duration: 13.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phân việc: không điểm, vì chưa có mục tiêu, lại giao luôn cả số liệu. Mô tả: một điểm, chỉ có chủ đề và giọng văn. Đánh giá: một điểm, sửa giọng mà bỏ qua con số đáng ngờ. Trách nhiệm: không điểm, vì đọc trước lớp điều chưa kiểm tra.
- slots: {"board.layout": "rows", "board.items": [{"t": "Phân việc: 0", "at": "Phân việc", "icon": "people", "c": "err", "s": "chưa có mục tiêu, giao cả số liệu"}, {"t": "Mô tả: 1", "at": "Mô tả", "icon": "chat", "c": "warn", "s": "chỉ có chủ đề và giọng văn"}, {"t": "Đánh giá: 1", "at": "Đánh giá", "icon": "search", "c": "warn", "s": "sửa giọng, bỏ qua con số"}, {"t": "Trách nhiệm: 0", "at": "Trách nhiệm", "icon": "pencil", "c": "err", "s": "đọc điều chưa kiểm tra"}], "board.title": "Chấm từng dòng", "board.kicker": "VÍ DỤ"}
- beats: "Phân việc" → Phân việc: 0; "Mô tả" → Mô tả: 1; "Đánh giá" → Đánh giá: 1; "Trách nhiệm" → Trách nhiệm: 0

## Scene 37 — Sửa dòng nào trước?

- type: board
- duration: 10.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có hai dòng không điểm, sửa dòng nào trước? Mình chọn phân việc, dòng đầu tiên. Nếu ngay từ đầu Code Ladder giữ phần số liệu lại để tự tìm, thì con số tám mươi phần trăm kia đã không lọt được vào bài.
- slots: {"board.layout": "flow", "board.items": [{"t": "Giữ phần số liệu", "at": "giữ phần số liệu", "icon": "person", "s": "không giao cho AI"}, {"t": "Tự tìm số", "at": "tự tìm", "icon": "search", "s": "có nguồn để dò lại"}, {"t": "80% không lọt vào", "at": "không lọt được", "icon": "shield", "c": "ok", "s": "chặn ngay từ đầu"}], "board.title": "Sửa dòng nào trước?", "board.kicker": "VÍ DỤ"}
- beats: "giữ phần số liệu" → Giữ phần số liệu; "tự tìm" → Tự tìm số; "không lọt được" → 80% không lọt vào

## Scene 38 — Vẫn bài đó, nói cho rõ

- type: board
- duration: 15.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm lại bài thuyết trình cho đúng nhé. Mục tiêu trước: nghe xong, cả lớp biết bỏ vỏ chuối vào thùng nào. Số liệu mình tự tìm. Rồi mới nhắn: viết lời dẫn mười phút cho lớp mình, có một trò đố nhanh, chỗ nào cần số liệu thì để trống cho mình điền. Khác hẳn câu một dòng lúc đầu.
- slots: {"board.layout": "chat", "board.items": [{"t": "(Mục tiêu) Nghe xong, lớp biết bỏ vỏ chuối vào thùng nào.", "at": "Mục tiêu trước", "who": "you"}, {"t": "Viết lời dẫn 10 phút cho lớp mình, có một trò đố nhanh. Chỗ cần số liệu thì để trống cho mình điền.", "at": "viết lời dẫn", "who": "you"}, {"t": "Mở bài: đố cả lớp… [số liệu: bạn điền]", "at": "để trống", "who": "ai", "mark": "ok"}], "board.title": "Vẫn bài đó, nói cho rõ", "board.kicker": "LÀM LẠI", "board.note": "ví dụ minh hoạ"}
- beats: "Mục tiêu trước" → (Mục tiêu) Nghe xong, lớp biết bỏ vỏ chuối vào thùng nào.; "viết lời dẫn" → Viết lời dẫn 10 phút cho lớp mình, có một trò đố nhanh. Chỗ cần số liệu thì để trống cho mình điền.; "để trống" → Mở bài: đố cả lớp… [số liệu: bạn điền]

## Scene 39 — Hai mươi thẻ từ vựng

- type: board
- duration: 11.28s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ca thứ hai. Một bạn cần hai mươi thẻ từ vựng để ôn thi. Bạn đó tự chọn từ trong sách, dặn mỗi từ một câu ví dụ dưới mười chữ. Nhận về là học luôn. Tuần sau mới phát hiện, có hai câu dùng từ sai nghĩa.
- slots: {"board.layout": "flow", "board.items": [{"t": "Tự chọn từ", "at": "tự chọn từ", "icon": "people", "c": "ok", "s": "phân việc rõ: 2 điểm"}, {"t": "Dặn dưới 10 chữ", "at": "dưới mười chữ", "icon": "chat", "c": "ok", "s": "mô tả rõ: 2 điểm"}, {"t": "Học luôn", "at": "học luôn", "icon": "book", "c": "err", "s": "không đọc lại: 0 điểm"}, {"t": "Hai câu sai nghĩa", "at": "sai nghĩa", "icon": "warning", "c": "err", "s": "tuần sau mới biết"}], "board.title": "Hai mươi thẻ từ vựng", "board.kicker": "VÍ DỤ 2"}
- beats: "tự chọn từ" → Tự chọn từ; "dưới mười chữ" → Dặn dưới 10 chữ; "học luôn" → Học luôn; "sai nghĩa" → Hai câu sai nghĩa

## Scene 40 — Chỉ thiếu vài phút dò lại

- type: board
- duration: 10.38s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai chữ D đầu bạn ấy làm rất tốt. Nhưng đánh giá thì không điểm, vì chưa đọc lại câu nào. Cách sửa cũng nhẹ thôi: tra từ điển thử vài câu trước, thấy ổn rồi thì mới yên tâm học hết cả bộ.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đã làm", "at": "chưa đọc lại", "icon": "cross", "c": "err", "l": ["Nhận về, học luôn", "Học nhầm cả tuần"]}, {"t": "Nên làm", "at": "tra từ điển", "icon": "check", "c": "ok", "l": ["Tra thử vài câu trước", "Ổn rồi mới học cả bộ"]}], "board.title": "Chỉ thiếu vài phút dò lại", "board.kicker": "VÍ DỤ 2"}
- beats: "chưa đọc lại" → Đã làm; "tra từ điển" → Nên làm

## Scene 41 — Dò lại hai mươi thẻ

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dò hai mươi thẻ có lâu không? Bạn không cần dò hết ngay. Chọn thử năm thẻ. Mở từ điển, so nghĩa của từ trong câu ví dụ. Cả năm đều đúng thì xem lướt phần còn lại. Có một thẻ sai thì dò hết. Mất vài phút, đỡ phải học nhầm cả tuần.
- slots: {"board.layout": "flow", "board.items": [{"t": "Chọn 5 thẻ", "at": "năm thẻ", "icon": "target", "c": 1}, {"t": "So với từ điển", "at": "Mở từ điển", "icon": "book", "c": 2}, {"t": "Đúng hết: xem lướt", "at": "đều đúng", "icon": "check", "c": "ok"}, {"t": "Có thẻ sai: dò hết", "at": "một thẻ sai", "icon": "warning", "c": "err"}], "board.title": "Dò lại hai mươi thẻ", "board.kicker": "LÀM MẪU"}
- beats: "năm thẻ" → Chọn 5 thẻ; "Mở từ điển" → So với từ điển; "đều đúng" → Đúng hết: xem lướt; "một thẻ sai" → Có thẻ sai: dò hết

## Scene 42 — Hai năng lực nào bị bỏ qua?

- type: board
- duration: 15.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tới lượt bạn. Có người nhờ AI tóm tắt biên bản họp, rồi gửi cho cả nhóm mà không đọc lại. Bản tóm tắt ghi sai tên người phụ trách. Trong bốn chữ D, hai chữ nào đã bị bỏ qua? Bạn nghĩ vài giây nhé.
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "Tóm tắt biên bản họp này giúp mình.", "at": "tóm tắt biên bản", "who": "you"}, {"t": "…Người phụ trách: (ghi sai tên)", "at": "ghi sai tên", "who": "ai", "mark": "err"}], "board.title": "Hai năng lực nào bị bỏ qua?", "board.kicker": "THỬ NGAY"}
- beats: "tóm tắt biên bản" → Tóm tắt biên bản họp này giúp mình.; "ghi sai tên" → …Người phụ trách: (ghi sai tên)

## Scene 43 — Đánh giá và trách nhiệm

- type: board
- duration: 10.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đáp án là đánh giá và trách nhiệm. Không đọc lại, nên không thấy chỗ sai. Thấy hay không cũng gửi luôn, nên cả nhóm nhận thông tin sai từ chính bạn. Chỉ cần dò lại phần tên người là chặn được rồi.
- slots: {"board.layout": "rows", "board.items": [{"t": "Đánh giá", "at": "Không đọc lại", "icon": "search", "c": 3, "s": "không đọc nên không thấy sai"}, {"t": "Trách nhiệm", "at": "gửi luôn", "icon": "pencil", "c": 5, "s": "gửi đi thứ chưa kiểm tra"}, {"t": "Cách sửa", "at": "dò lại phần tên", "icon": "check", "c": "ok", "s": "dò lại phần tên người"}], "board.title": "Đánh giá và trách nhiệm", "board.kicker": "ĐÁP ÁN"}
- beats: "Không đọc lại" → Đánh giá; "gửi luôn" → Trách nhiệm; "dò lại phần tên" → Cách sửa

## Scene 44 — React

- type: react
- duration: 2.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Gửi rồi mới thấy sai tên!
- slots: {"react.pose": "oops", "react.caption": "Gửi rồi *mới thấy*!"}

## Scene 45 — Không dùng AI cũng là giỏi

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn một điều hay bị quên: không dùng AI cũng là một lựa chọn giỏi. Lời xin lỗi gửi cho bạn thân thì nên tự viết. Quyết định không giao việc đó cho AI, chính là phân việc tốt. AI giỏi viết lời hay, nhưng người nhận chờ lời của bạn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Giao cho AI", "icon": "robot", "c": 2, "l": ["Đổi định dạng, viết nháp"]}, {"t": "Tự viết", "at": "Lời xin lỗi", "icon": "heart", "c": 4, "l": ["Lời xin lỗi bạn thân"]}], "board.title": "Không dùng AI cũng là giỏi", "board.kicker": "LƯU Ý"}
- beats: "Lời xin lỗi" → Tự viết

## Scene 46 — Việc nào đừng giao?

- type: board
- duration: 14.74s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ba việc này, việc nào bạn sẽ không giao? Một, lời chia buồn gửi người bạn vừa mất ông. Hai, đổi danh sách lớp sang thứ tự a b c. Ba, bài tập bạn đang làm để luyện thi. Bạn chọn, rồi tự nói lý do.
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Lời chia buồn gửi bạn", "at": "lời chia buồn", "icon": "heart", "c": 1}, {"t": "Xếp danh sách lớp theo a, b, c", "at": "Hai, đổi", "icon": "people", "c": 2}, {"t": "Bài tập để luyện thi", "at": "Ba, bài tập", "icon": "pencil", "c": 3}], "board.title": "Việc nào đừng giao?", "board.kicker": "THỬ NGAY"}
- beats: "lời chia buồn" → Lời chia buồn gửi bạn; "Hai, đổi" → Xếp danh sách lớp theo a, b, c; "Ba, bài tập" → Bài tập để luyện thi

## Scene 47 — Giữ hai, giao một

- type: board
- duration: 11.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Lời chia buồn thì giữ, người nhận cần lời của bạn. Bài luyện thi cũng giữ, làm hộ thì bài xong mà bạn chưa luyện được gì. Còn danh sách lớp thì giao, sai chỗ nào nhìn là thấy. Bài sau mình nói kỹ cách chọn này.
- slots: {"board.layout": "rows", "board.items": [{"t": "Lời chia buồn: giữ", "at": "chia buồn thì giữ", "icon": "heart", "c": 4, "s": "cần lời của bạn"}, {"t": "Bài luyện thi: giữ", "at": "luyện thi cũng giữ", "icon": "pencil", "c": 5, "s": "cần chính việc luyện"}, {"t": "Danh sách lớp: giao", "at": "thì giao", "icon": "check", "c": "ok", "s": "sai là thấy ngay"}], "board.title": "Giữ hai, giao một", "board.kicker": "ĐÁP ÁN"}
- beats: "chia buồn thì giữ" → Lời chia buồn: giữ; "luyện thi cũng giữ" → Bài luyện thi: giữ; "thì giao" → Danh sách lớp: giao

## Scene 48 — “Lần sau tôi sẽ…”

- type: board
- duration: 18.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm luôn một phiếu cho mình nhé. Nhớ lại một lần bạn dùng AI trong tuần này. Chấm bốn dòng, tìm dòng thấp nhất. Rồi viết đúng một câu. Đừng viết: lần sau tôi sẽ cẩn thận hơn. Hãy viết: lần sau tôi sẽ ghi mục tiêu ra giấy trước khi mở chatbot. Câu đó làm được ngay.
- hold: 3s
- slots: {"board.layout": "chat", "board.items": [{"who": "ai", "t": "Chấm bốn dòng: dòng nào thấp nhất?", "at": "Chấm bốn dòng"}, {"t": "Lần sau tôi sẽ cẩn thận hơn.", "at": "cẩn thận hơn", "who": "you", "mark": "err"}, {"t": "Lần sau tôi sẽ ghi mục tiêu ra giấy trước khi mở chatbot.", "at": "ghi mục tiêu ra giấy", "who": "you", "mark": "ok"}], "board.title": "“Lần sau tôi sẽ…”", "board.kicker": "LÀM NGAY HÔM NAY"}
- beats: "Chấm bốn dòng" → Chấm bốn dòng: dòng nào thấp nhất?; "cẩn thận hơn" → Lần sau tôi sẽ cẩn thận hơn.; "ghi mục tiêu ra giấy" → Lần sau tôi sẽ ghi mục tiêu ra giấy trước khi mở chatbot.

## Scene 49 — Nói tên, rồi nói câu hỏi

- type: board
- duration: 16.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ôn lần cuối trước khi tóm lại. Phân việc hỏi câu gì? Mô tả hỏi câu gì? Đánh giá hỏi câu gì? Trách nhiệm hỏi câu gì? Nói bằng lời của bạn, đừng lo đúng từng chữ. Rồi so với phần tóm tắt ngay sau đây.
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Phân việc hỏi gì?", "at": "Phân việc hỏi", "icon": "question", "c": 1}, {"t": "Mô tả hỏi gì?", "at": "Mô tả hỏi", "icon": "question", "c": 2}, {"t": "Đánh giá hỏi gì?", "at": "Đánh giá hỏi", "icon": "question", "c": 3}, {"t": "Trách nhiệm hỏi gì?", "at": "Trách nhiệm hỏi", "icon": "question", "c": 5}], "board.title": "Nói tên, rồi nói câu hỏi", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "Phân việc hỏi" → Phân việc hỏi gì?; "Mô tả hỏi" → Mô tả hỏi gì?; "Đánh giá hỏi" → Đánh giá hỏi gì?; "Trách nhiệm hỏi" → Trách nhiệm hỏi gì?

## Scene 50 — Bốn câu mang về

- type: board
- duration: 10.48s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm lại bốn câu. Việc này của ai? Mình nói với nó đủ chưa? Kết quả dùng được không? Và mình có dám đứng tên không? Bốn câu này không cần hỏi theo thứ tự, thấy vướng ở đâu thì hỏi lại câu đó.
- slots: {"board.layout": "rows", "board.items": [{"t": "Việc này của ai?", "at": "Việc này của ai", "icon": "people", "c": 1}, {"t": "Mình nói đủ chưa?", "at": "Mình nói với nó", "icon": "chat", "c": 2}, {"t": "Kết quả dùng được không?", "at": "Kết quả dùng được", "icon": "search", "c": 3}, {"t": "Mình dám đứng tên không?", "at": "dám đứng tên", "icon": "pencil", "c": 5}], "board.title": "Bốn câu mang về", "board.kicker": "TÓM TẮT", "board.note": "Theo AI Fluency: R. Dakan, J. Feller, Anthropic · CC BY-NC-SA 4.0 · đã viết lại"}
- beats: "Việc này của ai" → Việc này của ai?; "Mình nói với nó" → Mình nói đủ chưa?; "Kết quả dùng được" → Kết quả dùng được không?; "dám đứng tên" → Mình dám đứng tên không?

## Scene 51 — Cta

- type: cta
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bốn câu này, câu khó nhất thường là câu đầu tiên: việc nào nên giao, việc nào nên giữ. Bài sau mình chỉ bạn cách quyết định, chỉ với hai câu hỏi. Bài đọc và nguồn của khung bốn D có trong mô tả nhé.
- slots: {"cta.next_lesson": "Việc nào giao AI, việc nào giữ?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
