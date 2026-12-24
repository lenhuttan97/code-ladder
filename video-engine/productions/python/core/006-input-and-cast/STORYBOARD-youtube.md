---
format: youtube
lesson: tracks/python/core/L0-beginner/006-input-and-cast/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Từ trước tới giờ, chương trình của bạn chỉ nói một mình. Hôm nay nó sẽ hỏi bạn, chờ bạn gõ, rồi dùng câu trả lời để tính."
- slots: {"hook.text": "Máy biết hỏi lại bạn?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được chương trình biết hỏi người dùng, đổi câu trả lời thành số khi cần tính, và đọc được hai lỗi hay gặp khi nhập liệu. Bạn cần nhớ kiểu dữ liệu và f-string ở hai bài trước."
- slots: {"title.kicker": "PYTHON #006", "title.title": "Nhận câu trả lời", "title.sub": "hỏi → đổi kiểu → tính và in"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — input hỏi và chờ

- type: board
- duration: 18.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem một ví dụ trước. Bạn viết name bằng input, trong ngoặc là câu Tên bạn. Chạy lên, màn hình hiện câu hỏi rồi đứng chờ. Bạn gõ Code Ladder và nhấn Enter, chương trình mới đi tiếp. Lệnh input tạm dừng cả chương trình. Nó chờ bạn gõ một dòng rồi nhấn Enter. Sau đó nó đưa lại đúng nội dung dòng ấy, bỏ đi dấu xuống dòng ở cuối, và chương trình chạy tiếp."
- slots: {"board.layout": "flow", "board.title": "input hỏi và chờ", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "Hỏi tên", "at": "trong ngoặc là câu", "icon": "chat"}, {"t": "Đứng chờ Enter", "at": "đứng chờ", "icon": "clock"}, {"t": "Đưa lại dòng đã gõ", "at": "đưa lại đúng nội dung", "icon": "data", "c": 1}, {"t": "Bỏ dấu xuống dòng", "at": "bỏ đi dấu xuống dòng", "icon": "cross"}]}
- beats: "trong ngoặc là câu" → Hỏi tên; "đứng chờ" → Đứng chờ Enter; "đưa lại đúng nội dung" → Đưa lại dòng đã gõ; "bỏ đi dấu xuống dòng" → Bỏ dấu xuống dòng

## Scene 5 — Lời nhắc

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu bạn đặt trong ngoặc gọi là lời nhắc. Nó được hiện lên trước khi chờ, để người dùng biết cần gõ gì. Nhớ chừa một dấu cách sau dấu hai chấm cho dễ nhìn. Không có lời nhắc thì người dùng chỉ thấy màn hình đứng im."
- slots: {"board.layout": "flow", "board.title": "Lời nhắc", "board.kicker": "CHI TIẾT", "board.items": [{"t": "Lời nhắc", "at": "gọi là lời nhắc", "icon": "chat", "c": 3}, {"t": "Hiện trước khi chờ", "at": "trước khi chờ", "icon": "eye"}, {"t": "Chừa một dấu cách", "at": "Nhớ chừa", "icon": "pencil"}]}
- beats: "gọi là lời nhắc" → Lời nhắc; "trước khi chờ" → Hiện trước khi chờ; "Nhớ chừa" → Chừa một dấu cách

## Scene 6 — Đoán lời nhắc

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử đoán. Chương trình hỏi Tên bạn, bạn gõ Code Ladder. Sau đó nó in Chào, kèm biến name. Màn hình có hiện lại chữ Tên bạn trong câu chào không? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán lời nhắc", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Lời nhắc: Tên bạn", "at": "hỏi Tên bạn", "icon": "chat", "c": 3}, {"t": "Bạn gõ: Code Ladder", "at": "bạn gõ Code Ladder", "icon": "pencil", "c": 1}, {"t": "Câu chào gồm gì?", "at": "Màn hình có hiện lại", "icon": "question", "c": 6}]}
- beats: "hỏi Tên bạn" → Lời nhắc: Tên bạn; "bạn gõ Code Ladder" → Bạn gõ: Code Ladder; "Màn hình có hiện lại" → Câu chào gồm gì?

