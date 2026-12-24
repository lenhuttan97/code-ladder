---
format: youtube
lesson: tracks/llm/core/L0-beginner/012-project-ai-study-buddy/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.42s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "Bạn học với AI cả buổi, đọc tới đâu hiểu tới đó. Tắt máy đi, có người hỏi lại, thì không nói được câu nào. Vì sao vậy?"
- slots: {"hook.text": "Học với AI: hiểu hết, sao vẫn quên?"}

## Scene 2 — Hứa

- type: title
- duration: 10.18s
- transition_in: xfade
- layout: is-wide, tiêu đề lớn, dòng phụ dưới
- camera: drift
- voiceover: "Đây là bài thực hành cuối của chặng đầu tiên. Trong khoảng sáu mươi phút, bạn sẽ học một chủ đề nhỏ cùng chatbot, và làm ra một cuốn nhật ký học, ghi rõ mình hiểu gì và còn hổng chỗ nào."
- slots: {"title.kicker": "LLM #012", "title.title": "Học một chủ đề cùng chatbot", "title.sub": "hiểu → bị hỏi → dạy lại"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Cái bẫy

- type: board
- duration: 15.08s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chuyện này có lý do. Khi đọc một lời giải thích trôi chảy, bạn rất dễ thấy mình đã hiểu. Tắt máy đi, bạn lại không nói lại được. Cảm giác hiểu lúc đó đến từ câu chữ của AI, chưa phải từ đầu bạn. Hiểu khi đang đọc, và tự nói lại được, là hai chuyện khác nhau."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đang đọc", "icon": "eye", "l": ["Câu chữ trôi chảy", "Thấy hiểu hết"], "c": 1, "at": "đọc một lời giải thích"}, {"t": "Tắt máy", "icon": "brain", "l": ["Không nói lại được"], "c": "err", "at": "Tắt máy đi"}], "board.kicker": "CÁI BẪY", "board.title": "Thấy hiểu chưa chắc là nhớ"}
- beats: "đọc một lời giải thích" → Đang đọc; "Tắt máy đi" → Tắt máy
- sound: sfx__ui__error-buzz__v1 @ "không nói lại được"

## Scene 5 — Phản ứng màn hình

- type: react
- duration: 2.28s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Cảm giác hiểu là của màn hình!"
- slots: {"react.pose": "oops", "react.caption": "Hiểu là của *màn hình*!"}

## Scene 6 — Đóng sách rồi kể lại

- type: analogy
- duration: 12.5s
- transition_in: xfade
- layout: is-wide, nhãn trái, hình phải
- camera: drift
- voiceover: "Muốn biết mình nhớ thật hay chưa, cách làm giống như đóng sách rồi kể lại. Lúc sách còn mở, cái gì cũng quen. Đóng sách lại, bạn phải tự nhớ, tự tìm lời để giải thích. Kể tới đâu mà ấp úng, thì biết ngay chỗ đó mình chưa chắc."
- slots: {"analogy.illustration": ["illus__object__closed-book__v1"], "analogy.label": "Đóng sách rồi kể lại", "analogy.kicker": "Giống như"}

## Scene 7 — Đổi vai

- type: board
- duration: 12.06s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Vì vậy, bài này đổi vai một chút. AI giữ vai người hỏi và người nghe. Còn việc nhớ lại và giải thích là của bạn. Nếu bạn chỉ cần kết quả, nhờ AI làm là được. Nhưng khi học, thứ bạn cần chính là việc làm ra kết quả đó."
- slots: {"board.layout": "versus", "board.items": [{"t": "AI", "icon": "robot", "l": ["Người hỏi", "Người nghe"], "c": 2, "at": "AI giữ vai"}, {"t": "Bạn", "icon": "person", "l": ["Nhớ lại", "Giải thích"], "c": 1, "at": "Còn việc nhớ lại"}], "board.kicker": "ĐỔI VAI", "board.title": "AI hỏi, bạn trả lời"}
- beats: "AI giữ vai" → AI; "Còn việc nhớ lại" → Bạn

## Scene 8 — Cùng một giờ, hai kiểu học

- type: board
- duration: 14.86s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: So hai người học cùng một giờ. Người thứ nhất hỏi AI, đọc, thấy hay, đọc thêm ba lần nữa. Người thứ hai đọc một lần, rồi bắt AI hỏi mình, trả lời sai hai câu, sửa, rồi giảng lại. Người thứ nhất thấy dễ chịu hơn. Người thứ hai thấy mệt hơn, mà lát nữa kể lại được.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đọc bốn lần", "at": "Người thứ nhất hỏi", "icon": "eye", "c": "err", "l": ["Dễ chịu", "Tắt máy là khó kể lại"]}, {"t": "Đọc, bị hỏi, giảng", "at": "Người thứ hai đọc", "icon": "chat", "c": "ok", "l": ["Mệt hơn", "Kể lại được"]}], "board.title": "Cùng một giờ, hai kiểu học", "board.kicker": "SO SÁNH"}
- beats: "Người thứ nhất hỏi" → Đọc bốn lần; "Người thứ hai đọc" → Đọc, bị hỏi, giảng

## Scene 9 — Năm chặng

- type: board
- duration: 16.14s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Cả buổi học có năm chặng. Chặng một, chọn chủ đề, năm phút. Chặng hai, hiểu, mười lăm phút. Chặng ba, bị hỏi, mười phút. Chặng bốn, dạy lại và kiểm chứng, hai mươi phút. Chặng năm, mười phút không có AI. Chặng cuối là chặng quyết định, nó cho biết kiến thức đang nằm trong đầu bạn, hay ở màn hình."
- slots: {"board.layout": "flow", "board.items": [{"t": "Chọn", "s": "5 phút", "icon": "target", "at": "chọn chủ đề"}, {"t": "Hiểu", "s": "15 phút", "icon": "book", "at": "hiểu"}, {"t": "Bị hỏi", "s": "10 phút", "icon": "question", "at": "bị hỏi"}, {"t": "Dạy lại, tra", "s": "20 phút", "icon": "people", "at": "dạy lại"}, {"t": "Không có AI", "s": "10 phút", "icon": "lock", "c": 6, "at": "không có AI"}], "board.title": "Năm chặng, khoảng 60 phút"}
- beats: "chọn chủ đề" → Chọn; "hiểu" → Hiểu; "bị hỏi" → Bị hỏi; "dạy lại" → Dạy lại, tra; "không có AI" → Không có AI

