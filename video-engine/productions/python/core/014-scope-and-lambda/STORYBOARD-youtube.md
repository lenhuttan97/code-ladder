---
format: youtube
lesson: tracks/python/core/L1-junior/014-scope-and-lambda/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai hàm trong cùng một file đều dùng cái tên total. Chúng có ghi đè lên nhau không? Và ai quyết định tên nào thuộc về ai?"
- slots: {"hook.text": "Trùng tên có đè nhau?"}

## Scene 2 — Hứa

- type: title
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn biết biến nào là cục bộ, biến nào là toàn cục, đưa được một hàm vào hàm khác, viết được lambda và closure. Bạn cần nhớ def và return ở bài hàm. Ví dụ chính là bảng giá của một cửa hàng."
- slots: {"title.kicker": "PYTHON #014", "title.title": "Tên biến sống ở đâu?", "title.sub": "phạm vi → lambda → closure → lỗi hay gặp"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Phạm vi là gì

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi chương trình có nhiều hàm, sớm muộn hai hàm sẽ dùng cùng một tên. Python cần luật để chúng không đè nhau. Luật đó gọi là phạm vi, tức vùng code mà một cái tên có hiệu lực. Trùng tên là chuyện rất thường."
- slots: {"board.layout": "flow", "board.title": "Phạm vi là gì", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "hàm trùng tên", "at": "cùng một tên", "icon": "warning", "c": "warn"}, {"t": "cần luật", "at": "cần luật", "icon": "scale"}, {"t": "phạm vi của tên", "at": "gọi là phạm vi", "icon": "target", "c": "ok"}]}
- beats: "cùng một tên" → hàm trùng tên; "cần luật" → cần luật; "gọi là phạm vi" → phạm vi của tên

## Scene 5 — Đoán dùng ngoài hàm

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm compute total gán total bằng một trăm rồi kết thúc, không return gì. Sau khi gọi nó, bạn in total ở bên ngoài. Màn hình hiện một trăm, hiện None, hay báo lỗi? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dùng ngoài hàm", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "def compute_total():", "at": "Hàm compute total", "icon": "file", "c": 1}, {"t": "total = 100", "at": "gán total bằng một trăm", "icon": "pencil"}, {"t": "print(total) ở ngoài", "at": "in total ở bên ngoài", "icon": "search", "c": 6}, {"t": "Ra gì?", "at": "Màn hình hiện", "icon": "question", "c": 6}]}
- beats: "Hàm compute total" → def compute_total():; "gán total bằng một trăm" → total = 100; "in total ở bên ngoài" → print(total) ở ngoài; "Màn hình hiện" → Ra gì?

## Scene 6 — Biến cục bộ không ra ngoài

- type: mistake
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Name Error: tên total chưa được định nghĩa. Biến gán trong hàm chỉ tồn tại lúc hàm chạy, hết hàm là mất. Muốn lấy con số ra thì return total, rồi ở ngoài gán kết quả vào một biến."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/014-scope-and-lambda/code/broken_local_outside.py", "mistake.error": "NameError: name 'total' is not defined", "mistake.code_fix": "video-engine/productions/python/core/014-scope-and-lambda/snippets/fixed_local_outside.py"}
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hết hàm là biến bay mất tiêu!"
- slots: {"react.pose": "oops", "react.caption": "Hết hàm, biến *bay mất*!"}

## Scene 8 — Cục bộ và toàn cục

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Biến gán bên trong hàm gọi là biến cục bộ. Tham số của hàm cũng là cục bộ. Còn biến gán ở ngoài mọi hàm là biến toàn cục. Hai hàm cùng dùng total thì mỗi bên có một total riêng."
- slots: {"board.layout": "versus", "board.title": "Cục bộ và toàn cục", "board.kicker": "THUẬT NGỮ", "board.items": [{"t": "cục bộ", "at": "gọi là biến cục bộ", "icon": "lock", "c": 1, "l": ["gán trong hàm", "tham số cũng vậy"]}, {"t": "toàn cục", "at": "biến toàn cục", "icon": "file", "c": 2, "l": ["ở ngoài", "mọi hàm"]}]}
- beats: "gọi là biến cục bộ" → cục bộ; "biến toàn cục" → toàn cục

