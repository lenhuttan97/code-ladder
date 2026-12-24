---
format: youtube
lesson: tracks/python/core/L1-junior/012-functions/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng một công thức tính tiền, bạn chép ra ba chỗ trong chương trình. Mai giá đổi, bạn có chắc mình sửa đủ cả ba không?"
- slots: {"hook.text": "Chép ba chỗ, sửa mấy chỗ?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được hàm có tham số, phân biệt return với print, dùng giá trị mặc định và truyền theo tên, và gỡ được bốn lỗi hay gặp nhất. Bạn cần nhớ list và vòng for ở các bài trước."
- slots: {"title.kicker": "PYTHON #012", "title.title": "Viết một lần, gọi nhiều lần", "title.sub": "def và gọi → return → mặc định → bốn lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Vì sao cần hàm

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giả sử ba chỗ cùng tính tiền vé. Chép code ra ba lần thì mỗi lần đổi công thức phải sửa đủ ba nơi, quên một nơi là tính sai. Hàm giải việc đó: đặt tên cho đoạn code, viết một lần, gọi nhiều lần."
- slots: {"board.layout": "cards", "board.title": "Vì sao cần hàm", "board.kicker": "BÀI TOÁN", "board.items": [{"t": "Chép 3 lần", "s": "sửa đủ 3 nơi", "at": "Chép code ra ba lần", "icon": "file"}, {"t": "Quên một nơi", "s": "tính sai", "at": "quên một nơi", "icon": "warning", "c": "warn"}, {"t": "Dùng hàm", "s": "sửa một nơi", "at": "Hàm giải việc đó", "icon": "check", "c": "ok"}]}
- beats: "Chép code ra ba lần" → Chép 3 lần; "quên một nơi" → Quên một nơi; "Hàm giải việc đó" → Dùng hàm

## Scene 5 — Một hàm nhỏ

- type: code
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là một hàm nhỏ. Dòng def mở đầu: chữ def, tên hàm is even, trong ngoặc là n, rồi dấu hai chấm. Phần thụt lề bên dưới là thân hàm, ở đây trả về kết quả phép so n chia hai dư không. Hai dòng cuối là lời gọi hàm."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/you_do_1_even.py", "code.highlight": "1-2,5-6", "code.lang": "python", "code.output": "True\nFalse"}

## Scene 6 — Đoán lúc chạy thân hàm

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu hỏi đầu tiên. Khi Python đọc tới dòng def, nó có chạy luôn phần thân bên dưới không? Hay còn chờ điều gì khác? Nghĩ về hai dòng cuối của file rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lúc chạy thân hàm", "board.kicker": "ĐOÁN TRƯỚC", "board.items": [{"t": "Gặp dòng def", "at": "tới dòng def", "icon": "file", "c": 1}, {"t": "Thân chạy ngay?", "at": "có chạy luôn", "icon": "question", "c": 6}, {"t": "Hay chờ gì?", "at": "còn chờ điều gì", "icon": "question", "c": 1}]}
- beats: "tới dòng def" → Gặp dòng def; "có chạy luôn" → Thân chạy ngay?; "còn chờ điều gì" → Hay chờ gì?

## Scene 7 — Từ def tới lời gọi

- type: diagram
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python chưa chạy thân hàm. Dòng def chỉ ghi nhớ cái tên và phần thân. Tới khi gặp lời gọi, tức là tên hàm kèm cặp ngoặc tròn, máy mới nhảy vào thân, chạy xong rồi quay về đúng chỗ đã gọi."
- slots: {"diagram.nodes": [{"id": "n0", "label": "def: ghi nhớ tên"}, {"id": "n1", "label": "gặp lời gọi ( )"}, {"id": "n2", "label": "chạy thân hàm"}, {"id": "n3", "label": "quay về chỗ gọi"}], "diagram.edges": [["n0", "n1"], ["n1", "n2"], ["n2", "n3"]]}

## Scene 8 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Định nghĩa thôi thì chưa chạy gì cả!"
- slots: {"react.pose": "point", "react.caption": "def thôi thì *chưa chạy*!"}

## Scene 9 — Tham số và đối số

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tên đặt trong ngoặc ở dòng def gọi là tham số. Giá trị thật bạn đưa vào lúc gọi là đối số. Với hàm area có width và height, gọi area ba phẩy năm thì width bằng ba, height bằng năm, gán theo đúng thứ tự."
- slots: {"board.layout": "versus", "board.title": "Tham số và đối số", "board.kicker": "HAI TÊN GỌI", "board.items": [{"t": "Tham số", "at": "gọi là tham số", "icon": "pencil", "c": 1, "l": ["width, height", "ở dòng def"]}, {"t": "Đối số", "at": "là đối số", "icon": "data", "c": 2, "l": ["3, 5", "lúc gọi"]}], "board.verdict": "Gán theo đúng thứ tự", "board.verdict_at": "theo đúng thứ tự"}
- beats: "gọi là tham số" → Tham số; "là đối số" → Đối số

## Scene 10 — Đoán đổi thứ tự

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn hàm area đó, nhưng giờ bạn gọi area năm phẩy ba. Lúc này width nhận số mấy, height nhận số mấy? Đừng nhìn con số to nhỏ, hãy nhìn vị trí. Bấm dừng và trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đổi thứ tự", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "area(width, height)", "at": "hàm area đó", "icon": "file", "c": 1}, {"t": "Gọi area(5, 3)", "at": "area năm phẩy ba", "icon": "repeat"}, {"t": "width = ? height = ?", "at": "width nhận số mấy", "icon": "question", "c": 6}]}
- beats: "hàm area đó" → area(width, height); "area năm phẩy ba" → Gọi area(5, 3); "width nhận số mấy" → width = ? height = ?

## Scene 11 — Đáp án thứ tự

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "width nhận năm, height nhận ba. Python ghép theo vị trí: đối số đầu vào tham số đầu, đối số sau vào tham số sau. Nó không đoán ý bạn qua độ lớn của con số. Đổi chỗ hai đối số là đổi luôn giá trị của hai tham số."
- slots: {"board.layout": "flow", "board.title": "Đáp án thứ tự", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "width = 5", "at": "width nhận năm", "icon": "data", "c": 1}, {"t": "height = 3", "at": "height nhận ba", "icon": "data", "c": 2}, {"t": "Ghép theo vị trí", "at": "ghép theo vị trí", "icon": "check", "c": "ok"}]}
- beats: "width nhận năm" → width = 5; "height nhận ba" → height = 3; "ghép theo vị trí" → Ghép theo vị trí
- sound: sfx__ui__ding-success__v1 @ "ghép theo vị trí"

