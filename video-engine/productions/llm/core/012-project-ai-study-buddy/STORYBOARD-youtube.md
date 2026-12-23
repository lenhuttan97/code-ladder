---
format: youtube
lesson: tracks/llm/core/L0-beginner/012-project-ai-study-buddy/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.2s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "Bạn học với AI cả buổi, đọc tới đâu hiểu tới đó. Tắt máy đi, có người hỏi lại, thì không nói được câu nào. Vì sao vậy?"
- slots: {"hook.text": "Học với AI: hiểu hết, sao vẫn quên?"}

## Scene 2 — Hứa

- type: title
- duration: 10.3s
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
- duration: 14.2s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chuyện này có lý do. Khi đọc một lời giải thích trôi chảy, bạn rất dễ thấy mình đã hiểu. Tắt máy đi, bạn lại không nói lại được. Cảm giác hiểu lúc đó đến từ câu chữ của AI, chưa phải từ đầu bạn. Hiểu khi đang đọc, và tự nói lại được, là hai chuyện khác nhau."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đang đọc", "icon": "eye", "l": ["Câu chữ trôi chảy", "Thấy hiểu hết"], "c": 1, "at": "đọc một lời giải thích"}, {"t": "Tắt máy", "icon": "brain", "l": ["Không nói lại được"], "c": "err", "at": "Tắt máy đi"}], "board.kicker": "CÁI BẪY"}
- beats: "đọc một lời giải thích" → hiện Đang đọc; "Tắt máy đi" → hiện Tắt máy
- sound: sfx__ui__error-buzz__v1 @ "không nói lại được"

## Scene 5 — Phản ứng màn hình

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Cảm giác hiểu là của màn hình!"
- slots: {"react.pose": "oops", "react.caption": "Hiểu là của *màn hình*!"}

## Scene 6 — Đóng sách rồi kể lại

- type: analogy
- duration: 12.4s
- transition_in: xfade
- layout: is-wide, nhãn trái, hình phải
- camera: drift
- voiceover: "Muốn biết mình nhớ thật hay chưa, cách làm giống như đóng sách rồi kể lại. Lúc sách còn mở, cái gì cũng quen. Đóng sách lại, bạn phải tự nhớ, tự tìm lời để giải thích. Kể tới đâu mà ấp úng, thì biết ngay chỗ đó mình chưa chắc."
- slots: {"analogy.illustration": ["illus__object__closed-book__v1"], "analogy.label": "Đóng sách rồi kể lại", "analogy.kicker": "Giống như"}

## Scene 7 — Đổi vai

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Vì vậy, bài này đổi vai một chút. AI giữ vai người hỏi và người nghe. Còn việc nhớ lại và giải thích là của bạn. Nếu bạn chỉ cần kết quả, nhờ AI làm là được. Nhưng khi học, thứ bạn cần chính là việc làm ra kết quả đó."
- slots: {"board.layout": "versus", "board.items": [{"t": "AI", "icon": "robot", "l": ["Người hỏi", "Người nghe"], "c": 2, "at": "AI giữ vai"}, {"t": "Bạn", "icon": "person", "l": ["Nhớ lại", "Giải thích"], "c": 1, "at": "Còn việc nhớ lại"}], "board.kicker": "ĐỔI VAI"}
- beats: "AI giữ vai" → hiện AI; "Còn việc nhớ lại" → hiện Bạn