## Scene 9 — Đoán đọc biến ngoài

- type: board
- duration: 16.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ở ngoài hàm có rate bằng mười. Hàm show không có biến nào của riêng nó, chỉ print rate. Gọi show thì máy in được con số, hay báo lỗi vì không tìm thấy rate? Bấm dừng. Nghĩ xem hàm được nhìn thấy những gì."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đọc biến ngoài", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "rate = 10", "at": "có rate bằng mười", "icon": "file", "c": 1}, {"t": "show(): print(rate)", "at": "chỉ print rate", "icon": "search", "c": 6}, {"t": "In được không?", "at": "in được con số", "icon": "question", "c": 6}]}
- beats: "có rate bằng mười" → rate = 10; "chỉ print rate" → show(): print(rate); "in được con số" → In được không?

## Scene 10 — Đáp án đọc

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In được, ra mười. Trong hàm không có rate thì Python tìm ra bên ngoài. Đọc biến toàn cục là chuyện bình thường, không cần khai báo gì thêm. Hàm show không cần nhận rate qua tham số nào cả."
- slots: {"board.layout": "big", "board.title": "Đáp án đọc", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "10", "s": "đọc được biến ngoài", "at": "ra mười", "c": "ok"}]}
- beats: "ra mười" → 10
- sound: sfx__ui__ding-success__v1 @ "ra mười"

## Scene 11 — Đoán gán trong hàm

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm hàm change, bên trong gán rate bằng chín mươi chín. Gọi show, rồi change, rồi show lần nữa. Hai lần show in ra những số nào? Đừng vội, đi theo từng lời gọi."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gán trong hàm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "change(): rate = 99", "at": "gán rate bằng chín mươi chín", "icon": "pencil", "c": 1}, {"t": "show, change, show", "at": "Gọi show, rồi change", "icon": "repeat"}, {"t": "In số nào?", "at": "in ra những số nào", "icon": "question", "c": 6}]}
- beats: "gán rate bằng chín mươi chín" → change(): rate = 99; "Gọi show, rồi change" → show, change, show; "in ra những số nào" → In số nào?

## Scene 12 — Gán thì tạo biến mới

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cả hai lần đều in mười. Dòng rate bằng chín mươi chín trong change không sửa biến ngoài, nó tạo một biến cục bộ mới cùng tên. Biến đó sống đúng trong change rồi biến mất, rate bên ngoài vẫn nguyên."
- slots: {"code.file": "video-engine/productions/python/core/014-scope-and-lambda/snippets/rate.py", "code.highlight": "9-10", "code.lang": "python", "code.output": "10\n10"}

## Scene 13 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng tên mà là hai người khác!"
- slots: {"react.pose": "surprised", "react.caption": "Cùng tên, *hai người* khác!"}

## Scene 14 — Python tìm tên ở đâu

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi gặp một tên, Python tìm lần lượt bốn nơi. Đầu tiên trong hàm đang chạy. Rồi tới hàm bao ngoài nếu có. Rồi mức file. Cuối cùng là các tên có sẵn như print. Thấy ở đâu trước thì dùng ở đó."
- slots: {"board.layout": "flow", "board.title": "Python tìm tên ở đâu", "board.kicker": "THỨ TỰ TÌM", "board.items": [{"t": "trong hàm", "at": "trong hàm đang chạy", "icon": "target"}, {"t": "hàm bao ngoài", "at": "hàm bao ngoài", "icon": "gear"}, {"t": "mức file", "at": "mức file", "icon": "file"}, {"t": "tên có sẵn", "at": "tên có sẵn", "icon": "key"}]}
- beats: "trong hàm đang chạy" → trong hàm; "hàm bao ngoài" → hàm bao ngoài; "mức file" → mức file; "tên có sẵn" → tên có sẵn

