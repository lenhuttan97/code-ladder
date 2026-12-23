---
format: youtube
lesson: tracks/llm/core/L0-beginner/009-responsible-ai-use/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 5.1s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "Bạn dán bảng điểm cả lớp vào AI, đã xoá hết tên. Vậy là an toàn rồi, đúng không?"
- slots: {"hook.text": "Xoá tên rồi là an toàn chưa?"}

## Scene 2 — Hứa

- type: title
- duration: 12.2s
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
- duration: 15.1s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bắt đầu từ lúc bạn bấm nút gửi. Nội dung rời khỏi máy của bạn, và tới máy chủ, tức là máy tính của nhà cung cấp dịch vụ. Tuỳ công cụ và tuỳ cài đặt, nó có thể được lưu lại, hoặc dùng để cải thiện dịch vụ. Vì vậy, câu hỏi đầu tiên là: thứ này có được đưa vào không?"
- slots: {"board.layout": "flow", "board.items": [{"t": "Máy của bạn", "icon": "phone", "at": "rời khỏi máy"}, {"t": "Máy chủ", "s": "của nhà cung cấp dịch vụ", "icon": "globe", "at": "máy chủ"}, {"t": "Có thể được lưu", "s": "hoặc dùng để cải thiện dịch vụ", "icon": "data", "c": "warn", "at": "có thể được lưu lại"}], "board.kicker": "TRƯỚC KHI GỬI"}
- beats: "rời khỏi máy" → hiện Máy của bạn; "máy chủ" → hiện Máy chủ; "có thể được lưu lại" → hiện Có thể được lưu

## Scene 5 — Đèn giao thông

- type: analogy
- duration: 12.2s
- transition_in: xfade
- layout: is-wide, nhãn trái, hình phải
- camera: drift
- voiceover: "Để dễ nhớ, hãy phân loại giống như đèn giao thông. Đèn xanh thì đi, tức là đưa vào được. Đèn vàng thì chậm lại, xoá bớt rồi mới đưa. Đèn đỏ thì dừng, không đưa vào. Mỗi lần định dán thứ gì, bạn hỏi nó đang ở đèn nào."
- slots: {"analogy.illustration": ["illus__object__traffic-light__v1"], "analogy.label": "Ba màu cho mỗi thông tin", "analogy.kicker": "Giống như"}

## Scene 6 — Ví dụ từng màu

- type: board
- duration: 18.1s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Đèn xanh là thứ đã công khai, hoặc của riêng bạn mà lộ ra cũng không sao, như bài báo, đoạn văn tự viết. Đèn vàng là thứ cần cho công việc, nhưng lẫn thông tin nhận ra người: bảng điểm có tên, email của khách. Đèn đỏ là thứ lộ ra thì gây hại, hoặc bạn không có quyền chia sẻ: mật khẩu, số căn cước, hồ sơ bệnh, tài liệu mật của công ty."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xanh: đã công khai, hoặc của mình", "s": "bài báo công khai, đoạn văn tự viết", "icon": "check", "c": "ok", "at": "Đèn xanh"}, {"t": "Vàng: có lẫn thông tin của người", "s": "bảng điểm có tên, email của khách", "icon": "warning", "c": "warn", "at": "Đèn vàng"}, {"t": "Đỏ: lộ là có hại, không có quyền", "s": "mật khẩu, số căn cước, hồ sơ bệnh, tài liệu mật", "icon": "lock", "c": "err", "at": "Đèn đỏ"}], "board.title": "Thông tin nào đèn nào?"}
- beats: "Đèn xanh" → hiện Xanh: đã công khai, hoặc của m; "Đèn vàng" → hiện Vàng: có lẫn thông tin của ngư; "Đèn đỏ" → hiện Đỏ: lộ là có hại, không có quy

## Scene 7 — Phản ứng đèn đỏ

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Đèn đỏ thì đừng dán nhé!"
- slots: {"react.pose": "point", "react.caption": "Đèn đỏ: *đừng dán*!"}

## Scene 8 — Mở cài đặt ra xem

- type: board
- duration: 14.7s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tối nay bạn thử luôn nhé. Lấy chatbot mình hay dùng, mở phần cài đặt, rồi tìm mục về dữ liệu. Xem nội dung trò chuyện có được dùng để huấn luyện AI không, và tắt ở đâu. Còn nếu trường hay công ty có quy định riêng, thì cứ theo quy định đó, kể cả khi bạn thấy đèn xanh."
- slots: {"board.layout": "flow", "board.items": [{"t": "Mở cài đặt", "s": "của chatbot bạn hay dùng", "icon": "gear", "at": "mở phần cài đặt"}, {"t": "Tìm mục dữ liệu", "icon": "search", "at": "tìm mục về dữ liệu"}, {"t": "Dùng để dạy AI?", "s": "tắt ở đâu?", "icon": "question", "c": 6, "at": "huấn luyện"}], "board.kicker": "LÀM NGAY"}
- beats: "mở phần cài đặt" → hiện Mở cài đặt; "tìm mục về dữ liệu" → hiện Tìm mục dữ liệu; "huấn luyện" → hiện Dùng để dạy AI?