## Scene 7 — Đáp án câu chào

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Câu chào là Chào Code Ladder. Lời nhắc chỉ hiện một lần lúc hỏi, rồi xong việc. Trong name không có nó, nên in name ra cũng không thấy nó. Muốn thấy lại câu hỏi thì phải tự viết nó vào câu in."
- slots: {"board.layout": "big", "board.title": "Đáp án câu chào", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "name chỉ giữ Code Ladder", "at": "Không", "c": "ok"}]}
- beats: "Không" → Không
- sound: sfx__ui__ding-success__v1 @ "Câu chào là"

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hỏi xong là câu hỏi biến mất!"
- slots: {"react.pose": "shrug", "react.caption": "Hỏi xong rồi *biến mất*!"}

## Scene 9 — Đoán kiểu nhận được

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu hỏi quan trọng nhất bài này. Chương trình hỏi tuổi, bạn gõ hai chữ số, hai và không. Biến nhận được là số nguyên, hay là chuỗi? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán kiểu nhận được", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Bạn gõ: 20", "at": "bạn gõ hai chữ số", "icon": "pencil", "c": 1}, {"t": "int hay str?", "at": "là số nguyên", "icon": "question", "c": 6}]}
- beats: "bạn gõ hai chữ số" → Bạn gõ: 20; "là số nguyên" → int hay str?

## Scene 10 — Đáp án: chuỗi

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là chuỗi. Dù bạn gõ toàn chữ số, input vẫn đưa lại một đoạn chữ, giống như có dấu nháy bao quanh. Máy không tự đoán xem bạn định nhập số hay nhập chữ. Ai đoán số nguyên là đang đọc bằng mắt người: máy chỉ thấy hai ký tự đứng cạnh nhau."
- slots: {"board.layout": "big", "board.title": "Đáp án: chuỗi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "\"20\"", "s": "input luôn trả về str", "at": "Là chuỗi", "c": "ok"}]}
- beats: "Là chuỗi" → "20"
- sound: sfx__ui__ding-success__v1 @ "Là chuỗi"

## Scene 11 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Toàn chữ số mà vẫn là chữ!"
- slots: {"react.pose": "surprised", "react.caption": "Toàn số mà vẫn là *chữ*!"}

## Scene 12 — Quầy lễ tân

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hãy hình dung một quầy lễ tân. Bạn đọc gì, người trực cũng ghi vào sổ bằng chữ. Tên, số phòng, hay số tuổi đều thành chữ trên giấy. Lệnh input làm việc y hệt người trực đó. Ghi bằng chữ thì muốn tính phải đổi lại thành số."
- slots: {"board.layout": "flow", "board.title": "Quầy lễ tân", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Bạn đọc", "at": "Bạn đọc gì", "icon": "person"}, {"t": "Họ ghi bằng chữ", "at": "ghi vào sổ bằng chữ", "icon": "pencil", "c": 3}, {"t": "input cũng vậy", "at": "Lệnh input làm", "icon": "file"}]}
- beats: "Bạn đọc gì" → Bạn đọc; "ghi vào sổ bằng chữ" → Họ ghi bằng chữ; "Lệnh input làm" → input cũng vậy

## Scene 13 — Cộng một thì sao

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vậy chuyện gì xảy ra khi bạn lấy biến tuổi đó cộng với số một? Ba khả năng: ra số hai mươi mốt, ra chữ hai không một dính liền, hoặc dừng lại báo lỗi. Bấm dừng rồi chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Cộng một thì sao", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Ra 21?", "at": "ra số hai mươi mốt", "icon": "question", "c": 1}, {"t": "Ra \"201\"?", "at": "ra chữ hai không một", "icon": "question", "c": 2}, {"t": "Hay báo lỗi?", "at": "dừng lại báo lỗi", "icon": "question", "c": 3}]}
- beats: "ra số hai mươi mốt" → Ra 21?; "ra chữ hai không một" → Ra "201"?; "dừng lại báo lỗi" → Hay báo lỗi?

