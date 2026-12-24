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
- beats: "con số và ngày tháng" → Con số, ngày tháng; "tên riêng" → Tên riêng; "nguồn" → Nguồn; "nói chung cho tất cả" → Câu nói cho tất cả

## Scene 6 — Cầm bút lên, gạch thử

- type: board
- duration: 17.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cầm bút lên nhé. AI viết: quán cà phê Code Ladder mở năm hai nghìn không trăm mười lăm, hiện có mười hai chi nhánh, theo báo Ẩm thực, và ai cũng đồng ý đây là quán ngon nhất thành phố. Bạn gạch những chỗ nào? Có ít nhất bốn chỗ.
- hold: 5s
- slots: {"board.layout": "chat", "board.items": [{"t": "Quán cà phê Code Ladder mở năm 2015, hiện có 12 chi nhánh, theo báo Ẩm thực. Ai cũng đồng ý đây là quán ngon nhất thành phố.", "at": "mở năm", "who": "ai"}, {"t": "Gạch chỗ nào?", "at": "gạch những chỗ", "who": "you"}], "board.title": "Cầm bút lên, gạch thử", "board.kicker": "CÙNG LÀM", "board.note": "quán và báo trong ví dụ là bịa"}
- beats: "mở năm" → Quán cà phê Code Ladder mở năm 2015, hiện có 12 chi nhánh, theo báo Ẩm thực. Ai cũng đồng ý đây là quán ngon nhất thành phố.; "gạch những chỗ" → Gạch chỗ nào?

## Scene 7 — Đủ cả bốn loại

- type: board
- duration: 11.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Năm mở quán và mười hai chi nhánh là con số. Tên quán là tên riêng. Báo Ẩm thực là nguồn. Còn ai cũng đồng ý là câu nói chung cho tất cả. Loại cuối hay lọt nhất, vì nó trơn tuột, đọc qua chẳng thấy gì để nghi.
- slots: {"board.layout": "cards", "board.items": [{"t": "Con số", "at": "là con số", "icon": "data", "c": 1, "s": "năm 2015, 12 chi nhánh"}, {"t": "Tên riêng", "at": "là tên riêng", "icon": "person", "c": 2, "s": "tên quán"}, {"t": "Nguồn", "at": "là nguồn", "icon": "book", "c": 3, "s": "báo Ẩm thực"}, {"t": "Câu nói chung", "at": "câu nói chung", "icon": "people", "c": "err", "s": "“ai cũng đồng ý”"}], "board.title": "Đủ cả bốn loại", "board.kicker": "ĐÁP ÁN"}
- beats: "là con số" → Con số; "là tên riêng" → Tên riêng; "là nguồn" → Nguồn; "câu nói chung" → Câu nói chung

## Scene 8 — Chọn chỗ đáng tra

- type: board
- duration: 13.64s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Gạch xong mà thấy nhiều quá thì sao? Không cần tra hết. Hãy tự hỏi: nếu chi tiết này sai, kết luận của mình có đổ không? Có đổ thì phải tra. Một bản tóm tắt để đọc chơi, tra một hai chỗ là được. Còn con số bạn đưa vào báo cáo thì tra hết."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đọc chơi", "icon": "book", "l": ["Tóm tắt để biết", "Tra một hai chỗ"], "c": 2, "at": "đọc chơi"}, {"t": "Đưa vào báo cáo", "icon": "file", "l": ["Người khác sẽ dựa vào", "Tra hết các con số"], "c": 5, "at": "đưa vào báo cáo"}], "board.kicker": "CHỌN CHỖ TRA", "board.verdict": "Sai mà kết luận đổ thì phải tra", "board.verdict_at": "Có đổ thì phải tra", "board.title": "Chọn chỗ đáng tra"}
- beats: "đọc chơi" → Đọc chơi; "đưa vào báo cáo" → Đưa vào báo cáo

## Scene 9 — Chỉ đủ giờ tra hai chỗ

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ AI soạn lịch dã ngoại cho lớp, bạn chỉ đủ giờ tra hai chỗ. Đồi thông đẹp nhất vùng: sai cũng chẳng sao, bỏ qua. Xe chạy lúc sáu giờ sáng: sai là cả lớp lỡ xe, phải tra. Khu cắm trại mở cửa thứ bảy: sai là đứng ngoài cổng, cũng phải tra.
- slots: {"board.layout": "rows", "board.items": [{"t": "“Đồi thông đẹp nhất vùng”", "at": "Đồi thông", "icon": "cross", "c": 6, "s": "sai cũng chẳng sao"}, {"t": "“Xe chạy lúc 6 giờ sáng”", "at": "Xe chạy", "icon": "clock", "c": "err", "s": "sai là lỡ xe: tra"}, {"t": "“Khu cắm trại mở cửa thứ Bảy”", "at": "Khu cắm trại", "icon": "calendar", "c": "err", "s": "sai là đứng ngoài cổng: tra"}], "board.title": "Chỉ đủ giờ tra hai chỗ", "board.kicker": "VÍ DỤ", "board.note": "ví dụ minh hoạ"}
- beats: "Đồi thông" → “Đồi thông đẹp nhất vùng”; "Xe chạy" → “Xe chạy lúc 6 giờ sáng”; "Khu cắm trại" → “Khu cắm trại mở cửa thứ Bảy”

## Scene 10 — Phản ứng đỡ mệt

