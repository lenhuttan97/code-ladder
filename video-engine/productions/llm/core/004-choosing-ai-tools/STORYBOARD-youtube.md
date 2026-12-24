---
format: youtube
lesson: tracks/llm/core/L0-beginner/004-choosing-ai-tools/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: chọn khả năng của ứng dụng AI theo việc, bằng bốn câu hỏi -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 5.38s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ứng dụng AI bây giờ đầy nút bấm. Bấm sai nút, bạn chờ dài cổ mà vẫn nhận tin cũ.
- slots: {"hook.text": "Tìm web, Suy nghĩ, Tải file: bấm nút nào?"}

## Scene 2 — Title

- type: title
- duration: 10.66s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem xong video này, bạn sẽ biết mỗi nút trong ứng dụng AI bù cho điểm yếu nào của nó. Và bạn có bốn câu hỏi ngắn để chọn đúng nút, dù là việc ở nhà, ở trường hay ở công ty.
- slots: {"title.kicker": "LLM #004", "title.title": "Chọn công cụ AI thế nào?", "title.sub": "Động cơ và xe → Các nút → Bốn câu hỏi"}

## Scene 3 — Intro

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Các nút bù cho điểm yếu

- type: board
- duration: 12.42s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bài trước mình nói về bốn giới hạn của AI: không biết chuyện mới, hay bịa, dễ quên, và tính sai. Các ứng dụng gắn thêm nút để bù cho mấy điểm đó. Tên nút mỗi nơi một khác, nên bạn hãy nhớ khả năng, đừng nhớ tên.
- slots: {"board.layout": "rows", "board.items": [{"t": "Không biết chuyện mới", "at": "không biết chuyện mới", "icon": "clock"}, {"t": "Hay bịa khi thiếu thông tin", "at": "hay bịa", "icon": "question"}, {"t": "Dễ quên", "at": "dễ quên", "icon": "file"}, {"t": "Tính sai", "at": "tính sai", "icon": "data"}], "board.title": "Các nút bù cho điểm yếu", "board.kicker": "NHẮC LẠI"}
- beats: "không biết chuyện mới" → Không biết chuyện mới; "hay bịa" → Hay bịa khi thiếu thông tin; "dễ quên" → Dễ quên; "tính sai" → Tính sai

## Scene 5 — Analogy

- type: analogy
- duration: 11.96s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trước hết, phân biệt hai thứ. Mô hình là phần đoán chữ, giống như động cơ. Ứng dụng là thứ bạn mở ra bấm, giống như chiếc xe: có vô lăng, có ghế, có đèn. Cùng một động cơ, người ta lắp được vào nhiều chiếc xe khác nhau.
- slots: {"analogy.illustration": ["illus__object__engine-car__v1"], "analogy.label": "Mô hình là động cơ", "analogy.kicker": "Giống như là"}

## Scene 6 — Lỗi của động cơ hay của xe?

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phân biệt để làm gì? Để biết phải đổi cái gì khi kết quả chưa tốt. Ví dụ câu trả lời thiếu tin mới. Đừng vội chê mô hình dốt. Có khi chỉ vì ứng dụng chưa bật tìm web, bạn bật lên là xong.
- slots: {"board.layout": "versus", "board.items": [{"t": "Mô hình", "at": "chê mô hình", "icon": "brain", "c": 3, "l": ["Phần đoán chữ", "Có loại nhanh, loại nghĩ kỹ"]}, {"t": "Ứng dụng", "at": "ứng dụng chưa bật", "icon": "phone", "c": 1, "l": ["Ô chat, lịch sử, các nút", "Bật thêm khả năng ở đây"]}], "board.title": "Lỗi của động cơ hay của xe?", "board.kicker": "PHẦN 1"}
- beats: "chê mô hình" → Mô hình; "ứng dụng chưa bật" → Ứng dụng

## Scene 7 — Đổi động cơ hay bấm thêm nút?

- type: board
- duration: 16.78s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử bắt bệnh ba ca nhé. Ca một, hỏi lịch thi đấu tuần này, nó đưa lịch năm ngoái. Ca hai, nhờ xếp lịch trực cho sáu người với đủ thứ điều kiện, nó xếp trùng. Ca ba, hỏi về nội quy lớp bạn, nó trả lời chung chung. Mỗi ca bạn đổi cái gì?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Đưa lịch thi đấu năm ngoái", "at": "Ca một", "icon": "question", "c": 1}, {"t": "Xếp lịch trực bị trùng", "at": "Ca hai", "icon": "question", "c": 2}, {"t": "Trả lời nội quy lớp chung chung", "at": "Ca ba", "icon": "question", "c": 3}], "board.title": "Đổi động cơ hay bấm thêm nút?", "board.kicker": "CÙNG LÀM"}
- beats: "Ca một" → Đưa lịch thi đấu năm ngoái; "Ca hai" → Xếp lịch trực bị trùng; "Ca ba" → Trả lời nội quy lớp chung chung

## Scene 8 — Ba bệnh, ba cách chữa

- type: board
- duration: 12.88s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ca một thiếu tin mới, bật tìm web, đó là phần của chiếc xe. Ca hai nhiều điều kiện, đổi sang kiểu suy luận, đó là đổi động cơ. Ca ba nó chưa từng thấy nội quy lớp bạn, nên đưa file vào cho nó đọc. Không ca nào phải chê AI dốt cả.
- slots: {"board.layout": "rows", "board.items": [{"t": "Lịch cũ: bật tìm web", "at": "bật tìm web", "icon": "search", "c": 1, "s": "phần của ứng dụng"}, {"t": "Xếp trùng: đổi sang suy luận", "at": "kiểu suy luận", "icon": "brain", "c": 5, "s": "phần của mô hình"}, {"t": "Chung chung: đưa file vào", "at": "đưa file vào", "icon": "file", "c": "ok", "s": "nó chưa từng thấy nội quy"}], "board.title": "Ba bệnh, ba cách chữa", "board.kicker": "ĐÁP ÁN"}
- beats: "bật tìm web" → Lịch cũ: bật tìm web; "kiểu suy luận" → Xếp trùng: đổi sang suy luận; "đưa file vào" → Chung chung: đưa file vào

## Scene 9 — React

- type: react
- duration: 2.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hoá ra mình bấm thiếu nút!
- slots: {"react.pose": "surprised", "react.caption": "Mình *bấm thiếu nút*!"}

## Scene 10 — Trả lời nhanh hay nghĩ kỹ?

