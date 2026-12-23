---
format: youtube
lesson: tracks/llm/core/L0-beginner/002-how-llm-works/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: LLM đọc chữ thế nào, viết từng token ra sao và học từ đâu -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 6.04s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn sửa lỗi cho AI, nó xin lỗi rất lịch sự. Hôm sau mở lại, nó sai y như cũ. Vì sao vậy?
- slots: {"hook.text": "Sửa lỗi cho AI rồi, sao mai nó vẫn sai?"}

## Scene 2 — Title

- type: title
- duration: 11.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Để trả lời, mình sẽ mở nắp một LLM ra xem. Xong video này, bạn sẽ biết nó đọc chữ thế nào, viết từng chữ ra sao, và nó học được những thứ đó từ lúc nào. Không cần biết lập trình.
- slots: {"title.kicker": "LLM #002", "title.title": "LLM hoạt động thế nào?", "title.sub": "Đọc: token → Viết: vòng lặp → Học: ba giai đoạn"}

## Scene 3 — Intro

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — LLM nằm ở đâu?

- type: board
- duration: 13.02s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhắc lại nhanh bài trước. AI tạo sinh tính xác suất, rồi chọn. Loại làm việc với chữ gọi là LLM, tức là mô hình ngôn ngữ lớn. Hôm nay mình xem riêng loại này, vì nó nằm bên trong các ứng dụng chat bạn dùng mỗi ngày.
- slots: {"board.layout": "flow", "board.items": [{"t": "AI tạo sinh", "s": "tính xác suất rồi chọn", "at": "AI tạo sinh", "icon": "data"}, {"t": "LLM", "s": "loại làm việc với chữ", "at": "LLM", "icon": "book"}, {"t": "Ứng dụng chat", "s": "có LLM ở bên trong", "at": "ứng dụng chat", "icon": "chat"}], "board.title": "LLM nằm ở đâu?", "board.kicker": "NHẮC LẠI"}
- beats: "AI tạo sinh" → AI tạo sinh; "LLM" → LLM; "ứng dụng chat" → Ứng dụng chat

## Scene 5 — Token: mẩu chữ LLM đọc

- type: board
- duration: 10.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần một: nó đọc chữ thế nào? Bạn đọc theo từng từ. LLM thì không, câu được cắt thành những mẩu nhỏ, gọi là token. Token có thể là cả từ, một mảnh của từ, hoặc chỉ là một dấu câu.
- slots: {"board.layout": "cards", "board.items": [{"t": "Cả từ", "s": "từ hay gặp", "at": "cả từ", "icon": "book"}, {"t": "Một mảnh từ", "s": "từ hiếm bị cắt ra", "at": "một mảnh của từ", "icon": "file"}, {"t": "Dấu câu", "s": "dấu phẩy, dấu chấm", "at": "dấu câu", "icon": "pencil"}], "board.title": "Token: mẩu chữ LLM đọc", "board.kicker": "PHẦN 1"}
- beats: "cả từ" → Cả từ; "một mảnh của từ" → Một mảnh từ; "dấu câu" → Dấu câu

## Scene 6 — unwatched = 3 token

- type: board
- duration: 12.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ từ unwatched trong tiếng Anh, nghĩa là không ai xem. Nó có thể bị cắt thành ba token: un, watch, và ed. Nhờ cắt mảnh như vậy, gặp một từ chưa thấy bao giờ, mô hình vẫn đọc được, vì từng mảnh thì nó quen rồi.
- slots: {"board.layout": "flow", "board.items": [{"t": "un", "at": "ba token"}, {"t": "watch", "at": "watch"}, {"t": "ed", "at": "và ed"}, {"t": "đọc được", "s": "dù từ lạ", "at": "vẫn đọc được", "c": "ok", "icon": "check"}], "board.title": "unwatched = 3 token", "board.kicker": "VÍ DỤ"}
- beats: "ba token" → un; "watch" → watch; "và ed" → ed; "vẫn đọc được" → đọc được

## Scene 7 — Token ≠ từ

- type: board
- duration: 12.68s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nên nhớ: một token không phải là một từ. Với tiếng Anh, khoảng bốn trăm token mới bằng ba trăm từ. Tiếng Việt thì tỉ lệ khác, nên đừng lấy số từ làm số token. Muốn biết chính xác thì phải dùng công cụ đếm của chính mô hình đó.
- slots: {"board.layout": "big", "board.items": [{"t": "400", "s": "token tiếng Anh", "at": "bốn trăm token"}, {"t": "≈ 300", "s": "từ tiếng Anh", "at": "ba trăm từ", "c": 2}], "board.title": "Token ≠ từ", "board.kicker": "PHẦN 1"}
- beats: "bốn trăm token" → 400; "ba trăm từ" → ≈ 300

## Scene 8 — 600 từ là mấy token?

- type: board
- duration: 15.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tính thử một bài cho quen. Bạn có một bài viết tiếng Anh dài sáu trăm từ. Lúc nãy mình có bốn trăm token cho ba trăm từ. Vậy sáu trăm từ thì khoảng bao nhiêu token? Bạn nhẩm trong đầu trước đã.
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Bài viết tiếng Anh: 600 từ", "at": "sáu trăm từ", "icon": "file", "c": 1}, {"t": "300 từ ≈ 400 token", "at": "bốn trăm token", "icon": "scale", "c": 2, "s": "tỉ lệ vừa học"}, {"t": "600 từ ≈ ? token", "at": "khoảng bao nhiêu", "icon": "question", "c": 3}], "board.title": "600 từ là mấy token?", "board.kicker": "CÙNG LÀM"}
- beats: "sáu trăm từ" → Bài viết tiếng Anh: 600 từ; "bốn trăm token" → 300 từ ≈ 400 token; "khoảng bao nhiêu" → 600 từ ≈ ? token