## Scene 12 — return làm gì

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "return làm hai việc cùng lúc. Nó kết thúc hàm ngay tại đó, và đưa giá trị về đúng chỗ đã gọi. Nhờ vậy kết quả dùng tiếp được: gán vào biến, cộng với số khác, hay đưa vào câu lệnh if."
- slots: {"board.layout": "flow", "board.title": "return làm gì", "board.kicker": "TRẢ KẾT QUẢ", "board.items": [{"t": "Kết thúc hàm", "at": "kết thúc hàm ngay", "icon": "cross"}, {"t": "Đưa giá trị về", "at": "đưa giá trị về", "icon": "key", "c": 1}, {"t": "Dùng tiếp được", "at": "dùng tiếp được", "icon": "check", "c": "ok"}]}
- beats: "kết thúc hàm ngay" → Kết thúc hàm; "đưa giá trị về" → Đưa giá trị về; "dùng tiếp được" → Dùng tiếp được

## Scene 13 — Giống máy bán nước

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giống như là máy bán nước. Màn hình máy hiện chữ đã xong thì bạn đọc được, nhưng tay vẫn chưa có chai nào. Chỉ khi chai rơi xuống khay, bạn mới cầm đi dùng được. return chính là cái chai rơi xuống khay."
- slots: {"board.layout": "versus", "board.title": "Giống máy bán nước", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Chữ trên màn hình", "at": "Màn hình máy hiện", "icon": "eye", "c": 1, "l": ["đọc được", "không cầm được"]}, {"t": "Chai xuống khay", "at": "chai rơi xuống khay", "icon": "heart", "c": 2, "l": ["cầm đi", "dùng được"]}]}
- beats: "Màn hình máy hiện" → Chữ trên màn hình; "chai rơi xuống khay" → Chai xuống khay

## Scene 14 — Hàm tính vé

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới ví dụ chính: tính vé xem phim. Hàm ticket price nhận age và base. Dưới sáu tuổi trả về không. Từ sáu mươi tuổi trả về nửa giá gốc, dùng hai gạch chéo để tiền vẫn là số nguyên. Còn lại trả về đủ base."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/ticket_price.py", "code.highlight": "1-6", "code.lang": "python", "code.output": "Bé 4 tuổi: 0"}