- type: board
- duration: 11.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần hai: có hai kiểu mô hình. Kiểu nhanh, hỏi là viết câu trả lời ngay. Kiểu suy luận thì viết nháp trước: chia bài toán, thử vài hướng, rồi mới trả lời. Trong ứng dụng, nó thường mang tên Suy nghĩ, hoặc Thinking.
- slots: {"board.layout": "versus", "board.items": [{"t": "Kiểu nhanh", "at": "Kiểu nhanh", "icon": "clock", "c": 1, "l": ["Hỏi là trả lời ngay", "Dễ trượt bài nhiều bước"]}, {"t": "Kiểu suy luận", "at": "Kiểu suy luận", "icon": "brain", "c": 3, "l": ["Viết nháp rồi mới trả lời", "Chậm hơn, tốn hơn"]}], "board.title": "Trả lời nhanh hay nghĩ kỹ?", "board.kicker": "PHẦN 2"}
- beats: "Kiểu nhanh" → Kiểu nhanh; "Kiểu suy luận" → Kiểu suy luận

## Scene 11 — Nó viết gì trong tờ nháp?

- type: board
- duration: 15.86s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tờ nháp đó trông ra sao? Bạn nhờ xếp ba bạn A, B, C trực ba buổi. Bạn A không trực thứ hai, bạn B chỉ rảnh thứ tư. Nháp của nó đi từng bước. B phải là thứ tư. A còn thứ ba, vì thứ hai không được. Vậy bạn cuối cùng nhận thứ hai. Có nháp nên nó đỡ xếp trùng.
- slots: {"board.layout": "chat", "board.items": [{"t": "Xếp A, B, C trực thứ 2, 3, 4. A không trực thứ 2, B chỉ rảnh thứ 4.", "at": "nhờ xếp", "who": "you"}, {"t": "Nháp: B → thứ 4.", "at": "B phải là", "who": "ai"}, {"t": "Nháp: A không được thứ 2 → thứ 3.", "at": "A còn thứ ba", "who": "ai"}, {"t": "Vậy C → thứ 2.", "at": "bạn cuối cùng", "who": "ai", "mark": "ok"}], "board.title": "Nó viết gì trong tờ nháp?", "board.kicker": "XEM TỜ NHÁP", "board.note": "ví dụ minh hoạ"}
- beats: "nhờ xếp" → Xếp A, B, C trực thứ 2, 3, 4. A không trực thứ 2, B chỉ rảnh thứ 4.; "B phải là" → Nháp: B → thứ 4.; "A còn thứ ba" → Nháp: A không được thứ 2 → thứ 3.; "bạn cuối cùng" → Vậy C → thứ 2.

## Scene 12 — Việc nào dùng kiểu nào?

- type: board
- duration: 11.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dịch một đoạn văn, viết lại một câu, đặt tên cho con mèo: dùng kiểu nhanh. Xếp thời khoá biểu cho năm giáo viên, hay dò lỗi trong một bài giải dài: dùng kiểu suy luận, vì có nhiều điều kiện phải khớp với nhau.
- slots: {"board.layout": "rows", "board.items": [{"t": "Dịch đoạn văn, viết lại câu", "at": "Dịch một đoạn", "icon": "chat", "c": 1, "s": "nhanh"}, {"t": "Đặt tên cho con mèo", "at": "đặt tên", "icon": "heart", "c": 1, "s": "nhanh"}, {"t": "Thời khoá biểu cho 5 giáo viên", "at": "Xếp thời khoá biểu", "icon": "calendar", "c": 3, "s": "suy luận"}, {"t": "Dò lỗi trong bài giải dài", "at": "dò lỗi", "icon": "search", "c": 3, "s": "suy luận"}], "board.title": "Việc nào dùng kiểu nào?", "board.kicker": "VÍ DỤ"}
- beats: "Dịch một đoạn" → Dịch đoạn văn, viết lại câu; "đặt tên" → Đặt tên cho con mèo; "Xếp thời khoá biểu" → Thời khoá biểu cho 5 giáo viên; "dò lỗi" → Dò lỗi trong bài giải dài

## Scene 13 — React

- type: react
- duration: 2.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy cứ bật suy luận suốt cho chắc?
- slots: {"react.pose": "cheer", "react.caption": "Bật *suốt* cho chắc?"}

## Scene 14 — Nghĩ lâu không thêm tin mới

- type: board
- duration: 10.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đừng nhé. Đổi giọng một tin nhắn mà ngồi chờ thì không đáng. Hơn nữa, nghĩ lâu không làm nó biết thêm điều gì. Hỏi giá vàng hôm nay mà không có tìm web, thì mô hình suy luận cũng chịu.
- hold: 1.2s
- slots: {"board.layout": "big", "board.items": [{"t": "Nghĩ lâu", "at": "nghĩ lâu không", "icon": "brain", "c": 3, "s": "sắp xếp điều đã có"}, {"t": "0 tin mới", "at": "không có tìm web", "icon": "cross", "c": "err", "s": "không tìm web thì vẫn chịu"}], "board.title": "Nghĩ lâu không thêm tin mới", "board.kicker": "HIỂU LẦM"}
- beats: "nghĩ lâu không" → Nghĩ lâu; "không có tìm web" → 0 tin mới
- sound: sfx__ui__error-buzz__v1 @ "cũng chịu"

## Scene 15 — Nhanh hay suy luận?

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn chọn nhé. Việc một, sửa lỗi chính tả một email. Việc hai, xếp ba mươi khách vào năm bàn, có người không muốn ngồi cạnh nhau. Việc ba, dịch thực đơn quán ăn. Việc nào đáng để chờ?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Sửa chính tả một email", "at": "Việc một", "icon": "mail", "c": 1}, {"t": "Xếp 30 khách vào 5 bàn", "at": "Việc hai", "icon": "people", "c": 2}, {"t": "Dịch thực đơn", "at": "Việc ba", "icon": "book", "c": 3}], "board.title": "Nhanh hay suy luận?", "board.kicker": "THỬ NGAY", "board.note": "ví dụ minh hoạ"}
- beats: "Việc một" → Sửa chính tả một email; "Việc hai" → Xếp 30 khách vào 5 bàn; "Việc ba" → Dịch thực đơn

## Scene 16 — Cứ bắt đầu bằng kiểu nhanh