## Scene 8 — Năm chặng

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Cả buổi học có năm chặng. Chặng một, chọn chủ đề, năm phút. Chặng hai, hiểu, mười lăm phút. Chặng ba, bị hỏi, mười phút. Chặng bốn, dạy lại và kiểm chứng, hai mươi phút. Chặng năm, mười phút không có AI. Chặng cuối là chặng quyết định, nó cho biết kiến thức đang nằm trong đầu bạn, hay ở màn hình."
- slots: {"board.layout": "flow", "board.items": [{"t": "Chọn", "s": "5 phút", "icon": "target", "at": "chọn chủ đề"}, {"t": "Hiểu", "s": "15 phút", "icon": "book", "at": "hiểu"}, {"t": "Bị hỏi", "s": "10 phút", "icon": "question", "at": "bị hỏi"}, {"t": "Dạy lại, tra", "s": "20 phút", "icon": "people", "at": "dạy lại"}, {"t": "Không có AI", "s": "10 phút", "icon": "lock", "c": 6, "at": "không có AI"}], "board.title": "Năm chặng, khoảng 60 phút"}
- beats: "chọn chủ đề" → hiện Chọn; "hiểu" → hiện Hiểu; "bị hỏi" → hiện Bị hỏi; "dạy lại" → hiện Dạy lại, tra; "không có AI" → hiện Không có AI

## Scene 9 — Chọn chủ đề

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng một, chọn chủ đề. Chủ đề tốt thì nhỏ, và có nguồn để tra. Ví dụ, vì sao có ngày và đêm. Lịch sử thế giới thì quá rộng, học một giờ không hết. Bệnh của người thân thì riêng tư, và rủi ro cao. Chọn xong, viết mục tiêu một câu, và ghi ra những gì bạn đã biết. Chặng này chưa dùng AI."
- slots: {"board.layout": "rows", "board.items": [{"t": "Hợp: vì sao có ngày và đêm", "s": "nhỏ, có sách giáo khoa để tra", "icon": "check", "c": "ok", "at": "vì sao có ngày và đêm"}, {"t": "Quá rộng: lịch sử thế giới", "icon": "cross", "c": "err", "at": "Lịch sử thế giới"}, {"t": "Riêng tư: bệnh của người thân", "icon": "cross", "c": "err", "at": "Bệnh của người thân"}], "board.kicker": "CHẶNG MỘT"}
- beats: "vì sao có ngày và đêm" → hiện Hợp: vì sao có ngày và đêm; "Lịch sử thế giới" → hiện Quá rộng: lịch sử thế giới; "Bệnh của người thân" → hiện Riêng tư: bệnh của người thân

## Scene 10 — Phản ứng chưa dùng AI

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Chặng này chưa bật AI nhé!"
- slots: {"react.pose": "point", "react.caption": "Chặng này *chưa bật* AI!"}

## Scene 11 — Chặng hai: hiểu

- type: board
- duration: 16.5s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng hai, nhờ AI giải thích. Mình đi cùng Code Ladder, đang học lớp bảy, nhé. Bạn ấy nhắn: Tôi học lớp bảy, muốn hiểu vì sao có ngày và đêm, để giảng cho em lớp bốn. Giải thích tối đa sáu câu, dùng ví dụ quả cam và đèn pin. Chỗ nào không chắc thì nói là không chắc. Có mục tiêu, bối cảnh, đầu ra, đủ cả."
- slots: {"board.layout": "chat", "board.items": [{"t": "Tôi học lớp 7, muốn hiểu vì sao có ngày và đêm để giảng cho em lớp 4. Giải thích tối đa 6 câu, dùng ví dụ quả cam và đèn pin.", "who": "you", "at": "Tôi học lớp bảy"}, {"t": "Chỗ nào không chắc thì nói là không chắc.", "who": "you", "mark": "ok", "at": "Chỗ nào không chắc"}], "board.kicker": "CHẶNG HAI"}
- beats: "Tôi học lớp bảy" → hiện Tôi học lớp 7, muốn hiểu vì sa; "Chỗ nào không chắc" → hiện Chỗ nào không chắc thì nói là 

