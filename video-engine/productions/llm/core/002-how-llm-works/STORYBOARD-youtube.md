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
- duration: 6.7s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn sửa lỗi cho AI, nó xin lỗi rất lịch sự. Hôm sau mở lại, nó sai y như cũ. Vì sao vậy?
- slots: {"hook.text": "Sửa lỗi cho AI rồi, sao mai nó vẫn sai?"}

## Scene 2 — Title

- type: title
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Để trả lời, mình sẽ mở nắp một LLM ra xem. Xong video này, bạn sẽ biết nó đọc chữ thế nào, viết từng chữ ra sao, và nó học được những thứ đó từ lúc nào.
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
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhắc lại nhanh bài trước. AI tạo sinh tính xác suất, rồi chọn. Loại làm việc với chữ gọi là LLM, tức là mô hình ngôn ngữ lớn. Hôm nay mình xem riêng loại này, vì nó nằm bên trong các ứng dụng chat bạn dùng mỗi ngày.
- slots: {"board.layout": "flow", "board.items": [{"t": "AI tạo sinh", "s": "tính xác suất rồi chọn", "at": "AI tạo sinh", "icon": "data"}, {"t": "LLM", "s": "loại làm việc với chữ", "at": "LLM", "icon": "book"}, {"t": "Ứng dụng chat", "s": "có LLM ở bên trong", "at": "ứng dụng chat", "icon": "chat"}], "board.title": "LLM nằm ở đâu?", "board.kicker": "NHẮC LẠI"}
- beats: "AI tạo sinh" → AI tạo sinh; "LLM" → LLM; "ứng dụng chat" → Ứng dụng chat

## Scene 5 — Token: mẩu chữ LLM đọc

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần một: nó đọc chữ thế nào? Bạn đọc theo từng từ. LLM thì không. Trước khi tính toán, một công cụ sẽ cắt câu thành những mẩu nhỏ. Mỗi mẩu gọi là một token. Token có thể là cả từ, một mảnh của từ, hoặc chỉ là một dấu câu.
- slots: {"board.layout": "cards", "board.items": [{"t": "Cả từ", "s": "từ hay gặp", "at": "cả từ", "icon": "book"}, {"t": "Một mảnh từ", "s": "từ hiếm bị cắt ra", "at": "một mảnh của từ", "icon": "file"}, {"t": "Dấu câu", "s": "dấu phẩy, dấu chấm", "at": "dấu câu", "icon": "pencil"}], "board.title": "Token: mẩu chữ LLM đọc", "board.kicker": "PHẦN 1"}
- beats: "cả từ" → Cả từ; "một mảnh của từ" → Một mảnh từ; "dấu câu" → Dấu câu

## Scene 6 — unwatched = 3 token

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ từ unwatched trong tiếng Anh, nghĩa là không ai xem. Nó có thể bị cắt thành ba token: un, watch, và ed. Nhờ cắt mảnh như vậy, gặp một từ chưa thấy bao giờ, mô hình vẫn đọc được, vì từng mảnh thì nó quen rồi.
- slots: {"board.layout": "flow", "board.items": [{"t": "un", "at": "ba token"}, {"t": "watch", "at": "watch"}, {"t": "ed", "at": "và ed"}, {"t": "đọc được", "s": "dù từ lạ", "at": "vẫn đọc được", "c": "ok", "icon": "check"}], "board.title": "unwatched = 3 token", "board.kicker": "VÍ DỤ"}
- beats: "ba token" → un; "watch" → watch; "và ed" → ed; "vẫn đọc được" → đọc được

## Scene 7 — Token ≠ từ

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nên nhớ: một token không phải là một từ. Với tiếng Anh, khoảng bốn trăm token mới bằng ba trăm từ. Tiếng Việt thì tỉ lệ khác, nên đừng lấy số từ làm số token. Muốn biết chính xác thì phải dùng công cụ đếm của chính mô hình đó.
- slots: {"board.layout": "big", "board.items": [{"t": "400", "s": "token tiếng Anh", "at": "bốn trăm token"}, {"t": "≈ 300", "s": "từ tiếng Anh", "at": "ba trăm từ", "c": 2}], "board.title": "Token ≠ từ", "board.kicker": "PHẦN 1"}
- beats: "bốn trăm token" → 400; "ba trăm từ" → ≈ 300