## Scene 9 — Tình huống lớp trưởng

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Thử một tình huống. Mình là lớp trưởng, cần chia ba mươi bạn thành sáu nhóm đều sức, trong tay có một bảng rất đầy đủ. Mình xét từng cột. Để chia đều sức, AI chỉ cần điểm. Số điện thoại, địa chỉ: không cần, bỏ. Ghi chú sức khoẻ: đèn đỏ, bỏ luôn. Còn tên thì thay bằng ký hiệu, từ học sinh một tới học sinh ba mươi."
- slots: {"board.layout": "cards", "board.items": [{"t": "Điểm", "s": "cần, để chia đều sức", "icon": "check", "c": "ok", "at": "chỉ cần điểm"}, {"t": "Điện thoại, địa chỉ", "s": "không cần: bỏ", "icon": "trash", "c": "warn", "at": "Số điện thoại"}, {"t": "Ghi chú sức khoẻ", "s": "đèn đỏ: bỏ", "icon": "heart", "c": "err", "at": "Ghi chú sức khoẻ"}, {"t": "Tên", "s": "thay bằng HS1 đến HS30", "icon": "key", "c": 6, "at": "Còn tên"}], "board.kicker": "TÌNH HUỐNG", "board.title": "Chia 30 bạn thành 6 nhóm"}
- beats: "chỉ cần điểm" → hiện Điểm; "Số điện thoại" → hiện Điện thoại, địa chỉ; "Ghi chú sức khoẻ" → hiện Ghi chú sức khoẻ; "Còn tên" → hiện Tên

## Scene 10 — Giữ bảng đối chiếu và hỏi quyền

- type: board
- duration: 13.8s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Còn một câu nữa: mình có quyền dùng điểm không? Điểm là của các bạn trong lớp, nên mình hỏi cô chủ nhiệm trước. Bảng ghi ký hiệu nào ứng với bạn nào thì giữ ở máy mình, không gửi đi. Chia nhóm xong, mình ghép tên lại trên máy, và không đăng điểm lên nhóm chat."
- slots: {"board.layout": "rows", "board.items": [{"t": "Hỏi cô chủ nhiệm trước", "s": "điểm là của các bạn trong lớp", "icon": "person", "at": "hỏi cô chủ nhiệm"}, {"t": "Giữ bảng đối chiếu ở máy mình", "s": "HS1 là ai, chỉ mình biết", "icon": "home", "at": "giữ ở máy mình"}, {"t": "Không đăng điểm lên nhóm chat", "icon": "chat", "at": "không đăng điểm"}], "board.kicker": "TÌNH HUỐNG"}
- beats: "hỏi cô chủ nhiệm" → hiện Hỏi cô chủ nhiệm trước; "giữ ở máy mình" → hiện Giữ bảng đối chiếu ở máy mình; "không đăng điểm" → hiện Không đăng điểm lên nhóm chat

## Scene 11 — Cái bẫy: xoá tên

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Giờ quay lại câu hỏi đầu video: xoá tên rồi là an toàn chưa? Bạn đọc thử câu này: nữ hiệu trưởng duy nhất của trường X. Không có cái tên nào, mà ai trong trường cũng biết đó là ai. Ghép nghề nghiệp, nơi ở, và ngày tháng lại, người ta vẫn nhận ra được."
- slots: {"board.layout": "chat", "board.items": [{"t": "Nữ hiệu trưởng duy nhất của trường X…", "who": "you", "mark": "err", "at": "nữ hiệu trưởng duy nhất"}], "board.kicker": "CÁI BẪY"}
- beats: "nữ hiệu trưởng duy nhất" → hiện Nữ hiệu trưởng duy nhất của tr
- sound: sfx__ui__error-buzz__v1 @ "ai trong trường cũng biết"

## Scene 12 — Phản ứng vẫn lộ

- type: react
- duration: 1.9s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Không tên mà vẫn lộ!"
- slots: {"react.pose": "surprised", "react.caption": "Không tên mà *vẫn lộ*!"}