## Scene 15 — Đoán cộng điểm

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "score bằng không ở ngoài. Trong hàm add point bạn viết score bằng score cộng một. Vế phải cần đọc score. Gọi hàm thì score thành một, hay chương trình dừng vì lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cộng điểm", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "score = 0", "at": "bằng không ở ngoài", "icon": "file", "c": 1}, {"t": "score = score + 1", "at": "score bằng score cộng một", "icon": "pencil", "c": 6}, {"t": "Thành 1 hay lỗi?", "at": "thành một, hay", "icon": "question", "c": 6}]}
- beats: "bằng không ở ngoài" → score = 0; "score bằng score cộng một" → score = score + 1; "thành một, hay" → Thành 1 hay lỗi?

## Scene 16 — Vừa đọc vừa gán

- type: mistake
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình dừng với Unbound Local Error. Trong hàm có phép gán vào score, nên Python coi score là cục bộ ở mọi dòng của hàm. Vế phải đọc biến cục bộ khi nó chưa có giá trị. Sửa bằng tham số và return."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/014-scope-and-lambda/snippets/broken_unbound.py", "mistake.error": "UnboundLocalError: cannot access local variable 'score' where it is not associated with a value", "mistake.code_fix": "video-engine/productions/python/core/014-scope-and-lambda/snippets/fixed_unbound.py"}
- sound: sfx__ui__error-buzz__v1 @ "Unbound Local Error"

## Scene 17 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chưa kịp có giá trị đã đòi đọc!"
- slots: {"react.pose": "shrug", "react.caption": "Chưa có đã *đòi đọc*!"}

## Scene 18 — global hay return

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python có từ khoá global để gán thẳng ra biến ngoài. Nhưng khi đó hàm nào cũng đổi được biến, rất khó lần ra ai đã đổi. Truyền qua tham số và return thì đường đi của giá trị nhìn thấy ngay."
- slots: {"board.layout": "versus", "board.title": "global hay return", "board.kicker": "SO SÁNH", "board.items": [{"t": "global", "at": "từ khoá global", "icon": "warning", "c": "warn", "l": ["hàm nào cũng đổi", "khó lần ra"]}, {"t": "tham số + return", "at": "Truyền qua tham số", "icon": "check", "c": "ok", "l": ["thấy đường đi", "dễ kiểm"]}], "board.verdict": "Ưu tiên tham số và return", "board.verdict_at": "nhìn thấy ngay"}
- beats: "từ khoá global" → global; "Truyền qua tham số" → tham số + return

## Scene 19 — Làm lại không global

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là cách làm đúng cho bài cộng điểm. add point nhận score và trả về score cộng một. Ở ngoài gán lại vào score, gọi hai lần liên tiếp. Kết quả in ra là hai, và đọc từng dòng là biết vì sao."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/you_do_1_no_global.py", "code.highlight": "1-2,5-8", "code.lang": "python", "code.output": "2"}

## Scene 20 — Đoán có ngoặc

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "save là một hàm. Một dòng viết button action bằng save, không ngoặc. Dòng khác viết button action bằng save mở đóng ngoặc. Hai dòng này khác nhau chỗ nào, khi nào save thật sự chạy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán có ngoặc", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "x = save", "at": "không ngoặc", "icon": "pencil", "c": 1}, {"t": "x = save()", "at": "mở đóng ngoặc", "icon": "pencil", "c": 2}, {"t": "Khác chỗ nào?", "at": "khác nhau chỗ nào", "icon": "question", "c": 6}]}
- beats: "không ngoặc" → x = save; "mở đóng ngoặc" → x = save(); "khác nhau chỗ nào" → Khác chỗ nào?