- type: react
- duration: 2.34s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "May quá, khỏi tra từng chữ!"
- slots: {"react.pose": "happy", "react.caption": "Khỏi tra *từng chữ*!"}

## Scene 11 — Hai câu hỏi

- type: board
- duration: 16.1s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Với mỗi chỗ đã gạch, bạn hỏi đúng hai câu. Câu một: nguồn có thật không? Tìm đúng tên bài, tên sách, chứ đừng chỉ tìm tên tác giả, vì tác giả có thật không có nghĩa là bài đó có thật. Câu hai: nguồn có nói đúng như vậy không? Mở nguồn ra, tìm đúng câu nói về chi tiết đó, rồi so từng con số."
- slots: {"board.layout": "rows", "board.items": [{"t": "1. Nguồn có thật không?", "s": "tìm đúng tên bài, tên sách", "icon": "search", "at": "nguồn có thật không"}, {"t": "2. Nguồn có nói đúng vậy không?", "s": "mở ra, so từng con số, từng điều kiện", "icon": "eye", "at": "nguồn có nói đúng như vậy không"}], "board.title": "Hai câu hỏi cho mỗi chi tiết"}
- beats: "nguồn có thật không" → 1. Nguồn có thật không?; "nguồn có nói đúng như vậy không" → 2. Nguồn có nói đúng vậy không?

## Scene 12 — “Tác giả có thật, xong rồi”

- type: board
- duration: 11.42s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dừng ở câu một chút. Bạn tìm tên tác giả AI đưa, thấy người đó có thật, dạy đúng ngành luôn. Vậy xong chưa? Chưa. Bạn mới biết có người đó, chưa biết người đó có viết bài này. Bước tiếp theo là tìm đúng tên bài.
- slots: {"board.layout": "chat", "board.items": [{"t": "Tác giả có thật, đúng ngành. Xong rồi!", "at": "có thật, dạy", "who": "you", "mark": "err"}, {"t": "Người thì có thật. Còn bài này?", "at": "có viết bài này", "who": "ai"}, {"t": "Để mình tìm đúng tên bài.", "at": "tìm đúng tên bài", "who": "you", "mark": "ok"}], "board.title": "“Tác giả có thật, xong rồi”", "board.kicker": "TÌM LỖI"}
- beats: "có thật, dạy" → Tác giả có thật, đúng ngành. Xong rồi!; "có viết bài này" → Người thì có thật. Còn bài này?; "tìm đúng tên bài" → Để mình tìm đúng tên bài.

## Scene 13 — Tìm một bài báo trong một phút

- type: board
- duration: 13.48s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tìm cho nhanh thì làm vậy. Chép nguyên tên bài, đặt trong dấu ngoặc kép, để máy tìm đúng cả cụm. Ưu tiên trang của nơi xuất bản. Mở ra, bấm tìm trong trang, gõ con số bạn cần. Con số hiện ra thì đọc trọn câu chứa nó, đừng chỉ nhìn mỗi con số.
- slots: {"board.layout": "flow", "board.items": [{"t": "“Tên bài”", "at": "trong dấu ngoặc kép", "icon": "search", "c": 1, "s": "trong ngoặc kép"}, {"t": "Nơi xuất bản", "at": "nơi xuất bản", "icon": "globe", "c": 2, "s": "ưu tiên trang này"}, {"t": "Tìm trong trang", "at": "tìm trong trang", "icon": "eye", "c": 3, "s": "gõ con số cần dò"}, {"t": "Đọc trọn câu", "at": "đọc trọn câu", "icon": "check", "c": "ok", "s": "không chỉ con số"}], "board.title": "Tìm một bài báo trong một phút", "board.kicker": "LÀM MẪU"}
- beats: "trong dấu ngoặc kép" → “Tên bài”; "nơi xuất bản" → Nơi xuất bản; "tìm trong trang" → Tìm trong trang; "đọc trọn câu" → Đọc trọn câu

## Scene 14 — Ca thật: câu trả lời

- type: board
- duration: 15.46s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Giờ làm thử một ca. Giả sử AI đưa một đoạn về một bài báo khoa học. AI viết rằng bài báo công bố năm hai nghìn không trăm mười tám, giới thiệu một kiến trúc tên là Transformer, và đạt hai mươi tám phẩy bốn điểm khi dịch từ tiếng Anh sang tiếng Pháp. Bạn thấy có mấy chỗ cần gạch chân?"
- slots: {"board.layout": "chat", "board.items": [{"t": "Bài báo \"Attention Is All You Need\", công bố năm 2018, giới thiệu kiến trúc Transformer. Mô hình đạt 28.4 điểm BLEU ở bài dịch Anh–Pháp.", "who": "ai", "at": "AI viết"}, {"t": "Có mấy chỗ cần gạch chân?", "who": "you", "at": "mấy chỗ cần gạch chân"}], "board.kicker": "CA THỨ NHẤT", "board.note": "BLEU: một thang chấm bản dịch máy", "board.title": "Một câu trả lời về bài báo"}
- beats: "AI viết" → Bài báo "Attention Is All You Need", công bố năm 2018, giới thiệu kiến trúc Transformer. Mô hình đạt 28.4 điểm BLEU ở bài dịch Anh–Pháp.; "mấy chỗ cần gạch chân" → Có mấy chỗ cần gạch chân?

## Scene 15 — Đánh dấu và tìm nguồn

