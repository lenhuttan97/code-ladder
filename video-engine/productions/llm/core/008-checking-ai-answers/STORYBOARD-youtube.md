---
format: youtube
lesson: tracks/llm/core/L0-beginner/008-checking-ai-answers/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.36s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "AI đưa ra một câu trả lời, có tên bài báo hẳn hoi. Bạn tìm thử, bài báo có thật. Vậy đã tin được chưa?"
- slots: {"hook.text": "Nguồn có thật, đã tin được chưa?"}

## Scene 2 — Hứa

- type: title
- duration: 11.84s
- transition_in: xfade
- layout: is-wide, tiêu đề lớn, dòng phụ dưới
- camera: drift
- voiceover: "Câu trả lời là chưa. Trong video này, mình cùng các bạn kiểm tra một câu trả lời của AI từ đầu tới cuối: đánh dấu chỗ nào dễ sai, tra bằng hai câu hỏi, rồi ghi lại kết quả. Bạn không cần rành chủ đề đó vẫn bắt được lỗi."
- slots: {"title.kicker": "LLM #008", "title.title": "Kiểm tra câu trả lời của AI", "title.sub": "đánh dấu → hai câu hỏi → ghi kết quả"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Cây bút gạch chân

- type: analogy
- duration: 12.02s
- transition_in: xfade
- layout: is-wide, nhãn trái, hình phải
- camera: drift
- voiceover: "Trước hết, tra từng chữ thì mệt lắm, và cũng không cần. Hãy tưởng tượng bạn đọc câu trả lời với một cây bút trên tay. Đọc một lượt, thấy chỗ nào dễ sai thì gạch chân. Lát nữa, bạn chỉ tra những chỗ có gạch thôi."
- slots: {"analogy.illustration": ["illus__object__red-pen__v1"], "analogy.label": "Đọc với cây bút trên tay", "analogy.kicker": "Tưởng tượng"}

## Scene 5 — Bốn loại cần gạch chân

- type: board
- duration: 15.58s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Gạch chân những gì? Có bốn loại. Một là con số và ngày tháng. Hai là tên riêng: người, tổ chức, sản phẩm. Ba là nguồn: tên bài báo, tên sách, đường dẫn. Bốn là những câu nói chung cho tất cả, kiểu như các chuyên gia đều đồng ý. Đây là chỗ AI dễ điền bừa, mà cũng là chỗ bạn tra được."
- slots: {"board.layout": "cards", "board.items": [{"t": "Con số, ngày tháng", "s": "\"tăng 47%\", \"năm 1998\"", "icon": "calendar", "at": "con số và ngày tháng"}, {"t": "Tên riêng", "s": "người, tổ chức, sản phẩm", "icon": "person", "at": "tên riêng"}, {"t": "Nguồn", "s": "bài báo, sách, đường dẫn, câu trích", "icon": "book", "at": "nguồn"}, {"t": "Câu nói cho tất cả", "s": "\"các chuyên gia đều đồng ý\"", "icon": "people", "at": "nói chung cho tất cả"}], "board.title": "Bốn loại cần gạch chân"}
- beats: "con số và ngày tháng" → hiện Con số, ngày tháng; "tên riêng" → hiện Tên riêng; "nguồn" → hiện Nguồn; "nói chung cho tất cả" → hiện Câu nói cho tất cả

## Scene 6 — Chọn chỗ đáng tra

- type: board
- duration: 13.64s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Gạch xong mà thấy nhiều quá thì sao? Không cần tra hết. Hãy tự hỏi: nếu chi tiết này sai, kết luận của mình có đổ không? Có đổ thì phải tra. Một bản tóm tắt để đọc chơi, tra một hai chỗ là được. Còn con số bạn đưa vào báo cáo thì tra hết."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đọc chơi", "icon": "book", "l": ["Tóm tắt để biết", "Tra một hai chỗ"], "c": 2, "at": "đọc chơi"}, {"t": "Đưa vào báo cáo", "icon": "file", "l": ["Người khác sẽ dựa vào", "Tra hết các con số"], "c": 5, "at": "đưa vào báo cáo"}], "board.kicker": "CHỌN CHỖ TRA", "board.verdict": "Sai mà kết luận đổ thì phải tra"}
- beats: "đọc chơi" → hiện Đọc chơi; "đưa vào báo cáo" → hiện Đưa vào báo cáo