## Scene 14 — Đáp án: báo lỗi

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án là báo lỗi Type Error. Bên trái là chuỗi, bên phải là số, mà dấu cộng không nối chuỗi với số. Bạn đã gặp lỗi này ở bài kiểu dữ liệu, giờ nó quay lại. Muốn ra chuỗi dính liền thì cả hai bên phải là chuỗi, mà số một ở đây không có nháy."
- slots: {"board.layout": "chat", "board.title": "Đáp án: báo lỗi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "print(age + 1)", "at": "Đáp án là báo lỗi", "who": "you", "mark": "err"}, {"t": "TypeError: can only concatenate str (not \"int\") to str", "at": "Type Error", "who": "ai", "mark": "err"}]}
- beats: "Đáp án là báo lỗi" → print(age + 1); "Type Error" → TypeError: can only concatenate str (not "int") to str
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 15 — Ép kiểu là gì

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách chữa là ép kiểu, nghĩa là chuyển một giá trị từ kiểu này sang kiểu khác. Ở đây ta cần đổi chuỗi thành số. Đổi xong rồi thì cộng trừ nhân chia mới làm được. Các lệnh đổi kiểu này bạn đã thấy ở bài ba."
- slots: {"board.layout": "flow", "board.title": "Ép kiểu là gì", "board.kicker": "THUẬT NGỮ", "board.items": [{"t": "Chuỗi \"20\"", "at": "ép kiểu", "icon": "chat", "c": 1}, {"t": "Đổi kiểu", "at": "đổi chuỗi thành số", "icon": "repeat"}, {"t": "Số 20", "at": "Đổi xong rồi", "icon": "data", "c": 1}]}
- beats: "ép kiểu" → Chuỗi "20"; "đổi chuỗi thành số" → Đổi kiểu; "Đổi xong rồi" → Số 20

## Scene 16 — int cho số nguyên

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Với số nguyên thì dùng int. Viết age bằng int của age text, trong đó age text là chuỗi vừa nhập. Đuôi chữ text trong tên biến giúp bạn nhớ rằng đó vẫn là chữ. Sau dòng này, age dùng được như mọi con số khác."
- slots: {"board.layout": "chat", "board.title": "int cho số nguyên", "board.kicker": "LỆNH 1", "board.items": [{"t": "age = int(age_text)", "at": "age bằng int", "who": "you"}, {"t": "age là số 20", "at": "chuỗi vừa nhập", "who": "ai", "mark": "ok"}, {"t": "Đuôi _text: còn là chữ", "at": "Đuôi chữ text", "who": "ai"}]}
- beats: "age bằng int" → age = int(age_text); "chuỗi vừa nhập" → age là số 20; "Đuôi chữ text" → Đuôi _text: còn là chữ

## Scene 17 — Chương trình đầu tiên

- type: board
- duration: 18.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghép lại thành chương trình đầu tiên. Hỏi tên. Hỏi tuổi. Đổi tuổi ra số. Cuối cùng in lời chào và tuổi của năm sau. Bạn gõ hai mươi, máy báo năm sau bạn hai mươi mốt. Để in câu trả lời, dùng f-string đã học ở bài chuỗi. Trong ngoặc nhọn bạn viết age cộng một, máy tính xong rồi mới chèn. Còn name thì chỉ việc in lại, không phải đổi kiểu gì."
- slots: {"board.layout": "flow", "board.title": "Chương trình đầu tiên", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "Hỏi tên, hỏi tuổi", "at": "Hỏi tên", "icon": "chat"}, {"t": "Đổi tuổi ra số", "at": "Đổi tuổi ra số", "icon": "repeat"}, {"t": "In: tuổi năm sau", "at": "tuổi của năm sau", "icon": "check", "c": "ok"}, {"t": "{age + 1}", "at": "trong ngoặc nhọn", "icon": "pencil"}]}
- beats: "Hỏi tên" → Hỏi tên, hỏi tuổi; "Đổi tuổi ra số" → Đổi tuổi ra số; "tuổi của năm sau" → In: tuổi năm sau; "trong ngoặc nhọn" → {age + 1}

## Scene 18 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình biết chào đúng tên!"
- slots: {"react.pose": "cheer", "react.caption": "Biết chào đúng *tên* luôn!"}

## Scene 19 — Gộp một dòng

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có thể rút hai dòng thành một. Đặt int bọc bên ngoài input. Máy làm từ trong ra ngoài: hỏi trước, nhận chuỗi, rồi đổi sang số. Biến age nhận luôn con số, khỏi cần biến trung gian. Chọn cách nào đọc dễ hơn với bạn."
- slots: {"board.layout": "rows", "board.title": "Gộp một dòng", "board.kicker": "VIẾT GỌN", "board.items": [{"t": "int(input(...))", "at": "Đặt int bọc", "icon": "repeat"}, {"t": "Trong: hỏi, nhận chuỗi", "at": "từ trong ra ngoài", "icon": "chat", "c": 3}, {"t": "Ngoài: đổi ra số", "at": "đổi sang số", "icon": "data", "c": 1}]}
- beats: "Đặt int bọc" → int(input(...)); "từ trong ra ngoài" → Trong: hỏi, nhận chuỗi; "đổi sang số" → Ngoài: đổi ra số