- type: board
- duration: 14.72s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình gạch năm chỗ: tên bài, năm công bố, tên Transformer, số điểm, và cặp tiếng Anh Pháp. Giờ tới câu hỏi một. Mình tìm đúng tên bài trong ngoặc kép, và thấy nó trên arXiv, một kho bài báo khoa học. Bài có thật. Tới đây rất dễ yên tâm mà dừng lại. Mình đi tiếp."
- slots: {"board.layout": "cards", "board.items": [{"t": "Tên bài", "icon": "book", "at": "tên bài"}, {"t": "Năm 2018", "icon": "calendar", "at": "năm công bố"}, {"t": "Transformer", "icon": "chip", "at": "Transformer"}, {"t": "28.4 điểm", "icon": "target", "at": "số điểm"}, {"t": "Anh–Pháp", "icon": "globe", "at": "cặp tiếng Anh Pháp"}], "board.kicker": "CÂU HỎI MỘT", "board.title": "Năm chỗ cần gạch chân"}
- beats: "tên bài" → Tên bài; "năm công bố" → Năm 2018; "Transformer" → Transformer; "số điểm" → 28.4 điểm; "cặp tiếng Anh Pháp" → Anh–Pháp

## Scene 16 — So với bài gốc

- type: board
- duration: 17.28s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Câu hỏi hai. Mình mở bài ra, đọc phần tóm tắt. Bài có giới thiệu Transformer: khớp. Ngày đăng đầu tiên là tháng sáu năm hai nghìn không trăm mười bảy, vậy AI ghi sai năm. Còn hai mươi tám phẩy bốn điểm là của bài dịch Anh Đức. Bài dịch Anh Pháp được bốn mươi mốt phẩy tám. Con số có thật, nhưng bị gắn nhầm chỗ."
- slots: {"board.layout": "rows", "board.items": [{"t": "Giới thiệu Transformer: khớp", "icon": "check", "c": "ok", "at": "giới thiệu Transformer"}, {"t": "AI ghi 2018, gốc là 2017", "icon": "cross", "c": "err", "at": "hai nghìn không trăm mười bảy"}, {"t": "28.4 là của bài dịch Anh–Đức", "s": "Anh–Pháp đạt 41.8", "icon": "cross", "c": "err", "at": "bài dịch Anh Đức"}], "board.kicker": "CÂU HỎI HAI", "board.note": "Nguồn: arxiv.org/abs/1706.03762", "board.title": "So với bài gốc"}
- beats: "giới thiệu Transformer" → Giới thiệu Transformer: khớp; "hai nghìn không trăm mười bảy" → AI ghi 2018, gốc là 2017; "bài dịch Anh Đức" → 28.4 là của bài dịch Anh–Đức
- sound: sfx__ui__error-buzz__v1 @ "ghi sai năm"

## Scene 17 — Phản ứng bài thật

- type: react
- duration: 2.3s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Bài thật mà sai hai chỗ!"
- slots: {"react.pose": "surprised", "react.caption": "Bài thật, sai *hai chỗ*!"}

## Scene 18 — Chỉ cần so chữ với chữ

- type: board
- duration: 12s
- transition_in: xfade
- layout: big, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình không cần hiểu thang điểm đó là gì, cũng không cần biết Transformer chạy ra sao. Mình chỉ so chữ với chữ, số với số, giữa câu của AI và câu trong bài gốc. Vậy là đã bắt được cả hai lỗi."
- slots: {"board.layout": "big", "board.items": [{"t": "Chữ = chữ", "s": "so câu của AI với câu trong nguồn", "c": 2, "at": "so chữ với chữ"}, {"t": "Số = số", "s": "so đúng con số, đúng chỗ", "c": 5, "at": "số với số"}], "board.kicker": "CÁCH LÀM", "board.title": "Chỉ cần so chữ với chữ"}
- beats: "so chữ với chữ" → Chữ = chữ; "số với số" → Số = số

## Scene 19 — Nguồn thật vẫn sai được ba kiểu

- type: board
- duration: 16.04s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nguồn thật thì vẫn sai được theo ba kiểu, biết trước sẽ dễ soi. Sai mốc, như năm công bố lúc nãy. Gắn nhầm chỗ, như điểm của bài này đem cho bài kia. Và nói quá: bài gốc viết có thể giúp, AI kể thành chắc chắn giúp. Kiểu cuối không có con số nào để so, nên phải đọc cả câu.
- slots: {"board.layout": "cards", "board.items": [{"t": "Sai mốc", "at": "Sai mốc", "icon": "calendar", "c": 1, "s": "năm, ngày bị lệch"}, {"t": "Gắn nhầm chỗ", "at": "Gắn nhầm chỗ", "icon": "repeat", "c": 2, "s": "số của chuyện này, đem cho chuyện kia"}, {"t": "Nói quá", "at": "nói quá", "icon": "warning", "c": "err", "s": "“có thể giúp” thành “chắc chắn giúp”"}], "board.title": "Nguồn thật vẫn sai được ba kiểu", "board.kicker": "NHÌN RA KIỂU LỖI"}
- beats: "Sai mốc" → Sai mốc; "Gắn nhầm chỗ" → Gắn nhầm chỗ; "nói quá" → Nói quá

## Scene 20 — Ba kết quả