## Scene 15 — Đoán vì sao không elif

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Để ý hàm này có hai câu if rời nhau và không dùng elif. Với bé bốn tuổi, liệu máy có chạy tiếp xuống câu if thứ hai hay dòng return cuối không? Vì sao? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao không elif", "board.kicker": "ĐOÁN TRƯỚC", "board.items": [{"t": "age = 4", "at": "bé bốn tuổi", "icon": "person", "c": 1}, {"t": "Có chạy tiếp xuống?", "at": "có chạy tiếp xuống", "icon": "question", "c": 6}, {"t": "Vì sao?", "at": "Vì sao", "icon": "question", "c": 1}]}
- beats: "bé bốn tuổi" → age = 4; "có chạy tiếp xuống" → Có chạy tiếp xuống?; "Vì sao" → Vì sao?

## Scene 16 — Đáp án không elif

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không chạy tiếp. Bé bốn tuổi khớp điều kiện đầu, return không đã thoát khỏi hàm ngay. Vì thế các dòng bên dưới chỉ chạy khi khách từ sáu tuổi trở lên, không cần elif. Người sáu mươi lăm tuổi thì trượt điều kiện đầu rồi mới tới câu thứ hai."
- slots: {"board.layout": "flow", "board.title": "Đáp án không elif", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "4 < 6: đúng", "at": "khớp điều kiện đầu", "icon": "check", "c": "ok"}, {"t": "return 0: thoát", "at": "thoát khỏi hàm ngay", "icon": "cross", "c": "warn"}, {"t": "Không cần elif", "at": "không cần elif", "icon": "key"}]}
- beats: "khớp điều kiện đầu" → 4 < 6: đúng; "thoát khỏi hàm ngay" → return 0: thoát; "không cần elif" → Không cần elif
- sound: sfx__ui__ding-success__v1 @ "không cần elif"

## Scene 17 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gặp return là đi ra luôn!"
- slots: {"react.pose": "cheer", "react.caption": "Gặp return là *đi luôn*!"}

## Scene 18 — Giá trị mặc định

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ở dòng def, base bằng tám mươi nghìn là giá trị mặc định. Người gọi không nói gì về base thì hàm dùng tám mươi nghìn. age không có mặc định, vì mỗi khách một tuổi. base nên có mặc định, vì phần lớn suất chiếu cùng một giá, người gọi khỏi phải ghi lại mỗi lần."
- slots: {"board.layout": "flow", "board.title": "Giá trị mặc định", "board.kicker": "THAM SỐ", "board.items": [{"t": "base=80000", "at": "là giá trị mặc định", "icon": "money", "c": 1}, {"t": "Bỏ qua thì dùng nó", "at": "không nói gì về base", "icon": "check", "c": "ok"}, {"t": "age bắt buộc", "at": "age không có mặc định", "icon": "key"}]}
- beats: "là giá trị mặc định" → base=80000; "không nói gì về base" → Bỏ qua thì dùng nó; "age không có mặc định" → age bắt buộc

## Scene 19 — Đoán thứ tự tham số

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn viết def book, trong ngoặc là room bằng một trăm lẻ một, rồi tới name không có mặc định. Python nhận dòng này, hay từ chối ngay? Bấm dừng và chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thứ tự tham số", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "def book(room=101, name)", "at": "viết def book", "icon": "file", "c": 1}, {"t": "name không có mặc định", "at": "name không có mặc định", "icon": "warning"}, {"t": "Chạy được không?", "at": "Python nhận dòng này", "icon": "question", "c": 6}]}
- beats: "viết def book" → def book(room=101, name); "name không có mặc định" → name không có mặc định; "Python nhận dòng này" → Chạy được không?

## Scene 20 — Mặc định đứng trước

- type: mistake
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python từ chối ngay, báo Syntax Error: tham số không có mặc định lại đứng sau tham số có mặc định. Cách sửa là đưa name lên trước, room xuống sau. Khi đó gọi book chỉ cần đưa tên là đủ."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/012-functions/snippets/broken_book.py", "mistake.error": "SyntaxError: parameter without a default follows parameter with a default", "mistake.code_fix": "video-engine/productions/python/core/012-functions/snippets/fixed_book.py"}
- sound: sfx__ui__error-buzz__v1 @ "Syntax Error"

## Scene 21 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chưa chạy đã bị chặn ngay cửa!"
- slots: {"react.pose": "surprised", "react.caption": "Chưa chạy đã *bị chặn*!"}

## Scene 22 — Đoán vé người lớn

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn. Gọi ticket price sáu mươi lăm, chỉ một đối số. base lúc này là bao nhiêu, và hàm trả về số nào? Đi qua từng câu if một rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vé người lớn", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "ticket_price(65)", "at": "sáu mươi lăm", "icon": "data", "c": 1}, {"t": "base = ?", "at": "base lúc này", "icon": "question", "c": 1}, {"t": "Trả về số nào?", "at": "trả về số nào", "icon": "question", "c": 6}]}
- beats: "sáu mươi lăm" → ticket_price(65); "base lúc này" → base = ?; "trả về số nào" → Trả về số nào?

