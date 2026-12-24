---
format: youtube
lesson: tracks/python/core/L0-beginner/008-match-case/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình gọi món có mười lựa chọn, và bạn đang viết dòng elif thứ chín. Mắt hoa, tay mỏi. Python có cách viết nào gọn hơn không?"
- slots: {"hook.text": "Chín lần elif?"}

## Scene 2 — Hứa

- type: title
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được câu lệnh chọn nhánh bằng match, có nhánh mặc định, gộp nhiều giá trị, thêm điều kiện phụ, và tránh được ba lỗi người mới hay gặp. Bạn cần nhớ câu lệnh if ở bài trước."
- slots: {"title.kicker": "PYTHON #008", "title.title": "Chọn nhánh gọn hơn", "title.sub": "so khớp → mặc định → điều kiện"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Gọi món bằng match

- type: board
- duration: 19.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem ví dụ trước. Biến choice đang giữ chuỗi số hai. Bạn viết match choice, rồi case chuỗi số một in Phở bò, case chuỗi số hai in Bún chả. Chạy lên, màn hình hiện đúng Bún chả. Làm y việc đó bằng if thì mỗi dòng phải lặp lại tên biến và hai dấu bằng. Mười món là mười lần lặp. Với match, tên biến chỉ viết một lần ở đầu, mỗi case chỉ còn lại giá trị."
- slots: {"board.layout": "flow", "board.title": "Gọi món bằng match", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "choice = \"2\"", "at": "đang giữ chuỗi số hai", "icon": "data", "c": 6}, {"t": "Ra: Bún chả", "at": "đúng Bún chả", "icon": "check", "c": "ok"}, {"t": "if: lặp tên biến", "at": "phải lặp lại tên biến", "icon": "repeat", "c": "warn"}, {"t": "match: viết 1 lần", "at": "chỉ viết một lần", "icon": "pencil"}]}
- beats: "đang giữ chuỗi số hai" → choice = "2"; "đúng Bún chả" → Ra: Bún chả; "phải lặp lại tên biến" → if: lặp tên biến; "chỉ viết một lần" → match: viết 1 lần

## Scene 5 — Cấu trúc match

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chữ match đi trước giá trị cần xét, cuối dòng là dấu hai chấm. Bên dưới thụt vào bốn dấu cách là các case, mỗi case cũng có hai chấm. Lệnh của case thụt thêm bốn dấu nữa. Không có case nào đứng một mình ngoài match được."
- slots: {"board.layout": "flow", "board.title": "Cấu trúc match", "board.kicker": "CẤU TRÚC", "board.items": [{"t": "match giá trị:", "at": "giá trị cần xét", "icon": "search"}, {"t": "case mẫu:", "at": "các case", "icon": "file"}, {"t": "Lệnh thụt thêm", "at": "thụt thêm bốn", "icon": "key"}]}
- beats: "giá trị cần xét" → match giá trị:; "các case" → case mẫu:; "thụt thêm bốn" → Lệnh thụt thêm

## Scene 6 — Đoán có cần break

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn nào từng học ngôn ngữ khác sẽ quen viết lệnh break sau mỗi nhánh. Ở đây, chọn món số một, máy có chạy lan xuống cả các món bên dưới không? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán có cần break", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Không viết break", "at": "viết lệnh break", "icon": "file"}, {"t": "Chọn món số 1", "at": "chọn món số một", "icon": "pencil", "c": 1}, {"t": "Có chạy lan không?", "at": "có chạy lan", "icon": "question", "c": 6}]}
- beats: "viết lệnh break" → Không viết break; "chọn món số một" → Chọn món số 1; "có chạy lan" → Có chạy lan không?

## Scene 7 — Đáp án break

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Python chỉ chạy nhánh khớp đầu tiên rồi tự ra khỏi match. Bạn không cần lệnh break nào cả. Chọn món số một thì màn hình chỉ hiện một dòng Phở bò. Ai nghĩ sẽ hiện cả Bún chả là đang mang thói quen chạy lan từ ngôn ngữ khác sang."
- slots: {"board.layout": "big", "board.title": "Đáp án break", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "khớp xong là tự dừng", "at": "Không", "c": "ok"}]}
- beats: "Không" → Không
- sound: sfx__ui__ding-success__v1 @ "tự ra khỏi"

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vậy là khỏi cần viết break nữa!"
- slots: {"react.pose": "cheer", "react.caption": "Khỏi cần *break* luôn!"}

