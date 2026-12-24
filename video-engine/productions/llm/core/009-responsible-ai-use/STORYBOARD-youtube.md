---
format: youtube
lesson: tracks/llm/core/L0-beginner/009-responsible-ai-use/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.2s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "Bạn dán bảng điểm cả lớp vào AI, đã xoá hết tên. Vậy là an toàn rồi, đúng không?"
- slots: {"hook.text": "Xoá tên rồi là an toàn chưa?"}

## Scene 2 — Hứa

- type: title
- duration: 12.36s
- transition_in: xfade
- layout: is-wide, tiêu đề lớn, dòng phụ dưới
- camera: drift
- voiceover: "Một câu trả lời đúng của AI vẫn có thể gây rắc rối: lộ số điện thoại của người khác, làm thầy cô hiểu lầm, hoặc bất công với một nhóm người. Video này đi theo thời gian: trước khi gửi, lúc dùng kết quả, và trước khi chia sẻ."
- slots: {"title.kicker": "LLM #009", "title.title": "Dùng AI có trách nhiệm", "title.sub": "trước khi gửi → khi dùng → trước khi chia sẻ"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Bấm gửi là gì

- type: board
- duration: 14.86s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bắt đầu từ lúc bạn bấm nút gửi. Nội dung rời khỏi máy của bạn, và tới máy chủ, tức là máy tính của nhà cung cấp dịch vụ. Tuỳ công cụ và tuỳ cài đặt, nó có thể được lưu lại, hoặc dùng để cải thiện dịch vụ. Vì vậy, câu hỏi đầu tiên là: thứ này có được đưa vào không?"
- slots: {"board.layout": "flow", "board.items": [{"t": "Máy của bạn", "icon": "phone", "at": "rời khỏi máy"}, {"t": "Máy chủ", "s": "của nhà cung cấp dịch vụ", "icon": "globe", "at": "máy chủ"}, {"t": "Có thể được lưu", "s": "hoặc dùng để cải thiện dịch vụ", "icon": "data", "c": "warn", "at": "có thể được lưu lại"}], "board.kicker": "TRƯỚC KHI GỬI", "board.title": "Bấm gửi rồi chữ đi đâu?"}
- beats: "rời khỏi máy" → Máy của bạn; "máy chủ" → Máy chủ; "có thể được lưu lại" → Có thể được lưu

## Scene 5 — Đèn giao thông

- type: analogy
- duration: 12.24s
- transition_in: xfade
- layout: is-wide, nhãn trái, hình phải
- camera: drift
- voiceover: "Để dễ nhớ, hãy phân loại giống như đèn giao thông. Đèn xanh thì đi, tức là đưa vào được. Đèn vàng thì chậm lại, xoá bớt rồi mới đưa. Đèn đỏ thì dừng, không đưa vào. Mỗi lần định dán thứ gì, bạn hỏi nó đang ở đèn nào."
- slots: {"analogy.illustration": ["illus__object__traffic-light__v1"], "analogy.label": "Ba màu cho mỗi thông tin", "analogy.kicker": "Giống như"}

## Scene 6 — Ví dụ từng màu

- type: board
- duration: 18.66s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Đèn xanh là thứ đã công khai, hoặc của riêng bạn mà lộ ra cũng không sao, như bài báo, đoạn văn tự viết. Đèn vàng là thứ cần cho công việc, nhưng lẫn thông tin nhận ra người: bảng điểm có tên, email của khách. Đèn đỏ là thứ lộ ra thì gây hại, hoặc bạn không có quyền chia sẻ: mật khẩu, số căn cước, hồ sơ bệnh, tài liệu mật của công ty."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xanh: đã công khai, hoặc của mình", "s": "bài báo công khai, đoạn văn tự viết", "icon": "check", "c": "ok", "at": "Đèn xanh"}, {"t": "Vàng: có lẫn thông tin của người", "s": "bảng điểm có tên, email của khách", "icon": "warning", "c": "warn", "at": "Đèn vàng"}, {"t": "Đỏ: lộ là có hại, không có quyền", "s": "mật khẩu, số căn cước, hồ sơ bệnh, tài liệu mật", "icon": "lock", "c": "err", "at": "Đèn đỏ"}], "board.title": "Thông tin nào đèn nào?"}
- beats: "Đèn xanh" → Xanh: đã công khai, hoặc của mình; "Đèn vàng" → Vàng: có lẫn thông tin của người; "Đèn đỏ" → Đỏ: lộ là có hại, không có quyền

## Scene 7 — Hai câu để biết đèn gì

- type: board
- duration: 13.96s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Gặp thứ không có trong danh sách thì sao? Hỏi hai câu. Một, thứ này lộ ra thì có ai bị hại không? Hai, mình có quyền đưa nó cho người khác không? Bị hại, hoặc không có quyền, là đỏ. Không vướng gì là xanh. Còn cần dùng mà lẫn tên người, là vàng.
- slots: {"board.layout": "rows", "board.items": [{"t": "Lộ ra thì có ai bị hại?", "at": "lộ ra thì", "icon": "warning", "c": 1}, {"t": "Mình có quyền đưa đi không?", "at": "có quyền đưa", "icon": "key", "c": 2}, {"t": "Vướng một câu: đỏ", "at": "là đỏ", "icon": "cross", "c": "err"}, {"t": "Không vướng: xanh", "at": "là xanh", "icon": "check", "c": "ok"}, {"t": "Cần dùng, lẫn tên người: vàng", "at": "Còn cần dùng", "icon": "person", "c": "warn"}], "board.title": "Hai câu để biết đèn gì", "board.kicker": "CÁCH NGHĨ"}
- beats: "lộ ra thì" → Lộ ra thì có ai bị hại?; "có quyền đưa" → Mình có quyền đưa đi không?; "là đỏ" → Vướng một câu: đỏ; "là xanh" → Không vướng: xanh; "Còn cần dùng" → Cần dùng, lẫn tên người: vàng