- type: board
- duration: 11.78s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chỉ có việc xếp bàn là đáng chờ. Hai việc kia để kiểu nhanh. Còn khi phân vân thì có một mẹo: cứ thử kiểu nhanh trước. Thấy nó trượt vì nhiều điều kiện quá, mới nâng lên suy luận. Bạn chỉ trả giá chờ khi thật sự cần.
- slots: {"board.layout": "flow", "board.items": [{"t": "Thử kiểu nhanh", "at": "thử kiểu nhanh", "icon": "target", "c": 1}, {"t": "Xem kết quả", "at": "Thấy nó trượt", "icon": "eye", "c": 2, "s": "có trượt điều kiện nào?"}, {"t": "Nâng lên suy luận", "at": "nâng lên suy luận", "icon": "brain", "c": 5, "s": "chỉ khi cần"}], "board.title": "Cứ bắt đầu bằng kiểu nhanh", "board.kicker": "ĐÁP ÁN"}
- beats: "thử kiểu nhanh" → Thử kiểu nhanh; "Thấy nó trượt" → Xem kết quả; "nâng lên suy luận" → Nâng lên suy luận

## Scene 17 — Tìm web

- type: board
- duration: 12.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần ba: bốn khả năng gắn thêm. Đầu tiên là tìm web. Ứng dụng đi tìm vài trang, rồi đưa nội dung cho mô hình đọc. Nó bù cho chuyện không biết tin mới. Nhưng trang tìm được có thể cũ hoặc sai, nên bạn mở nguồn, xem ngày đăng.
- slots: {"board.layout": "flow", "board.items": [{"t": "Tìm vài trang", "at": "đi tìm vài trang", "icon": "search", "s": "trên web"}, {"t": "Đưa AI đọc", "at": "đưa nội dung", "icon": "eye", "s": "thêm tin mới"}, {"t": "Mở nguồn", "at": "mở nguồn", "icon": "check", "c": "ok", "s": "bạn xem ngày đăng"}], "board.title": "Tìm web", "board.kicker": "PHẦN 3"}
- beats: "đi tìm vài trang" → Tìm vài trang; "đưa nội dung" → Đưa AI đọc; "mở nguồn" → Mở nguồn

## Scene 18 — Mở nguồn, xem ngày

- type: board
- duration: 13.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ bạn hỏi giờ mở cửa bảo tàng. Nó đáp: mở tới năm giờ chiều, kèm một đường dẫn. Bạn bấm vào, thấy bài đăng từ ba năm trước. Vậy là chưa dùng được. Bạn bảo nó tìm trên trang chính thức của bảo tàng, hoặc tự mở trang đó, vài giây là xong.
- slots: {"board.layout": "chat", "board.items": [{"t": "Bảo tàng mở cửa tới mấy giờ?", "at": "giờ mở cửa", "who": "you"}, {"t": "Tới 5 giờ chiều. (kèm đường dẫn)", "at": "năm giờ chiều", "who": "ai"}, {"t": "Bài này đăng ba năm trước!", "at": "ba năm trước", "who": "you", "mark": "err"}, {"t": "Tìm trên trang chính thức của bảo tàng giúp mình.", "at": "trang chính thức", "who": "you", "mark": "ok"}], "board.title": "Mở nguồn, xem ngày", "board.kicker": "LÀM MẪU", "board.note": "ví dụ minh hoạ"}
- beats: "giờ mở cửa" → Bảo tàng mở cửa tới mấy giờ?; "năm giờ chiều" → Tới 5 giờ chiều. (kèm đường dẫn); "ba năm trước" → Bài này đăng ba năm trước!; "trang chính thức" → Tìm trên trang chính thức của bảo tàng giúp mình.

## Scene 19 — React

- type: react
- duration: 2.04s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tin mới mà ba tuổi rồi!
- slots: {"react.pose": "surprised", "react.caption": "Tin mới mà *ba tuổi*!"}

## Scene 20 — Đọc file

- type: board
- duration: 11.34s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thứ hai là đọc file. Bạn tải tài liệu lên, nội dung được đưa vào cuộc trò chuyện. Nó có cái thật để dựa vào, nên bớt phải đoán. Cái giá là file dài sẽ chiếm chỗ trên bàn làm việc, nên chỉ đưa phần cần dùng.
- slots: {"board.layout": "versus", "board.items": [{"t": "Được gì", "at": "có cái thật", "icon": "check", "c": "ok", "l": ["Có tài liệu thật để dựa", "Bớt phải đoán"]}, {"t": "Để ý gì", "at": "Cái giá", "icon": "warning", "c": "warn", "l": ["File dài chiếm chỗ", "Chỉ đưa phần cần dùng"]}], "board.title": "Đọc file", "board.kicker": "PHẦN 3"}
- beats: "có cái thật" → Được gì; "Cái giá" → Để ý gì

## Scene 21 — File 300 trang, hỏi một điều

- type: board
- duration: 13.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đố bạn. Bạn có hợp đồng ba trăm trang, chỉ cần hỏi đúng một điều khoản. Nút đọc file có rồi, vậy kéo cả ba trăm trang vào là xong? Bạn nhớ lại chiếc bàn làm việc của bài trước xem.
- hold: 3s
- slots: {"board.layout": "chat", "board.items": [{"t": "(kéo vào file 300 trang) Điều khoản phạt nói gì?", "at": "ba trăm trang", "who": "you"}, {"t": "Để mình tìm trong 300 trang…", "at": "kéo cả", "who": "ai"}], "board.title": "File 300 trang, hỏi một điều", "board.kicker": "ĐỐ BẠN"}
- beats: "ba trăm trang" → (kéo vào file 300 trang) Điều khoản phạt nói gì?; "kéo cả" → Để mình tìm trong 300 trang…

## Scene 22 — Đưa một chương, xin nguyên văn

- type: board
- duration: 10.78s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Kéo hết vào thì chỗ cần dễ bị sót, vì nó nằm đâu đó ở giữa. Bạn tách riêng chương có điều khoản đó. Đưa mỗi chương ấy thôi. Rồi yêu cầu trích nguyên văn, để bạn dò lại với bản gốc trong nửa phút.
- slots: {"board.layout": "rows", "board.items": [{"t": "Tách chương cần hỏi", "at": "tách riêng chương", "icon": "file", "c": 1}, {"t": "Đưa mỗi chương đó", "at": "mỗi chương ấy", "icon": "target", "c": 2}, {"t": "Xin trích nguyên văn", "at": "trích nguyên văn", "icon": "check", "c": "ok", "s": "dò lại với bản gốc"}], "board.title": "Đưa một chương, xin nguyên văn", "board.kicker": "ĐÁP ÁN"}
- beats: "tách riêng chương" → Tách chương cần hỏi; "mỗi chương ấy" → Đưa mỗi chương đó; "trích nguyên văn" → Xin trích nguyên văn

## Scene 23 — Bộ nhớ