## Scene 23 — Gọi ba khách

- type: code
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm trả về bốn mươi nghìn. base lấy mặc định tám mươi nghìn, sáu mươi lăm khớp nhánh từ sáu mươi, nên chia đôi. Trên màn hình là ba lời gọi đầu: bé bốn tuổi không đồng, người ba mươi tuổi tám mươi nghìn, người sáu mươi lăm bốn mươi nghìn."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/ticket_price.py", "code.highlight": "9-11", "code.lang": "python", "code.output": "Bé 4 tuổi: 0\nNgười 30 tuổi: 80000\nNgười 65 tuổi: 40000"}

## Scene 24 — Truyền theo tên

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Suất ba D giá một trăm hai mươi nghìn. Bạn viết base bằng một trăm hai mươi nghìn ngay trong lời gọi. Cách này gọi là đối số theo tên. Người đọc hiểu ngay con số đó là gì mà không phải mở lại dòng def."
- slots: {"board.layout": "flow", "board.title": "Truyền theo tên", "board.kicker": "ĐỐI SỐ THEO TÊN", "board.items": [{"t": "base=120000", "at": "viết base bằng", "icon": "money", "c": 1}, {"t": "Đối số theo tên", "at": "đối số theo tên", "icon": "pencil"}, {"t": "Đọc hiểu ngay", "at": "hiểu ngay", "icon": "eye", "c": "ok"}]}
- beats: "viết base bằng" → base=120000; "đối số theo tên" → Đối số theo tên; "hiểu ngay" → Đọc hiểu ngay

## Scene 25 — Đoán vé ba D

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vậy ticket price sáu mươi lăm, base bằng một trăm hai mươi nghìn thì ra bao nhiêu? Nhánh nào chạy, và nhánh đó tính trên giá gốc nào? Tính xong rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vé ba D", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "ticket_price(65, base=120000)", "at": "ticket price sáu mươi lăm", "icon": "data", "c": 1}, {"t": "Ra bao nhiêu?", "at": "ra bao nhiêu", "icon": "question", "c": 6}, {"t": "Nhánh nào chạy?", "at": "Nhánh nào chạy", "icon": "question", "c": 1}]}
- beats: "ticket price sáu mươi lăm" → ticket_price(65, base=120000); "ra bao nhiêu" → Ra bao nhiêu?; "Nhánh nào chạy" → Nhánh nào chạy?

## Scene 26 — Đáp án vé ba D

- type: code
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra sáu mươi nghìn. Vẫn là nhánh từ sáu mươi tuổi, nhưng lần này base là một trăm hai mươi nghìn, nên chia đôi được sáu mươi nghìn. Viết sáu mươi lăm, một trăm hai mươi nghìn cũng ra như vậy, nhưng người đọc phải nhớ số đứng sau là giá gốc."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/ticket_price.py", "code.highlight": "12", "code.lang": "python", "code.output": "Suất 3D, 65 tuổi: 60000"}

## Scene 27 — Cộng tiền cả nhà

- type: code
- duration: 13.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là chỗ return phát huy tác dụng. total cộng thẳng ba lời gọi hàm lại với nhau, vì mỗi lời gọi đã biến thành một con số. Nếu hàm chỉ print thì ba chỗ này đều nhận None, và phép cộng hỏng. Dòng cuối in ra cả nhà trả một trăm hai mươi nghìn đồng."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/ticket_price.py", "code.highlight": "14-15", "code.lang": "python", "code.output": "Cả nhà trả: 120000 đồng"}

## Scene 28 — Chạy cả file

- type: terminal
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy cả file trong terminal bằng lệnh python ticket price. Năm dòng hiện ra theo đúng thứ tự năm lệnh print: ba vé thường, một suất ba D, rồi dòng tổng. Hàm chỉ viết một lần mà được gọi bảy lần trong file này."
- slots: {"terminal.command": "python3 ticket_price.py", "terminal.stdout": "Bé 4 tuổi: 0\nNgười 30 tuổi: 80000\nNgười 65 tuổi: 40000\nSuất 3D, 65 tuổi: 60000\nCả nhà trả: 120000 đồng"}

## Scene 29 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một hàm, gọi tới bảy lần!"
- slots: {"react.pose": "happy", "react.caption": "Viết *một*, gọi *bảy*!"}

## Scene 30 — Đoán hàm clamp