## Scene 20 — Số có phần lẻ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giá tiền hay điểm số thường có phần lẻ. Lúc đó dùng float thay cho int. Bạn gõ mười hai chấm năm, float đổi ra đúng số mười hai chấm năm, giữ nguyên phần sau dấu chấm. Người dùng gõ dấu chấm, không gõ dấu phẩy."
- slots: {"board.layout": "flow", "board.title": "Số có phần lẻ", "board.kicker": "LỆNH 2", "board.items": [{"t": "Giá, điểm số", "at": "Giá tiền hay điểm số", "icon": "money"}, {"t": "Dùng float", "at": "dùng float", "icon": "repeat"}, {"t": "\"12.5\" → 12.5", "at": "đổi ra đúng số", "icon": "check", "c": "ok"}]}
- beats: "Giá tiền hay điểm số" → Giá, điểm số; "dùng float" → Dùng float; "đổi ra đúng số" → "12.5" → 12.5

## Scene 21 — Chọn int hay float

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn chọn giúp. Câu thứ nhất hỏi số lượng món hàng. Câu thứ hai hỏi đơn giá, có thể là mười hai chấm năm. Câu nào dùng int, câu nào dùng float? Bấm dừng rồi chọn cả hai."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Chọn int hay float", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Số lượng", "at": "số lượng món hàng", "icon": "data", "c": 1}, {"t": "Đơn giá", "at": "hỏi đơn giá", "icon": "money", "c": 2}, {"t": "int hay float?", "at": "Câu nào dùng int", "icon": "question", "c": 6}]}
- beats: "số lượng món hàng" → Số lượng; "hỏi đơn giá" → Đơn giá; "Câu nào dùng int" → int hay float?

## Scene 22 — Đáp án chọn kiểu

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số lượng đếm theo cái, nên dùng int. Đơn giá có thể lẻ, nên dùng float. Gõ số lượng ba và đơn giá mười hai chấm năm, chương trình in tổng ba mươi bảy chấm năm. Chọn kiểu là chọn theo ý nghĩa của con số."
- slots: {"board.layout": "versus", "board.title": "Đáp án chọn kiểu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "int", "at": "nên dùng int", "icon": "data", "c": 1, "l": ["Số lượng: 3", "đếm theo cái"]}, {"t": "float", "at": "nên dùng float", "icon": "money", "c": 2, "l": ["Đơn giá: 12.5", "có phần lẻ"]}], "board.verdict": "Tổng: 37.5", "board.verdict_at": "ba mươi bảy chấm năm"}
- beats: "nên dùng int" → int; "nên dùng float" → float
- sound: sfx__ui__ding-success__v1 @ "ba mươi bảy chấm năm"

## Scene 23 — Gõ lẻ vào int

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ thử phá. Chương trình dùng int cho giá, mà người dùng lại gõ mười hai chấm năm. Máy cắt còn mười hai, làm tròn lên mười ba, hay dừng lại? Bấm dừng và đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Gõ lẻ vào int", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "int(input(\"Giá: \"))", "at": "dùng int cho giá", "icon": "search", "c": 6}, {"t": "12? 13?", "at": "Máy cắt còn", "icon": "question", "c": 1}, {"t": "Hay dừng lại?", "at": "hay dừng lại", "icon": "question", "c": 2}]}
- beats: "dùng int cho giá" → int(input("Giá: ")); "Máy cắt còn" → 12? 13?; "hay dừng lại" → Hay dừng lại?

## Scene 24 — Đáp án: Value Error

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy dừng và báo Value Error, nghĩa là giá trị không hợp lệ. Thứ bạn gõ là chuỗi có dấu chấm, int không đọc ra số nguyên từ đó được. Nó không tự cắt giùm bạn. Muốn ra mười hai thì bạn phải tự yêu cầu, bằng cách đổi qua float trước."
- slots: {"board.layout": "chat", "board.title": "Đáp án: Value Error", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Gõ 12.5 khi code chờ int", "at": "Máy dừng", "who": "you", "mark": "err"}, {"t": "ValueError: invalid literal for int() with base 10: '12.5'", "at": "báo Value Error", "who": "ai", "mark": "err"}]}
- beats: "Máy dừng" → Gõ 12.5 khi code chờ int; "báo Value Error" → ValueError: invalid literal for int() with base 10: '12.5'
- sound: sfx__ui__error-buzz__v1 @ "Value Error"

## Scene 25 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu chấm đủ làm máy dừng!"
- slots: {"react.pose": "oops", "react.caption": "Một dấu *chấm*, máy dừng!"}

## Scene 26 — Sửa theo ý muốn

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sửa thế nào tuỳ bạn cần gì. Muốn giữ phần lẻ thì dùng float. Muốn bỏ phần lẻ thì đổi qua float trước rồi mới int, mười hai chấm năm sẽ thành mười hai. Bỏ phần lẻ là mất luôn, không lấy lại được."
- slots: {"board.layout": "versus", "board.title": "Sửa theo ý muốn", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "Giữ phần lẻ", "at": "Muốn giữ phần lẻ", "icon": "data", "c": "ok", "l": ["float(...)", "ra 12.5"]}, {"t": "Bỏ phần lẻ", "at": "Muốn bỏ phần lẻ", "icon": "data", "c": 2, "l": ["int(float(...))", "ra 12"]}]}
- beats: "Muốn giữ phần lẻ" → Giữ phần lẻ; "Muốn bỏ phần lẻ" → Bỏ phần lẻ