## Scene 9 — Khoảng 800 token

- type: board
- duration: 14.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Số từ gấp đôi thì số token cũng gấp đôi, nên khoảng tám trăm. Con số này là ước lượng thôi, nhưng nó có ích. Giới hạn độ dài của AI tính bằng token chứ không tính bằng từ, nên lần tới bạn thấy chữ token trong ứng dụng thì biết nó đang đếm cái gì.
- slots: {"board.layout": "big", "board.items": [{"t": "≈ 800", "at": "tám trăm", "icon": "check", "c": "ok", "s": "token cho 600 từ tiếng Anh"}], "board.title": "Khoảng 800 token", "board.kicker": "ĐÁP ÁN"}
- beats: "tám trăm" → ≈ 800

## Scene 10 — React

- type: react
- duration: 2.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cắt xong rồi thì sao nữa?
- slots: {"react.pose": "thinking", "react.caption": "Cắt xong rồi *sao nữa*?"}

## Scene 11 — Analogy

- type: analogy
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần hai: nó viết ra sao? Giống như bàn phím điện thoại của bạn. Bạn gõ hôm nay trời, bàn phím gợi ý vài chữ có thể đứng tiếp. Bạn chọn một chữ, nó lại gợi ý chữ sau nữa. LLM cũng làm việc đó, nhưng đọc cả đoạn dài và đoán giỏi hơn rất nhiều.
- slots: {"analogy.illustration": ["illus__object__keyboard-suggest__v1"], "analogy.label": "Đoán chữ tiếp theo", "analogy.kicker": "Giống như là"}

## Scene 12 — Vòng lặp bốn bước

- type: board
- duration: 11.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cụ thể, nó lặp đi lặp lại bốn bước nhỏ. Một, đọc toàn bộ token đang có. Hai, tính xác suất cho mọi token có thể đứng tiếp. Ba, chọn một token. Bốn, gắn token đó vào cuối, rồi quay lại bước một.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc hết", "at": "Một, đọc", "icon": "eye"}, {"t": "Tính xác suất", "at": "Hai, tính", "icon": "data"}, {"t": "Chọn một", "at": "Ba, chọn", "icon": "target"}, {"t": "Gắn vào cuối", "at": "Bốn, gắn", "icon": "pencil"}], "board.title": "Vòng lặp bốn bước", "board.loop": true, "board.kicker": "PHẦN 2"}
- beats: "Một, đọc" → Đọc hết; "Hai, tính" → Tính xác suất; "Ba, chọn" → Chọn một; "Bốn, gắn" → Gắn vào cuối

## Scene 13 — Hôm nay trời rất ___

- type: board
- duration: 13.16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chạy thử một vòng nhé. Câu đang có là hôm nay trời rất, chấm chấm chấm. Bước hai cho ra bảng điểm. Đẹp, bốn mươi lăm phần trăm. Nóng, hai mươi lăm. Lạnh, hai mươi. Mưa, tám. Bàn, hai. Giả sử lần này nó chọn trúng chữ nóng.
- slots: {"board.layout": "bars", "board.items": [{"t": "đẹp", "at": "Đẹp, bốn mươi lăm", "v": 45}, {"t": "nóng", "at": "Nóng, hai mươi lăm", "v": 25, "pick": true}, {"t": "lạnh", "at": "Lạnh, hai mươi", "v": 20}, {"t": "mưa", "at": "Mưa, tám", "v": 8}, {"t": "bàn", "at": "Bàn, hai", "v": 2}], "board.title": "Hôm nay trời rất ___", "board.note": "số minh hoạ, dùng cả từ làm token cho dễ đọc", "board.kicker": "VÒNG 1"}
- beats: "Đẹp, bốn mươi lăm" → đẹp; "Nóng, hai mươi lăm" → nóng; "Lạnh, hai mươi" → lạnh; "Mưa, tám" → mưa; "Bàn, hai" → bàn

## Scene 14 — Vòng 2 đọc lại cả câu

- type: board
- duration: 11.16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ câu mới là hôm nay trời rất nóng. Nó đọc lại cả câu này, và tính một bảng điểm mới hoàn toàn. Sau chữ nóng thì những chữ hợp sẽ khác hẳn sau chữ đẹp. Mỗi chữ được chọn trở thành đầu vào cho lần đoán sau.
- slots: {"board.layout": "rows", "board.items": [{"t": "Hôm nay trời rất ___", "s": "bảng điểm 1"}, {"t": "Hôm nay trời rất nóng ___", "s": "bảng điểm 2, tính lại từ đầu", "at": "hôm nay trời rất nóng"}, {"t": "Chữ trước dẫn chữ sau", "s": "chọn khác đi là câu đi hướng khác", "at": "Mỗi chữ được chọn", "c": 6}], "board.title": "Vòng 2 đọc lại cả câu", "board.kicker": "PHẦN 2"}
- beats: "hôm nay trời rất nóng" → Hôm nay trời rất nóng ___; "Mỗi chữ được chọn" → Chữ trước dẫn chữ sau

## Scene 15 — Mẹ nấu ___

- type: board
- duration: 17.44s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ bạn làm mô hình nhé. Câu đang có: mẹ nấu. Bảng điểm là cơm, sáu mươi phần trăm. Phở, hai mươi lăm. Canh, mười lăm. Lần này nó chọn phở. Hỏi bạn: việc đầu tiên nó làm ngay sau đó là gì, và bảng điểm tiếp theo có giống bảng này không?
- hold: 4s
- slots: {"board.layout": "bars", "board.items": [{"t": "cơm", "at": "cơm, sáu mươi", "c": 5, "v": 60}, {"t": "phở", "at": "Phở, hai mươi lăm", "c": 2, "v": 25}, {"t": "canh", "at": "Canh, mười lăm", "c": 1, "v": 15}], "board.title": "Mẹ nấu ___", "board.kicker": "CÙNG LÀM", "board.note": "số minh hoạ"}
- beats: "cơm, sáu mươi" → cơm; "Phở, hai mươi lăm" → phở; "Canh, mười lăm" → canh