## Scene 13 — Xếp đèn nhanh

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Xếp đèn nhanh vài thứ cho quen tay nhé. Bài phát biểu đã đăng báo: xanh. Ảnh chụp đoạn chat riêng của bạn thân: đỏ, vì đó là chuyện của người khác. Mật khẩu wifi của công ty: đỏ. Danh sách lương có tên nhân viên: cũng đỏ, nếu bạn không có quyền dùng nó."
- slots: {"board.layout": "rows", "board.items": [{"t": "Bài phát biểu đã đăng báo: xanh", "icon": "check", "c": "ok", "at": "Bài phát biểu"}, {"t": "Ảnh chat riêng của bạn thân: đỏ", "icon": "chat", "c": "err", "at": "Ảnh chụp đoạn chat"}, {"t": "Mật khẩu wifi của công ty: đỏ", "icon": "key", "c": "err", "at": "Mật khẩu wifi"}, {"t": "Danh sách lương có tên: đỏ", "s": "nếu bạn không có quyền dùng", "icon": "money", "c": "err", "at": "Danh sách lương"}], "board.kicker": "LUYỆN TAY", "board.title": "Bốn thứ này đèn gì?"}
- beats: "Bài phát biểu" → hiện Bài phát biểu đã đăng báo: xan; "Ảnh chụp đoạn chat" → hiện Ảnh chat riêng của bạn thân: đ; "Mật khẩu wifi" → hiện Mật khẩu wifi của công ty: đỏ; "Danh sách lương" → hiện Danh sách lương có tên: đỏ

## Scene 14 — Thử ngay

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn. Có người định dán câu này vào AI: viết thư xin lỗi khách tên Code Ladder, kèm số điện thoại, địa chỉ, vì giao trễ đơn thuốc tiểu đường ba ngày. Thông tin nào AI không cần? Và có một chi tiết đèn đỏ rất dễ bỏ sót, đó là gì? Bấm dừng video, nghĩ thử rồi mình cùng chữa."
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết thư xin lỗi khách Code Ladder, số 09xx xxx 123, ở số 5 đường Hoa Mai, vì giao trễ đơn thuốc tiểu đường 3 ngày.", "who": "you", "at": "viết thư xin lỗi"}], "board.kicker": "THỬ NGAY", "board.note": "tên và địa chỉ trong ví dụ là hư cấu"}
- beats: "viết thư xin lỗi" → hiện Viết thư xin lỗi khách Code La

## Scene 15 — Chữa bài

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Không cần tên, số điện thoại, địa chỉ. Chi tiết dễ sót là thuốc tiểu đường, vì nó cho biết bệnh của khách. Viết lại nhé: viết thư xin lỗi khách vì giao đơn hàng trễ ba ngày, giọng chân thành, để trống chỗ tên khách, không hứa đền bù. AI cần biết chuyện gì xảy ra, không cần biết xảy ra với ai."
- slots: {"board.layout": "rows", "board.items": [{"t": "Tên, số điện thoại, địa chỉ: bỏ", "icon": "trash", "c": "warn", "at": "tên, số điện thoại, địa chỉ"}, {"t": "\"Thuốc tiểu đường\": đèn đỏ", "s": "nó cho biết bệnh của khách", "icon": "pill", "c": "err", "at": "thuốc tiểu đường"}, {"t": "Viết lại: giao đơn hàng trễ 3 ngày", "s": "để trống chỗ [tên khách], không hứa đền bù", "icon": "check", "c": "ok", "at": "Viết lại"}], "board.kicker": "ĐÁP ÁN"}
- beats: "tên, số điện thoại, địa chỉ" → hiện Tên, số điện thoại, địa chỉ: b; "thuốc tiểu đường" → hiện "Thuốc tiểu đường": đèn đỏ; "Viết lại" → hiện Viết lại: giao đơn hàng trễ 3 
- sound: sfx__ui__ding-success__v1 @ "Viết lại nhé"

## Scene 16 — Có cần nói đã dùng AI

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng hai, khi dùng kết quả. Có cần nói mình đã dùng AI không? Hãy hỏi: nếu biết AI làm phần này, người nhận có nghĩ khác đi không? Bài nộp cho thầy cô: có, vì thầy cô đang đánh giá năng lực của bạn. Báo cáo cho khách hàng: thường là có. Sửa lỗi chính tả trong tin nhắn cho bạn bè: không cần."
- slots: {"board.layout": "rows", "board.items": [{"t": "Bài nộp cho thầy cô: có", "icon": "book", "c": "ok", "at": "Bài nộp cho thầy cô"}, {"t": "Báo cáo cho khách hàng: thường có", "icon": "file", "c": "ok", "at": "Báo cáo cho khách hàng"}, {"t": "Sửa chính tả tin nhắn: không cần", "icon": "chat", "c": 1, "at": "Sửa lỗi chính tả"}], "board.kicker": "KHI DÙNG", "board.title": "Có cần nói là đã dùng AI?"}
- beats: "Bài nộp cho thầy cô" → hiện Bài nộp cho thầy cô: có; "Báo cáo cho khách hàng" → hiện Báo cáo cho khách hàng: thường; "Sửa lỗi chính tả" → hiện Sửa chính tả tin nhắn: không c