## Scene 21 — Đáp án có ngoặc

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không ngoặc là lấy chính hàm, để dành gọi sau, hàm chưa chạy. Có ngoặc là chạy hàm ngay, rồi gán kết quả trả về. Tên hàm không kèm ngoặc cũng là một giá trị, gán được và truyền được."
- slots: {"board.layout": "versus", "board.title": "Đáp án có ngoặc", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "x = save", "at": "lấy chính hàm", "icon": "key", "c": 1, "l": ["hàm chưa chạy", "để gọi sau"]}, {"t": "x = save()", "at": "chạy hàm ngay", "icon": "repeat", "c": 2, "l": ["chạy ngay", "nhận kết quả"]}]}
- beats: "lấy chính hàm" → x = save; "chạy hàm ngay" → x = save()
- sound: sfx__ui__ding-success__v1 @ "chạy hàm ngay"

## Scene 22 — lambda

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi hàm cần đưa đi chỉ là một biểu thức ngắn, dùng lambda. Viết lambda price, hai chấm, price cộng hai nghìn. Trước dấu hai chấm là tham số, sau đó là đúng một biểu thức. Nó không cần tên, nên viết được ngay tại chỗ đang dùng."
- slots: {"board.layout": "flow", "board.title": "lambda", "board.kicker": "HÀM NGẮN", "board.items": [{"t": "lambda price:", "at": "Viết lambda price", "icon": "pencil", "c": 6}, {"t": "price + 2000", "at": "price cộng hai nghìn", "icon": "money", "c": 1}, {"t": "một biểu thức", "at": "đúng một biểu thức", "icon": "target"}]}
- beats: "Viết lambda price" → lambda price:; "price cộng hai nghìn" → price + 2000; "đúng một biểu thức" → một biểu thức

## Scene 23 — Đoán lambda có return

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết lambda n, hai chấm, return n nhân hai, vì quen viết return trong def. Python nhận dòng này, hay từ chối ngay khi đọc file? Bấm dừng và chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lambda có return", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "lambda n: return n * 2", "at": "lambda n, hai chấm", "icon": "file", "c": 6}, {"t": "Nhận hay từ chối?", "at": "Python nhận dòng này", "icon": "question", "c": 6}]}
- beats: "lambda n, hai chấm" → lambda n: return n * 2; "Python nhận dòng này" → Nhận hay từ chối?

## Scene 24 — Đáp án lambda

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Từ chối, báo Syntax Error. Sau dấu hai chấm của lambda chỉ được có một biểu thức, còn return là một câu lệnh. Bỏ chữ return đi là chạy. Cần nhiều dòng thì quay về dùng def. Với lambda, kết quả của biểu thức đó tự được trả về."
- slots: {"board.layout": "big", "board.title": "Đáp án lambda", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Từ chối", "s": "lambda n: n * 2", "at": "báo Syntax Error", "c": "ok"}]}
- beats: "báo Syntax Error" → Từ chối
- sound: sfx__ui__ding-success__v1 @ "báo Syntax Error"

## Scene 25 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lambda không chịu nghe chữ return!"
- slots: {"react.pose": "point", "react.caption": "Lambda *không cần* return!"}

## Scene 26 — Đưa hàm vào hàm

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới ví dụ chính: cửa hàng đổi giá. apply to all nhận danh sách giá và một hàm change. Nó đi qua từng giá, gọi change, rồi gom vào result. Dòng gói quà đưa vào một lambda cộng hai nghìn."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/price_changes.py", "code.highlight": "1-5,20", "code.lang": "python", "code.output": "Gói quà: [52000, 122000, 82000]"}