## Scene 10 — Hai chặng nào không dùng AI?

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đố nhanh, nhìn lại năm chặng: chọn, hiểu, bị hỏi, dạy lại, và chặng cuối. Có hai chặng không đụng tới AI, là hai chặng nào? Chặng đầu và chặng cuối. Đầu buổi, bạn tự biết mình muốn gì. Cuối buổi, bạn tự biết mình có gì.
- hold: 1s
- slots: {"board.layout": "big", "board.items": [{"t": "5 chặng", "s": "hai chặng không có AI", "at": "nhìn lại năm chặng", "c": 6}, {"t": "1 và 5", "s": "chọn chủ đề, và viết lại", "at": "Chặng đầu và chặng cuối", "c": "ok"}], "board.title": "Hai chặng nào không dùng AI?", "board.kicker": "ĐỐ NHANH"}
- beats: "nhìn lại năm chặng" → 5 chặng; "Chặng đầu và chặng cuối" → 1 và 5

## Scene 11 — Chọn chủ đề

- type: board
- duration: 16.16s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng một, chọn chủ đề. Chủ đề tốt thì nhỏ, và có nguồn để tra. Ví dụ, vì sao có ngày và đêm. Lịch sử thế giới thì quá rộng, học một giờ không hết. Bệnh của người thân thì riêng tư, và rủi ro cao. Chọn xong, viết mục tiêu một câu, và ghi ra những gì bạn đã biết. Chặng này chưa dùng AI."
- slots: {"board.layout": "rows", "board.items": [{"t": "Hợp: vì sao có ngày và đêm", "s": "nhỏ, có sách giáo khoa để tra", "icon": "check", "c": "ok", "at": "vì sao có ngày và đêm"}, {"t": "Quá rộng: lịch sử thế giới", "icon": "cross", "c": "err", "at": "Lịch sử thế giới"}, {"t": "Riêng tư: bệnh của người thân", "icon": "cross", "c": "err", "at": "Bệnh của người thân"}], "board.kicker": "CHẶNG MỘT", "board.title": "Chủ đề nhỏ, có nguồn để tra"}
- beats: "vì sao có ngày và đêm" → Hợp: vì sao có ngày và đêm; "Lịch sử thế giới" → Quá rộng: lịch sử thế giới; "Bệnh của người thân" → Riêng tư: bệnh của người thân

## Scene 12 — Chủ đề nào hợp?

- type: board
- duration: 14.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chọn giúp mình trong bốn chủ đề này. Giá xăng tuần này. Lãi kép là gì. Toàn bộ hoá học lớp mười. Vì sao bánh mì nở. Cái nào học được trong một giờ với AI, cái nào không, và vướng ở đâu?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Giá xăng tuần này", "at": "Giá xăng", "icon": "money", "c": 1}, {"t": "Lãi kép là gì", "at": "Lãi kép", "icon": "data", "c": 2}, {"t": "Toàn bộ hoá học lớp 10", "at": "Toàn bộ hoá học", "icon": "book", "c": 3}, {"t": "Vì sao bánh mì nở", "at": "bánh mì nở", "icon": "question", "c": 5}], "board.title": "Chủ đề nào hợp?", "board.kicker": "CÙNG LÀM"}
- beats: "Giá xăng" → Giá xăng tuần này; "Lãi kép" → Lãi kép là gì; "Toàn bộ hoá học" → Toàn bộ hoá học lớp 10; "bánh mì nở" → Vì sao bánh mì nở

## Scene 13 — Hai cái được, hai cái vướng

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Lãi kép và bánh mì nở thì hợp: nhỏ, tra được, thử được. Giá xăng thì vướng tin mới. Hoá học lớp mười thì quá rộng. Muốn cứu nó, cắt nhỏ ra: từ cả môn hoá, xuống một chương, xuống một câu: vì sao muối tan trong nước. Vậy là vừa một giờ.
- slots: {"board.layout": "rows", "board.items": [{"t": "Lãi kép, bánh mì nở: hợp", "at": "thì hợp", "icon": "check", "c": "ok", "s": "nhỏ, tra được, thử được"}, {"t": "Giá xăng: vướng tin mới", "at": "vướng tin mới", "icon": "warning", "c": "err"}, {"t": "Hoá lớp 10: quá rộng", "at": "quá rộng", "icon": "cross", "c": "err"}, {"t": "Cắt nhỏ: “Vì sao muối tan?”", "at": "cắt nhỏ ra", "icon": "target", "c": 5, "s": "vừa một giờ"}], "board.title": "Hai cái được, hai cái vướng", "board.kicker": "ĐÁP ÁN"}
- beats: "thì hợp" → Lãi kép, bánh mì nở: hợp; "vướng tin mới" → Giá xăng: vướng tin mới; "quá rộng" → Hoá lớp 10: quá rộng; "cắt nhỏ ra" → Cắt nhỏ: “Vì sao muối tan?”

## Scene 14 — React

- type: react
- duration: 2.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cả môn hoá trong một giờ á!
- slots: {"react.pose": "oops", "react.caption": "*Cả môn hoá* một giờ á?"}

## Scene 15 — Code Ladder viết gì ở chặng một?