## Scene 12 — Chặng ba: bị hỏi

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng ba, để AI hỏi ngược lại mình. Prompt là: hỏi tôi bốn câu về phần này, từ dễ tới khó, từng câu một, và chờ tôi trả lời. Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay. Đừng bỏ câu cuối nhé. Xin luôn đáp án thì bạn chỉ đọc thêm một lần nữa thôi."
- slots: {"board.layout": "chat", "board.items": [{"t": "Hỏi tôi 4 câu về phần này, từ dễ tới khó. Hỏi từng câu một và chờ tôi trả lời.", "who": "you", "at": "hỏi tôi bốn câu"}, {"t": "Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay.", "who": "you", "mark": "ok", "at": "Nếu tôi sai"}], "board.kicker": "CHẶNG BA"}
- beats: "hỏi tôi bốn câu" → hiện Hỏi tôi 4 câu về phần này, từ ; "Nếu tôi sai" → hiện Nếu tôi sai, gợi ý một câu, đừ

## Scene 13 — Trả lời sai rồi tự sửa

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới câu thứ ba, Code Ladder trả lời sai: có ngày và đêm là do Trái Đất đi quanh Mặt Trời. AI chỉ gợi ý: đi hết một vòng đó mất bao lâu? Một năm. Vậy một ngày một đêm không thể do chuyển động đó được. Bạn ấy tự sửa: là do Trái Đất tự quay quanh trục."
- slots: {"board.layout": "chat", "board.items": [{"t": "Có ngày và đêm là do Trái Đất đi quanh Mặt Trời.", "who": "you", "mark": "err", "at": "Trái Đất đi quanh Mặt Trời"}, {"t": "Đi hết một vòng quanh Mặt Trời mất bao lâu?", "who": "ai", "at": "mất bao lâu"}, {"t": "Một năm… Vậy là do Trái Đất tự quay quanh trục!", "who": "you", "mark": "ok", "at": "tự quay quanh trục"}], "board.kicker": "CHẶNG BA"}
- beats: "Trái Đất đi quanh Mặt Trời" → hiện Có ngày và đêm là do Trái Đất ; "mất bao lâu" → hiện Đi hết một vòng quanh Mặt Trời; "tự quay quanh trục" → hiện Một năm… Vậy là do Trái Đất tự
- sound: sfx__ui__ding-success__v1 @ "tự quay quanh trục"

## Scene 14 — Phản ứng tự sửa

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Sai một lần, tự sửa luôn!"
- slots: {"react.pose": "cheer", "react.caption": "Sai một lần, *tự sửa* luôn!"}

## Scene 15 — Chặng bốn: dạy lại

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng bốn, bạn làm thầy. Prompt là: đóng vai học sinh lớp bốn, tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu. Đừng khen, đừng giảng thay tôi. Thế là học sinh hỏi: vậy buổi tối Mặt Trời tắt ạ? Code Ladder phải nghĩ ra một cách nói mới, và nhờ thế hiểu chắc hơn. Nếu AI nhảy vào giảng thay, cứ nhắc: bạn là học sinh, chỉ hỏi thôi."
- slots: {"board.layout": "chat", "board.items": [{"t": "Đóng vai học sinh lớp 4. Tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu, mỗi lần một câu. Đừng khen, đừng giảng thay tôi.", "who": "you", "at": "đóng vai học sinh lớp bốn"}, {"t": "Vậy buổi tối Mặt Trời tắt ạ?", "who": "ai", "at": "Mặt Trời tắt"}], "board.kicker": "CHẶNG BỐN"}
- beats: "đóng vai học sinh lớp bốn" → hiện Đóng vai học sinh lớp 4. Tôi s; "Mặt Trời tắt" → hiện Vậy buổi tối Mặt Trời tắt ạ?