## Scene 8 — React

- type: react
- duration: 2.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cắt xong rồi thì sao nữa?
- slots: {"react.pose": "thinking", "react.caption": "Cắt xong rồi *sao nữa*?"}

## Scene 9 — Analogy

- type: analogy
- duration: 15.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần hai: nó viết ra sao? Giống như bàn phím điện thoại của bạn. Bạn gõ hôm nay trời, bàn phím gợi ý vài chữ có thể đứng tiếp. Bạn chọn một chữ, nó lại gợi ý chữ sau nữa. LLM cũng làm việc đó, nhưng đọc cả đoạn dài và đoán giỏi hơn rất nhiều.
- slots: {"analogy.illustration": ["illus__object__keyboard-suggest__v1"], "analogy.label": "Đoán chữ tiếp theo", "analogy.kicker": "Giống như là"}

## Scene 10 — Vòng lặp bốn bước

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cụ thể, nó lặp đi lặp lại bốn bước nhỏ. Một, đọc toàn bộ token đang có. Hai, tính xác suất cho mọi token có thể đứng tiếp. Ba, chọn một token. Bốn, gắn token đó vào cuối, rồi quay lại bước một.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc hết", "at": "Một, đọc", "icon": "eye"}, {"t": "Tính xác suất", "at": "Hai, tính", "icon": "data"}, {"t": "Chọn một", "at": "Ba, chọn", "icon": "target"}, {"t": "Gắn vào cuối", "at": "Bốn, gắn", "icon": "pencil"}], "board.title": "Vòng lặp bốn bước", "board.loop": true, "board.kicker": "PHẦN 2"}
- beats: "Một, đọc" → Đọc hết; "Hai, tính" → Tính xác suất; "Ba, chọn" → Chọn một; "Bốn, gắn" → Gắn vào cuối

## Scene 11 — Hôm nay trời rất ___

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chạy thử một vòng nhé. Câu đang có là hôm nay trời rất, chấm chấm chấm. Bước hai cho ra bảng điểm. Đẹp, bốn mươi lăm phần trăm. Nóng, hai mươi lăm. Lạnh, hai mươi. Mưa, tám. Bàn, hai. Giả sử lần này nó chọn trúng chữ nóng.
- slots: {"board.layout": "bars", "board.items": [{"t": "đẹp", "at": "Đẹp, bốn mươi lăm", "v": 45}, {"t": "nóng", "at": "Nóng, hai mươi lăm", "v": 25, "pick": true}, {"t": "lạnh", "at": "Lạnh, hai mươi", "v": 20}, {"t": "mưa", "at": "Mưa, tám", "v": 8}, {"t": "bàn", "at": "Bàn, hai", "v": 2}], "board.title": "Hôm nay trời rất ___", "board.note": "số minh hoạ, dùng cả từ làm token cho dễ đọc", "board.kicker": "VÒNG 1"}
- beats: "Đẹp, bốn mươi lăm" → đẹp; "Nóng, hai mươi lăm" → nóng; "Lạnh, hai mươi" → lạnh; "Mưa, tám" → mưa; "Bàn, hai" → bàn

## Scene 12 — Vòng 2 đọc lại cả câu

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ câu mới là hôm nay trời rất nóng. Nó đọc lại cả câu này, và tính một bảng điểm mới hoàn toàn. Sau chữ nóng thì những chữ hợp sẽ khác hẳn sau chữ đẹp. Mỗi chữ được chọn trở thành đầu vào cho lần đoán sau.
- slots: {"board.layout": "rows", "board.items": [{"t": "Hôm nay trời rất ___", "s": "bảng điểm 1"}, {"t": "Hôm nay trời rất nóng ___", "s": "bảng điểm 2, tính lại từ đầu", "at": "hôm nay trời rất nóng"}, {"t": "Chữ trước dẫn chữ sau", "s": "chọn khác đi là câu đi hướng khác", "at": "Mỗi chữ được chọn", "c": 6}], "board.title": "Vòng 2 đọc lại cả câu", "board.kicker": "PHẦN 2"}
- beats: "hôm nay trời rất nóng" → Hôm nay trời rất nóng ___; "Mỗi chữ được chọn" → Chữ trước dẫn chữ sau