## Scene 16 — Mẹ nấu phở ___

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nó gắn chữ phở vào cuối, thành mẹ nấu phở. Rồi đọc lại cả câu, và tính bảng mới. Bảng này khác hẳn: sau mẹ nấu phở thì chữ bò hay chữ gà hợp hơn, còn chữ cơm thì gần như hết cửa. Đổi một chữ là cả đoạn sau rẽ sang hướng khác.
- slots: {"board.layout": "flow", "board.items": [{"t": "Gắn “phở”", "at": "gắn chữ phở", "icon": "pencil", "c": 1, "s": "vào cuối câu"}, {"t": "Đọc lại", "at": "đọc lại cả câu", "icon": "eye", "c": 2, "s": "“Mẹ nấu phở ___”"}, {"t": "Bảng mới", "at": "bảng mới", "icon": "data", "c": "ok", "s": "“bò”, “gà” hợp hơn"}], "board.title": "Mẹ nấu phở ___", "board.kicker": "ĐÁP ÁN"}
- beats: "gắn chữ phở" → Gắn “phở”; "đọc lại cả câu" → Đọc lại; "bảng mới" → Bảng mới

## Scene 17 — React

- type: react
- duration: 2.06s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đổi một chữ, rẽ một hướng!
- slots: {"react.pose": "surprised", "react.caption": "Một chữ, *một hướng*!"}

## Scene 18 — Khi nào thì dừng?

- type: board
- duration: 11.54s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy khi nào nó dừng? Có hai trường hợp. Một là nó chọn trúng một token đặc biệt, mang nghĩa hết rồi. Hai là câu trả lời chạm giới hạn độ dài. Vì thế thỉnh thoảng bạn thấy AI trả lời bị cụt giữa chừng.
- slots: {"board.layout": "cards", "board.items": [{"t": "Gặp token “hết”", "s": "mô hình tự kết thúc", "at": "Một là", "icon": "check", "c": "ok"}, {"t": "Chạm giới hạn độ dài", "s": "câu bị cụt giữa chừng", "at": "Hai là", "icon": "warning", "c": "warn"}], "board.title": "Khi nào thì dừng?", "board.kicker": "PHẦN 2"}
- beats: "Một là" → Gặp token “hết”; "Hai là" → Chạm giới hạn độ dài

## Scene 19 — Chỉ học đúng năm câu

- type: board
- duration: 14.02s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nãy giờ mình cứ nói bảng điểm. Vậy điểm đó ở đâu ra? Mình làm một cái máy đoán chữ tí hon, chỉ cần giấy bút. Cả đời nó được đọc đúng năm câu này thôi. Bạn nhìn xem, sau chữ tôi thường là chữ gì?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "tôi thích học lập trình", "at": "điểm đó ở đâu", "icon": "book", "c": 1}, {"t": "tôi thích ăn phở", "at": "máy đoán chữ", "icon": "book", "c": 1}, {"t": "tôi thích học tiếng Anh", "at": "giấy bút", "icon": "book", "c": 1}, {"t": "tôi muốn ăn phở", "at": "năm câu này", "icon": "book", "c": 1}, {"t": "hôm nay tôi học lập trình", "at": "nhìn xem", "icon": "book", "c": 1}], "board.title": "Chỉ học đúng năm câu", "board.kicker": "LÀM BẰNG TAY"}
- beats: "điểm đó ở đâu" → tôi thích học lập trình; "máy đoán chữ" → tôi thích ăn phở; "giấy bút" → tôi thích học tiếng Anh; "năm câu này" → tôi muốn ăn phở; "nhìn xem" → hôm nay tôi học lập trình

## Scene 20 — Đếm chữ đứng sau “tôi”

- type: board
- duration: 10.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đếm thôi. Sau chữ tôi, chữ thích xuất hiện ba lần, muốn một lần, học một lần. Tổng cộng năm lần. Vậy thích được sáu mươi phần trăm, hai chữ kia mỗi chữ hai mươi. Đó, bạn vừa tự tay làm ra một bảng điểm.
- slots: {"board.layout": "bars", "board.items": [{"t": "thích", "at": "chữ thích", "c": 5, "v": 60}, {"t": "muốn", "at": "muốn một lần", "c": 2, "v": 20}, {"t": "học", "at": "học một lần", "c": 1, "v": 20}], "board.title": "Đếm chữ đứng sau “tôi”", "board.kicker": "LÀM BẰNG TAY", "board.note": "3, 1 và 1 lần trên tổng 5 lần"}
- beats: "chữ thích" → thích; "muốn một lần" → muốn; "học một lần" → học

## Scene 21 — Máy tí hon tự viết một câu

- type: board
- duration: 14.56s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cho nó viết thử, lần nào cũng lấy chữ gặp nhiều nhất. Từ tôi, nó ra thích. Sau thích, chữ học hay gặp nhất. Sau học là lập. Sau lập là trình. Ghép lại thành: tôi thích học lập trình. Không ai soạn sẵn câu này cho nó, nó ghép từng chữ mà ra.
- slots: {"board.layout": "flow", "board.items": [{"t": "tôi", "at": "Từ tôi", "c": 1}, {"t": "thích", "at": "ra thích", "c": 2}, {"t": "học", "at": "chữ học", "c": 3}, {"t": "lập", "at": "là lập", "c": 5}, {"t": "trình", "at": "là trình", "c": "ok"}], "board.title": "Máy tí hon tự viết một câu", "board.kicker": "LÀM BẰNG TAY"}
- beats: "Từ tôi" → tôi; "ra thích" → thích; "chữ học" → học; "là lập" → lập; "là trình" → trình