- type: board
- duration: 16.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm clamp giữ một con số trong khoảng từ low đến high, mặc định không và một trăm. Bạn gọi clamp năm mươi phẩy bốn mươi, rồi clamp năm mươi với high bằng bốn mươi. Hai lời gọi có ra giống nhau không? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hàm clamp", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "clamp(value, low=0, high=100)", "at": "Hàm clamp giữ", "icon": "file", "c": 1}, {"t": "clamp(50, 40)", "at": "clamp năm mươi phẩy bốn mươi", "icon": "data", "c": 1}, {"t": "clamp(50, high=40)", "at": "high bằng bốn mươi", "icon": "data", "c": 2}, {"t": "Có giống nhau?", "at": "Hai lời gọi", "icon": "question", "c": 6}]}
- beats: "Hàm clamp giữ" → clamp(value, low=0, high=100); "clamp năm mươi phẩy bốn mươi" → clamp(50, 40); "high bằng bốn mươi" → clamp(50, high=40); "Hai lời gọi" → Có giống nhau?

## Scene 31 — Đáp án clamp

- type: code
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không giống. Lời gọi đầu gán bốn mươi vào tham số thứ hai, tức là low, nên năm mươi vẫn nằm trong khoảng và trả về năm mươi. Lời gọi sau ghi rõ high bằng bốn mươi, năm mươi vượt trần nên trả về bốn mươi. Một chữ high đổi hẳn kết quả."
- slots: {"code.file": "video-engine/productions/python/core/012-functions/snippets/clamp.py", "code.highlight": "9-10", "code.lang": "python", "code.output": "50\n40"}

## Scene 32 — Đoán in ra None

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một câu gài. Hàm show chỉ có một dòng print text, không có return. Bạn viết result bằng show chữ A, rồi print result. Màn hình hiện những gì, mấy dòng? Bấm dừng rồi đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán in ra None", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "def show(text): print(text)", "at": "Hàm show", "icon": "file", "c": 1}, {"t": "result = show(\"A\")", "at": "result bằng show", "icon": "data"}, {"t": "print(result) → ?", "at": "Màn hình hiện", "icon": "question", "c": 6}]}
- beats: "Hàm show" → def show(text): print(text); "result bằng show" → result = show("A"); "Màn hình hiện" → print(result) → ?

## Scene 33 — Đáp án None

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai dòng. Dòng đầu là chữ A, do print bên trong hàm. Dòng sau là None, vì hàm chạy hết mà không gặp return. None là giá trị đặc biệt, có nghĩa là không có gì. Ai đoán chỉ một dòng là quên câu print ở dòng cuối."
- slots: {"board.layout": "chat", "board.title": "Đáp án None", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "A", "at": "Dòng đầu là chữ A", "who": "ai"}, {"t": "None", "at": "Dòng sau là None", "who": "ai", "mark": "err"}, {"t": "None = không có gì", "at": "giá trị đặc biệt", "who": "ai"}]}
- beats: "Dòng đầu là chữ A" → A; "Dòng sau là None" → None; "giá trị đặc biệt" → None = không có gì
- sound: sfx__ui__ding-success__v1 @ "Dòng sau là None"

## Scene 34 — Thiếu return

- type: mistake
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Và đây là lỗi hay gặp nhất. add tax print con số rồi thôi. Màn hình vẫn hiện năm mươi lăm nghìn nên bạn tưởng đúng, nhưng chỗ gọi nhận None, và None cộng một nghìn thì báo Type Error. Sửa bằng cách đổi print thành return."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/012-functions/code/broken_no_return.py", "mistake.error": "TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'", "mistake.code_fix": "video-engine/productions/python/core/012-functions/snippets/fixed_no_return.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 35 — Gọi thiếu gì

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn gọi ticket price với cặp ngoặc rỗng, không đưa gì vào. base có mặc định, còn age thì không. Máy sẽ tự coi tuổi bằng không, hay báo lỗi? Bấm dừng và chọn một."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Gọi thiếu gì", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "ticket_price()", "at": "cặp ngoặc rỗng", "icon": "search", "c": 6}, {"t": "Tự coi tuổi là 0?", "at": "tự coi tuổi", "icon": "question", "c": 1}, {"t": "Hay báo lỗi?", "at": "hay báo lỗi", "icon": "question", "c": 2}]}
- beats: "cặp ngoặc rỗng" → ticket_price(); "tự coi tuổi" → Tự coi tuổi là 0?; "hay báo lỗi" → Hay báo lỗi?

## Scene 36 — Thiếu đối số