## Scene 16 — Kiểm chứng ba chi tiết

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Vẫn ở chặng bốn, chọn ba chi tiết rồi mở sách ra tra. Ngày đêm do Trái Đất tự quay quanh trục: sách giáo khoa viết vậy, khớp. Đi quanh Mặt Trời hết khoảng một năm: khớp. Còn một câu về tốc độ quay ở Hà Nội mà AI đưa thêm, tìm không thấy nguồn, nên bỏ. Nhớ là tra trong sách, đừng hỏi lại chatbot."
- slots: {"board.layout": "rows", "board.items": [{"t": "Ngày đêm do Trái Đất tự quay", "s": "sách giáo khoa: khớp", "icon": "check", "c": "ok", "at": "Trái Đất tự quay"}, {"t": "Quanh Mặt Trời hết khoảng một năm", "s": "sách giáo khoa: khớp", "icon": "check", "c": "ok", "at": "khoảng một năm"}, {"t": "Một câu về tốc độ quay ở Hà Nội", "s": "không tìm thấy nguồn: bỏ", "icon": "question", "c": "warn", "at": "tốc độ quay ở Hà Nội"}], "board.kicker": "CHẶNG BỐN", "board.title": "Kiểm chứng ba chi tiết"}
- beats: "Trái Đất tự quay" → hiện Ngày đêm do Trái Đất tự quay; "khoảng một năm" → hiện Quanh Mặt Trời hết khoảng một ; "tốc độ quay ở Hà Nội" → hiện Một câu về tốc độ quay ở Hà Nộ

## Scene 17 — Chặng năm: không có AI

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng năm, đóng chatbot, viết ra những gì còn nhớ. Code Ladder viết được năm câu, giải thích được vì sao có ngày và đêm. Nhưng tới chỗ vì sao mùa hè ngày lại dài hơn, thì bí. Đó là chỗ còn hổng, và cũng là chủ đề cho lần sau."
- slots: {"board.layout": "rows", "board.items": [{"t": "Giải thích được", "s": "vì sao có ngày và đêm", "icon": "check", "c": "ok", "at": "giải thích được"}, {"t": "Còn hổng", "s": "vì sao mùa hè ngày dài hơn", "icon": "question", "c": "warn", "at": "mùa hè ngày lại dài hơn"}, {"t": "Lần sau học tiếp chỗ này", "icon": "target", "c": 6, "at": "lần sau"}], "board.kicker": "CHẶNG NĂM"}
- beats: "giải thích được" → hiện Giải thích được; "mùa hè ngày lại dài hơn" → hiện Còn hổng; "lần sau" → hiện Lần sau học tiếp chỗ này

## Scene 18 — Phản ứng chỗ hổng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Có chỗ hổng mới là học thật!"
- slots: {"react.pose": "happy", "react.caption": "Có chỗ hổng là *học thật*!"}

## Scene 19 — Ai đã làm phần nào

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Nhìn lại cả buổi xem ai đã làm phần nào. AI đã giải thích, đặt câu hỏi, và đóng vai người học. Còn Code Ladder thì trả lời, giảng lại, tra sách, và tự viết phần cuối. Những việc phải nhớ và phải nghĩ đều nằm ở phía người học."
- slots: {"board.layout": "versus", "board.items": [{"t": "AI", "icon": "robot", "l": ["Giải thích", "Đặt câu hỏi", "Đóng vai người học"], "c": 2, "at": "AI đã giải thích"}, {"t": "Code Ladder", "icon": "person", "l": ["Trả lời", "Giảng lại", "Tra sách", "Viết phần cuối"], "c": 1, "at": "Còn Code Ladder"}], "board.kicker": "NHÌN LẠI"}
- beats: "AI đã giải thích" → hiện AI; "Còn Code Ladder" → hiện Code Ladder

## Scene 20 — Nhật ký học