## Scene 22 — React

- type: react
- duration: 2.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ơ, nó viết được thật kìa!
- slots: {"react.pose": "surprised", "react.caption": "Nó *viết được* thật!"}

## Scene 23 — Máy tí hon và LLM thật

- type: board
- duration: 14.06s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tất nhiên nó chưa phải LLM. Máy tí hon chỉ nhìn đúng một chữ phía trước và chỉ biết đếm. LLM thật đọc cả đoạn dài, và có hàng tỷ con số được chỉnh lúc học. Nhưng hai bên giống nhau ở một điểm lớn: học từ dữ liệu nào thì viết theo dữ liệu đó.
- slots: {"board.layout": "versus", "board.items": [{"t": "Máy tí hon", "at": "Máy tí hon", "icon": "pencil", "c": 1, "l": ["Nhìn một chữ phía trước", "Chỉ biết đếm"]}, {"t": "LLM thật", "at": "LLM thật", "icon": "chip", "c": 5, "l": ["Đọc cả đoạn dài", "Hàng tỷ con số được chỉnh"]}], "board.title": "Máy tí hon và LLM thật", "board.kicker": "SO SÁNH"}
- beats: "Máy tí hon" → Máy tí hon; "LLM thật" → LLM thật

## Scene 24 — Gặp chữ chưa thấy bao giờ

- type: board
- duration: 14.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ mình làm khó nó: sau chữ xin là gì? Năm câu kia không có chữ xin nào, nên máy tí hon chịu, nó nói không biết. LLM thật thì khác. Nó luôn có một bảng điểm, nên nó vẫn chọn một chữ và viết tiếp, nghe rất xuôi, kể cả khi nó đang thiếu thông tin.
- slots: {"board.layout": "chat", "board.items": [{"t": "Sau chữ “xin” là gì?", "at": "sau chữ xin", "who": "you"}, {"t": "Máy tí hon: không biết.", "at": "nó nói không biết", "who": "ai"}, {"t": "LLM thật: vẫn chọn một chữ và viết tiếp…", "at": "vẫn chọn một chữ", "who": "ai", "mark": "err"}], "board.title": "Gặp chữ chưa thấy bao giờ", "board.kicker": "THỬ LÀM KHÓ NÓ"}
- beats: "sau chữ xin" → Sau chữ “xin” là gì?; "nó nói không biết" → Máy tí hon: không biết.; "vẫn chọn một chữ" → LLM thật: vẫn chọn một chữ và viết tiếp…

## Scene 25 — Không có kho câu trả lời

- type: board
- duration: 10.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều bạn hay hình dung mô hình soạn sẵn cả câu rồi mới gõ, hoặc mở kho ra lấy một câu có sẵn. Trong máy không có cái kho nào như vậy. Câu trả lời là bản vừa được viết, từng token một.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "soạn sẵn cả câu", "l": ["Tra câu trả lời trong kho", "Soạn sẵn rồi mới gõ"], "icon": "cross", "c": "err"}, {"t": "Thực ra", "at": "bản vừa được viết", "l": ["Viết mới từng token", "Viết được câu chưa ai viết"], "icon": "check", "c": "ok"}], "board.title": "Không có kho câu trả lời", "board.kicker": "HIỂU LẦM"}
- beats: "soạn sẵn cả câu" → Hay nghĩ; "bản vừa được viết" → Thực ra

## Scene 26 — React

- type: react
- duration: 2.42s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hèn gì hỏi hai lần ra hai câu!
- slots: {"react.pose": "happy", "react.caption": "Hèn gì mỗi lần *một khác*!"}

## Scene 27 — Lấy cao nhất mãi thì sao?

- type: board
- duration: 11.54s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn có thể hỏi: sao không luôn lấy chữ điểm cao nhất cho chắc? Làm vậy thì câu ổn định, nhưng viết đoạn dài nó dễ lặp lại chính mình. Bốc thăm theo điểm thì câu đa dạng hơn, đổi lại mỗi lần hỏi có thể ra một câu khác.
- slots: {"board.layout": "versus", "board.title": "Lấy cao nhất mãi thì sao?", "board.kicker": "PHẦN 2", "board.items": [{"t": "Luôn lấy cao nhất", "at": "luôn lấy chữ", "l": ["Câu ổn định", "Đoạn dài dễ lặp lại"], "icon": "target", "c": 1}, {"t": "Bốc theo điểm", "at": "Bốc thăm theo điểm", "l": ["Câu đa dạng hơn", "Mỗi lần có thể một khác"], "icon": "repeat", "c": 5}]}
- beats: "luôn lấy chữ" → Luôn lấy cao nhất; "Bốc thăm theo điểm" → Bốc theo điểm

## Scene 28 — Temperature: nút chỉnh độ thoáng

- type: board
- duration: 13.34s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bước chọn có một cái nút chỉnh, tên là temperature, dịch ra là nhiệt độ. Vặn thấp, nó gần như luôn lấy chữ điểm cao nhất, câu ổn định, dễ đoán. Vặn cao, những chữ điểm thấp có thêm cơ hội, câu đa dạng hơn, nhưng cũng dễ lạc đề hơn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Vặn thấp", "at": "Vặn thấp", "l": ["Gần như luôn “đẹp”", "Ổn định, dễ đoán"], "icon": "target", "c": 1}, {"t": "Vặn cao", "at": "Vặn cao", "l": ["“lạnh”, “mưa” có cơ hội", "Đa dạng, dễ lạc đề"], "icon": "repeat", "c": 5}], "board.title": "Temperature: nút chỉnh độ thoáng", "board.kicker": "PHẦN 2"}
- beats: "Vặn thấp" → Vặn thấp; "Vặn cao" → Vặn cao