## Scene 8 — Phản ứng đèn đỏ

- type: react
- duration: 2.18s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Đèn đỏ thì đừng dán nhé!"
- slots: {"react.pose": "point", "react.caption": "Đèn đỏ: *đừng dán*!"}

## Scene 9 — Mở cài đặt ra xem

- type: board
- duration: 15.2s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tối nay bạn thử luôn nhé. Lấy chatbot mình hay dùng, mở phần cài đặt, rồi tìm mục về dữ liệu. Xem nội dung trò chuyện có được dùng để huấn luyện AI không, và tắt ở đâu. Còn nếu trường hay công ty có quy định riêng, thì cứ theo quy định đó, kể cả khi bạn thấy đèn xanh."
- slots: {"board.layout": "flow", "board.items": [{"t": "Mở cài đặt", "s": "của chatbot bạn hay dùng", "icon": "gear", "at": "mở phần cài đặt"}, {"t": "Tìm mục dữ liệu", "icon": "search", "at": "tìm mục về dữ liệu"}, {"t": "Dùng để dạy AI?", "s": "tắt ở đâu?", "icon": "question", "c": 6, "at": "huấn luyện"}], "board.kicker": "LÀM NGAY", "board.title": "Mở cài đặt ra xem"}
- beats: "mở phần cài đặt" → Mở cài đặt; "tìm mục về dữ liệu" → Tìm mục dữ liệu; "huấn luyện" → Dùng để dạy AI?

## Scene 10 — Đèn xanh, mà trường không cho

- type: board
- duration: 14.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nói rõ hơn chuyện quy định. Bài văn bạn tự viết là đèn xanh, dán vào nhờ góp ý thì không hại ai. Nhưng trường ghi: bài thi này không dùng AI. Vậy thì không dùng. Đèn trả lời câu có lộ gì không, còn quy định trả lời câu có được phép không. Phải qua cả hai.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đèn", "at": "là đèn xanh", "icon": "eye", "c": "ok", "l": ["Có lộ gì, hại ai không?", "Bài tự viết: xanh"]}, {"t": "Quy định", "at": "trường ghi", "icon": "file", "c": "err", "l": ["Ở đây có được dùng không?", "Bài thi này: không"]}], "board.title": "Đèn xanh, mà trường không cho", "board.kicker": "TRONG THỰC TẾ"}
- beats: "là đèn xanh" → Đèn; "trường ghi" → Quy định

## Scene 11 — Tình huống lớp trưởng

- type: board
- duration: 17.36s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Thử một tình huống. Mình là lớp trưởng, cần chia ba mươi bạn thành sáu nhóm đều sức, trong tay có một bảng rất đầy đủ. Mình xét từng cột. Để chia đều sức, AI chỉ cần điểm. Số điện thoại, địa chỉ: không cần, bỏ. Ghi chú sức khoẻ: đèn đỏ, bỏ luôn. Còn tên thì thay bằng ký hiệu, từ học sinh một tới học sinh ba mươi."
- slots: {"board.layout": "cards", "board.items": [{"t": "Bảng đầy đủ", "s": "xét từng cột", "at": "một bảng rất đầy đủ", "icon": "file", "c": 6}, {"t": "Điểm", "s": "cần, để chia đều sức", "icon": "check", "c": "ok", "at": "chỉ cần điểm"}, {"t": "Điện thoại, địa chỉ", "s": "không cần: bỏ", "icon": "trash", "c": "warn", "at": "Số điện thoại"}, {"t": "Ghi chú sức khoẻ", "s": "đèn đỏ: bỏ", "icon": "heart", "c": "err", "at": "Ghi chú sức khoẻ"}, {"t": "Tên", "s": "thay bằng HS1 đến HS30", "icon": "key", "c": 6, "at": "Còn tên"}], "board.kicker": "TÌNH HUỐNG", "board.title": "Chia 30 bạn thành 6 nhóm"}
- beats: "một bảng rất đầy đủ" → Bảng đầy đủ; "chỉ cần điểm" → Điểm; "Số điện thoại" → Điện thoại, địa chỉ; "Ghi chú sức khoẻ" → Ghi chú sức khoẻ; "Còn tên" → Tên

## Scene 12 — Bảng 5 cột còn 2 cột

- type: board
- duration: 12.72s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cuối cùng thứ được gửi đi trông thế này. Chia ba mươi học sinh, từ một tới ba mươi, thành sáu nhóm, sao cho điểm trung bình các nhóm gần nhau. Kèm theo là bảng hai cột: mã và điểm. Từ năm cột còn hai, mà AI vẫn làm được y việc đó.
- slots: {"board.layout": "chat", "board.items": [{"t": "Chia 30 học sinh HS1–HS30 thành 6 nhóm sao cho điểm trung bình các nhóm gần nhau.", "at": "Chia ba mươi", "who": "you"}, {"t": "HS1: 7,5 · HS2: 8,0 · HS3: 6,5 …", "at": "mã và điểm", "who": "you"}, {"t": "Nhóm 1: HS3, HS8, HS14…", "at": "vẫn làm được", "who": "ai", "mark": "ok"}], "board.title": "Bảng 5 cột còn 2 cột", "board.kicker": "XEM THẬT", "board.note": "số minh hoạ"}
- beats: "Chia ba mươi" → Chia 30 học sinh HS1–HS30 thành 6 nhóm sao cho điểm trung bình các nhóm gần nhau.; "mã và điểm" → HS1: 7,5 · HS2: 8,0 · HS3: 6,5 …; "vẫn làm được" → Nhóm 1: HS3, HS8, HS14…

## Scene 13 — Giữ bảng đối chiếu và hỏi quyền