## Scene 9 — Mẫu khớp là gì

- type: board
- duration: 18.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thứ viết sau chữ case gọi là mẫu. Máy so giá trị với từng mẫu từ trên xuống. Khớp mẫu đầu tiên thì chạy khối lệnh của nó rồi thôi. Hãy hình dung máy phân loại thư ở bưu điện. Lá thư chạy qua từng ngăn một, ngăn nào khớp địa chỉ thì thư rơi xuống đó. Rơi rồi thì không đi tiếp tới ngăn khác nữa. Vì vậy thứ tự các ngăn có ý nghĩa."
- slots: {"board.layout": "flow", "board.title": "Mẫu khớp là gì", "board.kicker": "THUẬT NGỮ", "board.items": [{"t": "Mẫu: thứ sau case", "at": "gọi là mẫu", "icon": "file"}, {"t": "So từ trên xuống", "at": "từ trên xuống", "icon": "search"}, {"t": "Như ngăn thư", "at": "máy phân loại thư", "icon": "mail", "c": 1}, {"t": "Rơi là xong", "at": "không đi tiếp", "icon": "check", "c": "ok"}]}
- beats: "gọi là mẫu" → Mẫu: thứ sau case; "từ trên xuống" → So từ trên xuống; "máy phân loại thư" → Như ngăn thư; "không đi tiếp" → Rơi là xong

## Scene 10 — Nháy hay không

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu bẫy. Người dùng gõ số hai, biến choice nhận được từ input. Bạn viết case hai, không có dấu nháy. Máy có vào nhánh đó không? Nhớ input đưa lại kiểu gì, rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Nháy hay không", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "choice = input(...)", "at": "từ input", "icon": "chat", "c": 1}, {"t": "case 2: không nháy", "at": "viết case hai", "icon": "search", "c": 6}, {"t": "Có vào nhánh không?", "at": "Máy có vào", "icon": "question", "c": 1}]}
- beats: "từ input" → choice = input(...); "viết case hai" → case 2: không nháy; "Máy có vào" → Có vào nhánh không?

## Scene 11 — Đáp án nháy

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không vào. input đưa lại chuỗi, còn case hai không nháy là số nguyên, hai thứ khác kiểu nên không bằng nhau. Phải viết case chuỗi số hai, có dấu nháy. Lỗi này không báo gì, chỉ rơi xuống nhánh khác."
- slots: {"board.layout": "versus", "board.title": "Đáp án nháy", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "case 2:", "at": "còn case hai", "icon": "cross", "c": "err", "l": ["Số nguyên", "không khớp chuỗi"]}, {"t": "case \"2\":", "at": "Phải viết case chuỗi", "icon": "check", "c": "ok", "l": ["Chuỗi", "khớp"]}]}
- beats: "còn case hai" → case 2:; "Phải viết case chuỗi" → case "2":
- sound: sfx__ui__ding-success__v1 @ "có dấu nháy"

## Scene 12 — Nhánh mặc định

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn bắt mọi lựa chọn còn lại, thêm case gạch dưới. Dấu gạch dưới là mẫu đại diện, khớp với bất cứ giá trị nào. Nó làm việc như else, nên đặt ở cuối cùng. Đặt nó lên trên case khác thì Python không cho chạy."
- slots: {"board.layout": "flow", "board.title": "Nhánh mặc định", "board.kicker": "MẶC ĐỊNH", "board.items": [{"t": "case _:", "at": "thêm case gạch dưới", "icon": "pencil"}, {"t": "Mẫu đại diện", "at": "mẫu đại diện", "icon": "globe"}, {"t": "Đặt cuối cùng", "at": "đặt ở cuối", "icon": "key"}]}
- beats: "thêm case gạch dưới" → case _:; "mẫu đại diện" → Mẫu đại diện; "đặt ở cuối" → Đặt cuối cùng

## Scene 13 — Đoán món số chín

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thực đơn có ba món đánh số một tới ba, và bạn chưa viết nhánh mặc định nào. Khách gõ số chín. Chương trình báo lỗi, tự chọn món cuối, hay im lặng? Bấm dừng và chọn."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán món số chín", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Ba case: \"1\" \"2\" \"3\"", "at": "ba món đánh số", "icon": "file", "c": 1}, {"t": "Gõ \"9\"", "at": "Khách gõ số chín", "icon": "pencil", "c": 1}, {"t": "Chuyện gì xảy ra?", "at": "Chương trình báo lỗi", "icon": "question", "c": 6}]}
- beats: "ba món đánh số" → Ba case: "1" "2" "3"; "Khách gõ số chín" → Gõ "9"; "Chương trình báo lỗi" → Chuyện gì xảy ra?