- type: board
- duration: 12.36s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thứ ba là bộ nhớ. Ứng dụng lưu vài ghi chú về bạn, rồi đưa lại cho mô hình đọc vào lần sau. Nó không học từ bạn đâu, chỉ đọc lại tờ ghi chú. Mà nó ghi cả điều bạn không muốn, nên thỉnh thoảng bạn vào cài đặt xem và xoá.
- slots: {"board.layout": "versus", "board.items": [{"t": "Được gì", "at": "đưa lại cho mô hình", "icon": "file", "c": "ok", "l": ["Lần sau khỏi nhắc lại", "Là ghi chú, không phải học"]}, {"t": "Để ý gì", "at": "ghi cả điều", "icon": "trash", "c": "warn", "l": ["Ghi cả điều không muốn", "Vào cài đặt xem và xoá"]}], "board.title": "Bộ nhớ", "board.kicker": "PHẦN 3"}
- beats: "đưa lại cho mô hình" → Được gì; "ghi cả điều" → Để ý gì

## Scene 24 — “Nó nhớ mình ăn chay!”

- type: board
- duration: 13.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nghe câu này nhé. Chatbot nhớ tôi ăn chay từ tuần trước, vậy là nó đã học từ tôi. Sai ở đâu? Tuần trước, ứng dụng ghi một dòng: người dùng ăn chay. Hôm nay nó đưa dòng đó cho mô hình đọc. Bạn vào cài đặt xoá dòng ấy, là nó quên ngay.
- slots: {"board.layout": "chat", "board.items": [{"t": "Nó nhớ tôi ăn chay, vậy là nó học từ tôi rồi!", "at": "nhớ tôi ăn chay", "who": "you", "mark": "err"}, {"t": "Ghi chú: người dùng ăn chay.", "at": "người dùng ăn chay", "who": "ai"}, {"t": "(xoá ghi chú) Gợi ý món cho mình nhé?", "at": "xoá dòng ấy", "who": "you"}, {"t": "Bạn có kiêng món nào không?", "at": "nó quên ngay", "who": "ai"}], "board.title": "“Nó nhớ mình ăn chay!”", "board.kicker": "TÌM LỖI", "board.note": "ví dụ minh hoạ"}
- beats: "nhớ tôi ăn chay" → Nó nhớ tôi ăn chay, vậy là nó học từ tôi rồi!; "người dùng ăn chay" → Ghi chú: người dùng ăn chay.; "xoá dòng ấy" → (xoá ghi chú) Gợi ý món cho mình nhé?; "nó quên ngay" → Bạn có kiêng món nào không?

## Scene 25 — Agent

- type: board
- duration: 13.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thứ tư là agent, tức là AI tự làm nhiều bước: mở trang, sửa file, gửi đi. Ba cái trước chỉ đưa thêm chữ cho nó đọc. Còn cái này cho nó thêm tay chân. Tiện thật, nhưng nó làm sai là sai ngoài đời, không chỉ sai trên giấy.
- slots: {"board.layout": "versus", "board.items": [{"t": "Được gì", "at": "tự làm nhiều bước", "icon": "robot", "c": "ok", "l": ["Tự mở trang, sửa file, gửi", "Đỡ việc nhiều bước"]}, {"t": "Để ý gì", "at": "làm sai", "icon": "warning", "c": "err", "l": ["Sai là sai thật", "Bài 010 nói kỹ"]}], "board.title": "Agent", "board.kicker": "PHẦN 3"}
- beats: "tự làm nhiều bước" → Được gì; "làm sai" → Để ý gì

## Scene 26 — Sai trên giấy, sai ngoài đời

- type: board
- duration: 12.38s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cùng là nhầm giờ họp thôi. Bạn nhờ AI viết nháp email, nó ghi nhầm ba giờ thành bốn giờ. Bạn đọc, thấy, sửa, chưa ai biết. Còn agent thì viết xong gửi luôn cho cả phòng. Mười người đến trễ một tiếng. Lỗi y hệt, hậu quả khác xa.
- slots: {"board.layout": "versus", "board.items": [{"t": "Chỉ viết nháp", "at": "viết nháp email", "icon": "pencil", "c": "ok", "l": ["Nhầm 3 giờ thành 4 giờ", "Bạn đọc, sửa, chưa ai biết"]}, {"t": "Agent gửi luôn", "at": "Còn agent", "icon": "mail", "c": "err", "l": ["Vẫn lỗi nhầm đó", "Mười người đến trễ"]}], "board.title": "Sai trên giấy, sai ngoài đời", "board.kicker": "SO SÁNH", "board.note": "ví dụ minh hoạ"}
- beats: "viết nháp email" → Chỉ viết nháp; "Còn agent" → Agent gửi luôn

## Scene 27 — React

- type: react
- duration: 1.88s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mười người đứng chờ mình!
- slots: {"react.pose": "oops", "react.caption": "*Mười người* đứng chờ!"}

## Scene 28 — Chạy code để tính

- type: board
- duration: 11.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều ứng dụng còn cho AI chạy code để tính. Thay vì cộng nhẩm bằng chữ rồi trượt, nó viết ra một phép tính, cho máy chạy, rồi đọc kết quả cho bạn. Đây là cách bù cho điểm yếu về toán mà bài trước mình đã nói.
- slots: {"board.layout": "flow", "board.items": [{"t": "Viết phép tính", "at": "viết ra một phép tính", "icon": "pencil", "s": "bằng code"}, {"t": "Máy chạy", "at": "cho máy chạy", "icon": "gear", "s": "tính thật, không đoán"}, {"t": "Đọc kết quả", "at": "đọc kết quả", "icon": "chat", "c": "ok", "s": "trả lời cho bạn"}], "board.title": "Chạy code để tính", "board.kicker": "PHẦN 3"}
- beats: "viết ra một phép tính" → Viết phép tính; "cho máy chạy" → Máy chạy; "đọc kết quả" → Đọc kết quả

## Scene 29 — Bốn khả năng bù cho cái gì?

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ôn nhanh trước khi sang phần bốn. Tìm web bù cho điều gì? Đọc file bù cho điều gì? Bộ nhớ thì sao? Còn agent? Bạn nói thành tiếng bốn câu trả lời, mỗi câu vài chữ thôi.
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Tìm web?", "at": "Tìm web", "icon": "search", "c": 1}, {"t": "Đọc file?", "at": "Đọc file", "icon": "file", "c": 2}, {"t": "Bộ nhớ?", "at": "Bộ nhớ", "icon": "heart", "c": 3}, {"t": "Agent?", "at": "agent", "icon": "gear", "c": 5}], "board.title": "Bốn khả năng bù cho cái gì?", "board.kicker": "ÔN NHANH"}
- beats: "Tìm web" → Tìm web?; "Đọc file" → Đọc file?; "Bộ nhớ" → Bộ nhớ?; "agent" → Agent?