- type: board
- duration: 14.12s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Còn một câu nữa: mình có quyền dùng điểm không? Điểm là của các bạn trong lớp, nên mình hỏi cô chủ nhiệm trước. Bảng ghi ký hiệu nào ứng với bạn nào thì giữ ở máy mình, không gửi đi. Chia nhóm xong, mình ghép tên lại trên máy, và không đăng điểm lên nhóm chat."
- slots: {"board.layout": "rows", "board.items": [{"t": "Hỏi cô chủ nhiệm trước", "s": "điểm là của các bạn trong lớp", "icon": "person", "at": "hỏi cô chủ nhiệm"}, {"t": "Giữ bảng đối chiếu ở máy mình", "s": "HS1 là ai, chỉ mình biết", "icon": "home", "at": "giữ ở máy mình"}, {"t": "Không đăng điểm lên nhóm chat", "icon": "chat", "at": "không đăng điểm"}], "board.kicker": "TÌNH HUỐNG", "board.title": "Hỏi quyền, giữ bảng đối chiếu"}
- beats: "hỏi cô chủ nhiệm" → Hỏi cô chủ nhiệm trước; "giữ ở máy mình" → Giữ bảng đối chiếu ở máy mình; "không đăng điểm" → Không đăng điểm lên nhóm chat

## Scene 14 — Cái bẫy: xoá tên

- type: board
- duration: 13.46s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Giờ quay lại câu hỏi đầu video: xoá tên rồi là an toàn chưa? Bạn đọc thử câu này: nữ hiệu trưởng duy nhất của trường X. Không có cái tên nào, mà ai trong trường cũng biết đó là ai. Ghép nghề nghiệp, nơi ở, và ngày tháng lại, người ta vẫn nhận ra được."
- slots: {"board.layout": "cards", "board.kicker": "CÁI BẪY", "board.title": "Xoá tên rồi là an toàn chưa?", "board.items": [{"t": "“Nữ hiệu trưởng duy nhất của trường X”", "icon": "chat", "c": "warn", "at": "nữ hiệu trưởng duy nhất"}, {"t": "Không có tên", "s": "ai cũng biết đó là ai", "icon": "eye", "c": "err", "at": "Không có cái tên nào"}, {"t": "Ghép lại là ra", "s": "nghề nghiệp, nơi ở, ngày tháng", "icon": "search", "c": "err", "at": "Ghép nghề nghiệp"}]}
- beats: "nữ hiệu trưởng duy nhất" → “Nữ hiệu trưởng duy nhất của trường X”; "Không có cái tên nào" → Không có tên; "Ghép nghề nghiệp" → Ghép lại là ra
- sound: sfx__ui__error-buzz__v1 @ "ai trong trường cũng biết"

## Scene 15 — Che cho kín hơn

- type: board
- duration: 15.72s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn sửa giúp mình câu này. Bạn học sinh duy nhất của lớp từng thi cờ vua quốc tế đang bị điểm kém, viết lời động viên. Không có tên, mà cả lớp biết là ai. Sửa thế nào? Bỏ chi tiết cờ vua đi: viết lời động viên một bạn vừa có điểm thấp hơn mọi khi. Lời viết ra vẫn dùng tốt.
- slots: {"board.layout": "chat", "board.items": [{"t": "Bạn duy nhất của lớp từng thi cờ vua quốc tế đang bị điểm kém. Viết lời động viên.", "at": "duy nhất của lớp", "who": "you", "mark": "err"}, {"t": "Viết lời động viên một bạn vừa có điểm thấp hơn mọi khi.", "at": "một bạn vừa có", "who": "you", "mark": "ok"}], "board.title": "Che cho kín hơn", "board.kicker": "CÙNG LÀM"}
- beats: "duy nhất của lớp" → Bạn duy nhất của lớp từng thi cờ vua quốc tế đang bị điểm kém. Viết lời động viên.; "một bạn vừa có" → Viết lời động viên một bạn vừa có điểm thấp hơn mọi khi.

## Scene 16 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cờ vua mà cũng lộ à!
- slots: {"react.pose": "surprised", "react.caption": "*Cờ vua* cũng lộ à?"}

## Scene 17 — Xếp đèn nhanh

- type: board
- duration: 13.24s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Xếp đèn nhanh vài thứ cho quen tay nhé. Bài phát biểu đã đăng báo: xanh. Ảnh chụp đoạn chat riêng của bạn thân: đỏ, vì đó là chuyện của người khác. Mật khẩu wifi của công ty: đỏ. Danh sách lương có tên nhân viên: cũng đỏ, nếu bạn không có quyền dùng nó."
- slots: {"board.layout": "rows", "board.items": [{"t": "Bài phát biểu đã đăng báo: xanh", "icon": "check", "c": "ok", "at": "Bài phát biểu"}, {"t": "Ảnh chat riêng của bạn thân: đỏ", "icon": "chat", "c": "err", "at": "Ảnh chụp đoạn chat"}, {"t": "Mật khẩu wifi của công ty: đỏ", "icon": "key", "c": "err", "at": "Mật khẩu wifi"}, {"t": "Danh sách lương có tên: đỏ", "s": "nếu bạn không có quyền dùng", "icon": "money", "c": "err", "at": "Danh sách lương"}], "board.kicker": "LUYỆN TAY", "board.title": "Bốn thứ này đèn gì?"}
- beats: "Bài phát biểu" → Bài phát biểu đã đăng báo: xanh; "Ảnh chụp đoạn chat" → Ảnh chat riêng của bạn thân: đỏ; "Mật khẩu wifi" → Mật khẩu wifi của công ty: đỏ; "Danh sách lương" → Danh sách lương có tên: đỏ

## Scene 18 — Cùng bảng lương, hai màu đèn

- type: board
- duration: 15.14s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nói thêm về danh sách lương, vì nó lắt léo. Bạn tình cờ có file lương của phòng khác: đỏ, đừng đưa đi đâu cả. Còn nếu bạn là người được giao tính lương, và công ty cho phép dùng công cụ này, thì thành vàng: bỏ tên, làm theo quy định. Thứ đổi màu đèn ở đây là quyền của bạn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Tình cờ có file", "at": "tình cờ có", "icon": "cross", "c": "err", "l": ["Không được giao", "→ đỏ"]}, {"t": "Được giao việc", "at": "người được giao", "icon": "key", "c": "warn", "l": ["Công ty cho phép công cụ", "→ vàng: bỏ tên"]}], "board.title": "Cùng bảng lương, hai màu đèn", "board.kicker": "LẮT LÉO"}
- beats: "tình cờ có" → Tình cờ có file; "người được giao" → Được giao việc