- type: board
- duration: 16.0s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tất cả ghi vào một trang nhật ký học. Trong đó có mục tiêu một câu, ít nhất ba prompt đã dùng, bảng kiểm chứng, và phần viết lại khi không có AI. Cuối trang, ghi mình giải thích được gì, còn hổng gì, và AI đã giúp phần nào. Một trang nhật ký toàn chữ đã hiểu, thường là dấu hiệu bạn chưa làm chặng năm."
- slots: {"board.layout": "cards", "board.items": [{"t": "Mục tiêu một câu", "icon": "target", "at": "mục tiêu một câu"}, {"t": "Ít nhất ba prompt", "icon": "chat", "at": "ba prompt"}, {"t": "Bảng kiểm chứng", "icon": "search", "at": "bảng kiểm chứng"}, {"t": "Phần viết không có AI", "icon": "pencil", "at": "viết lại khi không có AI"}, {"t": "Được gì, hổng gì", "icon": "question", "at": "còn hổng gì"}, {"t": "AI giúp phần nào", "icon": "robot", "at": "AI đã giúp phần nào"}], "board.title": "Nhật ký học gồm gì?"}
- beats: "mục tiêu một câu" → hiện Mục tiêu một câu; "ba prompt" → hiện Ít nhất ba prompt; "bảng kiểm chứng" → hiện Bảng kiểm chứng; "viết lại khi không có AI" → hiện Phần viết không có AI; "còn hổng gì" → hiện Được gì, hổng gì; "AI đã giúp phần nào" → hiện AI giúp phần nào

## Scene 21 — Tự chấm

- type: board
- duration: 16.5s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Viết xong thì tự chấm. Mục tiêu có gọn trong một câu, với động từ làm được như giải thích, vẽ, tính không? Ba chi tiết có nguồn bạn đã mở ra chưa? Có ghi ít nhất một chỗ hổng không? Và trong prompt có lọt thông tin riêng của người khác không? Chỗ nào chưa đạt thì làm lại đúng chặng đó, không cần làm lại từ đầu."
- slots: {"board.layout": "cards", "board.items": [{"t": "Mục tiêu", "s": "một câu, có động từ làm được", "icon": "target", "at": "Mục tiêu"}, {"t": "Kiểm chứng", "s": "ba chi tiết, có nguồn đã mở", "icon": "search", "at": "Ba chi tiết"}, {"t": "Trung thực", "s": "có ít nhất một chỗ hổng", "icon": "heart", "at": "một chỗ hổng"}, {"t": "Riêng tư", "s": "không có thông tin của người khác", "icon": "lock", "at": "thông tin riêng"}], "board.kicker": "TỰ CHẤM"}
- beats: "Mục tiêu" → hiện Mục tiêu; "Ba chi tiết" → hiện Kiểm chứng; "một chỗ hổng" → hiện Trung thực; "thông tin riêng" → hiện Riêng tư

## Scene 22 — Ba lỗi hay gặp

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có ba lỗi hay gặp. Một, xin luôn đáp án của câu hỏi ôn. Hãy viết câu trả lời của mình ra trước, rồi mới xem. Hai, kiểm chứng bằng cách hỏi lại chatbot. Đó đâu phải nguồn ngoài, hãy mở sách hoặc trang chính thức. Ba, chọn chủ đề quá rộng, tới chặng hai đã hết giờ. Hãy thu nhỏ lại, tới khi mục tiêu vừa trong một câu."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xin luôn đáp án câu hỏi ôn", "s": "sửa: viết câu trả lời ra trước", "icon": "cross", "c": "err", "at": "xin luôn đáp án"}, {"t": "Kiểm chứng bằng cách hỏi lại AI", "s": "sửa: mở sách, mở trang chính thức", "icon": "cross", "c": "err", "at": "kiểm chứng bằng cách hỏi lại"}, {"t": "Chọn chủ đề quá rộng", "s": "sửa: thu nhỏ tới khi vừa một câu", "icon": "cross", "c": "err", "at": "chọn chủ đề quá rộng"}], "board.kicker": "LỖI HAY GẶP"}
- beats: "xin luôn đáp án" → hiện Xin luôn đáp án câu hỏi ôn; "kiểm chứng bằng cách hỏi lại" → hiện Kiểm chứng bằng cách hỏi lại A; "chọn chủ đề quá rộng" → hiện Chọn chủ đề quá rộng

## Scene 23 — Thử ngay