## Scene 27 — Đoán gọi quá sớm

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn có hàm add fee cộng hai nghìn. Giờ bạn viết apply nhận một giá và một hàm, rồi gọi apply năm mươi nghìn, add fee mở ngoặc năm mươi nghìn đóng ngoặc. Chương trình cộng phí bình thường, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gọi quá sớm", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "apply(price, change)", "at": "nhận một giá và một hàm", "icon": "file", "c": 1}, {"t": "apply(50000, add_fee(50000))", "at": "add fee mở ngoặc", "icon": "pencil", "c": 6}, {"t": "Chạy hay lỗi?", "at": "cộng phí bình thường", "icon": "question", "c": 6}]}
- beats: "nhận một giá và một hàm" → apply(price, change); "add fee mở ngoặc" → apply(50000, add_fee(50000)); "cộng phí bình thường" → Chạy hay lỗi?

## Scene 28 — Gọi thay vì đưa đi

- type: mistake
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: số nguyên không gọi được. add fee có ngoặc nên chạy trước, ra năm mươi hai nghìn, và change thành một con số. Bỏ cặp ngoặc đi để đưa chính hàm vào, chương trình mới gọi nó đúng lúc."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/014-scope-and-lambda/snippets/broken_called_too_early.py", "mistake.error": "TypeError: 'int' object is not callable", "mistake.code_fix": "video-engine/productions/python/core/014-scope-and-lambda/snippets/fixed_called_too_early.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 29 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đưa kết quả chứ đâu đưa hàm!"
- slots: {"react.pose": "oops", "react.caption": "Đưa số, *không phải* hàm!"}

## Scene 30 — Đoán hàm nhớ

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "make discount nhận percent, bên trong định nghĩa hàm discount rồi trả hàm đó về. student bằng make discount hai mươi. Hàm ngoài đã chạy xong rồi. Gọi student năm mươi nghìn còn biết giảm hai mươi phần trăm không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hàm nhớ", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "make_discount(20)", "at": "make discount hai mươi", "icon": "gear", "c": 1}, {"t": "hàm ngoài đã xong", "at": "đã chạy xong rồi", "icon": "clock"}, {"t": "Còn nhớ 20?", "at": "còn biết giảm", "icon": "question", "c": 6}]}
- beats: "make discount hai mươi" → make_discount(20); "đã chạy xong rồi" → hàm ngoài đã xong; "còn biết giảm" → Còn nhớ 20?

## Scene 31 — Closure

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn nhớ. Hàm discount bên trong đọc được percent của hàm ngoài, kể cả khi hàm ngoài đã xong. Hàm kèm theo những biến nó còn nhớ gọi là closure. Gọi student cho năm mươi nghìn ra bốn mươi nghìn."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/price_changes.py", "code.highlight": "8-12,16,18", "code.lang": "python", "code.output": "Sinh viên: [40000, 96000, 64000]"}

## Scene 32 — Đoán hai hàm

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ gọi thêm make discount năm cho thành viên, được một hàm thứ hai chạy trên cùng danh sách giá. Việc tạo hàm này có làm student đổi thành giảm năm phần trăm không? Bấm dừng và đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai hàm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "make_discount(5)", "at": "make discount năm", "icon": "gear", "c": 1}, {"t": "student có đổi?", "at": "đổi thành giảm", "icon": "question", "c": 6}]}
- beats: "make discount năm" → make_discount(5); "đổi thành giảm" → student có đổi?

## Scene 33 — Mỗi hàm một bộ nhớ

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không đổi. Mỗi lần gọi make discount là tạo ra một hàm mới, mang percent riêng của nó. Giá thành viên giảm năm phần trăm, giá sinh viên vẫn giảm hai mươi. Một khuôn, hai hàm, chỉ khác một con số."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/price_changes.py", "code.highlight": "19", "code.lang": "python", "code.output": "Thành viên: [47500, 114000, 76000]"}

## Scene 34 — Đoán trả về tax()

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết make tax để tạo hàm tính thuế, nhưng dòng cuối lại là return tax mở đóng ngoặc. Sau đó gọi make tax năm. Bạn ấy nhận được một hàm, hay chương trình dừng vì lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trả về tax()", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "def tax(price): ...", "at": "tạo hàm tính thuế", "icon": "file", "c": 1}, {"t": "return tax()", "at": "return tax mở đóng ngoặc", "icon": "pencil", "c": 6}, {"t": "Nhận hàm hay lỗi?", "at": "nhận được một hàm", "icon": "question", "c": 6}]}
- beats: "tạo hàm tính thuế" → def tax(price): ...; "return tax mở đóng ngoặc" → return tax(); "nhận được một hàm" → Nhận hàm hay lỗi?