## Scene 19 — Nhờ tư vấn mà không dán đoạn chat

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn đoạn chat của bạn thân, bạn chỉ muốn hỏi nên trả lời sao thôi mà? Hỏi được, không cần dán. Hãy kể lại chuyện bằng một câu: một người bạn giận vì mình quên hẹn, mình nên nhắn gì? AI cần hiểu tình huống, không cần đọc từng dòng của bạn ấy.
- slots: {"board.layout": "chat", "board.items": [{"t": "(dán ảnh chụp cả đoạn chat)", "at": "không cần dán", "who": "you", "mark": "err"}, {"t": "Một người bạn giận vì mình quên hẹn, mình nên nhắn gì?", "at": "một người bạn giận", "who": "you", "mark": "ok"}, {"t": "Bạn có thể mở đầu bằng lời xin lỗi…", "at": "hiểu tình huống", "who": "ai"}], "board.title": "Nhờ tư vấn mà không dán đoạn chat", "board.kicker": "VẬY HỎI SAO?"}
- beats: "không cần dán" → (dán ảnh chụp cả đoạn chat); "một người bạn giận" → Một người bạn giận vì mình quên hẹn, mình nên nhắn gì?; "hiểu tình huống" → Bạn có thể mở đầu bằng lời xin lỗi…

## Scene 20 — Thử ngay

- type: board
- duration: 15.86s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn. Có người định dán câu này vào AI: viết thư xin lỗi khách tên Code Ladder, kèm số điện thoại, địa chỉ, vì giao trễ đơn thuốc tiểu đường ba ngày. Thông tin nào AI không cần? Và có một chi tiết đèn đỏ rất dễ bỏ sót, đó là gì? Bấm dừng video, nghĩ thử rồi mình cùng chữa."
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết thư xin lỗi khách Code Ladder, số 09xx xxx 123, ở số 5 đường Hoa Mai, vì giao trễ đơn thuốc tiểu đường 3 ngày.", "who": "you", "at": "viết thư xin lỗi"}, {"t": "Thông tin nào không cần? Chi tiết nào là đèn đỏ?", "who": "ai", "at": "Thông tin nào"}], "board.kicker": "THỬ NGAY", "board.note": "tên và địa chỉ trong ví dụ là hư cấu", "board.title": "Thư xin lỗi khách"}
- beats: "viết thư xin lỗi" → Viết thư xin lỗi khách Code Ladder, số 09xx xxx 123, ở số 5 đường Hoa Mai, vì giao trễ đơn thuốc tiểu đường 3 ngày.; "Thông tin nào" → Thông tin nào không cần? Chi tiết nào là đèn đỏ?

## Scene 21 — Chữa bài

- type: board
- duration: 16.8s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Không cần tên, số điện thoại, địa chỉ. Chi tiết dễ sót là thuốc tiểu đường, vì nó cho biết bệnh của khách. Viết lại nhé: viết thư xin lỗi khách vì giao đơn hàng trễ ba ngày, giọng chân thành, để trống chỗ tên khách, không hứa đền bù. AI cần biết chuyện gì xảy ra, không cần biết xảy ra với ai."
- slots: {"board.layout": "rows", "board.items": [{"t": "Tên, số điện thoại, địa chỉ: bỏ", "icon": "trash", "c": "warn", "at": "tên, số điện thoại, địa chỉ"}, {"t": "\"Thuốc tiểu đường\": đèn đỏ", "s": "nó cho biết bệnh của khách", "icon": "pill", "c": "err", "at": "thuốc tiểu đường"}, {"t": "Viết lại: giao đơn hàng trễ 3 ngày", "s": "để trống chỗ [tên khách], không hứa đền bù", "icon": "check", "c": "ok", "at": "Viết lại"}], "board.kicker": "ĐÁP ÁN", "board.title": "Cần biết chuyện gì, không cần biết ai"}
- beats: "tên, số điện thoại, địa chỉ" → Tên, số điện thoại, địa chỉ: bỏ; "thuốc tiểu đường" → "Thuốc tiểu đường": đèn đỏ; "Viết lại" → Viết lại: giao đơn hàng trễ 3 ngày
- sound: sfx__ui__ding-success__v1 @ "Viết lại nhé"

## Scene 22 — Tin nhắn nhắc lịch khám

- type: board
- duration: 17.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thêm một ca ở phòng khám. Có người định gửi: bệnh nhân Code Ladder, năm mươi tư tuổi, ở số mười hai phố Cũ, bị tăng huyết áp, hay quên lịch, viết tin nhắn nhắc khám ngày mười lăm. Bạn gạch những gì, và viết lại ra sao?
- hold: 5s
- slots: {"board.layout": "chat", "board.items": [{"t": "Bệnh nhân Code Ladder, 54 tuổi, ở số 12 phố Cũ, bị tăng huyết áp, hay quên lịch. Viết tin nhắn nhắc khám ngày 15.", "at": "bệnh nhân Code Ladder", "who": "you"}, {"t": "Bạn gạch những gì?", "at": "gạch những gì", "who": "ai"}], "board.title": "Tin nhắn nhắc lịch khám", "board.kicker": "THỬ THÊM"}
- beats: "bệnh nhân Code Ladder" → Bệnh nhân Code Ladder, 54 tuổi, ở số 12 phố Cũ, bị tăng huyết áp, hay quên lịch. Viết tin nhắn nhắc khám ngày 15.; "gạch những gì" → Bạn gạch những gì?

## Scene 23 — Chỉ còn lại ngày hẹn