## Scene 14 — Đáp án món chín

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Im lặng. Không mẫu nào khớp nên không nhánh nào chạy, và cũng không có lỗi. Thêm case gạch dưới thì máy mới in được câu Món không có trong thực đơn. Vì không có lỗi nên khách tưởng máy đơ, mà người viết cũng khó phát hiện."
- slots: {"board.layout": "flow", "board.title": "Đáp án món chín", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Im lặng", "at": "Im lặng", "icon": "eye", "c": "warn"}, {"t": "Không có lỗi", "at": "không có lỗi", "icon": "check"}, {"t": "Thêm case _", "at": "Thêm case gạch dưới", "icon": "shield", "c": "ok"}]}
- beats: "Im lặng" → Im lặng; "không có lỗi" → Không có lỗi; "Thêm case gạch dưới" → Thêm case _
- sound: sfx__ui__ding-success__v1 @ "Im lặng"

## Scene 15 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nhánh cuối đỡ hết mọi thứ!"
- slots: {"react.pose": "happy", "react.caption": "Nhánh cuối *đỡ* hết!"}

## Scene 16 — Đèn giao thông

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bài đèn giao thông. Đỏ thì Dừng lại, vàng thì Đi chậm, xanh thì Đi tiếp, màu khác thì Màu không hợp lệ. Bốn nhánh: ba nhánh chữ và một nhánh gạch dưới. Màu đèn lấy từ input nên mẫu nào cũng có nháy."
- slots: {"board.layout": "rows", "board.title": "Đèn giao thông", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "đỏ: Dừng lại", "at": "Đỏ thì", "icon": "warning", "c": 1}, {"t": "vàng: Đi chậm", "at": "vàng thì", "icon": "clock", "c": 2}, {"t": "xanh: Đi tiếp", "at": "xanh thì", "icon": "check", "c": 3}, {"t": "_: không hợp lệ", "at": "màu khác", "icon": "question", "c": 4}]}
- beats: "Đỏ thì" → đỏ: Dừng lại; "vàng thì" → vàng: Đi chậm; "xanh thì" → xanh: Đi tiếp; "màu khác" → _: không hợp lệ

## Scene 17 — Gõ Đỏ viết hoa

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Người dùng gõ chữ Đỏ, có chữ Đ viết hoa, trong khi case của bạn viết đỏ thường. Máy in Dừng lại, hay in gì khác? Bấm dừng rồi đoán."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Gõ Đỏ viết hoa", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Bạn gõ: Đỏ", "at": "gõ chữ Đỏ", "icon": "pencil", "c": 1}, {"t": "case \"đỏ\":", "at": "case của bạn", "icon": "search", "c": 6}, {"t": "In gì?", "at": "Máy in Dừng lại", "icon": "question", "c": 1}]}
- beats: "gõ chữ Đỏ" → Bạn gõ: Đỏ; "case của bạn" → case "đỏ":; "Máy in Dừng lại" → In gì?

## Scene 18 — Đáp án Đỏ

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In Màu không hợp lệ. Match so khớp đúng từng ký tự, chữ hoa khác chữ thường. Muốn nhận cả hai thì đổi chuỗi về chữ thường trước khi match, hoặc gộp hai mẫu. Nhìn hai chữ trên màn hình gần như giống nhau, nên lỗi này rất khó thấy."
- slots: {"board.layout": "big", "board.title": "Đáp án Đỏ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Nhánh _", "s": "Màu không hợp lệ: Đỏ khác đỏ", "at": "Màu không hợp lệ", "c": "warn"}]}
- beats: "Màu không hợp lệ" → Nhánh _
- sound: sfx__ui__ding-success__v1 @ "đúng từng ký tự"

## Scene 19 — Gộp nhiều giá trị

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi nhiều giá trị làm chung một việc, nối chúng bằng dấu gạch đứng, nghĩa là hoặc. Ví dụ case start gạch đứng begin, gõ từ nào trong hai thì cũng in Bắt đầu. Muốn gộp ba hay bốn cũng được."
- slots: {"board.layout": "flow", "board.title": "Gộp nhiều giá trị", "board.kicker": "DẤU |", "board.items": [{"t": "Dấu |: hoặc", "at": "dấu gạch đứng", "icon": "plug"}, {"t": "\"start\" | \"begin\"", "at": "start gạch đứng begin", "icon": "file"}, {"t": "In Bắt đầu", "at": "cũng in Bắt đầu", "icon": "check", "c": "ok"}]}
- beats: "dấu gạch đứng" → Dấu |: hoặc; "start gạch đứng begin" → "start" | "begin"; "cũng in Bắt đầu" → In Bắt đầu