- type: board
- duration: 15.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trang giấy chặng một của Code Ladder chỉ có ba dòng. Mục tiêu: giải thích cho em lớp bốn vì sao có ngày và đêm, không nhìn tài liệu. Đã biết: Trái Đất quay. Chưa rõ: quay quanh cái gì thì sinh ra ngày đêm. Dòng chưa rõ quý nhất, lát nữa nhìn lại mới biết mình tiến được tới đâu.
- slots: {"board.layout": "chat", "board.items": [{"t": "Mục tiêu: giải thích cho em lớp 4 vì sao có ngày và đêm, không nhìn tài liệu.", "at": "Mục tiêu: giải thích", "who": "you"}, {"t": "Đã biết: Trái Đất quay.", "at": "Đã biết", "who": "you"}, {"t": "Chưa rõ: quay quanh cái gì thì sinh ra ngày đêm?", "at": "Chưa rõ: quay", "who": "you", "mark": "ok"}], "board.title": "Code Ladder viết gì ở chặng một?", "board.kicker": "XEM THẬT"}
- beats: "Mục tiêu: giải thích" → Mục tiêu: giải thích cho em lớp 4 vì sao có ngày và đêm, không nhìn tài liệu.; "Đã biết" → Đã biết: Trái Đất quay.; "Chưa rõ: quay" → Chưa rõ: quay quanh cái gì thì sinh ra ngày đêm?

## Scene 16 — Chặng hai: hiểu

- type: board
- duration: 17.78s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng hai, nhờ AI giải thích. Mình đi cùng Code Ladder, đang học lớp bảy, nhé. Bạn ấy nhắn: Tôi học lớp bảy, muốn hiểu vì sao có ngày và đêm, để giảng cho em lớp bốn. Giải thích tối đa sáu câu, dùng ví dụ quả cam và đèn pin. Chỗ nào không chắc thì nói là không chắc. Có mục tiêu, bối cảnh, đầu ra, đủ cả."
- slots: {"board.layout": "chat", "board.items": [{"t": "Tôi học lớp 7, muốn hiểu vì sao có ngày và đêm để giảng cho em lớp 4. Giải thích tối đa 6 câu, dùng ví dụ quả cam và đèn pin.", "who": "you", "at": "Tôi học lớp bảy"}, {"t": "Chỗ nào không chắc thì nói là không chắc.", "who": "you", "mark": "ok", "at": "Chỗ nào không chắc"}], "board.kicker": "CHẶNG HAI", "board.title": "Nhờ AI giải thích"}
- beats: "Tôi học lớp bảy" → Tôi học lớp 7, muốn hiểu vì sao có ngày và đêm để giảng cho em lớp 4. Giải thích tối đa 6 câu, dùng ví dụ quả cam và đèn pin.; "Chỗ nào không chắc" → Chỗ nào không chắc thì nói là không chắc.

## Scene 17 — Hỏi tiếp sao cho đỡ lan man?

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đọc xong mà vẫn lấn cấn thì hỏi tiếp thế nào? Đừng nhắn: giải thích thêm đi. Nó sẽ viết dài hơn, và bạn đọc thêm một trang nữa. Hãy chỉ đúng chỗ kẹt: câu ba nói Trái Đất tự quay, vậy sao mình không thấy chóng mặt? Hỏi trúng chỗ kẹt thì một câu trả lời ngắn là đủ.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hỏi chung chung", "at": "giải thích thêm đi", "icon": "cross", "c": "err", "l": ["“Giải thích thêm đi”", "Nhận thêm một trang"]}, {"t": "Chỉ đúng chỗ kẹt", "at": "chỉ đúng chỗ kẹt", "icon": "target", "c": "ok", "l": ["“Đất quay, sao không chóng mặt?”", "Câu trả lời ngắn là đủ"]}], "board.title": "Hỏi tiếp sao cho đỡ lan man?", "board.kicker": "KHI CHƯA HIỂU"}
- beats: "giải thích thêm đi" → Hỏi chung chung; "chỉ đúng chỗ kẹt" → Chỉ đúng chỗ kẹt

## Scene 18 — Quả cam và đèn pin

- type: board
- duration: 13.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ quả cam thì bạn làm thật được. Tắt đèn phòng. Bật đèn pin, chiếu vào quả cam. Nửa quay về phía đèn thì sáng, đó là ban ngày. Nửa bên kia tối, là ban đêm. Giờ xoay quả cam từ từ. Chỗ đang sáng đi dần vào tối. Đèn vẫn đứng yên suốt nhé.
- slots: {"board.layout": "flow", "board.items": [{"t": "Chiếu đèn pin", "at": "chiếu vào quả cam", "icon": "bulb", "c": 5}, {"t": "Nửa sáng", "at": "Nửa quay về", "icon": "eye", "c": "ok", "s": "ban ngày"}, {"t": "Nửa tối", "at": "Nửa bên kia", "icon": "clock", "c": 6, "s": "ban đêm"}, {"t": "Xoay quả cam", "at": "xoay quả cam", "icon": "repeat", "c": 2, "s": "sáng đi dần vào tối"}], "board.title": "Quả cam và đèn pin", "board.kicker": "LÀM THỬ TẠI CHỖ"}
- beats: "chiếu vào quả cam" → Chiếu đèn pin; "Nửa quay về" → Nửa sáng; "Nửa bên kia" → Nửa tối; "xoay quả cam" → Xoay quả cam

## Scene 19 — React

- type: react
- duration: 2.34s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đêm tới mà đèn có tắt đâu!
- slots: {"react.pose": "surprised", "react.caption": "Đèn *có tắt đâu*!"}

## Scene 20 — Chặng ba: bị hỏi