- type: board
- duration: 15.92s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tra xong thì ghi một trong ba kết quả. Khớp: dùng được, và ghi nguồn gốc, đừng ghi là AI nói. Sai: sửa theo nguồn, rồi tra thêm mấy chi tiết bên cạnh. Không tìm thấy: bỏ đi, hoặc ghi rõ là chưa kiểm chứng. Không tìm thấy chưa chắc là sai, chỉ là bạn chưa có quyền dùng nó như một sự thật."
- slots: {"board.layout": "rows", "board.items": [{"t": "Khớp", "s": "dùng, ghi nguồn gốc, không ghi \"AI nói\"", "icon": "check", "c": "ok", "at": "Khớp"}, {"t": "Sai", "s": "sửa theo nguồn, tra thêm chi tiết bên cạnh", "icon": "cross", "c": "err", "at": "Sai"}, {"t": "Không tìm thấy", "s": "bỏ, hoặc ghi rõ là chưa kiểm chứng", "icon": "question", "c": "warn", "at": "Không tìm thấy"}], "board.title": "Ghi một trong ba kết quả"}
- beats: "Khớp" → Khớp; "Sai" → Sai; "Không tìm thấy" → Không tìm thấy

## Scene 21 — Ghi kết quả nào?

- type: board
- duration: 16.06s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ghi thử ba trường hợp. Một, bạn mở trang của bảo tàng, giờ mở cửa đúng y AI nói. Hai, bạn tìm mãi, không thấy khảo sát mà AI nhắc. Ba, bài gốc ghi mười lăm, AI ghi năm mươi. Mỗi trường hợp ghi gì, và làm gì tiếp?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Giờ mở cửa đúng y trang bảo tàng", "at": "Một, bạn", "icon": "clock", "c": 1}, {"t": "Tìm mãi không thấy khảo sát đó", "at": "Hai, bạn", "icon": "search", "c": 2}, {"t": "Gốc ghi 15, AI ghi 50", "at": "Ba, bài", "icon": "data", "c": 3}], "board.title": "Ghi kết quả nào?", "board.kicker": "CÙNG LÀM"}
- beats: "Một, bạn" → Giờ mở cửa đúng y trang bảo tàng; "Hai, bạn" → Tìm mãi không thấy khảo sát đó; "Ba, bài" → Gốc ghi 15, AI ghi 50

## Scene 22 — Khớp, không tìm thấy, sai

- type: board
- duration: 14.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trường hợp một là khớp, dùng được, ghi nguồn là trang bảo tàng. Trường hợp hai là không tìm thấy: bỏ ra, hoặc ghi chưa kiểm chứng. Trường hợp ba là sai, sửa thành mười lăm. Rồi tra luôn mấy con số bên cạnh, vì đã trượt một chỗ thì chỗ gần đó cũng đáng ngờ.
- slots: {"board.layout": "rows", "board.items": [{"t": "Khớp", "at": "là khớp", "icon": "check", "c": "ok", "s": "ghi nguồn: trang bảo tàng"}, {"t": "Không tìm thấy", "at": "là không tìm thấy", "icon": "question", "c": "warn", "s": "bỏ, hoặc ghi “chưa kiểm chứng”"}, {"t": "Sai", "at": "là sai", "icon": "cross", "c": "err", "s": "sửa thành 15, tra tiếp chỗ bên cạnh"}], "board.title": "Khớp, không tìm thấy, sai", "board.kicker": "ĐÁP ÁN"}
- beats: "là khớp" → Khớp; "là không tìm thấy" → Không tìm thấy; "là sai" → Sai

## Scene 23 — Ca hai: tăng rồi giảm

- type: board
- duration: 12.68s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Ca thứ hai, lần này không có bài báo nào để tra. AI viết: tăng giá mười phần trăm, rồi giảm mười phần trăm, thì giá trở về như cũ. Nghe hợp lý quá đúng không? Bạn thử đoán xem câu này đúng hay sai, trước khi mình tính."
- slots: {"board.layout": "chat", "board.items": [{"t": "Tăng giá 10% rồi giảm 10% thì giá trở về như cũ.", "who": "ai", "at": "tăng giá mười phần trăm"}, {"t": "Đúng hay sai?", "who": "you", "at": "đúng hay sai"}], "board.kicker": "CA THỨ HAI", "board.title": "Tăng 10% rồi giảm 10%"}
- beats: "tăng giá mười phần trăm" → Tăng giá 10% rồi giảm 10% thì giá trở về như cũ.; "đúng hay sai" → Đúng hay sai?

## Scene 24 — Tính thử bằng số thật

- type: board
- duration: 14.52s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Với phép tính, nguồn ngoài chính là một ví dụ số do bạn tự tính. Lấy món đồ giá một trăm nghìn. Tăng mười phần trăm thành một trăm mười nghìn. Giảm mười phần trăm của số đó là bớt mười một nghìn, còn chín mươi chín nghìn. Vậy là câu của AI sai, vì lần giảm tính trên giá đã tăng."
- slots: {"board.layout": "flow", "board.items": [{"t": "100.000 đồng", "s": "giá ban đầu", "icon": "money", "at": "một trăm nghìn"}, {"t": "110.000 đồng", "s": "tăng 10%", "icon": "money", "at": "một trăm mười nghìn"}, {"t": "99.000 đồng", "s": "giảm 10% của 110.000", "icon": "cross", "c": "err", "at": "chín mươi chín nghìn"}], "board.kicker": "TỰ TÍNH", "board.title": "Tính thử bằng số thật"}
- beats: "một trăm nghìn" → 100.000 đồng; "một trăm mười nghìn" → 110.000 đồng; "chín mươi chín nghìn" → 99.000 đồng
- sound: sfx__ui__error-buzz__v1 @ "câu của AI sai"