## Scene 20 — Tháng nào mùa gì

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Hỏi tháng, in mùa. Tháng ba, bốn, năm là Xuân. Tháng mười hai, một, hai là Đông. Bạn viết mỗi tháng một case, hay gộp lại? Viết thử nhánh mùa Đông rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tháng nào mùa gì", "board.kicker": "TỰ LÀM", "board.items": [{"t": "3, 4, 5: Xuân", "at": "Tháng ba", "icon": "globe", "c": 1}, {"t": "12, 1, 2: Đông", "at": "Tháng mười hai", "icon": "globe", "c": 2}, {"t": "Viết nhánh Đông ra sao?", "at": "Viết thử nhánh", "icon": "question", "c": 6}]}
- beats: "Tháng ba" → 3, 4, 5: Xuân; "Tháng mười hai" → 12, 1, 2: Đông; "Viết thử nhánh" → Viết nhánh Đông ra sao?

## Scene 21 — Đáp án mùa Đông

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một case duy nhất: chuỗi mười hai, gạch đứng, chuỗi một, gạch đứng, chuỗi hai. Ba tháng chung một nhánh. Nhớ dấu nháy quanh từng số vì input đưa lại chuỗi. Ba mùa còn lại viết y như vậy. Viết ba case riêng vẫn chạy, nhưng đổi chữ Đông thì phải sửa ba chỗ."
- slots: {"board.layout": "big", "board.title": "Đáp án mùa Đông", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Một case", "s": "\"12\" | \"1\" | \"2\"", "at": "Một case duy nhất", "c": "ok"}]}
- beats: "Một case duy nhất" → Một case
- sound: sfx__ui__ding-success__v1 @ "chung một nhánh"

## Scene 22 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba tháng chỉ cần một dòng!"
- slots: {"react.pose": "cheer", "react.caption": "Ba tháng, *một* dòng!"}

## Scene 23 — Guard: thêm điều kiện

- type: board
- duration: 21s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau mẫu có thể viết thêm chữ if kèm điều kiện. Cái này gọi là guard, nghĩa là người gác. Nhánh chỉ chạy khi mẫu khớp và điều kiện đúng. Sai thì máy thử case kế tiếp. Ví dụ xếp loại. Case s, kèm if s lớn hơn hoặc bằng tám, là Giỏi. Case s, kèm if từ sáu trở lên, là Khá. Còn lại là Cần cố gắng. Chữ s nhận lấy giá trị đang xét. Điểm lấy từ input thì nhớ đổi ra số trước."
- slots: {"board.layout": "flow", "board.title": "Guard: thêm điều kiện", "board.kicker": "GUARD", "board.items": [{"t": "case mẫu if ...", "at": "viết thêm chữ if", "icon": "pencil"}, {"t": "guard: người gác", "at": "gọi là guard", "icon": "shield"}, {"t": ">= 8: Giỏi", "at": "là Giỏi", "icon": "trophy", "c": "ok"}, {"t": ">= 6: Khá", "at": "là Khá", "icon": "data", "c": 1}]}
- beats: "viết thêm chữ if" → case mẫu if ...; "gọi là guard" → guard: người gác; "là Giỏi" → >= 8: Giỏi; "là Khá" → >= 6: Khá

## Scene 24 — Đoán điểm bảy

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đưa điểm bảy vào chương trình xếp loại vừa rồi. Case đầu đòi từ tám, case sau đòi từ sáu. Máy vào case nào, và vì sao case đầu không nhận? Bấm dừng rồi giải thích thành tiếng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán điểm bảy", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "score = 7", "at": "điểm bảy", "icon": "pencil", "c": 1}, {"t": "Vào case nào?", "at": "Máy vào case nào", "icon": "question", "c": 1}, {"t": "Vì sao?", "at": "vì sao case đầu", "icon": "question", "c": 2}]}
- beats: "điểm bảy" → score = 7; "Máy vào case nào" → Vào case nào?; "vì sao case đầu" → Vì sao?