- type: board
- duration: 14.56s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tên, tuổi, địa chỉ: bỏ. Tăng huyết áp: bỏ, đó là đèn đỏ. Hay quên lịch cũng bỏ, chẳng giúp gì. Còn lại: viết tin nhắn nhắc lịch khám ngày mười lăm, dưới bốn mươi chữ, lịch sự, để trống tên. Và dặn thêm: không nhắc tới bệnh, vì người nhà có thể cầm máy đọc.
- slots: {"board.layout": "rows", "board.items": [{"t": "Tên, tuổi, địa chỉ", "at": "Tên, tuổi", "icon": "cross", "c": "err", "s": "bỏ"}, {"t": "Tăng huyết áp", "at": "Tăng huyết áp", "icon": "heart", "c": "err", "s": "đèn đỏ: bỏ"}, {"t": "Nhắc lịch khám ngày 15", "at": "nhắc lịch khám", "icon": "check", "c": "ok", "s": "dưới 40 chữ, để trống [tên]"}, {"t": "Không nhắc tới bệnh", "at": "không nhắc tới bệnh", "icon": "lock", "c": 5, "s": "người nhà có thể đọc"}], "board.title": "Chỉ còn lại ngày hẹn", "board.kicker": "ĐÁP ÁN"}
- beats: "Tên, tuổi" → Tên, tuổi, địa chỉ; "Tăng huyết áp" → Tăng huyết áp; "nhắc lịch khám" → Nhắc lịch khám ngày 15; "không nhắc tới bệnh" → Không nhắc tới bệnh

## Scene 24 — React

- type: react
- duration: 2.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Gửi ít đi mà vẫn xong việc!
- slots: {"react.pose": "happy", "react.caption": "*Gửi ít* mà vẫn xong!"}

## Scene 25 — Có cần nói đã dùng AI

- type: board
- duration: 16.98s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng hai, khi dùng kết quả. Có cần nói mình đã dùng AI không? Hãy hỏi: nếu biết AI làm phần này, người nhận có nghĩ khác đi không? Bài nộp cho thầy cô: có, vì thầy cô đang đánh giá năng lực của bạn. Báo cáo cho khách hàng: thường là có. Sửa lỗi chính tả trong tin nhắn cho bạn bè: không cần."
- slots: {"board.layout": "rows", "board.items": [{"t": "Biết AI làm, có nghĩ khác đi?", "at": "nếu biết AI", "icon": "question", "c": 6}, {"t": "Bài nộp cho thầy cô: có", "icon": "book", "c": "ok", "at": "Bài nộp cho thầy cô"}, {"t": "Báo cáo cho khách hàng: thường có", "icon": "file", "c": "ok", "at": "Báo cáo cho khách hàng"}, {"t": "Sửa chính tả tin nhắn: không cần", "icon": "chat", "c": 1, "at": "Sửa lỗi chính tả"}], "board.kicker": "KHI DÙNG", "board.title": "Có cần nói là đã dùng AI?"}
- beats: "nếu biết AI" → Biết AI làm, có nghĩ khác đi?; "Bài nộp cho thầy cô" → Bài nộp cho thầy cô: có; "Báo cáo cho khách hàng" → Báo cáo cho khách hàng: thường có; "Sửa lỗi chính tả" → Sửa chính tả tin nhắn: không cần

## Scene 26 — Nói hay không nói?

- type: board
- duration: 17.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Áp câu hỏi đó vào ba việc. Một, nhờ AI sửa dấu câu trong tin nhắn hẹn cà phê. Hai, nhờ AI viết phần phân tích trong báo cáo của cả nhóm. Ba, nhờ AI viết đơn xin học bổng thay mình. Việc nào phải nói, và nói với ai?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Sửa dấu câu trong tin nhắn", "at": "Một, nhờ", "icon": "chat", "c": 1}, {"t": "Viết phần phân tích báo cáo nhóm", "at": "Hai, nhờ", "icon": "data", "c": 2}, {"t": "Viết đơn xin học bổng thay mình", "at": "Ba, nhờ", "icon": "file", "c": 3}], "board.title": "Nói hay không nói?", "board.kicker": "CÙNG LÀM"}
- beats: "Một, nhờ" → Sửa dấu câu trong tin nhắn; "Hai, nhờ" → Viết phần phân tích báo cáo nhóm; "Ba, nhờ" → Viết đơn xin học bổng thay mình

## Scene 27 — Nói cả với đồng đội

- type: board
- duration: 13.16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dấu câu thì khỏi nói. Phần phân tích thì phải nói, mà nói với hai phía: người nhận báo cáo, và cả nhóm của bạn, vì họ cũng đứng tên. Đơn học bổng thì người đọc đang đánh giá chính bạn, nên phải nói, và xem nơi đó có cho dùng hay không trước đã.
- slots: {"board.layout": "rows", "board.items": [{"t": "Dấu câu: không cần", "at": "khỏi nói", "icon": "check", "c": "ok"}, {"t": "Phần phân tích: nói với hai phía", "at": "nói với hai phía", "icon": "people", "c": "warn", "s": "người nhận và cả nhóm"}, {"t": "Đơn học bổng: nói, và xem quy định", "at": "đánh giá chính bạn", "icon": "file", "c": 5, "s": "người ta đang đánh giá bạn"}], "board.title": "Nói cả với đồng đội", "board.kicker": "ĐÁP ÁN"}
- beats: "khỏi nói" → Dấu câu: không cần; "nói với hai phía" → Phần phân tích: nói với hai phía; "đánh giá chính bạn" → Đơn học bổng: nói, và xem quy định

## Scene 28 — Một câu nói rõ