## Scene 13 — Khi nào thì dừng?

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy khi nào nó dừng? Có hai trường hợp. Một là nó chọn trúng một token đặc biệt, mang nghĩa hết rồi. Hai là câu trả lời chạm giới hạn độ dài. Vì thế thỉnh thoảng bạn thấy AI trả lời bị cụt giữa chừng.
- slots: {"board.layout": "cards", "board.items": [{"t": "Gặp token “hết”", "s": "mô hình tự kết thúc", "at": "Một là", "icon": "check", "c": "ok"}, {"t": "Chạm giới hạn độ dài", "s": "câu bị cụt giữa chừng", "at": "Hai là", "icon": "warning", "c": "warn"}], "board.title": "Khi nào thì dừng?", "board.kicker": "PHẦN 2"}
- beats: "Một là" → Gặp token “hết”; "Hai là" → Chạm giới hạn độ dài

## Scene 14 — Không có kho câu trả lời

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều bạn hay hình dung mô hình soạn sẵn cả câu rồi mới gõ, hoặc mở kho ra lấy một câu có sẵn. Trong máy không có cái kho nào như vậy. Câu trả lời là bản vừa được viết, từng token một.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "soạn sẵn cả câu", "l": ["Tra câu trả lời trong kho", "Soạn sẵn rồi mới gõ"], "icon": "cross", "c": "err"}, {"t": "Thực ra", "at": "bản vừa được viết", "l": ["Viết mới từng token", "Viết được câu chưa ai viết"], "icon": "check", "c": "ok"}], "board.title": "Không có kho câu trả lời", "board.kicker": "HIỂU LẦM"}
- beats: "soạn sẵn cả câu" → Hay nghĩ; "bản vừa được viết" → Thực ra

## Scene 15 — React

- type: react
- duration: 2.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hèn gì hỏi hai lần ra hai câu!
- slots: {"react.pose": "happy", "react.caption": "Hèn gì mỗi lần *một khác*!"}

## Scene 16 — Temperature: nút chỉnh độ thoáng

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bước chọn có một cái nút chỉnh, tên là temperature, dịch ra là nhiệt độ. Vặn thấp, nó gần như luôn lấy chữ điểm cao nhất, câu ổn định, dễ đoán. Vặn cao, những chữ điểm thấp có thêm cơ hội, câu đa dạng hơn, nhưng cũng dễ lạc đề hơn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Vặn thấp", "at": "Vặn thấp", "l": ["Gần như luôn “đẹp”", "Ổn định, dễ đoán"], "icon": "target", "c": 1}, {"t": "Vặn cao", "at": "Vặn cao", "l": ["“lạnh”, “mưa” có cơ hội", "Đa dạng, dễ lạc đề"], "icon": "repeat", "c": 5}], "board.title": "Temperature: nút chỉnh độ thoáng", "board.kicker": "PHẦN 2"}
- beats: "Vặn thấp" → Vặn thấp; "Vặn cao" → Vặn cao

## Scene 17 — Đúng hay sai?

- type: board
- duration: 14.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử ngay nhé. Bạn của bạn nói: vặn temperature thấp thì AI trả lời đúng hơn. Câu đó đúng hay sai? Bạn nghĩ ba giây, và thử tự nêu lý do cho mình. Gợi ý: nhìn lại hai cột vừa rồi.
- hold: 3s
- slots: {"board.layout": "chat", "board.items": [{"t": "Temperature thấp thì AI trả lời đúng hơn!", "at": "vặn temperature thấp", "who": "you"}, {"t": "Đúng hay sai nhỉ?", "at": "đúng hay sai", "who": "ai"}], "board.title": "Đúng hay sai?", "board.kicker": "THỬ NGAY"}
- beats: "vặn temperature thấp" → Temperature thấp thì AI trả lờ; "đúng hay sai" → Đúng hay sai nhỉ?

## Scene 18 — Ổn định không phải là đúng

- type: board
- duration: 11.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đáp án là sai. Vặn thấp chỉ làm câu trả lời ổn định hơn. Nếu chữ điểm cao nhất là chữ sai, thì lần nào nó cũng sai, rất đều đặn. Muốn biết đúng hay không, bạn vẫn phải tự kiểm tra.
- slots: {"board.layout": "big", "board.items": [{"t": "Ổn định", "s": "lần nào cũng giống nhau", "at": "ổn định hơn", "c": 1}, {"t": "≠ Đúng", "s": "vẫn phải kiểm tra", "at": "chữ sai", "c": "err"}], "board.title": "Ổn định không phải là đúng", "board.kicker": "ĐÁP ÁN"}
- beats: "ổn định hơn" → Ổn định; "chữ sai" → ≠ Đúng
- sound: sfx__ui__error-buzz__v1 @ "chữ sai"