## Scene 27 — Gõ chữ vào số

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trường hợp nữa. Chương trình hỏi tuổi và chờ số, người dùng lại gõ hai mươi bằng chữ tiếng Việt. Lệnh int có hiểu không? Nếu không thì tên lỗi là gì? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Gõ chữ vào số", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Gõ: hai mươi", "at": "gõ hai mươi bằng chữ", "icon": "pencil", "c": 1}, {"t": "int có hiểu không?", "at": "có hiểu không", "icon": "question", "c": 1}, {"t": "Tên lỗi là gì?", "at": "tên lỗi là gì", "icon": "question", "c": 2}]}
- beats: "gõ hai mươi bằng chữ" → Gõ: hai mươi; "có hiểu không" → int có hiểu không?; "tên lỗi là gì" → Tên lỗi là gì?

## Scene 28 — Đáp án chữ Việt

- type: board
- duration: 14.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Int không hiểu chữ tiếng Việt, và báo Value Error. Lỗi này chỉ lộ lúc chạy, vì phải chờ người dùng gõ xong máy mới biết nội dung. Bài mười sáu sẽ dạy cách hỏi lại khi gõ sai. Trong thông báo, máy in lại đúng chữ bạn đã gõ, nhìn vào đó là biết đầu vào sai."
- slots: {"board.layout": "flow", "board.title": "Đáp án chữ Việt", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "ValueError", "at": "báo Value Error", "icon": "warning", "c": "err"}, {"t": "Lộ lúc chạy", "at": "chỉ lộ lúc chạy", "icon": "clock", "c": "warn"}, {"t": "Bài 016: hỏi lại", "at": "Bài mười sáu", "icon": "repeat"}]}
- beats: "báo Value Error" → ValueError; "chỉ lộ lúc chạy" → Lộ lúc chạy; "Bài mười sáu" → Bài 016: hỏi lại
- sound: sfx__ui__ding-success__v1 @ "chỉ lộ lúc chạy"

## Scene 29 — Hai lỗi, hai lý do

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gom lại hai lỗi vừa gặp. Type Error xảy ra khi bạn quên đổi kiểu rồi đem chữ đi cộng với số. Value Error xảy ra khi bạn đã đổi, nhưng thứ người dùng gõ không ra được số. Đọc đúng tên lỗi là biết sửa ở đâu."
- slots: {"board.layout": "versus", "board.title": "Hai lỗi, hai lý do", "board.kicker": "PHÂN BIỆT", "board.items": [{"t": "TypeError", "at": "Type Error xảy ra", "icon": "warning", "c": 5, "l": ["Quên đổi kiểu", "chữ + số"]}, {"t": "ValueError", "at": "Value Error xảy ra", "icon": "warning", "c": 3, "l": ["Đã đổi kiểu", "nội dung không ra số"]}]}
- beats: "Type Error xảy ra" → TypeError; "Value Error xảy ra" → ValueError

## Scene 30 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai lỗi, mỗi cái một kiểu!"
- slots: {"react.pose": "thinking", "react.caption": "Hai lỗi, *hai* nguyên nhân!"}

## Scene 31 — Lời chào riêng

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn viết. Hỏi tên người dùng, rồi in Chào, tên, dấu chấm than. Bạn cần mấy dòng, và có cần đổi kiểu cho biến tên không? Viết ra, chạy thử, rồi bấm xem tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Lời chào riêng", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Hỏi tên", "at": "Hỏi tên người dùng", "icon": "chat", "c": 1}, {"t": "In lời chào", "at": "rồi in Chào", "icon": "file", "c": 2}, {"t": "Có cần đổi kiểu?", "at": "có cần đổi kiểu", "icon": "question", "c": 6}]}
- beats: "Hỏi tên người dùng" → Hỏi tên; "rồi in Chào" → In lời chào; "có cần đổi kiểu" → Có cần đổi kiểu?