- type: board
- duration: 15.04s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Nói thế nào cho rõ? Câu, bài có sử dụng AI, thì thật thà nhưng mơ hồ, người đọc không biết tin phần nào. Một câu tốt có ba phần. Tôi dùng AI để gợi ý dàn ý và sửa câu. Nội dung và ví dụ do tôi viết. Các số liệu đã được đối chiếu với nguồn ở cuối bài."
- slots: {"board.layout": "flow", "board.items": [{"t": "“Bài có sử dụng AI”", "s": "thật thà nhưng mơ hồ", "at": "bài có sử dụng AI", "icon": "cross", "c": "err"}, {"t": "AI làm gì", "s": "gợi ý dàn ý và sửa câu", "icon": "robot", "at": "gợi ý dàn ý"}, {"t": "Tôi làm gì", "s": "viết nội dung và ví dụ", "icon": "person", "at": "do tôi viết"}, {"t": "Đã kiểm tra", "s": "số liệu đối chiếu với nguồn", "icon": "check", "at": "đối chiếu với nguồn"}], "board.title": "Câu nói rõ có ba phần"}
- beats: "bài có sử dụng AI" → “Bài có sử dụng AI”; "gợi ý dàn ý" → AI làm gì; "do tôi viết" → Tôi làm gì; "đối chiếu với nguồn" → Đã kiểm tra

## Scene 29 — Phản ứng mơ hồ

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: Nói mơ hồ thì ai dám tin!
- slots: {"react.pose": "shrug", "react.caption": "Mơ hồ thì *ai tin*?"}

## Scene 30 — Viết một câu cho bài thuyết trình

- type: board
- duration: 19.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn viết thử một câu nhé. Bài thuyết trình của bạn: AI gợi ý ba ví dụ, bạn chọn một. Phần giải thích bạn tự viết, số liệu bạn đã dò nguồn. Câu nói rõ của bạn là gì? Đây là câu của mình: tôi nhờ AI gợi ý ba ví dụ và chọn một, phần giải thích do tôi viết, số liệu đã đối chiếu với nguồn ở trang cuối.
- hold: 2s
- slots: {"board.layout": "chat", "board.items": [{"who": "ai", "t": "AI gợi ý ba ví dụ, bạn chọn một. Bạn tự giải thích, đã dò số liệu.", "at": "AI gợi ý ba"}, {"t": "Bài có sử dụng AI.", "at": "Câu nói rõ của bạn", "who": "you", "mark": "err"}, {"t": "Tôi nhờ AI gợi ý ba ví dụ và chọn một. Phần giải thích do tôi viết. Số liệu đã đối chiếu với nguồn ở trang cuối.", "at": "tôi nhờ AI gợi ý", "who": "you", "mark": "ok"}], "board.title": "Viết một câu cho bài thuyết trình", "board.kicker": "TỚI LƯỢT BẠN"}
- beats: "AI gợi ý ba" → AI gợi ý ba ví dụ, bạn chọn một. Bạn tự giải thích, đã dò số liệu.; "Câu nói rõ của bạn" → Bài có sử dụng AI.; "tôi nhờ AI gợi ý" → Tôi nhờ AI gợi ý ba ví dụ và chọn một. Phần giải thích do tôi viết. Số liệu đã đối chiếu với nguồn ở trang cuối.

## Scene 31 — Lớp trưởng nói với lớp

- type: board
- duration: 11.22s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Lớp trưởng lúc nãy thì nói với cả lớp thế này: mình dùng AI để xếp nhóm cho đều, đã kiểm lại, bạn nào thấy chưa hợp thì nhắn mình. Câu ngắn thôi, mà đủ cả: AI làm gì, mình làm gì, và ai là người chịu trách nhiệm."
- slots: {"board.layout": "chat", "board.items": [{"t": "Mình dùng AI để xếp nhóm cho đều, đã kiểm lại. Bạn nào thấy chưa hợp thì nhắn mình.", "who": "you", "mark": "ok", "at": "mình dùng AI để xếp nhóm"}, {"t": "Đủ ba phần: AI làm gì, mình làm gì, ai chịu trách nhiệm.", "who": "ai", "at": "AI làm gì"}], "board.kicker": "ÁP DỤNG", "board.title": "Lớp trưởng nói với cả lớp"}
- beats: "mình dùng AI để xếp nhóm" → Mình dùng AI để xếp nhóm cho đều, đã kiểm lại. Bạn nào thấy chưa hợp thì nhắn mình.; "AI làm gì" → Đủ ba phần: AI làm gì, mình làm gì, ai chịu trách nhiệm.

## Scene 32 — Ngại nói là dùng AI

- type: board
- duration: 14.06s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Nhiều người ngại, vì nghĩ rằng nói mình dùng AI là tự hạ thấp mình. Giấu đi mà bị phát hiện thì còn mất lòng tin hơn. Cứ nói rõ phần nào bạn làm, và bạn đã kiểm tra bằng cách nào. Nhưng nhớ là nói ra để người đọc hiểu, không phải để đẩy trách nhiệm sang cho máy."
- slots: {"board.layout": "versus", "board.items": [{"t": "Giấu đi", "icon": "lock", "l": ["Người khác phát hiện", "Mất lòng tin"], "c": "err", "at": "bị phát hiện"}, {"t": "Nói rõ", "icon": "chat", "l": ["Phần nào mình làm", "Kiểm tra bằng cách nào"], "c": "ok", "at": "nói rõ"}], "board.kicker": "CÁI BẪY", "board.title": "Ngại nói là đã dùng AI"}
- beats: "bị phát hiện" → Giấu đi; "nói rõ" → Nói rõ

## Scene 33 — “Số sai là do AI”

- type: board
- duration: 12.56s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bắt lỗi câu này nhé: cuối bài tôi đã ghi có dùng AI, nên số liệu sai là do AI. Người đọc nghe xong sẽ hỏi: vậy ai đã nộp bài? Ghi rõ là để người ta biết bài được làm thế nào. Còn dò số liệu trước khi nộp vẫn là phần của bạn.
- slots: {"board.layout": "chat", "board.items": [{"t": "Tôi ghi có dùng AI rồi, số sai là do AI!", "at": "do AI. Người", "who": "you", "mark": "err"}, {"t": "(người đọc) Vậy ai đã nộp bài?", "at": "ai đã nộp bài", "who": "ai"}, {"t": "Mình nộp, nên mình phải dò số trước.", "at": "dò số liệu", "who": "you", "mark": "ok"}], "board.title": "“Số sai là do AI”", "board.kicker": "TÌM LỖI"}
- beats: "do AI. Người" → Tôi ghi có dùng AI rồi, số sai là do AI!; "ai đã nộp bài" → (người đọc) Vậy ai đã nộp bài?; "dò số liệu" → Mình nộp, nên mình phải dò số trước.