## Scene 19 — Ba giai đoạn

- type: board
- duration: 12.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần ba: nó học những thứ này từ đâu? Có ba giai đoạn. Giống như một người học phổ thông cho biết rộng, rồi học nghề cho giỏi một việc, rồi đi làm. LLM cũng vậy, và mỗi giai đoạn có một cái tên.
- slots: {"board.layout": "flow", "board.items": [{"t": "Học phổ thông", "s": "biết rộng", "at": "học phổ thông", "icon": "book"}, {"t": "Học nghề", "s": "giỏi một việc", "at": "học nghề", "icon": "gear"}, {"t": "Đi làm", "s": "phục vụ người dùng", "at": "đi làm", "icon": "people"}], "board.title": "Ba giai đoạn", "board.kicker": "PHẦN 3"}
- beats: "học phổ thông" → Học phổ thông; "học nghề" → Học nghề; "đi làm" → Đi làm

## Scene 20 — 1. Huấn luyện trước

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giai đoạn một, tiếng Anh gọi là pretraining, tức là huấn luyện trước. Mô hình đọc một lượng văn bản khổng lồ, và tập đoán token kế tiếp. Đoán lệch, thì những con số bên trong nó được chỉnh một chút. Các con số đó gọi là tham số.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc", "s": "văn bản khổng lồ", "at": "đọc một lượng", "icon": "book"}, {"t": "Đoán", "s": "token kế tiếp", "at": "tập đoán", "icon": "target"}, {"t": "Lệch thì chỉnh", "s": "sửa tham số một chút", "at": "Đoán lệch", "icon": "gear"}], "board.title": "1. Huấn luyện trước", "board.loop": true, "board.kicker": "PHẦN 3"}
- beats: "đọc một lượng" → Đọc; "tập đoán" → Đoán; "Đoán lệch" → Lệch thì chỉnh

## Scene 21 — 2. Tinh chỉnh

- type: board
- duration: 15.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xong giai đoạn này, nó nắm ngữ pháp, từ vựng và nhiều kiến thức chung. Nhưng chưa ai dạy riêng cho nó việc gì. Nên tới giai đoạn hai, fine-tuning, tức là tinh chỉnh. Người ta cho nó học thêm một tập ví dụ nhỏ hơn nhiều, như những cặp câu hỏi và câu trả lời mẫu.
- slots: {"board.layout": "cards", "board.items": [{"t": "Sau giai đoạn 1", "s": "Ngữ pháp, từ vựng, kiến thức chung", "at": "nắm ngữ pháp", "icon": "brain"}, {"t": "2. Tinh chỉnh", "s": "Học thêm cặp hỏi – đáp mẫu, sát việc cần làm", "at": "tinh chỉnh", "icon": "pencil"}], "board.title": "2. Tinh chỉnh", "board.kicker": "PHẦN 3"}
- beats: "nắm ngữ pháp" → Sau giai đoạn 1; "tinh chỉnh" → 2. Tinh chỉnh

## Scene 22 — 3. Triển khai

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giai đoạn ba là triển khai, tức là đưa cho mọi người dùng. Bạn gửi câu hỏi, nó chạy vòng lặp bốn bước để trả lời. Lúc này tham số không đổi nữa. Bạn nói chuyện với nó cả ngày, những con số bên trong vẫn y nguyên như buổi sáng.
- slots: {"board.layout": "cards", "board.items": [{"t": "Bạn hỏi", "s": "nó chạy vòng lặp bốn bước", "at": "Bạn gửi câu hỏi", "icon": "chat"}, {"t": "Tham số đứng yên", "s": "không học thêm khi trò chuyện", "at": "tham số không đổi", "icon": "lock", "c": 6}], "board.title": "3. Triển khai", "board.kicker": "PHẦN 3"}
- beats: "Bạn gửi câu hỏi" → Bạn hỏi; "tham số không đổi" → Tham số đứng yên

## Scene 23 — React