## Scene 35 — Gọi thay vì trả về

- type: mistake
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: tax thiếu đối số price. Hai dấu ngoặc làm hàm tax chạy ngay bên trong make tax, mà chưa ai đưa giá cho nó. Bỏ ngoặc đi để trả về chính hàm, rồi gọi sau với giá thật."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/014-scope-and-lambda/snippets/broken_tax.py", "mistake.error": "TypeError: make_tax.<locals>.tax() missing 1 required positional argument: 'price'", "mistake.code_fix": "video-engine/productions/python/core/014-scope-and-lambda/snippets/fixed_tax.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 36 — Đoán giá gốc

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba lần đổi giá đã chạy trên cùng list prices. Dòng cuối in prices ra. Lúc này prices còn là năm mươi, một trăm hai mươi, tám mươi nghìn, hay đã bị sửa theo lần đổi cuối?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán giá gốc", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "prices: 50, 120, 80 nghìn", "at": "cùng list prices", "icon": "money", "c": 1}, {"t": "Sau 3 lần đổi giá", "at": "in prices ra", "icon": "repeat"}, {"t": "Còn như cũ không?", "at": "đã bị sửa", "icon": "question", "c": 6}]}
- beats: "cùng list prices" → prices: 50, 120, 80 nghìn; "in prices ra" → Sau 3 lần đổi giá; "đã bị sửa" → Còn như cũ không?

## Scene 37 — Đáp án giá gốc

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn như cũ. apply to all gom kết quả vào result, là một list mới sinh ra trong hàm, chứ không ghi ngược vào prices. Vì thế một danh sách gốc dùng lại được cho bao nhiêu cách đổi giá cũng được."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/price_changes.py", "code.highlight": "2,5,21", "code.lang": "python", "code.output": "Giá gốc: [50000, 120000, 80000]"}

## Scene 38 — Chạy cả file

- type: terminal
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy price changes trong terminal. Bốn dòng: sinh viên, thành viên, gói quà, rồi giá gốc. Vòng lặp đổi giá chỉ viết đúng một lần, còn cách đổi thì truyền vào từ ngoài. Thêm kiểu giảm mới không phải sửa vòng lặp."
- slots: {"terminal.command": "python3 price_changes.py", "terminal.stdout": "Sinh viên: [40000, 96000, 64000]\nThành viên: [47500, 114000, 76000]\nGói quà: [52000, 122000, 82000]\nGiá gốc: [50000, 120000, 80000]"}

## Scene 39 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một vòng lặp, ba kiểu giảm giá!"
- slots: {"react.pose": "cheer", "react.caption": "Một vòng, *ba kiểu* giá!"}

## Scene 40 — Đoán lọc điểm

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bài lọc. keep if nhận list và một hàm test, giữ số nào test trả True. make at least nhận minimum. Khi gọi keep if, bạn viết make at least năm có ngoặc. Sao chỗ này lại cần ngoặc?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lọc điểm", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "keep_if(numbers, test)", "at": "nhận list và một hàm", "icon": "file", "c": 1}, {"t": "make_at_least(5)", "at": "make at least năm", "icon": "gear", "c": 6}, {"t": "Sao có ngoặc?", "at": "cần ngoặc", "icon": "question", "c": 6}]}
- beats: "nhận list và một hàm" → keep_if(numbers, test); "make at least năm" → make_at_least(5); "cần ngoặc" → Sao có ngoặc?