- type: board
- duration: 14.34s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng ba, để AI hỏi ngược lại mình. Prompt là: hỏi tôi bốn câu về phần này, từ dễ tới khó, từng câu một, và chờ tôi trả lời. Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay. Đừng bỏ câu cuối nhé. Xin luôn đáp án thì bạn chỉ đọc thêm một lần nữa thôi."
- slots: {"board.layout": "chat", "board.items": [{"t": "Hỏi tôi 4 câu về phần này, từ dễ tới khó. Hỏi từng câu một và chờ tôi trả lời.", "who": "you", "at": "hỏi tôi bốn câu"}, {"t": "Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay.", "who": "you", "mark": "ok", "at": "Nếu tôi sai"}], "board.kicker": "CHẶNG BA", "board.title": "Để AI hỏi mình"}
- beats: "hỏi tôi bốn câu" → Hỏi tôi 4 câu về phần này, từ dễ tới khó. Hỏi từng câu một và chờ tôi trả lời.; "Nếu tôi sai" → Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay.

## Scene 21 — “Cho tôi 5 câu hỏi kèm đáp án”

- type: board
- duration: 14.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều bạn nhắn thế này: cho tôi năm câu hỏi ôn về lãi kép, kèm đáp án. Mắt bạn sẽ trượt xuống đáp án trước khi kịp nghĩ. Sửa lại: hỏi tôi năm câu về lãi kép, từng câu một, chờ tôi trả lời, sai thì gợi ý trước. Vẫn năm câu đó, mà lần này bạn phải lục trong đầu mình.
- slots: {"board.layout": "chat", "board.items": [{"t": "Cho tôi 5 câu hỏi ôn về lãi kép, kèm đáp án.", "at": "kèm đáp án", "who": "you", "mark": "err"}, {"t": "Hỏi tôi 5 câu về lãi kép, từng câu một. Chờ tôi trả lời. Sai thì gợi ý trước.", "at": "từng câu một", "who": "you", "mark": "ok"}, {"t": "Câu 1: lãi kép khác lãi đơn ở đâu?", "at": "Vẫn năm câu đó", "who": "ai"}], "board.title": "“Cho tôi 5 câu hỏi kèm đáp án”", "board.kicker": "SỬA PROMPT"}
- beats: "kèm đáp án" → Cho tôi 5 câu hỏi ôn về lãi kép, kèm đáp án.; "từng câu một" → Hỏi tôi 5 câu về lãi kép, từng câu một. Chờ tôi trả lời. Sai thì gợi ý trước.; "Vẫn năm câu đó" → Câu 1: lãi kép khác lãi đơn ở đâu?

## Scene 22 — Trả lời sai rồi tự sửa

- type: board
- duration: 14.24s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới câu thứ ba, Code Ladder trả lời sai: có ngày và đêm là do Trái Đất đi quanh Mặt Trời. AI chỉ gợi ý: đi hết một vòng đó mất bao lâu? Một năm. Vậy một ngày một đêm không thể do chuyển động đó được. Bạn ấy tự sửa: là do Trái Đất tự quay quanh trục."
- slots: {"board.layout": "chat", "board.items": [{"t": "Có ngày và đêm là do Trái Đất đi quanh Mặt Trời.", "who": "you", "mark": "err", "at": "Trái Đất đi quanh Mặt Trời"}, {"t": "Đi hết một vòng quanh Mặt Trời mất bao lâu?", "who": "ai", "at": "mất bao lâu"}, {"t": "À, do Trái Đất tự quay!", "who": "you", "mark": "ok", "at": "tự quay quanh trục"}], "board.kicker": "CHẶNG BA", "board.title": "Trả lời sai rồi tự sửa"}
- beats: "Trái Đất đi quanh Mặt Trời" → Có ngày và đêm là do Trái Đất đi quanh Mặt Trời.; "mất bao lâu" → Đi hết một vòng quanh Mặt Trời mất bao lâu?; "tự quay quanh trục" → À, do Trái Đất tự quay!
- sound: sfx__ui__ding-success__v1 @ "tự quay quanh trục"

## Scene 23 — Phản ứng tự sửa

- type: react
- duration: 2.66s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Sai một lần, tự sửa luôn!"
- slots: {"react.pose": "cheer", "react.caption": "Sai một lần, *tự sửa* luôn!"}

## Scene 24 — Chặng bốn: dạy lại

- type: board
- duration: 11.82s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng bốn, bạn làm thầy. Prompt là: đóng vai học sinh lớp bốn, tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu. Đừng khen, đừng giảng thay tôi. Chatbot rất hay nhảy vào giảng thay. Khi đó cứ nhắc: bạn là học sinh, chỉ hỏi thôi."
- slots: {"board.layout": "chat", "board.items": [{"t": "Đóng vai học sinh lớp 4. Tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu, mỗi lần một câu. Đừng khen, đừng giảng thay tôi.", "who": "you", "at": "đóng vai học sinh lớp bốn"}, {"t": "Để tôi giải thích cho bạn nhé…", "who": "ai", "mark": "err", "at": "nhảy vào giảng thay"}, {"t": "Bạn là học sinh, chỉ hỏi thôi.", "who": "you", "mark": "ok", "at": "bạn là học sinh, chỉ"}], "board.kicker": "CHẶNG BỐN", "board.title": "Bạn giảng, AI làm học sinh"}
- beats: "đóng vai học sinh lớp bốn" → Đóng vai học sinh lớp 4. Tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu, mỗi lần một câu. Đừng khen, đừng giảng thay tôi.; "nhảy vào giảng thay" → Để tôi giải thích cho bạn nhé…; "bạn là học sinh, chỉ" → Bạn là học sinh, chỉ hỏi thôi.

## Scene 25 — “Buổi tối Mặt Trời tắt ạ?”