- type: react
- duration: 2.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: À, nên nó đâu có nhớ!
- slots: {"react.pose": "oops", "react.caption": "Nên nó *đâu có nhớ*!"}

## Scene 24 — Lời sửa nằm lại cuộc trò chuyện

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đó là lý do bạn sửa lỗi hôm nay, mai nó vẫn sai. Lời sửa của bạn chỉ nằm trong cuộc trò chuyện đó, để mô hình đọc. Mở cuộc trò chuyện mới, trang giấy lại trắng tinh. Tham số thì chưa hề thay đổi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Sai rồi, họp lúc 3 giờ nhé.", "at": "sửa lỗi hôm nay", "who": "you"}, {"t": "Xin lỗi bạn, mình sửa lại: 3 giờ.", "at": "Lời sửa của bạn", "who": "ai", "mark": "ok"}, {"t": "(cuộc trò chuyện mới) Mấy giờ họp?", "at": "Mở cuộc trò chuyện mới", "who": "you"}, {"t": "Mình chưa có thông tin đó.", "at": "trắng tinh", "who": "ai", "c": 5}], "board.title": "Lời sửa nằm lại cuộc trò chuyện", "board.kicker": "TRẢ LỜI"}
- beats: "sửa lỗi hôm nay" → Sai rồi, họp lúc 3 giờ nhé.; "Lời sửa của bạn" → Xin lỗi bạn, mình sửa lại: 3 g; "Mở cuộc trò chuyện mới" → (cuộc trò chuyện mới) Mấy giờ ; "trắng tinh" → Mình chưa có thông tin đó.

## Scene 25 — “Bộ nhớ” là tờ ghi chú

- type: board
- duration: 15.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có người sẽ nói: nhưng ứng dụng của tôi nhớ tên tôi mà. Đúng, một số ứng dụng có chức năng ghi nhớ. Nhưng đó là tờ ghi chú, được đưa lại cho mô hình đọc mỗi lần. Mô hình không học thêm gì cả. Vì vậy, đổi cuộc trò chuyện thì nhớ nhắc lại thông tin quan trọng.
- slots: {"board.layout": "flow", "board.items": [{"t": "Ghi chú", "s": "ứng dụng lưu lại", "at": "tờ ghi chú", "icon": "file"}, {"t": "Đưa cho đọc", "s": "mỗi lần trò chuyện", "at": "đưa lại cho mô hình", "icon": "eye"}, {"t": "Trả lời", "s": "tham số vẫn vậy", "at": "không học thêm", "icon": "chat"}], "board.title": "“Bộ nhớ” là tờ ghi chú", "board.kicker": "TRONG THỰC TẾ"}
- beats: "tờ ghi chú" → Ghi chú; "đưa lại cho mô hình" → Đưa cho đọc; "không học thêm" → Trả lời

## Scene 26 — Mang về bốn ý

- type: board
- duration: 11.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm lại, LLM cắt chữ thành token. Nó viết bằng vòng lặp: đọc, tính, chọn, gắn. Temperature chỉnh độ đa dạng, không chỉnh đúng sai. Và nó học xong trước khi tới tay bạn, nên trò chuyện không làm nó giỏi lên.
- slots: {"board.layout": "rows", "board.items": [{"t": "Token: từ, mảnh từ, dấu câu", "at": "cắt chữ thành token"}, {"t": "Đọc, tính, chọn, gắn, lặp lại", "at": "đọc, tính"}, {"t": "Temperature: đa dạng, không phải đúng", "at": "Temperature"}, {"t": "Trò chuyện không làm nó giỏi lên", "at": "học xong trước"}], "board.title": "Mang về bốn ý", "board.kicker": "TÓM TẮT"}
- beats: "cắt chữ thành token" → Token: từ, mảnh từ, dấu câu; "đọc, tính" → Đọc, tính, chọn, gắn, lặp lại; "Temperature" → Temperature: đa dạng, không ph; "học xong trước" → Trò chuyện không làm nó giỏi l

## Scene 27 — Cta

- type: cta
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ bạn đã biết nó luôn chọn được một chữ, kể cả khi không biết gì. Bài sau mình xem điều đó gây ra chuyện gì: vì sao AI bịa mà giọng vẫn chắc nịch. Bài đọc và câu hỏi ôn tập có trong mô tả nhé.
- slots: {"cta.next_lesson": "Vì sao AI nói sai mà vẫn tự tin?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