## Scene 29 — Hỏi ba lần, hôm nay trời rất ___

- type: board
- duration: 12.54s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử hỏi ba lần với bảng điểm hôm nay trời rất. Vặn thấp thì ra: đẹp, đẹp, rồi lại đẹp. Vặn cao thì có thể ra đẹp, lần sau ra lạnh, lần sau nữa ra mưa. Bảng điểm vẫn là một bảng đó, chỉ có cách chọn là thoáng hơn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Vặn thấp", "at": "Vặn thấp", "icon": "target", "c": 1, "l": ["đẹp · đẹp · đẹp"]}, {"t": "Vặn cao", "at": "Vặn cao", "icon": "repeat", "c": 5, "l": ["đẹp · lạnh · mưa"]}], "board.title": "Hỏi ba lần, hôm nay trời rất ___", "board.kicker": "CHẠY THỬ", "board.note": "ví dụ minh hoạ"}
- beats: "Vặn thấp" → Vặn thấp; "Vặn cao" → Vặn cao

## Scene 30 — 10 tên cho quán cà phê

- type: board
- duration: 13.88s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tình huống thật nhé. Bạn sắp mở quán cà phê, cần mười cái tên thật khác nhau để chọn. Bạn muốn vặn nút này thấp hay cao? Và bạn có dùng luôn cái tên đầu tiên nó đưa không?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Cần: 10 cái tên khác nhau", "at": "mười cái tên", "icon": "pencil", "c": 1}, {"t": "Vặn thấp hay cao?", "at": "thấp hay cao", "icon": "question", "c": 2}, {"t": "Lấy luôn tên đầu tiên?", "at": "dùng luôn", "icon": "question", "c": 3}], "board.title": "10 tên cho quán cà phê", "board.kicker": "CÙNG LÀM"}
- beats: "mười cái tên" → Cần: 10 cái tên khác nhau; "thấp hay cao" → Vặn thấp hay cao?; "dùng luôn" → Lấy luôn tên đầu tiên?

## Scene 31 — Vặn cao, rồi tự chọn lọc

- type: board
- duration: 10.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vặn cao, vì bạn cần đa dạng. Để thấp thì mười cái tên dễ na ná nhau. Còn cái tên đầu tiên thì đừng vội lấy. Vặn cao cũng kéo theo vài tên lạc đề, nên việc chọn lọc vẫn là của bạn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Để cao", "at": "Vặn cao, vì", "icon": "repeat", "c": "ok", "l": ["Nhiều hướng khác nhau", "Có vài tên lạc đề"]}, {"t": "Để thấp", "at": "Để thấp thì", "icon": "target", "c": "warn", "l": ["Ổn định", "Mười tên na ná nhau"]}], "board.title": "Vặn cao, rồi tự chọn lọc", "board.kicker": "ĐÁP ÁN"}
- beats: "Vặn cao, vì" → Để cao; "Để thấp thì" → Để thấp

## Scene 32 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Quán mình tên gì giờ ta?
- slots: {"react.pose": "thinking", "react.caption": "Quán mình *tên gì* giờ?"}

## Scene 33 — Tìm mãi không thấy nút này?

- type: board
- duration: 15.71s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có thể bạn đang mở ứng dụng ra tìm cái nút này. Thường là không thấy đâu, vì nhà cung cấp đã đặt sẵn. Vài mô hình mới còn không cho chỉnh. Gemini từ bản ba chấm sáu Flash thì bỏ qua số bạn đặt. Claude bản dành cho lập trình viên thì bỏ hẳn nút này. Bạn chỉ cần nhớ ý tưởng là đủ.
- slots: {"board.layout": "cards", "board.items": [{"t": "Ứng dụng chat", "at": "đã đặt sẵn", "icon": "lock", "c": 1, "s": "đã đặt sẵn, thường không hiện"}, {"t": "Gemini 3.6 Flash trở đi", "at": "Gemini từ", "icon": "gear", "c": 2, "s": "bỏ qua số bạn đặt"}, {"t": "Claude API", "at": "bỏ hẳn", "icon": "cross", "c": 3, "s": "bỏ hẳn nút này"}], "board.title": "Tìm mãi không thấy nút này?", "board.kicker": "TRONG THỰC TẾ", "board.note": "theo tài liệu của hãng, xem tháng 12/2026"}
- beats: "đã đặt sẵn" → Ứng dụng chat; "Gemini từ" → Gemini 3.6 Flash trở đi; "bỏ hẳn" → Claude API

## Scene 34 — Đúng hay sai?

- type: board
- duration: 13.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử ngay nhé. Bạn của bạn nói: vặn temperature thấp thì AI trả lời đúng hơn. Câu đó đúng hay sai? Bạn nghĩ ba giây, và thử tự nêu lý do cho mình. Gợi ý: nhìn lại hai cột vừa rồi.
- hold: 3s
- slots: {"board.layout": "chat", "board.items": [{"t": "Temperature thấp thì AI trả lời đúng hơn!", "at": "vặn temperature thấp", "who": "you"}, {"t": "Đúng hay sai nhỉ?", "at": "đúng hay sai", "who": "ai"}], "board.title": "Đúng hay sai?", "board.kicker": "THỬ NGAY"}
- beats: "vặn temperature thấp" → Temperature thấp thì AI trả lời đúng hơn!; "đúng hay sai" → Đúng hay sai nhỉ?

## Scene 35 — Ổn định không phải là đúng