## Scene 30 — Không nút nào làm nó học thêm

- type: board
- duration: 12.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tìm web bù cho tin cũ. Đọc file bù cho chỗ thiếu thông tin. Bộ nhớ bù cho chuyện quên khi mở cuộc trò chuyện mới. Agent bù cho việc nó chỉ biết trả lời bằng chữ. Và không nút nào trong bốn nút làm mô hình học thêm cả.
- slots: {"board.layout": "rows", "board.items": [{"t": "Tìm web: tin cũ", "at": "tin cũ", "icon": "check", "c": 1}, {"t": "Đọc file: thiếu thông tin", "at": "thiếu thông tin", "icon": "check", "c": 2}, {"t": "Bộ nhớ: quên khi mở chat mới", "at": "chuyện quên", "icon": "check", "c": 3}, {"t": "Agent: chỉ biết nói", "at": "chỉ biết trả lời", "icon": "check", "c": 5}], "board.title": "Không nút nào làm nó học thêm", "board.kicker": "ĐÁP ÁN"}
- beats: "tin cũ" → Tìm web: tin cũ; "thiếu thông tin" → Đọc file: thiếu thông tin; "chuyện quên" → Bộ nhớ: quên khi mở chat mới; "chỉ biết trả lời" → Agent: chỉ biết nói

## Scene 31 — React

- type: react
- duration: 2.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cho nó tay chân, nghe hơi run nha!
- slots: {"react.pose": "surprised", "react.caption": "Có *tay chân* luôn hả?"}

## Scene 32 — Chữ bạn gõ đi đâu?

- type: board
- duration: 12.54s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần bốn: dữ liệu của bạn đi đâu? Phần lớn chatbot chạy trên đám mây. Nghĩa là chữ bạn gõ được gửi tới máy chủ của nhà cung cấp. Trước khi hỏi chuyện riêng, bạn tìm trong cài đặt hai điều: nó có được dùng để huấn luyện không, và lưu bao lâu.
- slots: {"board.layout": "flow", "board.items": [{"t": "Bạn gõ", "at": "chữ bạn gõ", "icon": "phone", "s": "trên máy của bạn"}, {"t": "Máy chủ", "at": "tới máy chủ", "icon": "data", "s": "của nhà cung cấp"}, {"t": "Để huấn luyện?", "at": "dùng để huấn luyện", "icon": "gear", "c": "warn", "s": "xem trong cài đặt"}, {"t": "Lưu bao lâu?", "at": "lưu bao lâu", "icon": "clock", "c": "warn", "s": "xem trong cài đặt"}], "board.title": "Chữ bạn gõ đi đâu?", "board.kicker": "PHẦN 4"}
- beats: "chữ bạn gõ" → Bạn gõ; "tới máy chủ" → Máy chủ; "dùng để huấn luyện" → Để huấn luyện?; "lưu bao lâu" → Lưu bao lâu?

## Scene 33 — Mở cài đặt, tìm hai dòng

- type: board
- duration: 15.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm luôn cho biết. Bạn mở phần cài đặt, vào mục dữ liệu hoặc quyền riêng tư. Tìm dòng cho phép dùng nội dung để huấn luyện, rồi quyết định bật hay tắt. Tìm tiếp dòng nói về thời gian lưu. Bản miễn phí, bản trả tiền, bản công ty có thể khác nhau, nên đừng nghe người khác kể rồi tin.
- slots: {"board.layout": "cards", "board.items": [{"t": "Dùng để huấn luyện?", "at": "để huấn luyện", "icon": "lock", "c": 1, "s": "tự quyết bật hay tắt"}, {"t": "Lưu bao lâu?", "at": "thời gian lưu", "icon": "data", "c": 2, "s": "xem thời gian lưu"}, {"t": "Bản nào?", "at": "Bản miễn phí", "icon": "people", "c": 5, "s": "miễn phí, trả tiền, công ty có thể khác"}], "board.title": "Mở cài đặt, tìm hai dòng", "board.kicker": "LÀM MẪU"}
- beats: "để huấn luyện" → Dùng để huấn luyện?; "thời gian lưu" → Lưu bao lâu?; "Bản miễn phí" → Bản nào?

## Scene 34 — Đám mây hay máy mình?

- type: board
- duration: 10.36s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cũng có cách để dữ liệu không rời máy. Bạn tải một mô hình mở về, chạy bằng phần mềm như Ollama. Đổi lại, máy phải đủ mạnh. Và mô hình vừa với máy cá nhân thường yếu hơn mô hình lớn trên đám mây.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đám mây", "icon": "globe", "c": 1, "l": ["Mô hình lớn, mạnh hơn", "Chữ được gửi đi"]}, {"t": "Máy của mình", "at": "dữ liệu không rời máy", "icon": "home", "c": 2, "l": ["Dữ liệu không rời máy", "Máy phải đủ mạnh"]}], "board.title": "Đám mây hay máy mình?", "board.kicker": "PHẦN 4"}
- beats: "dữ liệu không rời máy" → Máy của mình

## Scene 35 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Máy mình chắc hơi yếu…
- slots: {"react.pose": "thinking", "react.caption": "Máy mình *hơi yếu*…"}

## Scene 36 — Hỏi theo đúng thứ tự này

- type: board
- duration: 10.44s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ gom lại thành bốn câu hỏi. Một, dữ liệu này gửi ra ngoài được không? Hai, có cần tin mới không? Ba, có phải dựa vào tài liệu của mình không? Bốn, việc có nhiều bước ràng buộc nhau không?
- slots: {"board.layout": "rows", "board.items": [{"t": "Gửi ra ngoài được không?", "at": "Một,", "icon": "lock", "c": "err", "s": "không: chạy trên máy mình, hoặc thôi"}, {"t": "Cần tin mới không?", "at": "Hai,", "icon": "globe", "c": 1, "s": "có: bật tìm web"}, {"t": "Dựa vào tài liệu của mình?", "at": "Ba,", "icon": "file", "c": 2, "s": "có: đưa file vào"}, {"t": "Nhiều bước ràng buộc?", "at": "Bốn,", "icon": "brain", "c": 3, "s": "có: bật suy luận"}], "board.title": "Hỏi theo đúng thứ tự này", "board.kicker": "BỐN CÂU HỎI"}
- beats: "Một," → Gửi ra ngoài được không?; "Hai," → Cần tin mới không?; "Ba," → Dựa vào tài liệu của mình?; "Bốn," → Nhiều bước ràng buộc?