- type: board
- duration: 16.48s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Rồi học sinh hỏi: vậy buổi tối Mặt Trời tắt ạ? Code Ladder thử lần một: do Trái Đất tự quay quanh trục. Em hỏi lại: trục là gì ạ? Thử lần hai: Mặt Trời vẫn sáng, chỉ là mình đang ở nửa quả cam quay lưng lại với đèn. Em hiểu. Câu trả lời thứ hai không có trong đoạn AI viết, đó là của bạn ấy.
- slots: {"board.layout": "chat", "board.items": [{"t": "Vậy buổi tối Mặt Trời tắt ạ?", "at": "buổi tối Mặt Trời tắt", "who": "ai"}, {"t": "Do Trái Đất tự quay quanh trục.", "at": "tự quay quanh trục", "who": "you"}, {"t": "Trục là gì ạ?", "at": "trục là gì ạ", "who": "ai"}, {"t": "Mặt Trời vẫn sáng, mình đang ở nửa quả cam quay lưng lại với đèn.", "at": "Mặt Trời vẫn sáng", "who": "you", "mark": "ok"}], "board.title": "“Buổi tối Mặt Trời tắt ạ?”", "board.kicker": "XEM THẬT"}
- beats: "buổi tối Mặt Trời tắt" → Vậy buổi tối Mặt Trời tắt ạ?; "tự quay quanh trục" → Do Trái Đất tự quay quanh trục.; "trục là gì ạ" → Trục là gì ạ?; "Mặt Trời vẫn sáng" → Mặt Trời vẫn sáng, mình đang ở nửa quả cam quay lưng lại với đèn.

## Scene 26 — Kiểm chứng ba chi tiết

- type: board
- duration: 16.42s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Vẫn ở chặng bốn, chọn ba chi tiết rồi mở sách ra tra. Ngày đêm do Trái Đất tự quay quanh trục: sách giáo khoa viết vậy, khớp. Đi quanh Mặt Trời hết khoảng một năm: khớp. Còn một câu về tốc độ quay ở Hà Nội mà AI đưa thêm, tìm không thấy nguồn, nên bỏ. Nhớ là tra trong sách, đừng hỏi lại chatbot."
- slots: {"board.layout": "rows", "board.items": [{"t": "Ngày đêm do Trái Đất tự quay", "s": "sách giáo khoa: khớp", "icon": "check", "c": "ok", "at": "Trái Đất tự quay"}, {"t": "Quanh Mặt Trời hết khoảng một năm", "s": "sách giáo khoa: khớp", "icon": "check", "c": "ok", "at": "khoảng một năm"}, {"t": "Một câu về tốc độ quay ở Hà Nội", "s": "không tìm thấy nguồn: bỏ", "icon": "question", "c": "warn", "at": "tốc độ quay ở Hà Nội"}], "board.kicker": "CHẶNG BỐN", "board.title": "Kiểm chứng ba chi tiết"}
- beats: "Trái Đất tự quay" → Ngày đêm do Trái Đất tự quay; "khoảng một năm" → Quanh Mặt Trời hết khoảng một năm; "tốc độ quay ở Hà Nội" → Một câu về tốc độ quay ở Hà Nội

## Scene 27 — Ba chi tiết nào đáng tra?

- type: board
- duration: 14.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bài giảng có cả chục chi tiết, vì sao lại chọn ba cái đó? Hỏi một câu: chi tiết này sai thì bài giảng có đổ không? Nguyên nhân sinh ra ngày đêm: sai là đổ hết. Một vòng quanh Mặt Trời mất một năm: cũng đổ, vì mình dựa vào đó để sửa lỗi. Còn quả cam to hay nhỏ thì thôi.
- slots: {"board.layout": "rows", "board.items": [{"t": "Nguyên nhân sinh ra ngày đêm", "at": "Nguyên nhân", "icon": "search", "c": "warn", "s": "sai là đổ hết: tra"}, {"t": "Một vòng quanh Mặt Trời: một năm", "at": "Một vòng", "icon": "search", "c": "warn", "s": "mình dựa vào đó: tra"}, {"t": "Quả cam to hay nhỏ", "at": "quả cam to", "icon": "cross", "c": 6, "s": "không ảnh hưởng: bỏ qua"}], "board.title": "Ba chi tiết nào đáng tra?", "board.kicker": "CÁCH CHỌN"}
- beats: "Nguyên nhân" → Nguyên nhân sinh ra ngày đêm; "Một vòng" → Một vòng quanh Mặt Trời: một năm; "quả cam to" → Quả cam to hay nhỏ

## Scene 28 — React

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Quả cam to nhỏ kệ nó!
- slots: {"react.pose": "happy", "react.caption": "*Quả cam* to nhỏ kệ nó!"}

## Scene 29 — Chặng năm: không có AI

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng năm, đóng chatbot, viết ra những gì còn nhớ. Code Ladder viết được năm câu, giải thích được vì sao có ngày và đêm. Nhưng tới chỗ vì sao mùa hè ngày lại dài hơn, thì bí. Đó là chỗ còn hổng, và cũng là chủ đề cho lần sau."
- slots: {"board.layout": "rows", "board.items": [{"t": "Giải thích được", "s": "vì sao có ngày và đêm", "icon": "check", "c": "ok", "at": "giải thích được"}, {"t": "Còn hổng", "s": "vì sao mùa hè ngày dài hơn", "icon": "question", "c": "warn", "at": "mùa hè ngày lại dài hơn"}, {"t": "Học tiếp sau", "icon": "target", "c": 6, "at": "lần sau"}], "board.kicker": "CHẶNG NĂM", "board.title": "Đóng chatbot, viết từ trí nhớ"}
- beats: "giải thích được" → Giải thích được; "mùa hè ngày lại dài hơn" → Còn hổng; "lần sau" → Học tiếp sau