## Scene 32 — Đáp án lời chào

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai dòng là đủ: một dòng input để lấy tên, một dòng print với f-string. Không cần đổi kiểu, vì tên vốn là chữ. Chỉ đổi khi bạn định tính toán với thứ vừa nhập. Nếu lỡ bọc int cho tên, gõ Code Ladder vào là chương trình báo Value Error ngay."
- slots: {"board.layout": "flow", "board.title": "Đáp án lời chào", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Dòng input", "at": "một dòng input", "icon": "chat", "c": 1}, {"t": "print f-string", "at": "một dòng print", "icon": "file", "c": 2}, {"t": "Giữ nguyên chữ", "at": "Không cần đổi kiểu", "icon": "check", "c": "ok"}]}
- beats: "một dòng input" → Dòng input; "một dòng print" → print f-string; "Không cần đổi kiểu" → Giữ nguyên chữ
- sound: sfx__ui__ding-success__v1 @ "Không cần đổi kiểu"

## Scene 33 — Tổng và tích

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài khó hơn một chút. Hỏi hai số nguyên, người dùng gõ bốn rồi năm. Chương trình phải in tổng là chín và tích là hai mươi. Bạn đổi kiểu ở đâu, và đổi mấy lần? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tổng và tích", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Gõ 4 rồi 5", "at": "gõ bốn rồi năm", "icon": "pencil", "c": 1}, {"t": "Tổng 9, tích 20", "at": "in tổng là chín", "icon": "target"}, {"t": "Đổi mấy lần?", "at": "đổi mấy lần", "icon": "question", "c": 6}]}
- beats: "gõ bốn rồi năm" → Gõ 4 rồi 5; "in tổng là chín" → Tổng 9, tích 20; "đổi mấy lần" → Đổi mấy lần?

## Scene 34 — Đáp án tổng và tích

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi hai lần, mỗi câu trả lời một lần, ngay lúc nhập. Sau đó hai biến là số thật, bạn cộng và nhân thoải mái, không phải đổi lại ở dòng in nữa. Nhân hai số ra tích hai mươi, cộng ra tổng chín."
- slots: {"board.layout": "flow", "board.title": "Đáp án tổng và tích", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "int ở câu 1", "at": "Đổi hai lần", "icon": "repeat", "c": 1}, {"t": "int ở câu 2", "at": "mỗi câu trả lời", "icon": "repeat", "c": 2}, {"t": "Sau đó tính luôn", "at": "cộng và nhân", "icon": "check", "c": "ok"}]}
- beats: "Đổi hai lần" → int ở câu 1; "mỗi câu trả lời" → int ở câu 2; "cộng và nhân" → Sau đó tính luôn
- sound: sfx__ui__ding-success__v1 @ "không phải đổi lại"

## Scene 35 — Quên đổi thì sao

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu bẫy. Bạn quên int ở cả hai câu, rồi in biến thứ nhất cộng biến thứ hai. Người dùng gõ bốn và năm. Máy báo lỗi, hay in ra thứ gì? Nhớ dấu cộng làm gì với chuỗi. Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Quên đổi thì sao", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "a = \"4\", b = \"5\"", "at": "quên int ở cả hai", "icon": "chat", "c": 1}, {"t": "a + b ra gì?", "at": "cộng biến thứ hai", "icon": "question", "c": 6}, {"t": "Có lỗi không?", "at": "Máy báo lỗi", "icon": "question", "c": 1}]}
- beats: "quên int ở cả hai" → a = "4", b = "5"; "cộng biến thứ hai" → a + b ra gì?; "Máy báo lỗi" → Có lỗi không?

## Scene 36 — Đáp án quên đổi

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không lỗi, máy in bốn mươi lăm. Cả hai đều là chuỗi nên dấu cộng nối chúng lại thành hai chữ số đứng cạnh nhau. Đây là lỗi nguy hiểm, vì chương trình vẫn chạy mà ra sai. Vì vậy hãy tự kiểm kết quả, đừng chỉ nhìn xem có lỗi không."
- slots: {"board.layout": "big", "board.title": "Đáp án quên đổi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "45", "s": "chuỗi \"4\" nối chuỗi \"5\"", "at": "máy in bốn mươi lăm", "c": "warn"}]}
- beats: "máy in bốn mươi lăm" → 45
- sound: sfx__ui__error-buzz__v1 @ "Không lỗi"