## Scene 25 — Đáp án điểm bảy

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In Khá. Mẫu s ở case đầu khớp, nhưng điều kiện từ tám sai, nên máy bỏ qua và thử case sau. Case sau điều kiện đúng nên chạy, rồi dừng. Ai đoán không in gì là quên rằng guard sai thì máy vẫn đi tiếp xuống dưới."
- slots: {"board.layout": "flow", "board.title": "Đáp án điểm bảy", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Case 1: trượt", "at": "case đầu khớp", "icon": "cross", "c": "err"}, {"t": "Case 2: đúng", "at": "Case sau", "icon": "check", "c": "ok"}, {"t": "In Khá rồi dừng", "at": "rồi dừng", "icon": "file"}]}
- beats: "case đầu khớp" → Case 1: trượt; "Case sau" → Case 2: đúng; "rồi dừng" → In Khá rồi dừng
- sound: sfx__ui__ding-success__v1 @ "Case sau"

## Scene 26 — Cặp giá trị

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Match còn khớp được cả cặp giá trị, gọi là tuple, viết trong ngoặc đơn. Case ngoặc không phẩy không khớp khi cả hai đều bằng không. Bài mười ba sẽ dạy tuple đầy đủ. Hai vị trí được so riêng, theo đúng thứ tự."
- slots: {"board.layout": "flow", "board.title": "Cặp giá trị", "board.kicker": "TUPLE", "board.items": [{"t": "Tuple: cặp giá trị", "at": "gọi là tuple", "icon": "data", "c": 1}, {"t": "case (0, 0):", "at": "Case ngoặc không phẩy không", "icon": "search"}, {"t": "Cả hai bằng 0", "at": "cả hai đều bằng không", "icon": "check", "c": "ok"}]}
- beats: "gọi là tuple" → Tuple: cặp giá trị; "Case ngoặc không phẩy không" → case (0, 0):; "cả hai đều bằng không" → Cả hai bằng 0

## Scene 27 — Biến trong mẫu

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong mẫu, con số thì dùng để so, còn cái tên thì nhận giá trị. Case ngoặc x phẩy không nghĩa là vị trí hai phải bằng không, còn vị trí đầu là gì cũng được và được gán vào x. Tên vừa gán dùng được ngay trong khối lệnh."
- slots: {"board.layout": "versus", "board.title": "Biến trong mẫu", "board.kicker": "NHẬN GIÁ TRỊ", "board.items": [{"t": "Con số", "at": "con số thì", "icon": "scale", "c": 1, "l": ["Dùng để so", "phải bằng đúng"]}, {"t": "Cái tên", "at": "còn cái tên", "icon": "pencil", "c": 2, "l": ["Nhận giá trị", "gán vào tên"]}]}
- beats: "con số thì" → Con số; "còn cái tên" → Cái tên

## Scene 28 — Đoán điểm trên trục

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Các case lần lượt là: không phẩy không, x phẩy không, không phẩy y, và gạch dưới. Đưa vào cặp năm phẩy không. Case nào nhận, và x bằng mấy? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán điểm trên trục", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "(0, 0), (x, 0), (0, y), _", "at": "Các case lần lượt", "icon": "file"}, {"t": "point = (5, 0)", "at": "cặp năm phẩy không", "icon": "target", "c": 1}, {"t": "Case nào? x bằng mấy?", "at": "Case nào nhận", "icon": "question", "c": 6}]}
- beats: "Các case lần lượt" → (0, 0), (x, 0), (0, y), _; "cặp năm phẩy không" → point = (5, 0); "Case nào nhận" → Case nào? x bằng mấy?

## Scene 29 — Đáp án điểm trục

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Case x phẩy không nhận, và x bằng năm. Case đầu trượt vì vị trí đầu là năm, không phải không. Case thứ hai chỉ đòi vị trí sau bằng không, nên khớp. Case cuối gạch dưới không được xét nữa, vì đã có nhánh khớp."
- slots: {"board.layout": "flow", "board.title": "Đáp án điểm trục", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "(x, 0) nhận, x = 5", "at": "x phẩy không nhận", "icon": "check", "c": "ok"}, {"t": "(0, 0) trượt", "at": "Case đầu trượt", "icon": "cross", "c": "err"}, {"t": "Vị trí sau bằng 0", "at": "vị trí sau", "icon": "target"}]}
- beats: "x phẩy không nhận" → (x, 0) nhận, x = 5; "Case đầu trượt" → (0, 0) trượt; "vị trí sau" → Vị trí sau bằng 0
- sound: sfx__ui__ding-success__v1 @ "x bằng năm"