- type: board
- duration: 10.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đáp án là sai. Vặn thấp chỉ làm câu trả lời ổn định hơn. Nếu chữ điểm cao nhất là chữ sai, thì lần nào nó cũng sai, rất đều đặn. Muốn biết đúng hay không, bạn vẫn phải tự kiểm tra.
- slots: {"board.layout": "big", "board.items": [{"t": "Ổn định", "s": "lần nào cũng giống nhau", "at": "ổn định hơn", "c": 1}, {"t": "≠ Đúng", "s": "vẫn phải kiểm tra", "at": "chữ sai", "c": "err"}], "board.title": "Ổn định không phải là đúng", "board.kicker": "ĐÁP ÁN"}
- beats: "ổn định hơn" → Ổn định; "chữ sai" → ≠ Đúng
- sound: sfx__ui__error-buzz__v1 @ "chữ sai"

## Scene 36 — Ba giai đoạn

- type: board
- duration: 10.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần ba: nó học những thứ này từ đâu? Có ba giai đoạn. Giống như một người học phổ thông cho biết rộng, rồi học nghề cho giỏi một việc, rồi đi làm. LLM cũng vậy, và mỗi giai đoạn có một cái tên.
- slots: {"board.layout": "flow", "board.items": [{"t": "Học phổ thông", "s": "biết rộng", "at": "học phổ thông", "icon": "book"}, {"t": "Học nghề", "s": "giỏi một việc", "at": "học nghề", "icon": "gear"}, {"t": "Đi làm", "s": "phục vụ người dùng", "at": "đi làm", "icon": "people"}], "board.title": "Ba giai đoạn", "board.kicker": "PHẦN 3"}
- beats: "học phổ thông" → Học phổ thông; "học nghề" → Học nghề; "đi làm" → Đi làm

## Scene 37 — 1. Huấn luyện trước

- type: board
- duration: 12.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giai đoạn một, tiếng Anh gọi là pretraining, tức là huấn luyện trước. Mô hình đọc một lượng văn bản khổng lồ, và tập đoán token kế tiếp. Đoán lệch, thì những con số bên trong nó được chỉnh một chút. Các con số đó gọi là tham số.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc", "s": "văn bản khổng lồ", "at": "đọc một lượng", "icon": "book"}, {"t": "Đoán", "s": "token kế tiếp", "at": "tập đoán", "icon": "target"}, {"t": "Lệch thì chỉnh", "s": "sửa tham số một chút", "at": "Đoán lệch", "icon": "gear"}], "board.title": "1. Huấn luyện trước", "board.loop": true, "board.kicker": "PHẦN 3"}
- beats: "đọc một lượng" → Đọc; "tập đoán" → Đoán; "Đoán lệch" → Lệch thì chỉnh

## Scene 38 — Một lần đoán lệch

- type: board
- duration: 15.82s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem gần một lần chỉnh. Trong sách có câu: mặt trời mọc ở hướng đông. Người ta che chữ cuối đi, mô hình đoán là tây. Mở ra so, đáp án là đông. Lệch rồi, nên các con số bên trong được chỉnh một chút, để lần sau chữ đông cao điểm hơn. Việc này lặp lại rất nhiều lần.
- slots: {"board.layout": "rows", "board.items": [{"t": "Mặt trời mọc ở hướng ___", "at": "che chữ cuối", "icon": "eye", "c": 1, "s": "che chữ cuối"}, {"t": "Đoán: tây", "at": "đoán là tây", "icon": "cross", "c": "err"}, {"t": "Đáp án: đông", "at": "đáp án là đông", "icon": "check", "c": "ok", "s": "có sẵn trong câu"}, {"t": "Chỉnh tham số một chút", "at": "được chỉnh một chút", "icon": "gear", "c": 5, "s": "để “đông” cao điểm hơn"}], "board.title": "Một lần đoán lệch", "board.kicker": "VÍ DỤ", "board.note": "ví dụ minh hoạ"}
- beats: "che chữ cuối" → Mặt trời mọc ở hướng ___; "đoán là tây" → Đoán: tây; "đáp án là đông" → Đáp án: đông; "được chỉnh một chút" → Chỉnh tham số một chút

## Scene 39 — React

- type: react
- duration: 2.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Sai thì sửa, y như mình đi học!
- slots: {"react.pose": "happy", "react.caption": "Y như *mình đi học*!"}

## Scene 40 — 2. Tinh chỉnh

- type: board
- duration: 13.88s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xong giai đoạn này, nó nắm ngữ pháp, từ vựng và nhiều kiến thức chung. Nhưng chưa ai dạy riêng cho nó việc gì. Nên tới giai đoạn hai, fine-tuning, tức là tinh chỉnh. Người ta cho nó học thêm một tập ví dụ nhỏ hơn nhiều, như những cặp câu hỏi và câu trả lời mẫu.
- slots: {"board.layout": "cards", "board.items": [{"t": "Sau giai đoạn 1", "s": "Ngữ pháp, từ vựng, kiến thức chung", "at": "nắm ngữ pháp", "icon": "brain"}, {"t": "2. Tinh chỉnh", "s": "Học thêm cặp hỏi – đáp mẫu, sát việc cần làm", "at": "tinh chỉnh", "icon": "pencil"}], "board.title": "2. Tinh chỉnh", "board.kicker": "PHẦN 3"}
- beats: "nắm ngữ pháp" → Sau giai đoạn 1; "tinh chỉnh" → 2. Tinh chỉnh

## Scene 41 — Học rộng và học nghề