## Scene 7 — Phản ứng đỡ mệt

- type: react
- duration: 2.34s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "May quá, khỏi tra từng chữ!"
- slots: {"react.pose": "happy", "react.caption": "Khỏi tra *từng chữ*!"}

## Scene 8 — Hai câu hỏi

- type: board
- duration: 16.1s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Với mỗi chỗ đã gạch, bạn hỏi đúng hai câu. Câu một: nguồn có thật không? Tìm đúng tên bài, tên sách, chứ đừng chỉ tìm tên tác giả, vì tác giả có thật không có nghĩa là bài đó có thật. Câu hai: nguồn có nói đúng như vậy không? Mở nguồn ra, tìm đúng câu nói về chi tiết đó, rồi so từng con số."
- slots: {"board.layout": "rows", "board.items": [{"t": "1. Nguồn có thật không?", "s": "tìm đúng tên bài, tên sách", "icon": "search", "at": "nguồn có thật không"}, {"t": "2. Nguồn có nói đúng vậy không?", "s": "mở ra, so từng con số, từng điều kiện", "icon": "eye", "at": "nguồn có nói đúng như vậy không"}], "board.title": "Hai câu hỏi cho mỗi chi tiết"}
- beats: "nguồn có thật không" → hiện 1. Nguồn có thật không?; "nguồn có nói đúng như vậy không" → hiện 2. Nguồn có nói đúng vậy không

## Scene 9 — Ca thật: câu trả lời

- type: board
- duration: 15.46s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Giờ làm thử một ca. Giả sử AI đưa một đoạn về một bài báo khoa học. AI viết rằng bài báo công bố năm hai nghìn không trăm mười tám, giới thiệu một kiến trúc tên là Transformer, và đạt hai mươi tám phẩy bốn điểm khi dịch từ tiếng Anh sang tiếng Pháp. Bạn thấy có mấy chỗ cần gạch chân?"
- slots: {"board.layout": "chat", "board.items": [{"t": "Bài báo \"Attention Is All You Need\", công bố năm 2018, giới thiệu kiến trúc Transformer. Mô hình đạt 28.4 điểm BLEU ở bài dịch Anh–Pháp.", "who": "ai", "at": "AI viết"}], "board.kicker": "CA THỨ NHẤT", "board.note": "BLEU: một thang chấm bản dịch máy"}
- beats: "AI viết" → hiện Bài báo "Attention Is All You 

## Scene 10 — Đánh dấu và tìm nguồn

- type: board
- duration: 14.72s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình gạch năm chỗ: tên bài, năm công bố, tên Transformer, số điểm, và cặp tiếng Anh Pháp. Giờ tới câu hỏi một. Mình tìm đúng tên bài trong ngoặc kép, và thấy nó trên arXiv, một kho bài báo khoa học. Bài có thật. Tới đây rất dễ yên tâm mà dừng lại. Mình đi tiếp."
- slots: {"board.layout": "cards", "board.items": [{"t": "Tên bài", "icon": "book", "at": "tên bài"}, {"t": "Năm 2018", "icon": "calendar", "at": "năm"}, {"t": "Transformer", "icon": "chip", "at": "Transformer"}, {"t": "28.4 điểm", "icon": "target", "at": "số điểm"}, {"t": "Anh–Pháp", "icon": "globe", "at": "cặp tiếng Anh Pháp"}], "board.kicker": "CÂU HỎI MỘT", "board.title": "Năm chỗ cần gạch chân"}
- beats: "tên bài" → hiện Tên bài; "năm" → hiện Năm 2018; "Transformer" → hiện Transformer; "số điểm" → hiện 28.4 điểm; "cặp tiếng Anh Pháp" → hiện Anh–Pháp

## Scene 11 — So với bài gốc