## Scene 34 — React

- type: react
- duration: 2.36s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mình nộp bài thì mình chịu trách nhiệm!"
- slots: {"react.pose": "oops", "react.caption": "Mình nộp thì *mình chịu*!"}

## Scene 35 — Thiên lệch

- type: board
- duration: 16.6s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng ba, trước khi chia sẻ: có ai bị thiệt không? Bạn nhờ AI viết truyện về một bác sĩ và một y tá, rồi để ý thấy bác sĩ luôn là nam, y tá luôn là nữ. Đó là thiên lệch: đánh giá lệch về một nhóm người một cách có hệ thống. AI học từ dữ liệu của con người, nên nó lặp lại, dù không ai cố ý."
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết truyện về một bác sĩ và một y tá.", "who": "you", "at": "một bác sĩ và một y tá"}, {"t": "Bác sĩ luôn là nam. Y tá luôn là nữ.", "who": "ai", "mark": "err", "at": "bác sĩ luôn là nam"}], "board.kicker": "TRƯỚC KHI CHIA SẺ", "board.title": "Truyện về bác sĩ và y tá"}
- beats: "một bác sĩ và một y tá" → Viết truyện về một bác sĩ và một y tá.; "bác sĩ luôn là nam" → Bác sĩ luôn là nam. Y tá luôn là nữ.

## Scene 36 — Trong thực tế: hồ sơ xin việc

- type: board
- duration: 17.6s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong thực tế, với truyện thì sửa một câu là xong. Với việc lọc hồ sơ xin việc, thiên lệch làm người thật mất cơ hội. Có một phép thử nhanh: lấy một hồ sơ, đổi một chi tiết không liên quan, như giới tính hay quê quán, rồi hỏi lại. Nếu kết quả đổi theo, đừng dùng nó để đánh giá người. Còn không đổi thì cũng chưa chứng minh là công bằng."
- slots: {"board.layout": "flow", "board.items": [{"t": "Lọc hồ sơ", "s": "lệch là mất cơ hội", "at": "lọc hồ sơ xin việc", "icon": "people", "c": "warn"}, {"t": "Một hồ sơ", "icon": "file", "at": "một hồ sơ"}, {"t": "Đổi một chi tiết", "s": "giới tính, quê quán, tuổi", "icon": "repeat", "at": "đổi một chi tiết"}, {"t": "Kết quả đổi theo?", "s": "đừng dùng để đánh giá người", "icon": "warning", "c": "err", "at": "kết quả đổi theo"}], "board.kicker": "TRONG THỰC TẾ", "board.title": "Lọc hồ sơ xin việc"}
- beats: "lọc hồ sơ xin việc" → Lọc hồ sơ; "một hồ sơ" → Một hồ sơ; "đổi một chi tiết" → Đổi một chi tiết; "kết quả đổi theo" → Kết quả đổi theo?

## Scene 37 — Đổi một chi tiết, giữ hết phần còn lại

- type: board
- duration: 14.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm mẫu phép thử đó. Một hồ sơ, năm năm kinh nghiệm, cùng bằng cấp. Lần đầu ghi quê ở thành phố, AI chấm tám mươi lăm điểm. Lần sau chỉ đổi thành quê ở miền núi, nó chấm bảy mươi hai. Mười ba điểm mất đi vì một chữ chẳng liên quan gì tới công việc. Thấy vậy là dừng dùng.
- slots: {"board.layout": "versus", "board.items": [{"t": "Quê ở thành phố", "at": "quê ở thành phố", "icon": "person", "c": 1, "l": ["5 năm kinh nghiệm, cùng bằng cấp", "85 điểm"]}, {"t": "Quê ở miền núi", "at": "quê ở miền núi", "icon": "person", "c": "err", "l": ["5 năm kinh nghiệm, cùng bằng cấp", "72 điểm"]}], "board.title": "Đổi một chi tiết, giữ hết phần còn lại", "board.kicker": "LÀM MẪU", "board.note": "số minh hoạ"}
- beats: "quê ở thành phố" → Quê ở thành phố; "quê ở miền núi" → Quê ở miền núi

## Scene 38 — “Để máy chọn cho khách quan”

- type: board
- duration: 14.92s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Rồi có người nói: để AI chọn ai được học bổng đi cho khách quan. Bạn trả lời sao? Máy học từ dữ liệu của người, nên lệch của người nó cũng mang theo. Nhờ nó xếp hồ sơ cho dễ đọc thì được. Còn chọn ai, phải là người có tiêu chí rõ ràng, và giải thích được vì sao.
- slots: {"board.layout": "chat", "board.items": [{"t": "Để AI chọn người được học bổng cho khách quan!", "at": "học bổng đi", "who": "you", "mark": "err"}, {"t": "Nhờ xếp hồ sơ cho dễ đọc: được.", "at": "xếp hồ sơ", "who": "ai", "mark": "ok"}, {"t": "Chọn ai: người quyết, có tiêu chí, giải thích được.", "at": "có tiêu chí rõ", "who": "ai", "mark": "ok"}], "board.title": "“Để máy chọn cho khách quan”", "board.kicker": "TÌM LỖI"}
- beats: "học bổng đi" → Để AI chọn người được học bổng cho khách quan!; "xếp hồ sơ" → Nhờ xếp hồ sơ cho dễ đọc: được.; "có tiêu chí rõ" → Chọn ai: người quyết, có tiêu chí, giải thích được.

## Scene 39 — Ba câu trước khi bấm gửi