## Scene 41 — Tạo hàm kiểm tra

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vì make at least là hàm tạo ra hàm. Gọi nó mới lấy về được check, và chính check được đưa vào keep if, không kèm ngoặc. check nhớ minimum bằng năm. Lọc bốn, chín, sáu, ba, tám thì còn chín, sáu, tám."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/we_do_filter.py", "code.highlight": "9-13,17", "code.lang": "python", "code.output": "Đạt: [9, 6, 8]"}

## Scene 42 — Lọc số chẵn

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn lọc số chẵn thì không cần đặt tên hàm. Đưa thẳng lambda number, number chia hai lấy dư, so với không. keep if vẫn là hàm cũ, chỉ có điều kiện đổi. Kết quả còn bốn, sáu, tám. Các số lẻ là chín và ba bị bỏ."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/we_do_filter.py", "code.highlight": "1-6,18", "code.lang": "python", "code.output": "Số chẵn: [4, 6, 8]"}

## Scene 43 — Đoán trùng tên sum

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn đặt biến sum bằng không, dùng nó cộng dồn một, hai, ba. Sau đó muốn tính tổng bốn và năm nên gọi sum với list bốn, năm. Máy ra chín, hay báo lỗi? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trùng tên sum", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "sum = 0, cộng dồn", "at": "đặt biến sum", "icon": "money", "c": 1}, {"t": "sum([4, 5])", "at": "gọi sum với list", "icon": "pencil", "c": 6}, {"t": "Ra 9 hay lỗi?", "at": "ra chín, hay", "icon": "question", "c": 6}]}
- beats: "đặt biến sum" → sum = 0, cộng dồn; "gọi sum với list" → sum([4, 5]); "ra chín, hay" → Ra 9 hay lỗi?

## Scene 44 — Che mất tên có sẵn

- type: mistake
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error, số nguyên không gọi được. Python tìm tên ở mức file trước các tên có sẵn, mà sum ở mức file đang là con số sáu. Đổi tên biến thành total là hàm sum lại dùng được, ra chín."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/014-scope-and-lambda/code/broken_shadow_builtin.py", "mistake.error": "TypeError: 'int' object is not callable", "mistake.code_fix": "video-engine/productions/python/core/014-scope-and-lambda/snippets/fixed_shadow_builtin.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 45 — Tên nên tránh

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Những tên hay bị đặt trùng là list, str, max, min, sum và input. Đặt trùng thì dòng gán không báo gì, lỗi chỉ lộ ra về sau, ở chỗ bạn gọi hàm đó. Thêm một chữ vào tên là tránh được."
- slots: {"board.layout": "rows", "board.title": "Tên nên tránh", "board.kicker": "LƯU Ý", "board.items": [{"t": "list, str", "at": "list, str", "icon": "data", "c": 1}, {"t": "max, min, sum", "at": "max, min, sum", "icon": "money", "c": 2}, {"t": "input", "at": "và input", "icon": "chat", "c": 3}, {"t": "lỗi lộ muộn", "at": "lộ ra về sau", "icon": "clock", "c": "warn"}]}
- beats: "list, str" → list, str; "max, min, sum" → max, min, sum; "và input" → input; "lộ ra về sau" → lỗi lộ muộn

## Scene 46 — Tự viết apply twice

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. apply twice nhận một hàm change và một value, áp hàm đó hai lần liên tiếp. Đưa vào lambda n nhân ba và số hai. Kết quả là sáu, mười tám, hay số khác? Viết rồi chạy."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự viết apply twice", "board.kicker": "TỰ LÀM", "board.items": [{"t": "apply_twice(change, value)", "at": "nhận một hàm change", "icon": "pencil", "c": 1}, {"t": "lambda n: n * 3, 2", "at": "lambda n nhân ba", "icon": "gear", "c": 6}, {"t": "Ra mấy?", "at": "Kết quả là", "icon": "question", "c": 6}]}
- beats: "nhận một hàm change" → apply_twice(change, value); "lambda n nhân ba" → lambda n: n * 3, 2; "Kết quả là" → Ra mấy?