- type: board
- duration: 17.28s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Câu hỏi hai. Mình mở bài ra, đọc phần tóm tắt. Bài có giới thiệu Transformer: khớp. Ngày đăng đầu tiên là tháng sáu năm hai nghìn không trăm mười bảy, vậy AI ghi sai năm. Còn hai mươi tám phẩy bốn điểm là của bài dịch Anh Đức. Bài dịch Anh Pháp được bốn mươi mốt phẩy tám. Con số có thật, nhưng bị gắn nhầm chỗ."
- slots: {"board.layout": "rows", "board.items": [{"t": "Giới thiệu Transformer: khớp", "icon": "check", "c": "ok", "at": "giới thiệu Transformer"}, {"t": "AI ghi 2018, gốc là 2017", "icon": "cross", "c": "err", "at": "hai nghìn không trăm mười bảy"}, {"t": "28.4 là của bài dịch Anh–Đức", "s": "Anh–Pháp đạt 41.8", "icon": "cross", "c": "err", "at": "bài dịch Anh Đức"}], "board.kicker": "CÂU HỎI HAI", "board.note": "Nguồn: arxiv.org/abs/1706.03762"}
- beats: "giới thiệu Transformer" → hiện Giới thiệu Transformer: khớp; "hai nghìn không trăm mười bảy" → hiện AI ghi 2018, gốc là 2017; "bài dịch Anh Đức" → hiện 28.4 là của bài dịch Anh–Đức
- sound: sfx__ui__error-buzz__v1 @ "ghi sai năm"

## Scene 12 — Phản ứng bài thật

- type: react
- duration: 2.3s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Bài thật mà sai hai chỗ!"
- slots: {"react.pose": "surprised", "react.caption": "Bài thật, sai *hai chỗ*!"}

## Scene 13 — Chỉ cần so chữ với chữ

- type: board
- duration: 12s
- transition_in: xfade
- layout: big, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình không cần hiểu thang điểm đó là gì, cũng không cần biết Transformer chạy ra sao. Mình chỉ so chữ với chữ, số với số, giữa câu của AI và câu trong bài gốc. Vậy là đã bắt được cả hai lỗi."
- slots: {"board.layout": "big", "board.items": [{"t": "Chữ = chữ", "s": "so câu của AI với câu trong nguồn", "c": 2, "at": "so chữ với chữ"}], "board.kicker": "CÁCH LÀM"}
- beats: "so chữ với chữ" → hiện Chữ = chữ

## Scene 14 — Ba kết quả

- type: board
- duration: 15.92s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tra xong thì ghi một trong ba kết quả. Khớp: dùng được, và ghi nguồn gốc, đừng ghi là AI nói. Sai: sửa theo nguồn, rồi tra thêm mấy chi tiết bên cạnh. Không tìm thấy: bỏ đi, hoặc ghi rõ là chưa kiểm chứng. Không tìm thấy chưa chắc là sai, chỉ là bạn chưa có quyền dùng nó như một sự thật."
- slots: {"board.layout": "rows", "board.items": [{"t": "Khớp", "s": "dùng, ghi nguồn gốc, không ghi \"AI nói\"", "icon": "check", "c": "ok", "at": "Khớp"}, {"t": "Sai", "s": "sửa theo nguồn, tra thêm chi tiết bên cạnh", "icon": "cross", "c": "err", "at": "Sai"}, {"t": "Không tìm thấy", "s": "bỏ, hoặc ghi rõ là chưa kiểm chứng", "icon": "question", "c": "warn", "at": "Không tìm thấy"}], "board.title": "Ghi một trong ba kết quả"}
- beats: "Khớp" → hiện Khớp; "Sai" → hiện Sai; "Không tìm thấy" → hiện Không tìm thấy

## Scene 15 — Ca hai: tăng rồi giảm