## Scene 37 — Vì sao câu một đứng đầu?

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vì sao câu gửi ra ngoài phải hỏi trước? Vì gửi đi rồi thì không lấy lại được. Ba câu sau, bạn chọn nhầm thì bấm lại nút khác, mất thêm vài phút. Còn câu một mà sai thì chuyện riêng đã nằm trên máy người khác.
- slots: {"board.layout": "versus", "board.items": [{"t": "Sai ở câu 1", "at": "không lấy lại được", "icon": "lock", "c": "err", "l": ["Đã gửi là không lấy lại"]}, {"t": "Sai ở câu 2, 3, 4", "at": "bấm lại nút khác", "icon": "repeat", "c": "ok", "l": ["Đổi nút, làm lại", "Mất thêm vài phút"]}], "board.title": "Vì sao câu một đứng đầu?", "board.kicker": "BỐN CÂU HỎI"}
- beats: "không lấy lại được" → Sai ở câu 1; "bấm lại nút khác" → Sai ở câu 2, 3, 4

## Scene 38 — Chọn trường cho em

- type: board
- duration: 13.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử một việc thật. Em bạn thi được hai mươi bốn điểm, bạn muốn danh sách ngành còn cơ hội năm nay. Gửi được, miễn là bỏ tên em ra. Cần tin mới: bật tìm web. Trường có file điểm chuẩn: đưa file vào. Lọc theo điểm, khối, học phí: bật suy luận.
- slots: {"board.layout": "rows", "board.items": [{"t": "Gửi được, nhưng bỏ tên em", "at": "bỏ tên em", "icon": "lock"}, {"t": "Điểm chuẩn năm nay: tìm web", "at": "Cần tin mới", "icon": "globe"}, {"t": "Đưa file điểm chuẩn của trường", "at": "đưa file vào", "icon": "file"}, {"t": "Lọc nhiều điều kiện: suy luận", "at": "bật suy luận", "icon": "brain"}], "board.title": "Chọn trường cho em", "board.kicker": "VÍ DỤ"}
- beats: "bỏ tên em" → Gửi được, nhưng bỏ tên em; "Cần tin mới" → Điểm chuẩn năm nay: tìm web; "đưa file vào" → Đưa file điểm chuẩn của trường; "bật suy luận" → Lọc nhiều điều kiện: suy luận

## Scene 39 — Bỏ gì trước khi gửi?

- type: board
- duration: 13.62s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bỏ tên ra là bỏ thế nào? So hai cách viết. Cách đầu ghi đủ họ tên, số báo danh, tên trường của em. Cách sau chỉ ghi: một học sinh, hai mươi bốn điểm, khối A. AI lọc ngành theo điểm và theo khối, nên câu trả lời không kém đi chút nào.
- slots: {"board.layout": "versus", "board.items": [{"t": "Gửi thừa", "at": "họ tên, số báo danh", "icon": "cross", "c": "err", "l": ["Họ tên, số báo danh", "Tên trường của em"]}, {"t": "Gửi vừa đủ", "at": "một học sinh", "icon": "check", "c": "ok", "l": ["Một học sinh, 24 điểm", "Khối A"]}], "board.title": "Bỏ gì trước khi gửi?", "board.kicker": "LÀM MẪU"}
- beats: "họ tên, số báo danh" → Gửi thừa; "một học sinh" → Gửi vừa đủ

## Scene 40 — Còn một bước cuối

- type: board
- duration: 10.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có kết quả rồi thì dùng luôn được chưa? Chưa đâu. Trước khi điền nguyện vọng, bạn mở lại file gốc của trường, so từng dòng điểm. Chọn đúng nút giúp câu trả lời tốt hơn, còn kiểm tra lại vẫn là việc của bạn.
- slots: {"board.layout": "flow", "board.items": [{"t": "AI lọc danh sách", "at": "Có kết quả", "icon": "robot", "s": "theo điểm, khối, học phí"}, {"t": "Mở lại file gốc", "at": "mở lại file gốc", "icon": "file", "s": "của trường"}, {"t": "So từng dòng điểm", "at": "so từng dòng", "icon": "check", "c": "ok", "s": "rồi mới điền"}], "board.title": "Còn một bước cuối", "board.kicker": "VÍ DỤ"}
- beats: "Có kết quả" → AI lọc danh sách; "mở lại file gốc" → Mở lại file gốc; "so từng dòng" → So từng dòng điểm

## Scene 41 — Việc nhỏ thì đừng bật gì

- type: board
- duration: 10.34s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Một việc nhỏ hơn: bạn muốn viết lại câu mai nghỉ nha cho lịch sự, để gửi thầy. Gửi được, không cần tin mới, không có tài liệu, chỉ một bước. Vậy thì để chế độ nhanh, khỏi bật gì thêm.
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết lại cho lịch sự để gửi thầy: “Mai nghỉ nha”", "at": "mai nghỉ nha", "who": "you"}, {"t": "Thưa thầy, ngày mai em xin phép nghỉ học ạ.", "at": "để chế độ nhanh", "who": "ai", "mark": "ok"}], "board.title": "Việc nhỏ thì đừng bật gì", "board.kicker": "VÍ DỤ"}
- beats: "mai nghỉ nha" → Viết lại cho lịch sự để gửi thầy: “Mai nghỉ nha”; "để chế độ nhanh" → Thưa thầy, ngày mai em xin phép nghỉ học ạ.

## Scene 42 — Nội quy sáu trang, tìm mâu thuẫn

- type: board
- duration: 14.72s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Một việc khó hơn. Câu lạc bộ có bản nội quy sáu trang, bạn muốn tìm những chỗ đá nhau, như trang hai cho nghỉ ba buổi, trang năm lại nói hai. Bạn đi qua bốn câu hỏi, rồi chọn nút nhé.
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Bản nội quy 6 trang", "at": "sáu trang", "icon": "file", "c": 1}, {"t": "Trang 2: nghỉ 3 buổi", "at": "trang hai", "icon": "calendar", "c": 2}, {"t": "Trang 5: nghỉ 2 buổi", "at": "trang năm", "icon": "warning", "c": "warn", "s": "đá nhau với trang 2"}, {"t": "Đi qua bốn câu hỏi", "at": "bốn câu hỏi", "icon": "question", "c": 3, "s": "rồi chọn nút"}], "board.title": "Nội quy sáu trang, tìm mâu thuẫn", "board.kicker": "CÙNG LÀM", "board.note": "ví dụ minh hoạ"}
- beats: "sáu trang" → Bản nội quy 6 trang; "trang hai" → Trang 2: nghỉ 3 buổi; "trang năm" → Trang 5: nghỉ 2 buổi; "bốn câu hỏi" → Đi qua bốn câu hỏi