## Scene 25 — Phản ứng mất tiền

- type: react
- duration: 1.94s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Ơ, mất một nghìn rồi!"
- slots: {"react.pose": "oops", "react.caption": "Ơ, mất *1.000 đồng*!"}

## Scene 26 — Giảm nửa giá, rồi giảm nửa giá nữa

- type: board
- duration: 16.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thêm một câu nữa cho vui. Cửa hàng ghi: giảm năm mươi phần trăm, rồi giảm thêm năm mươi phần trăm. AI bảo: vậy là được miễn phí. Nghe cộng lại đúng một trăm phần trăm luôn. Bạn lấy món đồ một trăm nghìn, tính thử xem còn bao nhiêu.
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "Giảm 50%, rồi giảm thêm 50% là còn bao nhiêu?", "at": "giảm thêm năm mươi", "who": "you"}, {"t": "50 + 50 = 100, vậy là miễn phí!", "at": "miễn phí", "who": "ai"}, {"t": "Thử với món 100.000 đồng…", "at": "món đồ một trăm nghìn", "who": "you"}], "board.title": "Giảm nửa giá, rồi giảm nửa giá nữa", "board.kicker": "THỬ NGAY"}
- beats: "giảm thêm năm mươi" → Giảm 50%, rồi giảm thêm 50% là còn bao nhiêu?; "miễn phí" → 50 + 50 = 100, vậy là miễn phí!; "món đồ một trăm nghìn" → Thử với món 100.000 đồng…

## Scene 27 — Vẫn phải trả 25.000

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Một trăm nghìn, giảm nửa còn năm mươi nghìn. Lần sau giảm nửa của năm mươi nghìn, là bớt hai mươi lăm nghìn. Vậy vẫn phải trả hai mươi lăm nghìn. Cùng một cái bẫy với câu lúc nãy: lần sau tính trên giá mới. Tính bằng số thật thì mười giây là lộ.
- slots: {"board.layout": "flow", "board.items": [{"t": "100.000", "at": "Một trăm nghìn", "icon": "money", "c": 1}, {"t": "50.000", "at": "còn năm mươi nghìn", "icon": "money", "c": 2, "s": "giảm nửa lần một"}, {"t": "25.000", "at": "phải trả", "icon": "check", "c": "ok", "s": "giảm nửa của 50.000"}], "board.title": "Vẫn phải trả 25.000", "board.kicker": "ĐÁP ÁN"}
- beats: "Một trăm nghìn" → 100.000; "còn năm mươi nghìn" → 50.000; "phải trả" → 25.000

## Scene 28 — Hỏi lại AI có được không

- type: board
- duration: 14.96s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Sao không hỏi lại AI cho nhanh: chắc không đấy? Vì nó có thể xin lỗi, rồi đổi câu đúng thành câu sai. Nhờ một AI khác thì sao? Hai bên có thể học từ dữ liệu giống nhau, và sai giống nhau. Dùng để tìm chỗ nghi ngờ thì được. Còn kết luận thì phải dựa vào nguồn gốc."
- slots: {"board.layout": "rows", "board.items": [{"t": "Hỏi lại: \"Chắc không?\"", "s": "AI có thể đổi câu đúng thành câu sai", "icon": "repeat", "c": "err", "at": "hỏi lại"}, {"t": "Nhờ một AI khác kiểm tra", "s": "hai AI có thể sai giống nhau", "icon": "robot", "c": "err", "at": "một AI khác"}, {"t": "Mở nguồn gốc ra xem", "icon": "book", "c": "ok", "at": "nguồn gốc"}], "board.kicker": "CÁI BẪY", "board.title": "Hỏi lại AI có được không?"}
- beats: "hỏi lại" → Hỏi lại: "Chắc không?"; "một AI khác" → Nhờ một AI khác kiểm tra; "nguồn gốc" → Mở nguồn gốc ra xem

## Scene 29 — Có ghi nguồn chưa đủ

- type: board
- duration: 10.96s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có câu trả lời ghi nguồn đầy đủ ở cuối, nhìn rất yên tâm. Nhưng AI bịa được cả nguồn: tên bài, tên sách, đường dẫn. Vậy nên chỉ tính là có nguồn khi bạn đã tự tay mở nó ra và đọc thấy câu cần tìm."
- slots: {"board.layout": "rows", "board.items": [{"t": "AI có ghi nguồn", "s": "nguồn cũng có thể là bịa", "icon": "warning", "c": "warn", "at": "AI bịa được cả nguồn"}, {"t": "Bạn đã mở nguồn ra", "s": "lúc này mới tính là có nguồn", "icon": "check", "c": "ok", "at": "đã tự tay mở nó ra"}], "board.kicker": "CÁI BẪY", "board.title": "Có ghi nguồn đã đủ chưa?"}
- beats: "AI bịa được cả nguồn" → AI có ghi nguồn; "đã tự tay mở nó ra" → Bạn đã mở nguồn ra

## Scene 30 — Hỏi ba lần