## Scene 37 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sai mà máy không thèm kêu!"
- slots: {"react.pose": "surprised", "react.caption": "Sai mà máy *im re*!"}

## Scene 38 — Số chẵn qua float

- type: board
- duration: 14.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm một câu. Người dùng gõ đúng hai chữ số, hai và không, không có dấu chấm. Nhưng chương trình lại đổi bằng float, rồi in ra. Màn hình hiện hai mươi, hay hiện thứ gì khác? Bấm dừng và đoán."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Số chẵn qua float", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Bạn gõ: 20", "at": "gõ đúng hai chữ số", "icon": "pencil", "c": 1}, {"t": "Đổi bằng float", "at": "đổi bằng float", "icon": "repeat"}, {"t": "In ra gì?", "at": "Màn hình hiện", "icon": "question", "c": 6}]}
- beats: "gõ đúng hai chữ số" → Bạn gõ: 20; "đổi bằng float" → Đổi bằng float; "Màn hình hiện" → In ra gì?

## Scene 39 — Đáp án qua float

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in hai mươi chấm không. Float luôn cho ra số thập phân, nên kể cả số tròn cũng mang đuôi chấm không. Giá trị vẫn là hai mươi, chỉ khác kiểu và cách viết. Ai đoán hai mươi là quên rằng lệnh đổi quyết định kiểu, không phải thứ người dùng gõ."
- slots: {"board.layout": "big", "board.title": "Đáp án qua float", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "20.0", "s": "float cho ra số thập phân", "at": "hai mươi chấm không", "c": "ok"}]}
- beats: "hai mươi chấm không" → 20.0
- sound: sfx__ui__ding-success__v1 @ "hai mươi chấm không"

## Scene 40 — Điểm cộng thêm

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm một bài có số lẻ. Hỏi điểm bằng float, rồi cộng thêm không chấm năm. Người dùng gõ bảy chấm năm, chương trình in điểm sau cộng là tám chấm không. Kết quả có đuôi chấm không vì vẫn là số thập phân."
- slots: {"board.layout": "flow", "board.title": "Điểm cộng thêm", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "float(input(...))", "at": "Hỏi điểm bằng float", "icon": "repeat"}, {"t": "Cộng 0.5", "at": "cộng thêm", "icon": "data", "c": 1}, {"t": "7.5 thành 8.0", "at": "tám chấm không", "icon": "check", "c": "ok"}]}
- beats: "Hỏi điểm bằng float" → float(input(...)); "cộng thêm" → Cộng 0.5; "tám chấm không" → 7.5 thành 8.0

## Scene 41 — Hoá đơn hai câu hỏi

- type: board
- duration: 16.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối để tự viết. Hỏi số lượng, hỏi đơn giá, rồi in dòng Tổng. Bạn chọn lệnh đổi nào cho từng câu, và phép tính đặt ở đâu trong dòng in? Người dùng gõ ba và mười hai chấm năm. Bấm dừng, viết thử."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Hoá đơn hai câu hỏi", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Hỏi số lượng: 3", "at": "Hỏi số lượng", "icon": "data", "c": 1}, {"t": "Hỏi đơn giá: 12.5", "at": "hỏi đơn giá", "icon": "money", "c": 2}, {"t": "Tính ở đâu?", "at": "phép tính đặt ở đâu", "icon": "question", "c": 6}]}
- beats: "Hỏi số lượng" → Hỏi số lượng: 3; "hỏi đơn giá" → Hỏi đơn giá: 12.5; "phép tính đặt ở đâu" → Tính ở đâu?

## Scene 42 — Đáp án hoá đơn

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số lượng bọc int, đơn giá bọc float, ngay quanh lệnh input. Dòng in dùng f-string, đặt phép nhân trong ngoặc nhọn. Máy hiện Tổng ba mươi bảy chấm năm. Thứ tự dòng quan trọng: hỏi xong cả hai câu rồi mới tính được."
- slots: {"board.layout": "flow", "board.title": "Đáp án hoá đơn", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "int quanh input", "at": "Số lượng bọc int", "icon": "repeat", "c": 1}, {"t": "float quanh input", "at": "đơn giá bọc float", "icon": "repeat", "c": 2}, {"t": "Nhân trong { }", "at": "đặt phép nhân", "icon": "key"}, {"t": "Tổng: 37.5", "at": "Máy hiện Tổng", "icon": "check", "c": "ok"}]}
- beats: "Số lượng bọc int" → int quanh input; "đơn giá bọc float" → float quanh input; "đặt phép nhân" → Nhân trong { }; "Máy hiện Tổng" → Tổng: 37.5
- sound: sfx__ui__ding-success__v1 @ "Máy hiện Tổng"