## Scene 43 — Đọc file và suy luận

- type: board
- duration: 12.04s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nội quy câu lạc bộ thường không có gì riêng tư, gửi được. Tin mới thì không cần. Dựa vào chính bản nội quy, nên đưa file vào. Còn phải so từng điều với các điều khác, nên bật suy luận. Hai nút là đủ, nút tìm web cứ để yên.
- slots: {"board.layout": "rows", "board.items": [{"t": "Gửi được", "at": "gửi được", "icon": "check", "c": "ok", "s": "không có gì riêng tư"}, {"t": "Không cần tin mới", "at": "thì không cần", "icon": "cross", "c": 6}, {"t": "Đưa bản nội quy vào", "at": "đưa file vào", "icon": "file", "c": 2}, {"t": "Bật suy luận", "at": "bật suy luận", "icon": "brain", "c": 5, "s": "so từng điều với nhau"}], "board.title": "Đọc file và suy luận", "board.kicker": "ĐÁP ÁN"}
- beats: "gửi được" → Gửi được; "thì không cần" → Không cần tin mới; "đưa file vào" → Đưa bản nội quy vào; "bật suy luận" → Bật suy luận

## Scene 44 — React

- type: react
- duration: 1.92s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai nút thôi, gọn ghê!
- slots: {"react.pose": "happy", "react.caption": "*Hai nút* là đủ!"}

## Scene 45 — Biên bản họp có bảng lương

- type: board
- duration: 14.78s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tới lượt bạn. Bạn có biên bản họp công ty mười hai trang, trong đó có lương của từng người. Bạn cần danh sách việc phải làm. Đi qua bốn câu hỏi, bạn sẽ làm thế nào? Nghĩ vài giây nhé.
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "(biên bản 12 trang, có lương từng người)", "at": "mười hai trang", "who": "you"}, {"t": "Liệt kê giúp mình các việc phải làm.", "at": "danh sách việc", "who": "you"}], "board.title": "Biên bản họp có bảng lương", "board.kicker": "THỬ NGAY"}
- beats: "mười hai trang" → (biên bản 12 trang, có lương từng người); "danh sách việc" → Liệt kê giúp mình các việc phải làm.

## Scene 46 — Bỏ phần lương ra trước

- type: board
- duration: 11.84s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vướng ngay câu một: có lương của người khác, chưa gửi được. Bạn dùng công cụ công ty cho phép, chưa có thì hỏi trước. Rồi bỏ phần lương ra, đưa phần còn lại vào. Không cần tin mới, không nhiều bước, nên để chế độ nhanh.
- slots: {"board.layout": "rows", "board.items": [{"t": "Có lương người khác: dừng", "at": "lương của người khác", "icon": "lock", "c": "err"}, {"t": "Dùng công cụ công ty cho phép", "at": "công ty cho phép", "icon": "shield", "c": 1}, {"t": "Bỏ phần lương, đưa phần còn lại", "at": "bỏ phần lương", "icon": "file", "c": 2}, {"t": "Để chế độ nhanh", "at": "chế độ nhanh", "icon": "clock", "c": "ok"}], "board.title": "Bỏ phần lương ra trước", "board.kicker": "ĐÁP ÁN"}
- beats: "lương của người khác" → Có lương người khác: dừng; "công ty cho phép" → Dùng công cụ công ty cho phép; "bỏ phần lương" → Bỏ phần lương, đưa phần còn lại; "chế độ nhanh" → Để chế độ nhanh

## Scene 47 — React

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Suýt nữa thì gửi luôn bảng lương!
- slots: {"react.pose": "oops", "react.caption": "Suýt gửi *bảng lương*!"}

## Scene 48 — Ba việc, bật nút nào?

- type: board
- duration: 14.36s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm nhanh ba việc nữa nhé. Việc một: hỏi thời tiết Đà Nẵng cuối tuần này. Việc hai: nghĩ mười cái tên cho một con mèo. Việc ba: phân tích nhật ký cá nhân của bạn trong ba năm. Mỗi việc bạn bật gì?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Thời tiết Đà Nẵng cuối tuần này", "at": "Việc một", "icon": "globe", "c": 1}, {"t": "Mười cái tên cho con mèo", "at": "Việc hai", "icon": "heart", "c": 5}, {"t": "Nhật ký cá nhân ba năm", "at": "Việc ba", "icon": "book", "c": 4}], "board.title": "Ba việc, bật nút nào?", "board.kicker": "CÙNG LÀM"}
- beats: "Việc một" → Thời tiết Đà Nẵng cuối tuần này; "Việc hai" → Mười cái tên cho con mèo; "Việc ba" → Nhật ký cá nhân ba năm

## Scene 49 — Đáp án ba việc

- type: board
- duration: 10.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thời tiết thì bật tìm web, vì cần tin mới. Tên mèo thì khỏi bật gì, để chế độ nhanh. Còn nhật ký là chuyện rất riêng, nên chỉ chạy trên máy mình, hoặc đừng đưa vào AI luôn cho yên tâm.
- slots: {"board.layout": "rows", "board.items": [{"t": "Thời tiết: bật tìm web", "at": "bật tìm web", "icon": "globe", "c": 1}, {"t": "Tên mèo: chế độ nhanh", "at": "chế độ nhanh", "icon": "clock", "c": 5}, {"t": "Nhật ký: máy mình, hoặc thôi", "at": "chạy trên máy mình", "icon": "lock", "c": 4}], "board.title": "Đáp án ba việc", "board.kicker": "ĐÁP ÁN"}
- beats: "bật tìm web" → Thời tiết: bật tìm web; "chế độ nhanh" → Tên mèo: chế độ nhanh; "chạy trên máy mình" → Nhật ký: máy mình, hoặc thôi

## Scene 50 — Hai câu nghe rất hợp lý mà sai