- type: board
- duration: 12.68s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Ca thứ hai, lần này không có bài báo nào để tra. AI viết: tăng giá mười phần trăm, rồi giảm mười phần trăm, thì giá trở về như cũ. Nghe hợp lý quá đúng không? Bạn thử đoán xem câu này đúng hay sai, trước khi mình tính."
- slots: {"board.layout": "chat", "board.items": [{"t": "Tăng giá 10% rồi giảm 10% thì giá trở về như cũ.", "who": "ai", "at": "tăng giá mười phần trăm"}], "board.kicker": "CA THỨ HAI"}
- beats: "tăng giá mười phần trăm" → hiện Tăng giá 10% rồi giảm 10% thì 

## Scene 16 — Tính thử bằng số thật

- type: board
- duration: 14.52s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Với phép tính, nguồn ngoài chính là một ví dụ số do bạn tự tính. Lấy món đồ giá một trăm nghìn. Tăng mười phần trăm thành một trăm mười nghìn. Giảm mười phần trăm của số đó là bớt mười một nghìn, còn chín mươi chín nghìn. Vậy là câu của AI sai, vì lần giảm tính trên giá đã tăng."
- slots: {"board.layout": "flow", "board.items": [{"t": "100.000 đồng", "s": "giá ban đầu", "icon": "money", "at": "một trăm nghìn"}, {"t": "110.000 đồng", "s": "tăng 10%", "icon": "money", "at": "một trăm mười nghìn"}, {"t": "99.000 đồng", "s": "giảm 10% của 110.000", "icon": "cross", "c": "err", "at": "chín mươi chín nghìn"}], "board.kicker": "TỰ TÍNH"}
- beats: "một trăm nghìn" → hiện 100.000 đồng; "một trăm mười nghìn" → hiện 110.000 đồng; "chín mươi chín nghìn" → hiện 99.000 đồng
- sound: sfx__ui__error-buzz__v1 @ "câu của AI sai"

## Scene 17 — Phản ứng mất tiền

- type: react
- duration: 1.94s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Ơ, mất một nghìn rồi!"
- slots: {"react.pose": "oops", "react.caption": "Ơ, mất *1.000 đồng*!"}

## Scene 18 — Hỏi lại AI có được không

- type: board
- duration: 14.96s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Sao không hỏi lại AI cho nhanh: chắc không đấy? Vì nó có thể xin lỗi, rồi đổi câu đúng thành câu sai. Nhờ một AI khác thì sao? Hai bên có thể học từ dữ liệu giống nhau, và sai giống nhau. Dùng để tìm chỗ nghi ngờ thì được. Còn kết luận thì phải dựa vào nguồn gốc."
- slots: {"board.layout": "rows", "board.items": [{"t": "Hỏi lại: \"Chắc không?\"", "s": "AI có thể đổi câu đúng thành câu sai", "icon": "repeat", "c": "err", "at": "hỏi lại"}, {"t": "Nhờ một AI khác kiểm tra", "s": "hai AI có thể sai giống nhau", "icon": "robot", "c": "err", "at": "một AI khác"}, {"t": "Mở nguồn gốc ra xem", "icon": "book", "c": "ok", "at": "nguồn gốc"}], "board.kicker": "CÁI BẪY", "board.title": "Hỏi lại AI có được không?"}
- beats: "hỏi lại" → hiện Hỏi lại: "Chắc không?"; "một AI khác" → hiện Nhờ một AI khác kiểm tra; "nguồn gốc" → hiện Mở nguồn gốc ra xem

## Scene 19 — Có ghi nguồn chưa đủ

- type: board
- duration: 10.96s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có câu trả lời ghi nguồn đầy đủ ở cuối, nhìn rất yên tâm. Nhưng AI bịa được cả nguồn: tên bài, tên sách, đường dẫn. Vậy nên chỉ tính là có nguồn khi bạn đã tự tay mở nó ra và đọc thấy câu cần tìm."
- slots: {"board.layout": "rows", "board.items": [{"t": "AI có ghi nguồn", "s": "nguồn cũng có thể là bịa", "icon": "warning", "c": "warn", "at": "AI bịa được cả nguồn"}, {"t": "Bạn đã mở nguồn ra", "s": "lúc này mới tính là có nguồn", "icon": "check", "c": "ok", "at": "đã tự tay mở nó ra"}], "board.kicker": "CÁI BẪY"}
- beats: "AI bịa được cả nguồn" → hiện AI có ghi nguồn; "đã tự tay mở nó ra" → hiện Bạn đã mở nguồn ra