## Scene 30 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cái tên đứng đó là hứng liền!"
- slots: {"react.pose": "shrug", "react.caption": "Tên nào cũng *hứng* được!"}

## Scene 31 — Đoán tên đứng một mình

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi nổi tiếng nhất. Bạn đặt case other lên đầu, sau đó mới tới case chuỗi số một, vì muốn so với biến other. Máy sẽ làm gì? Nghĩ tới chuyện cái tên trong mẫu nhận giá trị."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tên đứng một mình", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "case other: đặt đầu", "at": "đặt case other lên", "icon": "file", "c": 6}, {"t": "case \"1\": đặt sau", "at": "case chuỗi số một", "icon": "file"}, {"t": "Máy làm gì?", "at": "Máy sẽ làm gì", "icon": "question", "c": 1}]}
- beats: "đặt case other lên" → case other: đặt đầu; "case chuỗi số một" → case "1": đặt sau; "Máy sẽ làm gì" → Máy làm gì?

## Scene 32 — Đáp án tên đứng một mình

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Syntax Error ngay, chưa chạy dòng nào. Nó nói cái tên other bắt hết mọi giá trị, nên các mẫu phía sau không tới được. Muốn so chuỗi một thì đặt nó lên trước. Nhánh mặc định thì cứ dùng gạch dưới."
- slots: {"board.layout": "chat", "board.title": "Đáp án tên đứng một mình", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "case other: ở trên", "at": "Máy báo", "who": "you", "mark": "err"}, {"t": "SyntaxError: name capture 'other' makes remaining patterns unreachable", "at": "Nó nói cái tên other", "who": "ai", "mark": "err"}, {"t": "case \"1\": trước, case _: cuối", "at": "đặt nó lên trước", "who": "you", "mark": "ok"}]}
- beats: "Máy báo" → case other: ở trên; "Nó nói cái tên other" → SyntaxError: name capture 'other' makes remaining patterns unreachable; "đặt nó lên trước" → case "1": trước, case _: cuối
- sound: sfx__ui__error-buzz__v1 @ "Syntax Error"

## Scene 33 — Hai lỗi trình bày

- type: board
- duration: 16.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi thứ hai: dòng match quên dấu hai chấm ở cuối. Máy báo Syntax Error, kèm câu expected, nghĩa là đang chờ dấu hai chấm. Thêm vào là xong. Câu báo lỗi nói đúng thứ đang thiếu. Lỗi thứ ba: lệnh trong case đứng ngang hàng với chữ case. Máy báo Indentation Error, đang chờ một khối thụt vào sau case. Thụt lệnh đó vào thêm bốn dấu cách."
- slots: {"board.layout": "chat", "board.title": "Hai lỗi trình bày", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "match choice", "at": "quên dấu hai chấm", "who": "you", "mark": "err"}, {"t": "SyntaxError: expected ':'", "at": "Máy báo Syntax Error", "who": "ai", "mark": "err"}, {"t": "Lệnh không thụt sau case", "at": "đứng ngang hàng", "who": "you", "mark": "err"}, {"t": "IndentationError", "at": "Indentation Error", "who": "ai", "mark": "err"}]}
- beats: "quên dấu hai chấm" → match choice; "Máy báo Syntax Error" → SyntaxError: expected ':'; "đứng ngang hàng" → Lệnh không thụt sau case; "Indentation Error" → IndentationError
- sound: sfx__ui__error-buzz__v1 @ "Syntax Error"

## Scene 34 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba lỗi đều hiện trước khi chạy!"
- slots: {"react.pose": "point", "react.caption": "Lỗi lộ *ngay* từ đầu!"}

## Scene 35 — Phiên bản Python

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Match có từ Python ba chấm mười. Máy của khoá học dùng ba chấm mười bốn nên chạy tốt. Máy cài ba chấm chín trở xuống sẽ báo Syntax Error vì chưa hiểu câu lệnh này. Kiểm phiên bản bằng lệnh đã học ở bài một."
- slots: {"board.layout": "flow", "board.title": "Phiên bản Python", "board.kicker": "LƯU Ý", "board.items": [{"t": "Từ Python 3.10", "at": "ba chấm mười", "icon": "calendar"}, {"t": "Khoá học: 3.14", "at": "ba chấm mười bốn", "icon": "check", "c": "ok"}, {"t": "Bản cũ: lỗi", "at": "ba chấm chín", "icon": "warning", "c": "warn"}]}
- beats: "ba chấm mười" → Từ Python 3.10; "ba chấm mười bốn" → Khoá học: 3.14; "ba chấm chín" → Bản cũ: lỗi