- type: board
- duration: 12.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hai hiểu lầm cuối. Một, mô hình suy luận thì không bịa. Vẫn bịa được, vì nó vẫn đoán chữ, và vẫn thiếu cái nó chưa có. Hai, đã bật tìm web thì chắc chắn đúng. Chưa chắc, nó có thể đọc trúng trang cũ, hoặc hiểu nhầm trang đó.
- slots: {"board.layout": "versus", "board.items": [{"t": "Suy luận hết bịa", "at": "Một, mô hình", "icon": "brain", "c": "err", "l": ["Vẫn là đoán chữ", "Vẫn thiếu cái chưa có"]}, {"t": "Tìm web luôn đúng", "at": "Hai, đã bật", "icon": "globe", "c": "err", "l": ["Có thể đọc trang cũ", "Có thể hiểu nhầm trang"]}], "board.title": "Hai câu nghe rất hợp lý mà sai", "board.kicker": "HIỂU LẦM"}
- beats: "Một, mô hình" → Suy luận hết bịa; "Hai, đã bật" → Tìm web luôn đúng

## Scene 51 — “Nó nghĩ lâu lắm, chắc đúng”

- type: board
- duration: 13.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thêm một câu nữa hay gặp. Bạn bật suy luận, hỏi tỷ giá hôm nay, nó nghĩ gần một phút rồi đưa ra con số. Nghĩ lâu vậy chắc đúng rồi. Không đâu. Tờ nháp dài mấy thì cũng không có tỷ giá hôm nay ở trong. Thiếu nút tìm web, con số đó vẫn là đoán.
- slots: {"board.layout": "chat", "board.items": [{"t": "(bật suy luận) Tỷ giá hôm nay bao nhiêu?", "at": "hỏi tỷ giá", "who": "you"}, {"t": "(nghĩ gần một phút) Tỷ giá là…", "at": "đưa ra con số", "who": "ai"}, {"t": "Nghĩ lâu vậy chắc đúng rồi.", "at": "chắc đúng rồi", "who": "you", "mark": "err"}, {"t": "Chưa bật tìm web thì vẫn là đoán.", "at": "Thiếu nút tìm web", "who": "ai"}], "board.title": "“Nó nghĩ lâu lắm, chắc đúng”", "board.kicker": "TÌM LỖI"}
- beats: "hỏi tỷ giá" → (bật suy luận) Tỷ giá hôm nay bao nhiêu?; "đưa ra con số" → (nghĩ gần một phút) Tỷ giá là…; "chắc đúng rồi" → Nghĩ lâu vậy chắc đúng rồi.; "Thiếu nút tìm web" → Chưa bật tìm web thì vẫn là đoán.

## Scene 52 — Đọc lại bốn câu hỏi

- type: board
- duration: 17.82s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trước khi tóm lại, thử không nhìn lại nhé. Câu hỏi thứ nhất là gì, và vì sao nó đứng đầu? Câu thứ hai dẫn tới nút nào? Câu thứ ba thì đưa cái gì vào? Câu thứ tư thì bật cái gì? Nói ra được hết là bạn dùng được ngay hôm nay.
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Câu 1 là gì, vì sao đứng đầu?", "at": "thứ nhất", "icon": "question", "c": 1}, {"t": "Câu 2 dẫn tới nút nào?", "at": "thứ hai", "icon": "question", "c": 2}, {"t": "Câu 3 đưa gì vào?", "at": "thứ ba", "icon": "question", "c": 3}, {"t": "Câu 4 bật gì?", "at": "thứ tư", "icon": "question", "c": 5}], "board.title": "Đọc lại bốn câu hỏi", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "thứ nhất" → Câu 1 là gì, vì sao đứng đầu?; "thứ hai" → Câu 2 dẫn tới nút nào?; "thứ ba" → Câu 3 đưa gì vào?; "thứ tư" → Câu 4 bật gì?

## Scene 53 — Đi tìm bốn nút

- type: board
- duration: 13.68s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem xong video, bạn làm một việc nhỏ. Mở ứng dụng AI bạn hay dùng. Tìm nút tìm web nằm ở đâu. Tìm chỗ tải file lên. Vào cài đặt xem bộ nhớ đang ghi gì về bạn. Rồi xem nó có agent không. Không thấy nút nào thì cũng là một câu trả lời.
- slots: {"board.layout": "rows", "board.items": [{"t": "Nút tìm web ở đâu?", "at": "Tìm nút tìm web", "icon": "search", "c": 1}, {"t": "Tải file lên ở đâu?", "at": "tải file lên", "icon": "file", "c": 2}, {"t": "Bộ nhớ đang ghi gì về bạn?", "at": "bộ nhớ đang ghi", "icon": "eye", "c": 3}, {"t": "Có agent không?", "at": "có agent không", "icon": "gear", "c": 5}], "board.title": "Đi tìm bốn nút", "board.kicker": "LÀM NGAY HÔM NAY"}
- beats: "Tìm nút tìm web" → Nút tìm web ở đâu?; "tải file lên" → Tải file lên ở đâu?; "bộ nhớ đang ghi" → Bộ nhớ đang ghi gì về bạn?; "có agent không" → Có agent không?

## Scene 54 — React

- type: react
- duration: 2.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nó ghi mình thích trà sữa!
- slots: {"react.pose": "surprised", "react.caption": "Nó ghi mình *thích trà sữa*!"}

## Scene 55 — Mang về bốn ý

- type: board
- duration: 11.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm lại. Mô hình là động cơ, ứng dụng gắn thêm khả năng. Việc rõ ràng thì để nhanh, việc nhiều bước thì bật suy luận. Tìm web cho tin mới, đưa file để nó bớt đoán. Và luôn hỏi trước tiên: cái này gửi đi được không?
- slots: {"board.layout": "rows", "board.items": [{"t": "Mô hình là động cơ, ứng dụng là xe", "at": "Mô hình là động cơ"}, {"t": "Rõ: nhanh. Nhiều bước: suy luận", "at": "Việc rõ ràng"}, {"t": "Tin mới: web. Bớt đoán: đưa file", "at": "Tìm web"}, {"t": "Hỏi đầu tiên: gửi đi được không?", "at": "luôn hỏi trước tiên"}], "board.title": "Mang về bốn ý", "board.kicker": "TÓM TẮT"}
- beats: "Mô hình là động cơ" → Mô hình là động cơ, ứng dụng là xe; "Việc rõ ràng" → Rõ: nhanh. Nhiều bước: suy luận; "Tìm web" → Tin mới: web. Bớt đoán: đưa file; "luôn hỏi trước tiên" → Hỏi đầu tiên: gửi đi được không?

## Scene 56 — Cta

- type: cta
- duration: 13.62s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có công cụ trong tay rồi, vậy mà cùng một AI, người này dùng rất hay, người kia dùng dở. Khác nhau ở đâu? Bài sau mình nói về bốn năng lực làm nên chỗ khác đó. Bài đọc và câu hỏi ôn tập có trong mô tả nhé.
- slots: {"cta.next_lesson": "Bốn năng lực dùng AI"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