- type: mistake
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo lỗi, không tự đoán. Thông báo ghi rõ ticket price thiếu một đối số bắt buộc, và đọc luôn tên nó là age. Cách sửa là đưa tuổi vào, ví dụ ba mươi. Đọc hết dòng lỗi là biết ngay thiếu cái gì."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/012-functions/code/broken_missing_argument.py", "mistake.error": "TypeError: ticket_price() missing 1 required positional argument: 'age'", "mistake.code_fix": "video-engine/productions/python/core/012-functions/snippets/fixed_missing_argument.py"}
- sound: sfx__ui__error-buzz__v1 @ "Máy báo lỗi"

## Scene 37 — Đoán gọi trước

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong file này, dòng gọi double bốn nằm ở trên cùng, còn def double nằm bên dưới. Cả hai đều có trong file. Python có tìm thấy hàm không? Nhớ máy đọc file theo chiều nào rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gọi trước", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "Dòng 1: gọi double(4)", "at": "dòng gọi double", "icon": "file", "c": 1}, {"t": "Bên dưới: def double", "at": "def double nằm", "icon": "pencil", "c": 6}, {"t": "Tìm thấy hàm không?", "at": "có tìm thấy hàm", "icon": "question", "c": 6}]}
- beats: "dòng gọi double" → Dòng 1: gọi double(4); "def double nằm" → Bên dưới: def double; "có tìm thấy hàm" → Tìm thấy hàm không?

## Scene 38 — Gọi trước khi định nghĩa

- type: mistake
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không tìm thấy, máy báo Name Error: tên double chưa được định nghĩa. Python chạy file từ trên xuống, tới dòng đầu thì dòng def chưa chạy tới. Cách sửa: đặt các hàm ở đầu file, lời gọi ở dưới."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/012-functions/code/broken_call_before_def.py", "mistake.error": "NameError: name 'double' is not defined", "mistake.code_fix": "video-engine/productions/python/core/012-functions/snippets/fixed_call_order.py"}
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 39 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chưa đọc tới thì coi như chưa có!"
- slots: {"react.pose": "shrug", "react.caption": "Chưa tới thì *chưa có*!"}

## Scene 40 — Đoán giỏ hàng

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu khó nhất bài. add item có tham số cart mặc định là list rỗng. Gọi lần đầu thêm sữa, lần sau thêm bánh, cả hai lần đều không đưa giỏ vào. Lần thứ hai in ra những gì? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán giỏ hàng", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "def add_item(item, cart=[])", "at": "add item có tham số", "icon": "file", "c": 1}, {"t": "Lần 1: \"sữa\"", "at": "lần đầu thêm sữa", "icon": "data", "c": 1}, {"t": "Lần 2: \"bánh\" → ?", "at": "Lần thứ hai in ra", "icon": "question", "c": 6}]}
- beats: "add item có tham số" → def add_item(item, cart=[]); "lần đầu thêm sữa" → Lần 1: "sữa"; "Lần thứ hai in ra" → Lần 2: "bánh" → ?

## Scene 41 — Giỏ hàng dính nhau

- type: code
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lần thứ hai in ra cả sữa lẫn bánh. Không hề báo lỗi, chỉ cho kết quả sai: giỏ thứ hai có luôn sữa của giỏ thứ nhất, dù lời gọi đó chỉ đưa vào chữ bánh. Chương trình vẫn chạy tới hết, nên không đọc kỹ kết quả thì rất dễ bỏ qua."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/wrong_default_list.py", "code.highlight": "1-3,6-7", "code.lang": "python", "code.output": "['sữa']\n['sữa', 'bánh']"}

## Scene 42 — Một list dùng chung

- type: diagram
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hình dung thế này. Dòng def chạy một lần và tạo một cái list. Lời gọi thứ nhất bỏ sữa vào list đó. Lời gọi thứ hai không tạo list mới, nó bỏ bánh vào đúng list cũ. Vậy nên giỏ cứ đầy dần."
- slots: {"diagram.nodes": [{"id": "n0", "label": "def chạy: tạo 1 list"}, {"id": "n1", "label": "gọi 1: thêm sữa"}, {"id": "n2", "label": "gọi 2: thêm bánh"}, {"id": "n3", "label": "vẫn list đó"}], "diagram.edges": [["n0", "n1"], ["n1", "n2"], ["n2", "n3"]]}

## Scene 43 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai khách mà chung một giỏ!"
- slots: {"react.pose": "surprised", "react.caption": "Hai khách, *một giỏ*!"}