## Scene 30 — Năm câu viết khi đã tắt máy

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đây là phần Code Ladder viết khi đã tắt chatbot. Mặt Trời luôn sáng. Trái Đất tự quay quanh trục. Nửa quay về phía Mặt Trời là ngày. Nửa quay lưng lại là đêm. Quay hết một vòng là một ngày đêm. Câu nào cũng ngắn, có chỗ hơi vụng, nhưng toàn bộ là chữ của bạn ấy.
- slots: {"board.layout": "rows", "board.items": [{"t": "Mặt Trời luôn sáng.", "at": "Mặt Trời luôn sáng", "icon": "pencil", "c": 1}, {"t": "Trái Đất tự quay quanh trục.", "at": "Trái Đất tự quay", "icon": "pencil", "c": 1}, {"t": "Nửa quay về phía Mặt Trời là ngày.", "at": "là ngày", "icon": "pencil", "c": 1}, {"t": "Nửa quay lưng lại là đêm.", "at": "là đêm", "icon": "pencil", "c": 1}, {"t": "Quay hết một vòng: một ngày đêm.", "at": "một ngày đêm", "icon": "pencil", "c": 1}], "board.title": "Năm câu viết khi đã tắt máy", "board.kicker": "XEM THẬT"}
- beats: "Mặt Trời luôn sáng" → Mặt Trời luôn sáng.; "Trái Đất tự quay" → Trái Đất tự quay quanh trục.; "là ngày" → Nửa quay về phía Mặt Trời là ngày.; "là đêm" → Nửa quay lưng lại là đêm.; "một ngày đêm" → Quay hết một vòng: một ngày đêm.

## Scene 31 — Bí thì đừng mở chatbot vội

- type: board
- duration: 13.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đang viết mà bí thì sao? Tay sẽ muốn mở chatbot ra ngay. Khoan đã. Để một dấu hỏi vào chỗ đó, rồi viết tiếp phần còn lại. Cố nhớ thêm một phút nữa. Hết giờ mới được mở ra so. Những dấu hỏi còn lại trên giấy chính là danh sách học cho lần sau.
- slots: {"board.layout": "flow", "board.items": [{"t": "Để dấu hỏi", "at": "một dấu hỏi", "icon": "question", "c": "warn"}, {"t": "Viết tiếp", "at": "viết tiếp", "icon": "pencil", "c": 1}, {"t": "Nhớ thêm 1 phút", "at": "thêm một phút", "icon": "clock", "c": 2}, {"t": "Mới mở ra so", "at": "mở ra so", "icon": "eye", "c": "ok"}], "board.title": "Bí thì đừng mở chatbot vội", "board.kicker": "KHI BÍ"}
- beats: "một dấu hỏi" → Để dấu hỏi; "viết tiếp" → Viết tiếp; "thêm một phút" → Nhớ thêm 1 phút; "mở ra so" → Mới mở ra so

## Scene 32 — Phản ứng chỗ hổng

- type: react
- duration: 2.16s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Có chỗ hổng mới là học thật!"
- slots: {"react.pose": "happy", "react.caption": "Có chỗ hổng là *học thật*!"}

## Scene 33 — Ai đã làm phần nào

- type: board
- duration: 12.64s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Nhìn lại cả buổi xem ai đã làm phần nào. AI đã giải thích, đặt câu hỏi, và đóng vai người học. Còn Code Ladder thì trả lời, giảng lại, tra sách, và tự viết phần cuối. Những việc phải nhớ và phải nghĩ đều nằm ở phía người học."
- slots: {"board.layout": "versus", "board.items": [{"t": "AI", "icon": "robot", "l": ["Giải thích", "Đặt câu hỏi", "Đóng vai người học"], "c": 2, "at": "AI đã giải thích"}, {"t": "Code Ladder", "icon": "person", "l": ["Trả lời", "Giảng lại", "Tra sách", "Viết phần cuối"], "c": 1, "at": "Còn Code Ladder"}], "board.kicker": "NHÌN LẠI", "board.title": "Ai đã làm phần nào?"}
- beats: "AI đã giải thích" → AI; "Còn Code Ladder" → Code Ladder

## Scene 34 — Nhật ký học

- type: board
- duration: 16.42s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tất cả ghi vào một trang nhật ký học. Trong đó có mục tiêu một câu, ít nhất ba prompt đã dùng, bảng kiểm chứng, và phần viết lại khi không có AI. Cuối trang, ghi mình giải thích được gì, còn hổng gì, và AI đã giúp phần nào. Một trang nhật ký toàn chữ đã hiểu, thường là dấu hiệu bạn chưa làm chặng năm."
- slots: {"board.layout": "cards", "board.items": [{"t": "Mục tiêu một câu", "icon": "target", "at": "mục tiêu một câu"}, {"t": "Ít nhất ba prompt", "icon": "chat", "at": "ba prompt"}, {"t": "Bảng kiểm chứng", "icon": "search", "at": "bảng kiểm chứng"}, {"t": "Phần viết không có AI", "icon": "pencil", "at": "viết lại khi không có AI"}, {"t": "Được gì, hổng gì", "icon": "question", "at": "còn hổng gì"}, {"t": "AI giúp phần nào", "icon": "robot", "at": "AI đã giúp phần nào"}], "board.title": "Nhật ký học gồm gì?"}
- beats: "mục tiêu một câu" → Mục tiêu một câu; "ba prompt" → Ít nhất ba prompt; "bảng kiểm chứng" → Bảng kiểm chứng; "viết lại khi không có AI" → Phần viết không có AI; "còn hổng gì" → Được gì, hổng gì; "AI đã giúp phần nào" → AI giúp phần nào

## Scene 35 — Tự chấm

- type: board
- duration: 16.92s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Viết xong thì tự chấm. Mục tiêu có gọn trong một câu, với động từ làm được như giải thích, vẽ, tính không? Ba chi tiết có nguồn bạn đã mở ra chưa? Có ghi ít nhất một chỗ hổng không? Và trong prompt có lọt thông tin riêng của người khác không? Chỗ nào chưa đạt thì làm lại đúng chặng đó, không cần làm lại từ đầu."
- slots: {"board.layout": "cards", "board.items": [{"t": "Mục tiêu", "s": "một câu, có động từ làm được", "icon": "target", "at": "Mục tiêu"}, {"t": "Kiểm chứng", "s": "ba chi tiết, có nguồn đã mở", "icon": "search", "at": "Ba chi tiết"}, {"t": "Trung thực", "s": "có ít nhất một chỗ hổng", "icon": "heart", "at": "một chỗ hổng"}, {"t": "Riêng tư", "s": "không có thông tin của người khác", "icon": "lock", "at": "thông tin riêng"}], "board.kicker": "TỰ CHẤM", "board.title": "Tự chấm cuốn nhật ký"}
- beats: "Mục tiêu" → Mục tiêu; "Ba chi tiết" → Kiểm chứng; "một chỗ hổng" → Trung thực; "thông tin riêng" → Riêng tư