- type: board
- duration: 12.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đặt hai giai đoạn cạnh nhau cho dễ nhớ. Huấn luyện trước thì đọc rất nhiều, chuyện gì cũng đọc, và ra một mô hình biết rộng, gọi là mô hình nền. Tinh chỉnh thì đọc ít hơn nhiều, nhưng toàn ví dụ sát việc. Điểm chung là cả hai đều chỉnh tham số.
- slots: {"board.layout": "versus", "board.items": [{"t": "Huấn luyện trước", "at": "Huấn luyện trước", "icon": "book", "c": 1, "l": ["Rất nhiều văn bản", "Ra mô hình nền, biết rộng"]}, {"t": "Tinh chỉnh", "at": "Tinh chỉnh thì", "icon": "gear", "c": 5, "l": ["Ít ví dụ hơn, sát việc", "Làm tốt việc cần làm"]}], "board.title": "Học rộng và học nghề", "board.kicker": "SO SÁNH"}
- beats: "Huấn luyện trước" → Huấn luyện trước; "Tinh chỉnh thì" → Tinh chỉnh

## Scene 42 — 3. Triển khai

- type: board
- duration: 12.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giai đoạn ba là triển khai, tức là đưa cho mọi người dùng. Bạn gửi câu hỏi, nó chạy vòng lặp bốn bước để trả lời. Lúc này tham số không đổi nữa. Bạn nói chuyện với nó cả ngày, những con số bên trong vẫn y nguyên như buổi sáng.
- slots: {"board.layout": "cards", "board.items": [{"t": "Bạn hỏi", "s": "nó chạy vòng lặp bốn bước", "at": "Bạn gửi câu hỏi", "icon": "chat"}, {"t": "Tham số đứng yên", "s": "không học thêm khi trò chuyện", "at": "tham số không đổi", "icon": "lock", "c": 6}], "board.title": "3. Triển khai", "board.kicker": "PHẦN 3"}
- beats: "Bạn gửi câu hỏi" → Bạn hỏi; "tham số không đổi" → Tham số đứng yên

## Scene 43 — Lúc nào thì nó thật sự học?

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đố bạn câu này. Trong ba giai đoạn, huấn luyện trước, tinh chỉnh, và triển khai, giai đoạn nào các con số bên trong có thay đổi, giai đoạn nào thì đứng yên?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Huấn luyện trước", "at": "huấn luyện trước", "icon": "book", "c": 1}, {"t": "Tinh chỉnh", "at": "tinh chỉnh", "icon": "gear", "c": 2}, {"t": "Triển khai", "at": "triển khai", "icon": "people", "c": 3}], "board.title": "Lúc nào thì nó thật sự học?", "board.kicker": "ÔN NHANH"}
- beats: "huấn luyện trước" → Huấn luyện trước; "tinh chỉnh" → Tinh chỉnh; "triển khai" → Triển khai

## Scene 44 — Hai lần đổi, một lần đứng yên

- type: board
- duration: 10.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai giai đoạn đầu thì các con số có đổi. Riêng triển khai thì đứng yên. Mà mình chỉ gặp nó ở giai đoạn ba, lúc nó đã học xong từ trước rồi. Bạn đang nói chuyện với một người đã ra trường.
- slots: {"board.layout": "big", "board.items": [{"t": "Có đổi", "at": "có đổi", "icon": "gear", "c": 5, "s": "huấn luyện trước, tinh chỉnh"}, {"t": "Đứng yên", "at": "đứng yên", "icon": "lock", "c": 6, "s": "triển khai: lúc bạn dùng"}], "board.title": "Hai lần đổi, một lần đứng yên", "board.kicker": "ĐÁP ÁN"}
- beats: "có đổi" → Có đổi; "đứng yên" → Đứng yên

## Scene 45 — React

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: À, nên nó đâu có nhớ!
- slots: {"react.pose": "oops", "react.caption": "Nên nó *đâu có nhớ*!"}

## Scene 46 — Lời sửa nằm lại cuộc trò chuyện

- type: board
- duration: 11.36s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đó là lý do bạn sửa lỗi hôm nay, mai nó vẫn sai. Lời sửa của bạn chỉ nằm trong cuộc trò chuyện đó, để mô hình đọc. Mở cuộc trò chuyện mới, trang giấy lại trắng tinh. Tham số thì chưa hề thay đổi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Sai rồi, họp lúc 3 giờ nhé.", "at": "sửa lỗi hôm nay", "who": "you"}, {"t": "Xin lỗi bạn, mình sửa lại: 3 giờ.", "at": "Lời sửa của bạn", "who": "ai", "mark": "ok"}, {"t": "(cuộc trò chuyện mới) Mấy giờ họp?", "at": "Mở cuộc trò chuyện mới", "who": "you"}, {"t": "Mình chưa có thông tin đó.", "at": "trắng tinh", "who": "ai", "c": 5}], "board.title": "Lời sửa nằm lại cuộc trò chuyện", "board.kicker": "TRẢ LỜI"}
- beats: "sửa lỗi hôm nay" → Sai rồi, họp lúc 3 giờ nhé.; "Lời sửa của bạn" → Xin lỗi bạn, mình sửa lại: 3 giờ.; "Mở cuộc trò chuyện mới" → (cuộc trò chuyện mới) Mấy giờ họp?; "trắng tinh" → Mình chưa có thông tin đó.

## Scene 47 — Dạy một lần, ai cũng được nhờ?

- type: board
- duration: 14.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy câu này sai ở đâu: hôm qua tôi đã chỉ cho chatbot chỗ sai, nên từ nay ai hỏi nó cũng trả lời đúng. Có hai chỗ sai. Một, tham số không đổi, nên nó chưa học được gì. Hai, lời sửa nằm trong cuộc trò chuyện của bạn, người khác mở máy họ ra thì không hề có.
- slots: {"board.layout": "chat", "board.items": [{"t": "Tôi chỉ chỗ sai rồi, từ nay ai hỏi nó cũng đúng!", "at": "hôm qua tôi", "who": "you", "mark": "err"}, {"t": "Tham số không đổi: nó chưa học gì.", "at": "Một, tham số", "who": "ai"}, {"t": "Người khác không thấy lời sửa của bạn.", "at": "Hai, lời sửa", "who": "ai"}], "board.title": "Dạy một lần, ai cũng được nhờ?", "board.kicker": "TÌM LỖI"}
- beats: "hôm qua tôi" → Tôi chỉ chỗ sai rồi, từ nay ai hỏi nó cũng đúng!; "Một, tham số" → Tham số không đổi: nó chưa học gì.; "Hai, lời sửa" → Người khác không thấy lời sửa của bạn.