## Scene 44 — Sửa bằng None

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách sửa là để mặc định bằng None. Trong hàm, nếu cart là None thì lúc đó mới tạo một list rỗng mới. Mỗi lời gọi không đưa giỏ vào sẽ có giỏ riêng. Chạy lại, lần một chỉ có sữa, lần hai chỉ có bánh."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/fixed_default_list.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "['sữa']\n['bánh']"}

## Scene 45 — Mặc định nào an toàn

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mặc định là số, chuỗi, hay đúng sai thì không gặp chuyện này, vì những thứ đó không sửa tại chỗ được. Mặc định là list thì dễ dính. Khi cần list, hãy để None rồi tạo list bên trong hàm."
- slots: {"board.layout": "versus", "board.title": "Mặc định nào an toàn", "board.kicker": "QUY TẮC", "board.items": [{"t": "Số, chuỗi, True", "at": "là số, chuỗi", "icon": "check", "c": "ok", "l": ["dùng làm mặc định", "được"]}, {"t": "list", "at": "là list thì dễ dính", "icon": "warning", "c": "warn", "l": ["dùng None", "rồi tạo trong hàm"]}]}
- beats: "là số, chuỗi" → Số, chuỗi, True; "là list thì dễ dính" → list

## Scene 46 — Phí giao hàng

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghép lại bằng một bài cùng làm. Hàm shipping fee nhận weight và express, mặc định không giao nhanh. Phí cơ bản mười lăm nghìn cho hai ký đầu, mỗi ký vượt thêm năm nghìn. Nếu giao nhanh thì nhân đôi tổng phí, rồi return."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/we_do_shipping.py", "code.highlight": "1-7", "code.lang": "python", "code.output": "1 kg: 15000"}

## Scene 47 — Đoán phí bốn ký

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đơn hàng bốn ký, giao nhanh. Tính tay từng bước: phí cơ bản, cộng phần vượt, rồi có nhân đôi không. Con số cuối cùng là bao nhiêu? Bấm dừng và viết ra."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán phí bốn ký", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "shipping_fee(4, express=True)", "at": "bốn ký, giao nhanh", "icon": "data", "c": 1}, {"t": "Phần vượt bao nhiêu kg?", "at": "cộng phần vượt", "icon": "question", "c": 1}, {"t": "Tổng phí?", "at": "Con số cuối cùng", "icon": "question", "c": 6}]}
- beats: "bốn ký, giao nhanh" → shipping_fee(4, express=True); "cộng phần vượt" → Phần vượt bao nhiêu kg?; "Con số cuối cùng" → Tổng phí?

## Scene 48 — Đáp án phí

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Năm mươi nghìn. Vượt hai ký nên cộng mười nghìn vào mười lăm nghìn, được hai mươi lăm nghìn. Giao nhanh nhân đôi thành năm mươi nghìn. Viết express bằng True thì người đọc khỏi phải đoán chữ True nghĩa là gì."
- slots: {"board.layout": "flow", "board.title": "Đáp án phí", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "15000 + 10000", "at": "cộng mười nghìn", "icon": "data", "c": 1}, {"t": "x 2 = 50000", "at": "nhân đôi thành", "icon": "check", "c": "ok"}, {"t": "express=True rõ", "at": "Viết express bằng True", "icon": "eye"}]}
- beats: "cộng mười nghìn" → 15000 + 10000; "nhân đôi thành" → x 2 = 50000; "Viết express bằng True" → express=True rõ
- sound: sfx__ui__ding-success__v1 @ "nhân đôi thành"

## Scene 49 — Tự làm đếm điểm đạt

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn tự viết. count passed nhận list điểm và pass mark mặc định là năm, trả về số điểm đạt. Với bốn điểm bốn, năm, bảy, chín, mức mặc định đạt mấy điểm, còn pass mark bằng tám thì mấy? Viết, chạy, rồi mới xem tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm đếm điểm đạt", "board.kicker": "TỰ LÀM", "board.items": [{"t": "count_passed(scores, pass_mark=5)", "at": "count passed nhận", "icon": "pencil", "c": 1}, {"t": "Mức mặc định: mấy?", "at": "mức mặc định đạt", "icon": "question", "c": 1}, {"t": "pass_mark=8: mấy?", "at": "còn pass mark", "icon": "question", "c": 6}]}
- beats: "count passed nhận" → count_passed(scores, pass_mark=5); "mức mặc định đạt" → Mức mặc định: mấy?; "còn pass mark" → pass_mark=8: mấy?