## Scene 36 — Bắt lỗi một cuốn nhật ký

- type: board
- duration: 17.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tới lượt bạn làm giám khảo. Có một cuốn nhật ký thế này. Ba prompt đều là: giải thích thêm. Bảng kiểm chứng, cột nguồn ghi: đã hỏi lại chatbot. Phần cuối ghi: đã hiểu hết. Nhìn thì đủ mục, mà có ba chỗ cần sửa. Bạn tìm thử nhé.
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Prompt: “giải thích thêm” × 3", "at": "giải thích thêm", "icon": "chat", "c": 1}, {"t": "Nguồn: “đã hỏi lại chatbot”", "at": "đã hỏi lại chatbot", "icon": "robot", "c": 2}, {"t": "Cuối trang: “đã hiểu hết”", "at": "đã hiểu hết", "icon": "heart", "c": 3}], "board.title": "Bắt lỗi một cuốn nhật ký", "board.kicker": "THỬ NGAY"}
- beats: "giải thích thêm" → Prompt: “giải thích thêm” × 3; "đã hỏi lại chatbot" → Nguồn: “đã hỏi lại chatbot”; "đã hiểu hết" → Cuối trang: “đã hiểu hết”

## Scene 37 — Ba chỗ cần sửa

- type: board
- duration: 14.42s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chỗ một: thiếu prompt để AI hỏi mình, và prompt để mình dạy lại. Chỗ hai: nguồn phải nằm ngoài chatbot, như sách hoặc trang chính thức. Chỗ ba: đã hiểu hết, nghĩa là chưa làm chặng năm, hoặc làm rồi mà chưa dám ghi chỗ hổng. Ghi ra không ai chê đâu.
- slots: {"board.layout": "rows", "board.items": [{"t": "Thêm “hỏi tôi” và “tôi giảng”", "at": "Chỗ một", "icon": "chat", "c": "ok"}, {"t": "Nguồn: sách, trang chính thức", "at": "Chỗ hai", "icon": "book", "c": "ok"}, {"t": "Làm chặng năm, ghi chỗ hổng", "at": "Chỗ ba", "icon": "pencil", "c": "ok"}], "board.title": "Ba chỗ cần sửa", "board.kicker": "ĐÁP ÁN"}
- beats: "Chỗ một" → Thêm “hỏi tôi” và “tôi giảng”; "Chỗ hai" → Nguồn: sách, trang chính thức; "Chỗ ba" → Làm chặng năm, ghi chỗ hổng

## Scene 38 — React

- type: react
- duration: 2.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ghi chỗ hổng ra, nhẹ người ghê!
- slots: {"react.pose": "happy", "react.caption": "Ghi ra là *nhẹ người*!"}

## Scene 39 — Ba lỗi hay gặp

- type: board
- duration: 18.24s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có ba lỗi hay gặp. Một, xin luôn đáp án của câu hỏi ôn. Hãy viết câu trả lời của mình ra trước, rồi mới xem. Hai, kiểm chứng bằng cách hỏi lại chatbot. Đó đâu phải nguồn ngoài, hãy mở sách hoặc trang chính thức. Ba, chọn chủ đề quá rộng, tới chặng hai đã hết giờ. Hãy thu nhỏ lại, tới khi mục tiêu vừa trong một câu."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xin luôn đáp án câu hỏi ôn", "s": "sửa: viết câu trả lời ra trước", "icon": "cross", "c": "err", "at": "xin luôn đáp án"}, {"t": "Kiểm chứng bằng cách hỏi lại AI", "s": "sửa: mở sách, mở trang chính thức", "icon": "cross", "c": "err", "at": "kiểm chứng bằng cách hỏi lại"}, {"t": "Chọn chủ đề quá rộng", "s": "sửa: thu nhỏ tới khi vừa một câu", "icon": "cross", "c": "err", "at": "chọn chủ đề quá rộng"}], "board.kicker": "LỖI HAY GẶP", "board.title": "Ba chỗ dễ trượt"}
- beats: "xin luôn đáp án" → Xin luôn đáp án câu hỏi ôn; "kiểm chứng bằng cách hỏi lại" → Kiểm chứng bằng cách hỏi lại AI; "chọn chủ đề quá rộng" → Chọn chủ đề quá rộng

## Scene 40 — Thử ngay

- type: board
- duration: 14.36s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn, với chủ đề vòng tuần hoàn của nước. Hãy viết ba prompt. Prompt thứ nhất để hiểu bài. Prompt thứ hai để AI hỏi bạn. Prompt thứ ba để bạn dạy lại. Gợi ý nhé: mỗi prompt đều nên có một câu ngăn AI làm thay bạn. Bấm dừng video, viết xong rồi xem tiếp."
- slots: {"board.layout": "rows", "board.items": [{"t": "Prompt hiểu", "s": "tôi học lớp ____, muốn ____, tối đa ____ câu", "icon": "book", "at": "để hiểu bài"}, {"t": "Prompt bị hỏi", "s": "hỏi tôi 4 câu, ____; nếu tôi sai thì ____", "icon": "question", "at": "để AI hỏi bạn"}, {"t": "Prompt dạy lại", "s": "đóng vai ____; tôi giảng, bạn ____", "icon": "people", "at": "để bạn dạy lại"}], "board.kicker": "THỬ NGAY", "board.title": "Vòng tuần hoàn của nước"}
- beats: "để hiểu bài" → Prompt hiểu; "để AI hỏi bạn" → Prompt bị hỏi; "để bạn dạy lại" → Prompt dạy lại

## Scene 41 — Chữa bài