## Scene 20 — Hỏi ba lần

- type: board
- duration: 13.02s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có một cách để tìm chỗ đáng ngờ: hỏi cùng một câu ba lần, trong ba cuộc trò chuyện mới. Nếu ba câu trả lời mâu thuẫn nhau, bạn nên nghi ngờ. Nhưng nếu ba câu giống nhau thì sao? Vẫn chưa chứng minh được gì, vì AI có thể sai giống hệt cả ba lần."
- slots: {"board.layout": "rows", "board.items": [{"t": "Ba câu mâu thuẫn nhau", "s": "nên nghi ngờ", "icon": "warning", "c": "warn", "at": "mâu thuẫn nhau"}, {"t": "Ba câu giống nhau", "s": "chưa chứng minh được gì", "icon": "question", "c": 1, "at": "giống nhau"}], "board.kicker": "MẸO TÌM CHỖ NGỜ", "board.title": "Hỏi ba lần, ba cuộc trò chuyện"}
- beats: "mâu thuẫn nhau" → hiện Ba câu mâu thuẫn nhau; "giống nhau" → hiện Ba câu giống nhau

## Scene 21 — Prompt dễ kiểm tra

- type: board
- duration: 16.9s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong thực tế, khi nhờ AI đọc tài liệu, bạn có thể đỡ việc cho mình ngay từ đầu. Hãy dặn: chỉ dùng tài liệu mình đưa, mỗi ý kèm một câu trích nguyên văn. Và dặn thêm: thiếu thì cứ nói là không đủ thông tin. Lúc kiểm tra, bạn chỉ việc dò câu trích trong tài liệu. Vẫn phải dò nhé, vì AI có thể sửa chữ."
- slots: {"board.layout": "chat", "board.items": [{"t": "Chỉ dùng tài liệu tôi đưa. Với mỗi ý, trích nguyên văn câu chứng minh. Không tìm được câu nào thì bỏ ý đó.", "who": "you", "mark": "ok", "at": "chỉ dùng tài liệu mình đưa"}, {"t": "Nếu tài liệu không có thông tin, hãy nói là không đủ thông tin.", "who": "you", "mark": "ok", "at": "không đủ thông tin"}], "board.kicker": "TRONG THỰC TẾ"}
- beats: "chỉ dùng tài liệu mình đưa" → hiện Chỉ dùng tài liệu tôi đưa. Với; "không đủ thông tin" → hiện Nếu tài liệu không có thông ti

## Scene 22 — Thử ngay

- type: board
- duration: 15.88s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn. Đoạn gốc viết: khảo sát hai trăm học sinh của trường, hai mươi bảy phần trăm dùng điện thoại hơn ba giờ mỗi ngày. AI tóm tắt thành: bảy mươi hai phần trăm học sinh Việt Nam dùng điện thoại hơn ba giờ mỗi ngày. Có hai lỗi trong đó. Bấm dừng video và tìm thử nhé."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đoạn gốc", "icon": "file", "l": ["Khảo sát 200 học sinh", "của trường:", "27% dùng điện thoại", "hơn 3 giờ mỗi ngày"], "c": 1, "at": "Đoạn gốc"}, {"t": "AI tóm tắt", "icon": "robot", "l": ["Theo khảo sát,", "72% học sinh Việt Nam", "dùng điện thoại", "hơn 3 giờ mỗi ngày"], "c": 5, "at": "AI tóm tắt"}], "board.kicker": "THỬ NGAY", "board.title": "Tìm hai lỗi"}
- beats: "Đoạn gốc" → hiện Đoạn gốc; "AI tóm tắt" → hiện AI tóm tắt

## Scene 23 — Chữa bài