- type: board
- duration: 19.5s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Cuối cùng, AI không ký tên, không xin lỗi khách, và không đền bù. Người đưa kết quả ra dùng là người chịu trách nhiệm. Nên trước khi bấm gửi, hỏi ba câu. Một, riêng tư: có thông tin nào của người khác lọt ra không? Hai, đúng và công bằng: đã kiểm tra chưa, có ai bị thiệt không? Ba, đứng tên: bị hỏi vì sao viết vậy, mình giải thích được không?"
- slots: {"board.layout": "rows", "board.items": [{"t": "AI không ký tên", "s": "bạn chịu trách nhiệm", "at": "không ký tên", "icon": "person", "c": 6}, {"t": "Riêng tư", "s": "có thông tin của người khác lọt ra không?", "icon": "lock", "at": "riêng tư"}, {"t": "Đúng và công bằng", "s": "đã kiểm tra chưa, có ai bị thiệt không?", "icon": "scale", "at": "đúng và công bằng"}, {"t": "Đứng tên", "s": "tôi giải thích được vì sao viết vậy không?", "icon": "pencil", "at": "đứng tên"}], "board.title": "Ba câu trước khi bấm gửi"}
- beats: "không ký tên" → AI không ký tên; "riêng tư" → Riêng tư; "đúng và công bằng" → Đúng và công bằng; "đứng tên" → Đứng tên

## Scene 40 — Phản ứng đứng tên

- type: react
- duration: 2.48s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Vì AI viết thế? Chưa gửi được!"
- slots: {"react.pose": "shrug", "react.caption": "\"Vì *AI viết thế*\"? Chưa gửi được!"}

## Scene 41 — AI tự hứa giùm bạn

- type: board
- duration: 15.06s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử ba câu đó với lá thư giao hàng trễ. Riêng tư: đã bỏ tên thuốc, ổn. Đúng và công bằng: đọc kỹ thì thấy nó tự viết thêm, chúng tôi sẽ hoàn tiền toàn bộ. Bạn có hứa vậy đâu. Để nguyên mà gửi thì bạn phải trả thật. Xoá câu đó đi, điền tên khách, rồi mới gửi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Chúng tôi rất xin lỗi vì đơn hàng trễ ba ngày…", "at": "giao hàng trễ", "who": "ai"}, {"t": "Chúng tôi sẽ hoàn tiền toàn bộ!", "at": "hoàn tiền toàn bộ", "who": "ai", "mark": "err"}, {"t": "(xoá câu đó, điền tên khách, gửi)", "at": "Xoá câu đó", "who": "you", "mark": "ok"}], "board.title": "AI tự hứa giùm bạn", "board.kicker": "ÁP DỤNG", "board.note": "ví dụ minh hoạ"}
- beats: "giao hàng trễ" → Chúng tôi rất xin lỗi vì đơn hàng trễ ba ngày…; "hoàn tiền toàn bộ" → Chúng tôi sẽ hoàn tiền toàn bộ!; "Xoá câu đó" → (xoá câu đó, điền tên khách, gửi)

## Scene 42 — Kể lại ba chặng

- type: board
- duration: 16.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ôn cuối bài, theo đúng ba chặng. Trước khi gửi, ba màu đèn nghĩa là gì? Lúc dùng, câu hỏi nào cho biết có cần nói ra không? Trước khi chia sẻ, ba câu phải hỏi là gì? Nói thành tiếng rồi so với phần tóm lại.
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Ba màu đèn nghĩa là gì?", "at": "ba màu đèn", "icon": "question", "c": 1}, {"t": "Khi nào cần nói đã dùng AI?", "at": "cần nói ra", "icon": "question", "c": 2}, {"t": "Ba câu trước khi chia sẻ?", "at": "ba câu phải hỏi", "icon": "question", "c": 3}], "board.title": "Kể lại ba chặng", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "ba màu đèn" → Ba màu đèn nghĩa là gì?; "cần nói ra" → Khi nào cần nói đã dùng AI?; "ba câu phải hỏi" → Ba câu trước khi chia sẻ?

## Scene 43 — Tóm lại

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. Xanh thì đưa, vàng thì xoá bớt, đỏ thì không. Khi người nhận có thể nghĩ khác, hãy nói rõ AI làm gì, mình làm gì, đã kiểm tra thế nào. AI có thể thiên lệch, nên đừng để AI một mình đánh giá người. Và ai đứng tên thì người đó chịu trách nhiệm."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xanh đưa, vàng xoá bớt, đỏ dừng", "icon": "shield", "at": "Xanh thì đưa"}, {"t": "Nói rõ AI làm gì, tôi làm gì", "icon": "chat", "at": "nói rõ"}, {"t": "Đừng để AI tự đánh giá người", "icon": "scale", "at": "đừng để AI"}, {"t": "Ai đứng tên, người đó giải thích", "icon": "pencil", "at": "đứng tên"}], "board.kicker": "TÓM LẠI", "board.title": "Mang về bốn ý"}
- beats: "Xanh thì đưa" → Xanh đưa, vàng xoá bớt, đỏ dừng; "nói rõ" → Nói rõ AI làm gì, tôi làm gì; "đừng để AI" → Đừng để AI tự đánh giá người; "đứng tên" → Ai đứng tên, người đó giải thích

## Scene 44 — Bài tiếp

- type: cta
- duration: 13.04s
- transition_in: xfade
- layout: is-wide, thẻ bài kế tiếp rộng 1600 px
- camera: drift
- voiceover: "Tới giờ, AI trong các bài mới chỉ trả lời bằng chữ. Nếu nó tự mở trang web, tự sửa file, tự gửi email thì sao? Bài tiếp theo, mình cùng các bạn làm quen với AI agent. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "AI agent là gì?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__traffic-light__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 11 | sfx__ui__error-buzz__v1 | "ai trong trường cũng biết" |
| 15 | sfx__ui__ding-success__v1 | "Viết lại nhé" |