## Scene 47 — Đáp án apply twice

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra mười tám. Lời gọi bên trong chạy trước: hai nhân ba được sáu. Sau đó sáu lại được đưa vào change lần nữa, thành mười tám. Thân hàm chỉ có một dòng return lồng hai lời gọi vào nhau."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/you_do_2_twice.py", "code.highlight": "1-2,5", "code.lang": "python", "code.output": "18"}

## Scene 48 — Đoán hai lời chào

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "make greeter nhận câu chào, trả về hàm nhận tên. hello tạo từ Xin chào, bye tạo từ Tạm biệt. Gọi hello rồi bye cùng với tên Lan, hai dòng in ra sẽ là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai lời chào", "board.kicker": "TỰ LÀM", "board.items": [{"t": "hello = make_greeter(...)", "at": "hello tạo từ", "icon": "chat", "c": 1}, {"t": "bye = make_greeter(...)", "at": "bye tạo từ", "icon": "chat", "c": 2}, {"t": "In gì?", "at": "hai dòng in ra", "icon": "question", "c": 6}]}
- beats: "hello tạo từ" → hello = make_greeter(...); "bye tạo từ" → bye = make_greeter(...); "hai dòng in ra" → In gì?

## Scene 49 — Đáp án lời chào

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng đầu là Xin chào, Lan. Dòng sau là Tạm biệt, Lan. Hai hàm sinh từ cùng một khuôn, mỗi hàm giữ câu chào riêng của mình. Cách tương tự làm được bộ đổi đơn vị, mét hay phút. Muốn lời chào mới chỉ cần gọi thêm một lần."
- slots: {"code.file": "tracks/python/core/L1-junior/014-scope-and-lambda/code/you_do_3_greeter.py", "code.highlight": "1-5,8-11", "code.lang": "python", "code.output": "Xin chào, Lan!\nTạm biệt, Lan!"}

## Scene 50 — Ôn nhanh

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Gán biến trong hàm có đổi biến ngoài không? x bằng f khác x bằng f mở đóng ngoặc ra sao? Và lambda có cần return không? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Gán trong hàm?", "at": "có đổi biến ngoài", "icon": "question", "c": 1}, {"t": "f khác f()?", "at": "khác x bằng f", "icon": "question", "c": 2}, {"t": "lambda cần return?", "at": "có cần return", "icon": "question", "c": 3}]}
- beats: "có đổi biến ngoài" → Gán trong hàm?; "khác x bằng f" → f khác f()?; "có cần return" → lambda cần return?

## Scene 51 — Tóm lại

- type: summary
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Biến gán trong hàm là cục bộ. Muốn đưa giá trị ra thì return. f là chính hàm, f mở đóng ngoặc là kết quả. lambda là hàm một biểu thức. Closure là hàm còn nhớ biến nơi nó sinh ra."
- slots: {"summary.points": ["Gán trong hàm: cục bộ", "f là hàm, f() là kết quả", "lambda: một biểu thức", "Closure: hàm còn nhớ"]}

## Scene 52 — Bài tiếp

- type: cta
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã đưa được hàm vào hàm. Vậy nếu đưa một hàm vào lệnh sắp xếp thì xếp theo được tiêu chí gì? Bài tiếp theo: sắp xếp với key. Nhớ tự viết bộ đổi đơn vị trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Sắp xếp với key"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "Name Error" |
| 10 | sfx__ui__ding-success__v1 | "ra mười" |
| 16 | sfx__ui__error-buzz__v1 | "Unbound Local Error" |
| 21 | sfx__ui__ding-success__v1 | "chạy hàm ngay" |
| 24 | sfx__ui__ding-success__v1 | "báo Syntax Error" |
| 28 | sfx__ui__error-buzz__v1 | "Type Error" |
| 35 | sfx__ui__error-buzz__v1 | "Type Error" |
| 44 | sfx__ui__error-buzz__v1 | "Type Error" |