- type: board
- duration: 16.84s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Lỗi thứ nhất dễ thấy: con số bị đảo, gốc là hai mươi bảy phần trăm. Lỗi thứ hai kín hơn: học sinh Việt Nam. Khảo sát chỉ hỏi hai trăm học sinh của một trường, không thể nói thay cho cả nước. Câu sửa lại là: trong hai trăm học sinh được khảo sát ở trường, hai mươi bảy phần trăm dùng điện thoại hơn ba giờ mỗi ngày."
- slots: {"board.layout": "rows", "board.items": [{"t": "72%: sai, gốc là 27%", "icon": "cross", "c": "err", "at": "con số"}, {"t": "\"Học sinh Việt Nam\": nói quá", "s": "chỉ hỏi 200 học sinh của một trường", "icon": "cross", "c": "err", "at": "học sinh Việt Nam"}, {"t": "Trong 200 học sinh được hỏi: 27%", "icon": "check", "c": "ok", "at": "Câu sửa lại"}], "board.kicker": "ĐÁP ÁN"}
- beats: "con số" → hiện 72%: sai, gốc là 27%; "học sinh Việt Nam" → hiện "Học sinh Việt Nam": nói quá; "Câu sửa lại" → hiện Trong 200 học sinh được hỏi: 2
- sound: sfx__ui__ding-success__v1 @ "Câu sửa lại"

## Scene 24 — Câu nghe rất khoa học

- type: board
- duration: 15.22s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Thêm một câu để bạn luyện mắt. Theo nghiên cứu của một đại học hàng đầu ở Mỹ, uống nước ấm buổi sáng giúp thông minh hơn ba mươi phần trăm. Nghe rất khoa học, mà đại học nào, nghiên cứu nào, thì không nói. Không có tên để tìm, tức là chưa qua nổi câu hỏi một. Vậy đừng chia sẻ nó như một sự thật."
- slots: {"board.layout": "chat", "board.items": [{"t": "Theo nghiên cứu của một đại học hàng đầu ở Mỹ, uống nước ấm buổi sáng giúp thông minh hơn 30%.", "who": "ai", "mark": "err", "at": "Theo nghiên cứu"}], "board.kicker": "LUYỆN MẮT"}
- beats: "Theo nghiên cứu" → hiện Theo nghiên cứu của một đại họ

## Scene 25 — Tóm lại

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. Đọc một lượt, gạch chân con số, tên, nguồn, và những câu nói chung cho tất cả. Với mỗi chỗ, hỏi hai câu: nguồn có thật không, và có nói đúng như vậy không. Gặp phép tính thì tự thử bằng số. Chưa tìm thấy bằng chứng thì chưa dùng như sự thật."
- slots: {"board.layout": "rows", "board.items": [{"t": "Gạch chân số, tên, nguồn", "icon": "pencil", "at": "gạch chân"}, {"t": "Nguồn có thật không?", "icon": "search", "at": "nguồn có thật không"}, {"t": "Nguồn có nói đúng vậy không?", "icon": "eye", "at": "có nói đúng như vậy không"}, {"t": "Phép tính thì tự thử bằng số", "icon": "money", "at": "tự thử bằng số"}], "board.kicker": "TÓM LẠI"}
- beats: "gạch chân" → hiện Gạch chân số, tên, nguồn; "nguồn có thật không" → hiện Nguồn có thật không?; "có nói đúng như vậy không" → hiện Nguồn có nói đúng vậy không?; "tự thử bằng số" → hiện Phép tính thì tự thử bằng số

## Scene 26 — Bài tiếp

- type: cta
- duration: 12.38s
- transition_in: xfade
- layout: is-wide, thẻ bài kế tiếp rộng 1600 px
- camera: drift
- voiceover: "Câu trả lời đúng rồi, nhưng dùng và chia sẻ nó vẫn có thể gây rắc rối, ví dụ làm lộ thông tin của người khác. Bài tiếp theo, mình cùng bạn xem cách dùng AI có trách nhiệm. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Dùng AI có trách nhiệm"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__red-pen__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 11 | sfx__ui__error-buzz__v1 | "ghi sai năm" |
| 16 | sfx__ui__error-buzz__v1 | "câu của AI sai" |
| 23 | sfx__ui__ding-success__v1 | "Câu sửa lại" |