## Scene 36 — Lệnh từ bàn phím

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chương trình nhận lệnh: start hoặc begin thì Bắt đầu, stop hoặc end thì Dừng, help thì Trợ giúp, còn lại là Lệnh lạ. Cần mấy case tất cả? Đếm rồi bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Lệnh từ bàn phím", "board.kicker": "THỬ NGAY", "board.items": [{"t": "\"start\" | \"begin\"", "at": "start hoặc begin", "icon": "gear", "s": "\"stop\" | \"end\""}, {"t": "\"help\"", "at": "help thì", "icon": "question"}, {"t": "Cần mấy case?", "at": "Cần mấy case", "icon": "question", "c": 6}]}
- beats: "start hoặc begin" → "start" | "begin"; "help thì" → "help"; "Cần mấy case" → Cần mấy case?

## Scene 37 — Đáp án số case

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bốn case. Một case gộp start với begin, một case gộp stop với end, một case cho help, và case gạch dưới cho mọi lệnh lạ. Gộp mẫu giúp bớt hẳn hai nhánh. Viết riêng từng chữ thì thành sáu case, hai cặp bị lặp lệnh giống hệt nhau."
- slots: {"board.layout": "big", "board.title": "Đáp án số case", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "4", "s": "hai nhánh gộp, help, và _", "at": "Bốn case", "c": "ok"}]}
- beats: "Bốn case" → 4
- sound: sfx__ui__ding-success__v1 @ "Bốn case"

## Scene 38 — Đoán trùng hai case

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một câu nữa. Bạn viết hai case đều khớp được với số chín: case đầu có guard từ sáu trở lên, case sau có guard từ tám trở lên. Đưa số chín vào, máy in theo case nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trùng hai case", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Đầu: s >= 6", "at": "case đầu có guard", "icon": "shield", "c": 1}, {"t": "Sau: s >= 8", "at": "case sau có guard", "icon": "shield", "c": 2}, {"t": "Số 9 vào case nào?", "at": "Đưa số chín vào", "icon": "question", "c": 6}]}
- beats: "case đầu có guard" → Đầu: s >= 6; "case sau có guard" → Sau: s >= 8; "Đưa số chín vào" → Số 9 vào case nào?