- type: board
- duration: 13.02s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có một cách để tìm chỗ đáng ngờ: hỏi cùng một câu ba lần, trong ba cuộc trò chuyện mới. Nếu ba câu trả lời mâu thuẫn nhau, bạn nên nghi ngờ. Nhưng nếu ba câu giống nhau thì sao? Vẫn chưa chứng minh được gì, vì AI có thể sai giống hệt cả ba lần."
- slots: {"board.layout": "rows", "board.items": [{"t": "Ba câu mâu thuẫn nhau", "s": "nên nghi ngờ", "icon": "warning", "c": "warn", "at": "mâu thuẫn nhau"}, {"t": "Ba câu giống nhau", "s": "chưa chứng minh được gì", "icon": "question", "c": 1, "at": "giống nhau"}], "board.kicker": "MẸO TÌM CHỖ NGỜ", "board.title": "Hỏi ba lần, ba cuộc trò chuyện"}
- beats: "mâu thuẫn nhau" → Ba câu mâu thuẫn nhau; "giống nhau" → Ba câu giống nhau

## Scene 31 — Ba lần hỏi, hai đáp án

- type: board
- duration: 14.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm thử nhé. Bạn hỏi năm thành lập của một ngôi trường, ba lần, ba cuộc trò chuyện mới. Lần đầu: một chín chín tám. Lần hai: hai nghìn lẻ một. Lần ba: một chín chín tám. Đừng bỏ phiếu theo số đông. Ba câu đá nhau chỉ nói một điều: chỗ này phải mở trang của trường ra xem.
- slots: {"board.layout": "cards", "board.items": [{"t": "Lần 1: 1998", "at": "Lần đầu", "icon": "chat", "c": 1}, {"t": "Lần 2: 2001", "at": "Lần hai", "icon": "chat", "c": 3}, {"t": "Lần 3: 1998", "at": "Lần ba", "icon": "chat", "c": 1}, {"t": "Mở trang của trường", "at": "trang của trường", "icon": "globe", "c": "ok", "s": "không bỏ phiếu"}], "board.title": "Ba lần hỏi, hai đáp án", "board.kicker": "VÍ DỤ", "board.note": "ví dụ minh hoạ"}
- beats: "Lần đầu" → Lần 1: 1998; "Lần hai" → Lần 2: 2001; "Lần ba" → Lần 3: 1998; "trang của trường" → Mở trang của trường

## Scene 32 — React

- type: react
- duration: 2.14s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai chọi một cũng chưa chắc!
- slots: {"react.pose": "shrug", "react.caption": "*Hai chọi một* chưa chắc!"}

## Scene 33 — Prompt dễ kiểm tra

- type: board
- duration: 16.9s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong thực tế, khi nhờ AI đọc tài liệu, bạn có thể đỡ việc cho mình ngay từ đầu. Hãy dặn: chỉ dùng tài liệu mình đưa, mỗi ý kèm một câu trích nguyên văn. Và dặn thêm: thiếu thì cứ nói là không đủ thông tin. Lúc kiểm tra, bạn chỉ việc dò câu trích trong tài liệu. Vẫn phải dò nhé, vì AI có thể sửa chữ."
- slots: {"board.layout": "chat", "board.items": [{"t": "Chỉ dùng tài liệu tôi đưa. Với mỗi ý, trích nguyên văn câu chứng minh. Không tìm được câu nào thì bỏ ý đó.", "who": "you", "mark": "ok", "at": "chỉ dùng tài liệu mình đưa"}, {"t": "Nếu tài liệu không có thông tin, hãy nói là không đủ thông tin.", "who": "you", "mark": "ok", "at": "không đủ thông tin"}], "board.kicker": "TRONG THỰC TẾ", "board.title": "Dặn trước để dễ kiểm tra"}
- beats: "chỉ dùng tài liệu mình đưa" → Chỉ dùng tài liệu tôi đưa. Với mỗi ý, trích nguyên văn câu chứng minh. Không tìm được câu nào thì bỏ ý đó.; "không đủ thông tin" → Nếu tài liệu không có thông tin, hãy nói là không đủ thông tin.

## Scene 34 — Hỏi trên bản nội quy

- type: board
- duration: 12.96s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Viết ra thì thế này. Bản nội quy đặt trong thẻ. Dưới đó: chỉ dùng văn bản trong thẻ. Sau mỗi ý, trích nguyên văn câu chứng minh và số điều. Nội quy không nói tới thì trả lời là không đủ thông tin. Có số điều, bạn lật đúng chỗ trong vài giây.
- slots: {"board.layout": "chat", "board.items": [{"t": "<noi_quy> … </noi_quy>", "at": "đặt trong thẻ", "who": "you"}, {"t": "Chỉ dùng văn bản trong thẻ. Sau mỗi ý, trích nguyên văn câu chứng minh và số điều.", "at": "trích nguyên văn", "who": "you"}, {"t": "Nội quy không nói tới thì trả lời: không đủ thông tin.", "at": "không nói tới", "who": "you", "mark": "ok"}], "board.title": "Hỏi trên bản nội quy", "board.kicker": "LÀM MẪU"}
- beats: "đặt trong thẻ" → <noi_quy> … </noi_quy>; "trích nguyên văn" → Chỉ dùng văn bản trong thẻ. Sau mỗi ý, trích nguyên văn câu chứng minh và số điều.; "không nói tới" → Nội quy không nói tới thì trả lời: không đủ thông tin.

## Scene 35 — Câu trích bị thêm hai chữ