## Scene 48 — “Bộ nhớ” là tờ ghi chú

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có người sẽ nói: nhưng ứng dụng của tôi nhớ tên tôi mà. Đúng, một số ứng dụng có chức năng ghi nhớ. Nhưng đó là tờ ghi chú, được đưa lại cho mô hình đọc mỗi lần. Mô hình không học thêm gì cả. Vì vậy, đổi cuộc trò chuyện thì nhớ nhắc lại thông tin quan trọng.
- slots: {"board.layout": "flow", "board.items": [{"t": "Ghi chú", "s": "ứng dụng lưu lại", "at": "tờ ghi chú", "icon": "file"}, {"t": "Đưa cho đọc", "s": "mỗi lần trò chuyện", "at": "đưa lại cho mô hình", "icon": "eye"}, {"t": "Trả lời", "s": "tham số vẫn vậy", "at": "không học thêm", "icon": "chat"}], "board.title": "“Bộ nhớ” là tờ ghi chú", "board.kicker": "TRONG THỰC TẾ"}
- beats: "tờ ghi chú" → Ghi chú; "đưa lại cho mô hình" → Đưa cho đọc; "không học thêm" → Trả lời

## Scene 49 — Câu mở đầu nên có gì?

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm mẫu luôn. Mở cuộc trò chuyện mới, đừng viết trống không kiểu: viết tiếp phần hôm qua đi. Nó không biết hôm qua là gì. Hãy nhắc lại: mình đang viết thư mời họp phụ huynh, họp lúc ba giờ chiều, giọng thân mật, giờ viết giúp phần kết. Dài thêm một dòng, mà khỏi phải sửa ba lượt.
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết tiếp phần hôm qua đi.", "at": "viết tiếp phần", "who": "you", "mark": "err"}, {"t": "Mình đang viết thư mời họp phụ huynh, họp lúc 3 giờ chiều, giọng thân mật. Viết giúp phần kết.", "at": "mình đang viết thư", "who": "you", "mark": "ok"}], "board.title": "Câu mở đầu nên có gì?", "board.kicker": "ÁP DỤNG NGAY"}
- beats: "viết tiếp phần" → Viết tiếp phần hôm qua đi.; "mình đang viết thư" → Mình đang viết thư mời họp phụ huynh, họp lúc 3 giờ chiều, giọng thân mật. Viết giúp phần kết.

## Scene 50 — React

- type: react
- duration: 2.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dài một dòng, đỡ sửa ba lượt!
- slots: {"react.pose": "happy", "react.caption": "Thêm *một dòng* là đủ!"}

## Scene 51 — Kể lại cho một người bạn

- type: board
- duration: 17.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trước khi tóm lại, bạn thử kể cho một người chưa xem video này. Token là gì? Bốn bước của vòng lặp là gì? Vì sao hỏi hai lần ra hai câu? Và vì sao sửa hôm nay, mai nó vẫn sai? Bấm dừng nếu cần, rồi so với phần tóm tắt.
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Token là gì?", "at": "Token là gì", "icon": "question", "c": 1}, {"t": "Bốn bước của vòng lặp?", "at": "Bốn bước", "icon": "question", "c": 2}, {"t": "Sao hỏi hai lần ra hai câu?", "at": "hỏi hai lần", "icon": "question", "c": 3}, {"t": "Sao sửa rồi mai vẫn sai?", "at": "sửa hôm nay", "icon": "question", "c": 5}], "board.title": "Kể lại cho một người bạn", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "Token là gì" → Token là gì?; "Bốn bước" → Bốn bước của vòng lặp?; "hỏi hai lần" → Sao hỏi hai lần ra hai câu?; "sửa hôm nay" → Sao sửa rồi mai vẫn sai?

## Scene 52 — Mang về bốn ý

- type: board
- duration: 12.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm lại, LLM cắt chữ thành token. Nó viết bằng vòng lặp: đọc, tính, chọn, gắn. Temperature chỉnh độ đa dạng, không chỉnh đúng sai. Và nó học xong trước khi tới tay bạn, nên trò chuyện không làm nó giỏi lên.
- slots: {"board.layout": "rows", "board.items": [{"t": "Token: từ, mảnh từ, dấu câu", "at": "cắt chữ thành token"}, {"t": "Đọc, tính, chọn, gắn, lặp lại", "at": "đọc, tính"}, {"t": "Temperature: đa dạng, không phải đúng", "at": "Temperature"}, {"t": "Trò chuyện không làm nó giỏi lên", "at": "học xong trước"}], "board.title": "Mang về bốn ý", "board.kicker": "TÓM TẮT"}
- beats: "cắt chữ thành token" → Token: từ, mảnh từ, dấu câu; "đọc, tính" → Đọc, tính, chọn, gắn, lặp lại; "Temperature" → Temperature: đa dạng, không phải đúng; "học xong trước" → Trò chuyện không làm nó giỏi lên

## Scene 53 — Cta

- type: cta
- duration: 12.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ bạn đã biết nó luôn chọn được một chữ, kể cả khi không biết gì. Bài sau mình xem điều đó gây ra chuyện gì: vì sao AI bịa mà giọng vẫn chắc nịch. Bài đọc và câu hỏi ôn tập có trong mô tả nhé.
- slots: {"cta.next_lesson": "Vì sao AI nói sai mà vẫn tự tin?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