## Scene 39 — Đáp án hai case

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vào case đầu, loại Khá, dù chín điểm đáng được Giỏi. Match dừng ở nhánh khớp đầu tiên, giống chuỗi elif. Vì vậy điều kiện chặt hơn phải viết lên trước. Máy không tự chọn nhánh khít nhất, nó chỉ đọc từ trên xuống."
- slots: {"board.layout": "big", "board.title": "Đáp án hai case", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Case đầu", "s": "chặt hơn phải viết trước", "at": "Vào case đầu", "c": "warn"}]}
- beats: "Vào case đầu" → Case đầu
- sound: sfx__ui__ding-success__v1 @ "chặt hơn"

## Scene 40 — Guard đều trượt

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn bộ xếp loại Giỏi, Khá, Cần cố gắng. Đưa điểm bốn vào. Hai case đầu đều có mẫu khớp, nhưng còn điều kiện đi kèm. Máy in chữ gì, hay không in gì cả? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Guard đều trượt", "board.kicker": "THỬ NGAY", "board.items": [{"t": "score = 4", "at": "Đưa điểm bốn", "icon": "pencil", "c": 1}, {"t": "Hai guard đầu", "at": "Hai case đầu", "icon": "shield"}, {"t": "In gì?", "at": "Máy in chữ gì", "icon": "question", "c": 6}]}
- beats: "Đưa điểm bốn" → score = 4; "Hai case đầu" → Hai guard đầu; "Máy in chữ gì" → In gì?

## Scene 41 — Đáp án điểm bốn

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In Cần cố gắng. Cả hai guard đều sai nên máy đi tiếp xuống case cuối. Vì case cuối là nhánh đại diện khớp mọi giá trị, không điểm nào bị bỏ sót mà không được xếp loại. Bỏ case cuối thì điểm bốn sẽ không được in gì cả."
- slots: {"board.layout": "flow", "board.title": "Đáp án điểm bốn", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Guard 8: sai", "at": "Cả hai guard", "icon": "cross", "c": "err"}, {"t": "Xuống case cuối", "at": "case cuối", "icon": "repeat"}, {"t": "Cần cố gắng", "at": "không điểm nào", "icon": "check", "c": "ok"}]}
- beats: "Cả hai guard" → Guard 8: sai; "case cuối" → Xuống case cuối; "không điểm nào" → Cần cố gắng
- sound: sfx__ui__ding-success__v1 @ "không điểm nào"

## Scene 42 — match hay if

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một giá trị so với nhiều hằng số cụ thể thì chọn match. Điều kiện phức tạp, so nhiều biến, hay khoảng giá trị đơn giản thì if và elif vẫn rõ hơn. Cả hai đều dùng được, chọn cái người đọc hiểu nhanh hơn."
- slots: {"board.layout": "versus", "board.title": "match hay if", "board.kicker": "CHỌN CÔNG CỤ", "board.items": [{"t": "match", "at": "chọn match", "icon": "check", "c": 1, "l": ["Một giá trị", "nhiều hằng số"]}, {"t": "if / elif", "at": "Điều kiện phức tạp", "icon": "gear", "c": 2, "l": ["Nhiều biến", "điều kiện phức tạp"]}]}
- beats: "chọn match" → match; "Điều kiện phức tạp" → if / elif

## Scene 43 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Dấu nào gộp nhiều giá trị vào một case? Nhánh mặc định viết thế nào? Và vì sao đặt tên đứng một mình lên đầu lại bị lỗi? Trả lời thành tiếng nhé."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Dấu nào gộp mẫu?", "at": "Dấu nào gộp", "icon": "question", "c": 1}, {"t": "Mặc định viết sao?", "at": "Nhánh mặc định", "icon": "question", "c": 2}, {"t": "Vì sao tên đầu bị lỗi?", "at": "vì sao đặt tên", "icon": "question", "c": 3}]}
- beats: "Dấu nào gộp" → Dấu nào gộp mẫu?; "Nhánh mặc định" → Mặc định viết sao?; "vì sao đặt tên" → Vì sao tên đầu bị lỗi?

## Scene 44 — Tóm lại

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Match chạy nhánh khớp đầu tiên rồi dừng. Gạch dưới là mặc định. Gạch đứng để gộp. Guard thêm điều kiện. Và tên đứng một mình thì nhận mọi giá trị. Số đọc từ bàn phím thì viết mẫu có nháy."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "Khớp đầu tiên rồi dừng", "at": "nhánh khớp đầu tiên", "icon": "check"}, {"t": "_ mặc định, | gộp", "at": "Gạch dưới là", "icon": "plug"}, {"t": "Guard: thêm điều kiện", "at": "Guard thêm", "icon": "shield"}, {"t": "Tên nhận mọi giá trị", "at": "tên đứng một mình", "icon": "warning"}]}
- beats: "nhánh khớp đầu tiên" → Khớp đầu tiên rồi dừng; "Gạch dưới là" → _ mặc định, | gộp; "Guard thêm" → Guard: thêm điều kiện; "tên đứng một mình" → Tên nhận mọi giá trị

## Scene 45 — Bài tiếp

- type: cta
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình của bạn đã chọn được đường, nhưng mỗi việc vẫn chỉ làm một lần. Bài tiếp theo, mình cho máy lặp lại công việc bằng vòng lặp. Nhớ viết thử bài mùa trong năm trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Vòng lặp"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__ding-success__v1 | "tự ra khỏi" |
| 11 | sfx__ui__ding-success__v1 | "có dấu nháy" |
| 14 | sfx__ui__ding-success__v1 | "Im lặng" |
| 18 | sfx__ui__ding-success__v1 | "đúng từng ký tự" |
| 21 | sfx__ui__ding-success__v1 | "chung một nhánh" |
| 25 | sfx__ui__ding-success__v1 | "Case sau" |
| 29 | sfx__ui__ding-success__v1 | "x bằng năm" |
| 32 | sfx__ui__error-buzz__v1 | "Syntax Error" |
| 33 | sfx__ui__error-buzz__v1 | "Syntax Error" |
| 37 | sfx__ui__ding-success__v1 | "Bốn case" |
| 39 | sfx__ui__ding-success__v1 | "chặt hơn" |
| 41 | sfx__ui__ding-success__v1 | "không điểm nào" |