## Scene 17 — Một câu nói rõ

- type: board
- duration: 14.7s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Nói thế nào cho rõ? Câu, bài có sử dụng AI, thì thật thà nhưng mơ hồ, người đọc không biết tin phần nào. Một câu tốt có ba phần. Tôi dùng AI để gợi ý dàn ý và sửa câu. Nội dung và ví dụ do tôi viết. Các số liệu đã được đối chiếu với nguồn ở cuối bài."
- slots: {"board.layout": "flow", "board.items": [{"t": "AI làm gì", "s": "gợi ý dàn ý và sửa câu", "icon": "robot", "at": "gợi ý dàn ý"}, {"t": "Tôi làm gì", "s": "viết nội dung và ví dụ", "icon": "person", "at": "do tôi viết"}, {"t": "Đã kiểm tra", "s": "số liệu đối chiếu với nguồn", "icon": "check", "at": "đối chiếu với nguồn"}], "board.title": "Câu nói rõ có ba phần"}
- beats: "gợi ý dàn ý" → hiện AI làm gì; "do tôi viết" → hiện Tôi làm gì; "đối chiếu với nguồn" → hiện Đã kiểm tra

## Scene 18 — Lớp trưởng nói với lớp

- type: board
- duration: 11.9s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Lớp trưởng lúc nãy thì nói với cả lớp thế này: mình dùng AI để xếp nhóm cho đều, đã kiểm lại, bạn nào thấy chưa hợp thì nhắn mình. Câu ngắn thôi, mà đủ cả: AI làm gì, mình làm gì, và ai là người chịu trách nhiệm."
- slots: {"board.layout": "chat", "board.items": [{"t": "Mình dùng AI để xếp nhóm cho đều, đã kiểm lại. Bạn nào thấy chưa hợp thì nhắn mình.", "who": "you", "mark": "ok", "at": "mình dùng AI để xếp nhóm"}], "board.kicker": "ÁP DỤNG"}
- beats: "mình dùng AI để xếp nhóm" → hiện Mình dùng AI để xếp nhóm cho đ

## Scene 19 — Ngại nói là dùng AI

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: versus, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Nhiều người ngại, vì nghĩ rằng nói mình dùng AI là tự hạ thấp mình. Giấu đi mà bị phát hiện thì còn mất lòng tin hơn. Cứ nói rõ phần nào bạn làm, và bạn đã kiểm tra bằng cách nào. Nhưng nhớ là nói ra để người đọc hiểu, không phải để đẩy trách nhiệm sang cho máy."
- slots: {"board.layout": "versus", "board.items": [{"t": "Giấu đi", "icon": "lock", "l": ["Người khác phát hiện", "Mất lòng tin"], "c": "err", "at": "bị phát hiện"}, {"t": "Nói rõ", "icon": "chat", "l": ["Phần nào mình làm", "Kiểm tra bằng cách nào"], "c": "ok", "at": "nói rõ"}], "board.kicker": "CÁI BẪY"}
- beats: "bị phát hiện" → hiện Giấu đi; "nói rõ" → hiện Nói rõ

## Scene 20 — Thiên lệch

- type: board
- duration: 16.9s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Chặng ba, trước khi chia sẻ: có ai bị thiệt không? Bạn nhờ AI viết truyện về một bác sĩ và một y tá, rồi để ý thấy bác sĩ luôn là nam, y tá luôn là nữ. Đó là thiên lệch: đánh giá lệch về một nhóm người một cách có hệ thống. AI học từ dữ liệu của con người, nên nó lặp lại, dù không ai cố ý."
- slots: {"board.layout": "chat", "board.items": [{"t": "Viết truyện về một bác sĩ và một y tá.", "who": "you", "at": "một bác sĩ và một y tá"}, {"t": "Bác sĩ luôn là nam. Y tá luôn là nữ.", "who": "ai", "mark": "err", "at": "bác sĩ luôn là nam"}], "board.kicker": "TRƯỚC KHI CHIA SẺ"}
- beats: "một bác sĩ và một y tá" → hiện Viết truyện về một bác sĩ và m; "bác sĩ luôn là nam" → hiện Bác sĩ luôn là nam. Y tá luôn 