- type: board
- duration: 13.74s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Và đây là lý do vẫn phải dò. Bản gốc viết: vắng quá ba buổi thì phải báo. AI trích: vắng quá ba buổi liên tiếp thì phải báo. Thêm có hai chữ liên tiếp, mà nghĩa khác hẳn. Bạn vắng bốn buổi rải rác, theo bản gốc là phải báo, theo câu trích thì không.
- slots: {"board.layout": "versus", "board.items": [{"t": "Bản gốc", "at": "Bản gốc viết", "icon": "file", "c": "ok", "l": ["“Vắng quá ba buổi thì phải báo”", "Vắng 4 buổi rải rác: phải báo"]}, {"t": "Câu AI trích", "at": "AI trích", "icon": "robot", "c": "err", "l": ["“…quá ba buổi liên tiếp…”", "Vắng 4 buổi rải rác: khỏi báo?"]}], "board.title": "Câu trích bị thêm hai chữ", "board.kicker": "SOI KỸ", "board.note": "ví dụ minh hoạ"}
- beats: "Bản gốc viết" → Bản gốc; "AI trích" → Câu AI trích

## Scene 36 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai chữ thôi mà khác hẳn!
- slots: {"react.pose": "surprised", "react.caption": "*Hai chữ* mà khác hẳn!"}

## Scene 37 — Thử ngay

- type: board
- duration: 15.88s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn. Đoạn gốc viết: khảo sát hai trăm học sinh của trường, hai mươi bảy phần trăm dùng điện thoại hơn ba giờ mỗi ngày. AI tóm tắt thành: bảy mươi hai phần trăm học sinh Việt Nam dùng điện thoại hơn ba giờ mỗi ngày. Có hai lỗi trong đó. Bấm dừng video và tìm thử nhé."
- slots: {"board.layout": "versus", "board.items": [{"t": "Đoạn gốc", "icon": "file", "l": ["Khảo sát 200 học sinh", "của trường:", "27% dùng điện thoại", "hơn 3 giờ mỗi ngày"], "c": 1, "at": "Đoạn gốc"}, {"t": "AI tóm tắt", "icon": "robot", "l": ["Theo khảo sát,", "72% học sinh Việt Nam", "dùng điện thoại", "hơn 3 giờ mỗi ngày"], "c": 5, "at": "AI tóm tắt"}], "board.kicker": "THỬ NGAY", "board.title": "Tìm hai lỗi"}
- beats: "Đoạn gốc" → Đoạn gốc; "AI tóm tắt" → AI tóm tắt

## Scene 38 — Chữa bài

- type: board
- duration: 16.84s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Lỗi thứ nhất dễ thấy: con số bị đảo, gốc là hai mươi bảy phần trăm. Lỗi thứ hai kín hơn: học sinh Việt Nam. Khảo sát chỉ hỏi hai trăm học sinh của một trường, không thể nói thay cho cả nước. Câu sửa lại là: trong hai trăm học sinh được khảo sát ở trường, hai mươi bảy phần trăm dùng điện thoại hơn ba giờ mỗi ngày."
- slots: {"board.layout": "rows", "board.items": [{"t": "72%: sai, gốc là 27%", "icon": "cross", "c": "err", "at": "con số"}, {"t": "\"Học sinh Việt Nam\": nói quá", "s": "chỉ hỏi 200 học sinh của một trường", "icon": "cross", "c": "err", "at": "học sinh Việt Nam"}, {"t": "Trong 200 học sinh được hỏi: 27%", "icon": "check", "c": "ok", "at": "Câu sửa lại"}], "board.kicker": "ĐÁP ÁN", "board.title": "Hai lỗi, và câu sửa lại"}
- beats: "con số" → 72%: sai, gốc là 27%; "học sinh Việt Nam" → "Học sinh Việt Nam": nói quá; "Câu sửa lại" → Trong 200 học sinh được hỏi: 27%
- sound: sfx__ui__ding-success__v1 @ "Câu sửa lại"

## Scene 39 — Món mới của quán

- type: board
- duration: 15.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm thêm một câu cho chắc. Đoạn gốc: quán khảo sát năm mươi khách quen, bốn mươi người thích món mới. AI tóm tắt: chín mươi phần trăm người tiêu dùng thích món mới. Lại có hai lỗi. Lần này bạn phải tự tính một chút.
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "Gốc: khảo sát 50 khách quen, 40 người thích món mới.", "at": "Đoạn gốc", "who": "you"}, {"t": "90% người tiêu dùng thích món mới.", "at": "AI tóm tắt", "who": "ai"}, {"t": "Tìm hai lỗi!", "at": "hai lỗi", "who": "you"}], "board.title": "Món mới của quán", "board.kicker": "THỬ THÊM"}
- beats: "Đoạn gốc" → Gốc: khảo sát 50 khách quen, 40 người thích món mới.; "AI tóm tắt" → 90% người tiêu dùng thích món mới.; "hai lỗi" → Tìm hai lỗi!

## Scene 40 — 80%, và chỉ là khách quen

- type: board
- duration: 12.02s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bốn mươi trên năm mươi là tám mươi phần trăm, không phải chín mươi. Còn khách quen của quán bị nói thành người tiêu dùng. Mà khách quen thì vốn đã thích quán rồi. Lỗi nói quá này giống hệt ca học sinh lúc nãy, gặp hai lần là bạn quen mắt.
- slots: {"board.layout": "rows", "board.items": [{"t": "40 / 50 = 80%", "at": "Bốn mươi trên năm mươi", "icon": "data", "c": "ok", "s": "không phải 90%"}, {"t": "“Khách quen” ≠ “người tiêu dùng”", "at": "khách quen của quán", "icon": "people", "c": "err", "s": "nói quá"}, {"t": "Khách quen vốn đã thích quán", "at": "vốn đã thích", "icon": "heart", "c": "warn"}], "board.title": "80%, và chỉ là khách quen", "board.kicker": "ĐÁP ÁN"}
- beats: "Bốn mươi trên năm mươi" → 40 / 50 = 80%; "khách quen của quán" → “Khách quen” ≠ “người tiêu dùng”; "vốn đã thích" → Khách quen vốn đã thích quán