## Scene 50 — Đáp án điểm đạt

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mức mặc định năm thì đạt ba điểm: năm, bảy và chín. Đổi pass mark thành tám thì chỉ còn chín đạt, được một. Cùng một hàm, đổi một đối số là ra câu trả lời khác. Điểm đúng bằng pass mark vẫn được tính, vì điều kiện là lớn hơn hoặc bằng."
- slots: {"board.layout": "versus", "board.title": "Đáp án điểm đạt", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "pass_mark=5", "at": "Mức mặc định năm", "icon": "data", "c": 1, "l": ["3 điểm đạt", "5, 7, 9"]}, {"t": "pass_mark=8", "at": "pass mark thành tám", "icon": "data", "c": 2, "l": ["1 điểm đạt", "chỉ 9"]}], "board.verdict": "Đổi đối số, đổi kết quả", "board.verdict_at": "đổi một đối số"}
- beats: "Mức mặc định năm" → pass_mark=5; "pass mark thành tám" → pass_mark=8

## Scene 51 — Thân hàm đếm điểm

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là thân hàm. Biến count bắt đầu bằng không, vòng for đi qua từng điểm, điểm nào từ pass mark trở lên thì cộng một. Lệnh return nằm ngoài vòng for, nên hàm chỉ trả về sau khi đã xét hết list."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/you_do_4_passed.py", "code.highlight": "1-6", "code.lang": "python", "code.output": "3\n1"}

## Scene 52 — Đoán list rỗng

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một hàm khác tên average: cộng hết điểm rồi chia cho số điểm. Nếu đưa vào một list rỗng mà hàm không kiểm tra gì trước, chuyện gì xảy ra ở phép chia? Bấm dừng và đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán list rỗng", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "average(scores)", "at": "tên average", "icon": "file", "c": 1}, {"t": "scores = []", "at": "một list rỗng", "icon": "data", "c": 1}, {"t": "Phép chia ra sao?", "at": "ở phép chia", "icon": "question", "c": 6}]}
- beats: "tên average" → average(scores); "một list rỗng" → scores = []; "ở phép chia" → Phép chia ra sao?

## Scene 53 — Trả về sớm khi rỗng

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số điểm bằng không, nên phép chia sẽ báo Zero Division Error. Hàm chặn từ đầu: nếu len của scores bằng không thì return không ngay, các dòng cộng và chia bên dưới không chạy. Gọi với bảy, tám, chín ra tám chấm không, còn list rỗng ra không."
- slots: {"code.file": "tracks/python/core/L1-junior/012-functions/code/you_do_2_average.py", "code.highlight": "2-3", "code.lang": "python", "code.output": "8.0\n0"}

## Scene 54 — Ôn nhanh

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Dòng def có chạy thân hàm không? Hàm không có return thì trả về gì? Và vì sao không nên lấy list làm mặc định? Trả lời thành tiếng rồi nghe phần tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "def có chạy thân?", "at": "có chạy thân hàm", "icon": "question", "c": 1}, {"t": "Không return: trả gì?", "at": "trả về gì", "icon": "question", "c": 2}, {"t": "Vì sao tránh list?", "at": "vì sao không nên", "icon": "question", "c": 3}]}
- beats: "có chạy thân hàm" → def có chạy thân?; "trả về gì" → Không return: trả gì?; "vì sao không nên" → Vì sao tránh list?

## Scene 55 — Tóm lại

- type: summary
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. def chỉ ghi nhớ hàm, gọi tên kèm ngoặc thì thân mới chạy. return trả giá trị và thoát hàm, còn print chỉ hiện chữ. Tham số có mặc định đứng sau. Và đừng dùng list làm mặc định."
- slots: {"summary.points": ["def ghi nhớ, gọi ( ) mới chạy", "return trả về, print chỉ hiện", "Mặc định đứng sau, gọi theo tên", "Đừng để list làm mặc định"]}

## Scene 56 — Bài tiếp

- type: cta
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm đã gói được việc làm. Còn dữ liệu thì sao, ngoài list ra còn cách cất nào khác? Bài tiếp theo: tuple, dict và set. Với dict, bạn tra dữ liệu theo tên thay vì theo vị trí. Nhớ tự viết hàm đếm điểm trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Tuple, dict và set"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 11 | sfx__ui__ding-success__v1 | "ghép theo vị trí" |
| 16 | sfx__ui__ding-success__v1 | "không cần elif" |
| 20 | sfx__ui__error-buzz__v1 | "Syntax Error" |
| 33 | sfx__ui__ding-success__v1 | "Dòng sau là None" |
| 34 | sfx__ui__error-buzz__v1 | "Type Error" |
| 36 | sfx__ui__error-buzz__v1 | "Máy báo lỗi" |
| 38 | sfx__ui__error-buzz__v1 | "Name Error" |
| 48 | sfx__ui__ding-success__v1 | "nhân đôi thành" |