## Scene 21 — Phản ứng thiên lệch

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Máy mà cũng thiên vị à?"
- slots: {"react.pose": "thinking", "react.caption": "Máy mà cũng *thiên vị* à?"}

## Scene 22 — Trong thực tế: hồ sơ xin việc

- type: board
- duration: 17.6s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong thực tế, với truyện thì sửa một câu là xong. Với việc lọc hồ sơ xin việc, thiên lệch làm người thật mất cơ hội. Có một phép thử nhanh: lấy một hồ sơ, đổi một chi tiết không liên quan, như giới tính hay quê quán, rồi hỏi lại. Nếu kết quả đổi theo, đừng dùng nó để đánh giá người. Còn không đổi thì cũng chưa chứng minh là công bằng."
- slots: {"board.layout": "flow", "board.items": [{"t": "Một hồ sơ", "icon": "file", "at": "một hồ sơ"}, {"t": "Đổi một chi tiết", "s": "giới tính, quê quán, tuổi", "icon": "repeat", "at": "đổi một chi tiết"}, {"t": "Kết quả đổi theo?", "s": "đừng dùng để đánh giá người", "icon": "warning", "c": "err", "at": "kết quả đổi theo"}], "board.kicker": "TRONG THỰC TẾ"}
- beats: "một hồ sơ" → hiện Một hồ sơ; "đổi một chi tiết" → hiện Đổi một chi tiết; "kết quả đổi theo" → hiện Kết quả đổi theo?

## Scene 23 — Ba câu trước khi bấm gửi

- type: board
- duration: 17.6s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Cuối cùng, AI không ký tên, không xin lỗi khách, và không đền bù. Người đưa kết quả ra dùng là người chịu trách nhiệm. Nên trước khi bấm gửi, hỏi ba câu. Một, riêng tư: có thông tin nào của người khác lọt ra không? Hai, đúng và công bằng: đã kiểm tra chưa, có ai bị thiệt không? Ba, đứng tên: bị hỏi vì sao viết vậy, mình giải thích được không?"
- slots: {"board.layout": "rows", "board.items": [{"t": "Riêng tư", "s": "có thông tin của người khác lọt ra không?", "icon": "lock", "at": "riêng tư"}, {"t": "Đúng và công bằng", "s": "đã kiểm tra chưa, có ai bị thiệt không?", "icon": "scale", "at": "đúng và công bằng"}, {"t": "Đứng tên", "s": "tôi giải thích được vì sao viết vậy không?", "icon": "pencil", "at": "đứng tên"}], "board.title": "Ba câu trước khi bấm gửi"}
- beats: "riêng tư" → hiện Riêng tư; "đúng và công bằng" → hiện Đúng và công bằng; "đứng tên" → hiện Đứng tên

## Scene 24 — Phản ứng đứng tên

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Vì AI viết thế? Chưa gửi được!"
- slots: {"react.pose": "shrug", "react.caption": "\"Vì *AI viết thế*\"? Chưa gửi được!"}

## Scene 25 — Tóm lại

- type: board
- duration: 14.0s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. Xanh thì đưa, vàng thì xoá bớt, đỏ thì không. Khi người nhận có thể nghĩ khác, hãy nói rõ AI làm gì, mình làm gì, đã kiểm tra thế nào. AI có thể thiên lệch, nên đừng để AI một mình đánh giá người. Và ai đứng tên thì người đó chịu trách nhiệm."
- slots: {"board.layout": "rows", "board.items": [{"t": "Xanh đưa, vàng xoá bớt, đỏ dừng", "icon": "shield", "at": "Xanh thì đưa"}, {"t": "Nói rõ AI làm gì, tôi làm gì", "icon": "chat", "at": "nói rõ"}, {"t": "Đừng để AI tự đánh giá người", "icon": "scale", "at": "đừng để AI"}, {"t": "Ai đứng tên, người đó giải thích", "icon": "pencil", "at": "đứng tên"}], "board.kicker": "TÓM LẠI"}
- beats: "Xanh thì đưa" → hiện Xanh đưa, vàng xoá bớt, đỏ dừn; "nói rõ" → hiện Nói rõ AI làm gì, tôi làm gì; "đừng để AI" → hiện Đừng để AI tự đánh giá người; "đứng tên" → hiện Ai đứng tên, người đó giải thí

## Scene 26 — Bài tiếp

- type: cta
- duration: 10.1s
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