- type: board
- duration: 14.0s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn, với chủ đề vòng tuần hoàn của nước. Hãy viết ba prompt. Prompt thứ nhất để hiểu bài. Prompt thứ hai để AI hỏi bạn. Prompt thứ ba để bạn dạy lại. Gợi ý nhé: mỗi prompt đều nên có một câu ngăn AI làm thay bạn. Bấm dừng video, viết xong rồi xem tiếp."
- slots: {"board.layout": "rows", "board.items": [{"t": "Prompt hiểu", "s": "tôi học lớp ____, muốn ____, tối đa ____ câu", "icon": "book", "at": "để hiểu bài"}, {"t": "Prompt bị hỏi", "s": "hỏi tôi 4 câu, ____; nếu tôi sai thì ____", "icon": "question", "at": "để AI hỏi bạn"}, {"t": "Prompt dạy lại", "s": "đóng vai ____; tôi giảng, bạn ____", "icon": "people", "at": "để bạn dạy lại"}], "board.kicker": "THỬ NGAY", "board.title": "Vòng tuần hoàn của nước"}
- beats: "để hiểu bài" → hiện Prompt hiểu; "để AI hỏi bạn" → hiện Prompt bị hỏi; "để bạn dạy lại" → hiện Prompt dạy lại

## Scene 24 — Chữa bài

- type: board
- duration: 18.5s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Đây là đáp án mẫu. Prompt một: Tôi học lớp sáu, muốn vẽ và giải thích vòng tuần hoàn của nước, tối đa sáu câu. Prompt hai: hỏi tôi bốn câu, từng câu một, chờ tôi trả lời, sai thì gợi ý trước. Prompt ba: đóng vai bạn cùng lớp chưa học bài này, hỏi lại chỗ khó hiểu, đừng giảng thay. Tới chặng năm, đóng chatbot, vẽ lại hình từ trí nhớ, rồi mới so với sách."
- slots: {"board.layout": "rows", "board.items": [{"t": "Lớp 6, vẽ và giải thích, 6 câu", "icon": "book", "c": "ok", "at": "Tôi học lớp sáu"}, {"t": "Từng câu một, sai thì gợi ý trước", "icon": "question", "c": "ok", "at": "từng câu một"}, {"t": "Bạn cùng lớp, chỉ hỏi lại", "icon": "people", "c": "ok", "at": "bạn cùng lớp"}], "board.kicker": "ĐÁP ÁN"}
- beats: "Tôi học lớp sáu" → hiện Lớp 6, vẽ và giải thích, 6 câu; "từng câu một" → hiện Từng câu một, sai thì gợi ý tr; "bạn cùng lớp" → hiện Bạn cùng lớp, chỉ hỏi lại

## Scene 25 — Tóm lại

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. Khi học, để AI hỏi và nghe, còn bạn nhớ lại và giải thích. Tra ba chi tiết quan trọng trong sách. Rồi đóng chatbot, viết lại bằng lời của mình. Hai ngày sau, thử viết lại lần nữa mà không nhìn nhật ký, bạn sẽ biết mình còn nhớ tới đâu."
- slots: {"board.layout": "rows", "board.items": [{"t": "AI hỏi và nghe, bạn giải thích", "icon": "chat", "at": "AI hỏi và nghe"}, {"t": "Tra ba chi tiết trong sách", "icon": "book", "at": "Tra ba chi tiết"}, {"t": "Đóng chatbot rồi viết lại", "icon": "lock", "at": "đóng chatbot"}, {"t": "Hai ngày sau, viết lại lần nữa", "icon": "calendar", "at": "Hai ngày sau"}], "board.kicker": "TÓM LẠI"}
- beats: "AI hỏi và nghe" → hiện AI hỏi và nghe, bạn giải thích; "Tra ba chi tiết" → hiện Tra ba chi tiết trong sách; "đóng chatbot" → hiện Đóng chatbot rồi viết lại; "Hai ngày sau" → hiện Hai ngày sau, viết lại lần nữa

## Scene 26 — Bài tiếp

- type: cta
- duration: 10.1s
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