## Scene 41 — React

- type: react
- duration: 2.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Khách quen mà, khen là phải!
- slots: {"react.pose": "happy", "react.caption": "*Khách quen* mà!"}

## Scene 42 — Câu nghe rất khoa học

- type: board
- duration: 15.22s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Thêm một câu để bạn luyện mắt. Theo nghiên cứu của một đại học hàng đầu ở Mỹ, uống nước ấm buổi sáng giúp thông minh hơn ba mươi phần trăm. Nghe rất khoa học, mà đại học nào, nghiên cứu nào, thì không nói. Không có tên để tìm, tức là chưa qua nổi câu hỏi một. Vậy đừng chia sẻ nó như một sự thật."
- slots: {"board.layout": "chat", "board.items": [{"t": "Theo nghiên cứu của một đại học hàng đầu ở Mỹ, uống nước ấm buổi sáng giúp thông minh hơn 30%.", "who": "ai", "mark": "err", "at": "Theo nghiên cứu"}, {"t": "Đại học nào? Nghiên cứu nào?", "who": "you", "at": "đại học nào"}], "board.kicker": "LUYỆN MẮT", "board.title": "Câu nghe rất khoa học"}
- beats: "Theo nghiên cứu" → Theo nghiên cứu của một đại học hàng đầu ở Mỹ, uống nước ấm buổi sáng giúp thông minh hơn 30%.; "đại học nào" → Đại học nào? Nghiên cứu nào?

## Scene 43 — Hỏi thứ bạn rành nhất

- type: board
- duration: 13.68s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tập dễ nhất là hỏi AI về thứ bạn rành: đội bóng bạn mê, món bạn hay nấu, khu phố bạn ở. Chọn ba chi tiết trong câu trả lời. Mở nguồn, ghi khớp, sai, hay không tìm thấy. Vì bạn rành sẵn, bạn sẽ thấy rất rõ nó hay trượt ở kiểu nào.
- slots: {"board.layout": "flow", "board.items": [{"t": "Hỏi thứ mình rành", "at": "thứ bạn rành", "icon": "heart", "c": 1}, {"t": "Chọn 3 chi tiết", "at": "ba chi tiết", "icon": "pencil", "c": 2}, {"t": "Mở nguồn, ghi lại", "at": "Mở nguồn", "icon": "search", "c": 3}, {"t": "Thấy chỗ hay trượt", "at": "hay trượt", "icon": "eye", "c": "ok"}], "board.title": "Hỏi thứ bạn rành nhất", "board.kicker": "LÀM NGAY HÔM NAY"}
- beats: "thứ bạn rành" → Hỏi thứ mình rành; "ba chi tiết" → Chọn 3 chi tiết; "Mở nguồn" → Mở nguồn, ghi lại; "hay trượt" → Thấy chỗ hay trượt

## Scene 44 — Bạn trả lời sao?

- type: board
- duration: 15.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Câu ôn cuối. Một người bạn nói: tôi đưa cho AI khác kiểm tra rồi, nó bảo đúng. Bạn trả lời người đó sao, và chỉ họ làm hai bước nào? Bấm dừng, nói thành tiếng, rồi so với phần tóm lại.
- hold: 5s
- slots: {"board.layout": "chat", "board.items": [{"t": "(bạn của bạn) Mình đưa AI khác kiểm tra rồi, nó bảo đúng!", "at": "nó bảo đúng", "who": "ai"}, {"t": "…", "at": "trả lời người đó", "who": "you"}], "board.title": "Bạn trả lời sao?", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "nó bảo đúng" → (bạn của bạn) Mình đưa AI khác kiểm tra rồi, nó bảo đúng!; "trả lời người đó" → …

## Scene 45 — Tóm lại

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. Đọc một lượt, gạch chân con số, tên, nguồn, và những câu nói chung cho tất cả. Với mỗi chỗ, hỏi hai câu: nguồn có thật không, và có nói đúng như vậy không. Gặp phép tính thì tự thử bằng số. Chưa tìm thấy bằng chứng thì chưa dùng như sự thật."
- slots: {"board.layout": "rows", "board.items": [{"t": "Gạch chân số, tên, nguồn", "icon": "pencil", "at": "gạch chân"}, {"t": "Nguồn có thật không?", "icon": "search", "at": "nguồn có thật không"}, {"t": "Nguồn có nói đúng vậy không?", "icon": "eye", "at": "có nói đúng như vậy không"}, {"t": "Phép tính thì tự thử bằng số", "icon": "money", "at": "tự thử bằng số"}], "board.kicker": "TÓM LẠI", "board.title": "Mang về bốn ý"}
- beats: "gạch chân" → Gạch chân số, tên, nguồn; "nguồn có thật không" → Nguồn có thật không?; "có nói đúng như vậy không" → Nguồn có nói đúng vậy không?; "tự thử bằng số" → Phép tính thì tự thử bằng số

## Scene 46 — Bài tiếp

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