- type: board
- duration: 20.32s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Đây là đáp án mẫu. Prompt một: Tôi học lớp sáu, muốn vẽ và giải thích vòng tuần hoàn của nước, tối đa sáu câu. Prompt hai: hỏi tôi bốn câu, từng câu một, chờ tôi trả lời, sai thì gợi ý trước. Prompt ba: đóng vai bạn cùng lớp chưa học bài này, hỏi lại chỗ khó hiểu, đừng giảng thay. Tới chặng năm, đóng chatbot, vẽ lại hình từ trí nhớ, rồi mới so với sách."
- slots: {"board.layout": "rows", "board.items": [{"t": "Lớp 6, vẽ và giải thích, 6 câu", "icon": "book", "c": "ok", "at": "Tôi học lớp sáu"}, {"t": "Từng câu một, sai thì gợi ý trước", "icon": "question", "c": "ok", "at": "từng câu một"}, {"t": "Bạn cùng lớp, chỉ hỏi lại", "icon": "people", "c": "ok", "at": "bạn cùng lớp"}], "board.kicker": "ĐÁP ÁN", "board.title": "Ba prompt mẫu"}
- beats: "Tôi học lớp sáu" → Lớp 6, vẽ và giải thích, 6 câu; "từng câu một" → Từng câu một, sai thì gợi ý trước; "bạn cùng lớp" → Bạn cùng lớp, chỉ hỏi lại

## Scene 42 — Hai ngày sau, quên mất một nửa

- type: board
- duration: 12.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai ngày sau bạn viết lại, và quên mất một nửa. Buổi học hỏng rồi à? Không hề. Quên là chuyện bình thường. Và chính lúc bạn cố lục lại trong đầu, trí nhớ được giữ lâu hơn. Bạn chỉ học lại đúng nửa bị quên, rồi vài ngày sau thử thêm lần nữa.
- slots: {"board.layout": "chat", "board.items": [{"t": "Hai ngày thôi mà quên mất một nửa!", "at": "quên mất một nửa", "who": "you"}, {"t": "Bình thường. Cố nhớ lại giúp nhớ lâu hơn.", "at": "cố lục lại", "who": "ai"}, {"t": "Học lại đúng nửa bị quên, vài ngày sau thử nữa.", "at": "học lại đúng nửa", "who": "you", "mark": "ok"}], "board.title": "Hai ngày sau, quên mất một nửa", "board.kicker": "NÓI THẬT VỚI NHAU"}
- beats: "quên mất một nửa" → Hai ngày thôi mà quên mất một nửa!; "cố lục lại" → Bình thường. Cố nhớ lại giúp nhớ lâu hơn.; "học lại đúng nửa" → Học lại đúng nửa bị quên, vài ngày sau thử nữa.

## Scene 43 — Kể năm chặng, kèm một câu dặn

- type: board
- duration: 15.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trước khi tóm lại, bạn kể năm chặng theo thứ tự nhé. Mỗi chặng thêm một câu: ở đó mình phải làm gì. Chặng nào kể chưa ra thì tua lại đúng chặng đó. Đây cũng là một lần tập đóng sách rồi kể lại đấy.
- hold: 5s
- slots: {"board.layout": "flow", "board.items": [{"t": "Chặng 1", "at": "kể năm chặng", "icon": "question", "c": 1}, {"t": "Chặng 2", "at": "theo thứ tự", "icon": "question", "c": 2}, {"t": "Chặng 3", "at": "Mỗi chặng thêm", "icon": "question", "c": 3}, {"t": "Chặng 4", "at": "phải làm gì", "icon": "question", "c": 5}, {"t": "Chặng 5", "at": "tua lại", "icon": "question", "c": 6}], "board.title": "Kể năm chặng, kèm một câu dặn", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "kể năm chặng" → Chặng 1; "theo thứ tự" → Chặng 2; "Mỗi chặng thêm" → Chặng 3; "phải làm gì" → Chặng 4; "tua lại" → Chặng 5

## Scene 44 — Tóm lại

- type: board
- duration: 13.94s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. Khi học, để AI hỏi và nghe, còn bạn nhớ lại và giải thích. Tra ba chi tiết quan trọng trong sách. Rồi đóng chatbot, viết lại bằng lời của mình. Hai ngày sau, thử viết lại lần nữa mà không nhìn nhật ký, bạn sẽ biết mình còn nhớ tới đâu."
- slots: {"board.layout": "rows", "board.items": [{"t": "AI hỏi và nghe, bạn giải thích", "icon": "chat", "at": "AI hỏi và nghe"}, {"t": "Tra ba chi tiết trong sách", "icon": "book", "at": "Tra ba chi tiết"}, {"t": "Đóng chatbot rồi viết lại", "icon": "lock", "at": "đóng chatbot"}, {"t": "Hai ngày sau, viết lại lần nữa", "icon": "calendar", "at": "Hai ngày sau"}], "board.kicker": "TÓM LẠI", "board.title": "Mang về bốn ý"}
- beats: "AI hỏi và nghe" → AI hỏi và nghe, bạn giải thích; "Tra ba chi tiết" → Tra ba chi tiết trong sách; "đóng chatbot" → Đóng chatbot rồi viết lại; "Hai ngày sau" → Hai ngày sau, viết lại lần nữa

## Scene 45 — Bài tiếp

- type: cta
- duration: 12.76s
- transition_in: xfade
- layout: is-wide, thẻ bài kế tiếp rộng 1600 px
- camera: drift
- voiceover: "Vậy là các bạn đã đi hết chặng đầu tiên: hiểu AI, dùng AI, và kiểm tra được AI. Chặng sau, mình sẽ bắt đầu gọi AI từ code, và bạn cần biết một chút Python trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Gọi AI từ code"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__closed-book__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 4 | sfx__ui__error-buzz__v1 | "không nói lại được" |
| 13 | sfx__ui__ding-success__v1 | "tự quay quanh trục" |