## Scene 43 — Thói quen nên có

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có ba thói quen giúp bạn đỡ lỗi. Đổi kiểu ngay lúc nhập. Đặt tên có đuôi text nếu biến còn là chữ. Và viết lời nhắc rõ ràng, để người dùng biết phải gõ số hay gõ chữ. Ví dụ lời nhắc ghi rõ nhập tuổi bằng chữ số thì ít người gõ nhầm thành chữ."
- slots: {"board.layout": "rows", "board.title": "Thói quen nên có", "board.kicker": "KỸ NĂNG", "board.items": [{"t": "Đổi ngay lúc nhập", "at": "Đổi kiểu ngay", "icon": "repeat"}, {"t": "Đuôi _text cho chữ", "at": "đuôi text", "icon": "pencil"}, {"t": "Lời nhắc rõ ràng", "at": "lời nhắc rõ ràng", "icon": "chat"}]}
- beats: "Đổi kiểu ngay" → Đổi ngay lúc nhập; "đuôi text" → Đuôi _text cho chữ; "lời nhắc rõ ràng" → Lời nhắc rõ ràng

## Scene 44 — Ôn nhanh

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Input đưa lại kiểu gì? Số có phần lẻ thì đổi bằng lệnh nào? Và quên đổi kiểu rồi cộng với số thì gặp lỗi tên gì? Trả lời thành tiếng rồi nghe tiếp."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "input trả kiểu gì?", "at": "Input đưa lại", "icon": "question", "c": 1}, {"t": "Số lẻ đổi bằng gì?", "at": "Số có phần lẻ", "icon": "question", "c": 2}, {"t": "Quên đổi: lỗi gì?", "at": "quên đổi kiểu rồi cộng", "icon": "question", "c": 3}]}
- beats: "Input đưa lại" → input trả kiểu gì?; "Số có phần lẻ" → Số lẻ đổi bằng gì?; "quên đổi kiểu rồi cộng" → Quên đổi: lỗi gì?

## Scene 45 — Tóm lại

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Input luôn đưa lại chuỗi. Muốn tính thì đổi bằng int hoặc float. Quên đổi thì báo lỗi hoặc nối chữ. Gõ không ra số thì Value Error. Thấy tên lỗi Type Error thì tìm chỗ quên đổi, thấy Value Error thì xem người dùng đã gõ gì."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "input trả chuỗi", "at": "Input luôn", "icon": "chat"}, {"t": "Tính: int, float", "at": "Muốn tính", "icon": "repeat"}, {"t": "Quên đổi: sai", "at": "Quên đổi thì", "icon": "warning"}, {"t": "Không ra số: ValueError", "at": "Gõ không ra số", "icon": "search"}]}
- beats: "Input luôn" → input trả chuỗi; "Muốn tính" → Tính: int, float; "Quên đổi thì" → Quên đổi: sai; "Gõ không ra số" → Không ra số: ValueError

## Scene 46 — Bài tiếp

- type: cta
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình của bạn đã biết nghe. Nhưng nó vẫn làm y một kiểu, dù bạn trả lời gì. Bài tiếp theo, mình dạy nó chọn đường đi theo câu trả lời. Nhớ gõ thử bài tổng và tích trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Rẽ nhánh với if"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__ding-success__v1 | "Câu chào là" |
| 10 | sfx__ui__ding-success__v1 | "Là chuỗi" |
| 14 | sfx__ui__error-buzz__v1 | "Type Error" |
| 22 | sfx__ui__ding-success__v1 | "ba mươi bảy chấm năm" |
| 24 | sfx__ui__error-buzz__v1 | "Value Error" |
| 28 | sfx__ui__ding-success__v1 | "chỉ lộ lúc chạy" |
| 32 | sfx__ui__ding-success__v1 | "Không cần đổi kiểu" |
| 34 | sfx__ui__ding-success__v1 | "không phải đổi lại" |
| 36 | sfx__ui__error-buzz__v1 | "Không lỗi" |
| 39 | sfx__ui__ding-success__v1 | "hai mươi chấm không" |
| 42 | sfx__ui__ding-success__v1 | "Máy hiện Tổng" |
