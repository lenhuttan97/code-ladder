---
format: youtube
lesson: tracks/python/core/L1-junior/027-classes/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 8.7s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh bạ là một dict, và ở đâu cũng sửa được nó. Lỡ có dòng code gán số hàng trong kho thành âm năm, chẳng ai ngăn lại cả. Chặn kiểu gì bây giờ?"
- slots: {"hook.text": "Kho âm năm món, ai chặn?"}

## Scene 2 — Hứa

- type: title
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được một lớp có init và vài phương thức, tạo nhiều đối tượng từ nó, hiểu self là gì, và đặt quy tắc để dữ liệu không rơi vào trạng thái sai. Ví dụ chính là kho bút và vở."
- slots: {"title.kicker": "PYTHON #027", "title.title": "Lớp và đối tượng", "title.sub": "dữ liệu và thao tác ở cùng một chỗ"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Điểm yếu của dict

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh bạ trước đây là một dict, được đưa vào từng hàm. Với dữ liệu nhiều quy tắc hơn thì ai cũng ghi thẳng vào được. Lớp gom dữ liệu và các hàm được phép thay đổi nó vào cùng một chỗ. Muốn chặn thì phải có một lối đi riêng."
- slots: {"board.layout": "versus", "board.title": "Điểm yếu của dict", "board.kicker": "VÌ SAO CẦN", "board.items": [{"t": "dict", "at": "Danh bạ trước đây", "icon": "cross", "c": "err", "l": ["ai cũng ghi được", "stock = -5"]}, {"t": "class", "at": "Lớp gom dữ liệu", "icon": "check", "c": "ok", "l": ["dữ liệu + thao tác"]}]}
- beats: "Danh bạ trước đây" → dict; "Lớp gom dữ liệu" → class

## Scene 5 — Khuôn và sản phẩm

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lớp mô tả một loại thứ: có dữ liệu gì, làm được gì. Đối tượng là một thứ cụ thể tạo từ lớp. Giống như một mẫu đơn in sẵn và từng tờ đơn đã điền: chung các ô, khác nội dung. Một lớp tạo được bao nhiêu đối tượng cũng được."
- slots: {"board.layout": "flow", "board.title": "Khuôn và sản phẩm", "board.kicker": "HAI KHÁI NIỆM", "board.items": [{"t": "lớp: mẫu đơn", "at": "Lớp mô tả", "icon": "file", "c": 1}, {"t": "đối tượng: tờ đã điền", "at": "Đối tượng là", "icon": "pencil", "c": 2}, {"t": "chung ô, khác nội dung", "at": "mẫu đơn in sẵn", "icon": "data", "c": "ok"}]}
- beats: "Lớp mô tả" → lớp: mẫu đơn; "Đối tượng là" → đối tượng: tờ đã điền; "mẫu đơn in sẵn" → chung ô, khác nội dung

## Scene 6 — Bạn đã dùng lớp rồi

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "list cũng là một lớp, và ngoặc vuông một hai là một đối tượng của nó. Khi bạn gọi scores chấm append mười, bạn đang gọi một hàm viết trong lớp đó. Hàm viết trong lớp gọi là phương thức. Chuỗi và dict cũng là lớp như vậy."
- slots: {"board.layout": "rows", "board.title": "Bạn đã dùng lớp rồi", "board.kicker": "QUEN MÀ LẠ", "board.items": [{"t": "list là một lớp", "at": "list cũng là", "icon": "file", "c": 1}, {"t": "[1, 2] là một đối tượng", "at": "ngoặc vuông một hai", "icon": "data", "c": 2}, {"t": "append là phương thức", "at": "scores chấm append", "icon": "gear", "c": 3}]}
- beats: "list cũng là" → list là một lớp; "ngoặc vuông một hai" → [1, 2] là một đối tượng; "scores chấm append" → append là phương thức

## Scene 7 — Đoán ai truyền self

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lớp Product có hàm init nhận ba thứ: self, name và price. Lúc tạo, bạn chỉ viết Product, bút, năm nghìn, tức hai giá trị. Giá trị cho self lấy từ đâu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ai truyền self", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "__init__(self, name, price)", "at": "nhận ba thứ", "icon": "file", "c": 1}, {"t": "Product(\"bút\", 5000)", "at": "Product, bút", "icon": "pencil", "c": 2}, {"t": "self ở đâu ra?", "at": "lấy từ đâu", "icon": "question", "c": 6}]}
- beats: "nhận ba thứ" → __init__(self, name, price); "Product, bút" → Product("bút", 5000); "lấy từ đâu" → self ở đâu ra?

## Scene 8 — init và self

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python tự đưa vào. Gọi tên lớp thì Python tạo một đối tượng trống, rồi gọi init với đối tượng đó làm self. Init điền dữ liệu ban đầu, ví dụ self chấm name bằng name. Bạn không truyền self khi gọi."
- slots: {"board.layout": "flow", "board.title": "init và self", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "tạo đối tượng trống", "at": "tạo một đối tượng trống", "icon": "file", "c": 1}, {"t": "gọi __init__(self, ...)", "at": "rồi gọi init", "icon": "gear", "c": 2}, {"t": "self.name = name", "at": "điền dữ liệu", "icon": "check", "c": "ok"}]}
- beats: "tạo một đối tượng trống" → tạo đối tượng trống; "rồi gọi init" → gọi __init__(self, ...); "điền dữ liệu" → self.name = name

## Scene 9 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python lặng lẽ đưa self vào!"
- slots: {"react.pose": "point", "react.caption": "self được đưa vào *lặng lẽ*!"}

## Scene 10 — Lớp Product

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là lớp Product. Init nhận tên, giá và số hàng trong kho, rồi cất cả ba vào self. stock mặc định bằng không vì món mới chưa nhập hàng. Quy tắc tham số mặc định giống hàm thường. Mỗi món giữ số hàng riêng của nó."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/product.py", "code.highlight": "1-5", "code.lang": "python"}

## Scene 11 — Đoán quy tắc bán

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ viết sell nhận số lượng cần bán. Trong hai việc, trừ kho và kiểm tra còn đủ hàng, nên làm việc nào trước? Làm ngược lại thì điều gì xảy ra khi bán quá số?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán quy tắc bán", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "trừ kho", "at": "trừ kho và", "icon": "data", "c": 1}, {"t": "kiểm tra đủ hàng", "at": "kiểm tra còn đủ", "icon": "search", "c": 2}, {"t": "việc nào trước?", "at": "làm việc nào trước", "icon": "question", "c": 6}]}
- beats: "trừ kho và" → trừ kho; "kiểm tra còn đủ" → kiểm tra đủ hàng; "làm việc nào trước" → việc nào trước?

## Scene 12 — Kiểm trước, sửa sau

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kiểm trước. Nếu trừ rồi mới phát hiện thiếu thì kho đã thành số âm, dù có báo lỗi. Kiểm trước thì bán không được, kho vẫn nguyên như cũ. Đó là lý do quy tắc đặt ngay đầu phương thức."
- slots: {"board.layout": "versus", "board.title": "Kiểm trước, sửa sau", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "trừ rồi kiểm", "at": "Nếu trừ rồi", "icon": "cross", "c": "err", "l": ["kho đã âm"]}, {"t": "kiểm rồi trừ", "at": "Kiểm trước thì", "icon": "check", "c": "ok", "l": ["kho còn nguyên"]}]}
- beats: "Nếu trừ rồi" → trừ rồi kiểm; "Kiểm trước thì" → kiểm rồi trừ

## Scene 13 — restock và sell

- type: code
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "restock chỉ nhận số dương, sai thì ném ValueError. sell so số cần bán với số còn trong kho, thiếu thì ném lỗi kèm số còn lại. Đủ thì trừ kho và trả về tiền thu, chứ không in ra. Mọi nơi bán hàng đều đi qua đây nên quy tắc chỉ viết một lần."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/product.py", "code.highlight": "7-16", "code.lang": "python"}

## Scene 14 — Đoán vì sao trả tiền

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "sell tính được tiền thu nhưng không print ra, mà return con số đó. Viết print ngay trong sell thì gọn hơn một dòng. Vậy return được lợi gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao trả tiền", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "return price * quantity", "at": "return con số đó", "icon": "money", "c": 1}, {"t": "print trong sell?", "at": "Viết print ngay", "icon": "question", "c": 6}, {"t": "lợi gì?", "at": "được lợi gì", "icon": "question", "c": 6}]}
- beats: "return con số đó" → return price * quantity; "Viết print ngay" → print trong sell?; "được lợi gì" → lợi gì?

## Scene 15 — Đáp án trả tiền

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỗ gọi cộng dồn được doanh thu, lưu lại hay so sánh, muốn in thì in. Còn in ngay trong sell thì con số chỉ hiện lên màn hình rồi thôi, chương trình không cầm lại được. Hai lần bán thì cộng hai kết quả lại là ra doanh thu."
- slots: {"board.layout": "big", "board.title": "Đáp án trả tiền", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Dùng tiếp được", "s": "chỗ gọi quyết định", "at": "Chỗ gọi cộng dồn", "c": "ok"}]}
- beats: "Chỗ gọi cộng dồn" → Dùng tiếp được
- sound: sfx__ui__ding-success__v1 @ "Chỗ gọi cộng dồn"

## Scene 16 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Return để còn cầm lại mà dùng!"
- slots: {"react.pose": "point", "react.caption": "Return để *còn dùng*!"}

## Scene 17 — Đoán print mặc định

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tạo một Product tên pen, rồi print pen. Lớp chưa viết gì về cách in. Bạn sẽ thấy tên và giá của cây bút, hay thấy một thứ khác hẳn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán print mặc định", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "print(pen)", "at": "print pen", "icon": "pencil", "c": 1}, {"t": "tên và giá?", "at": "thấy tên và giá", "icon": "question", "c": 6}, {"t": "hay thứ khác?", "at": "một thứ khác hẳn", "icon": "question", "c": 6}]}
- beats: "print pen" → print(pen); "thấy tên và giá" → tên và giá?; "một thứ khác hẳn" → hay thứ khác?

## Scene 18 — Phương thức __str__

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một thứ khác hẳn: tên lớp kèm một địa chỉ bộ nhớ khó đọc. Viết thêm phương thức dunder str trả về một chuỗi thì print dùng chuỗi đó. Ở đây nó ghi tên món và số còn lại. Gọi print lên đối tượng là Python tìm tới phương thức này."
- slots: {"board.layout": "versus", "board.title": "Phương thức __str__", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "mặc định", "at": "Một thứ khác hẳn", "icon": "warning", "c": "warn", "l": ["<...Product object", "at 0x7f...>"]}, {"t": "có __str__", "at": "Viết thêm phương thức", "icon": "check", "c": "ok", "l": ["bút: còn 10"]}]}
- beats: "Một thứ khác hẳn" → mặc định; "Viết thêm phương thức" → có __str__

## Scene 19 — Đoán bốn dòng in

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ví dụ mẫu: bút có mười cây, vở mới tạo rồi nhập ba quyển. Bán bốn bút, sau đó thử bán năm vở trong try, rồi print cả hai món. Bút giá năm nghìn. Bốn dòng in ra là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bốn dòng in", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "bút: 10, giá 5000", "at": "bút có mười cây", "icon": "data", "c": 1}, {"t": "vở: 0 + 3", "at": "nhập ba quyển", "icon": "data", "c": 2}, {"t": "sell(4), sell(5)", "at": "Bán bốn bút", "icon": "money", "c": 3}, {"t": "in ra gì?", "at": "Bốn dòng in ra", "icon": "question", "c": 6}]}
- beats: "bút có mười cây" → bút: 10, giá 5000; "nhập ba quyển" → vở: 0 + 3; "Bán bốn bút" → sell(4), sell(5); "Bốn dòng in ra" → in ra gì?

## Scene 20 — Chạy product

- type: terminal
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thu hai mươi nghìn. Bán năm quyển vở không được vì chỉ còn ba. Sau đó bút còn sáu, còn vở vẫn là ba, vì lần bán hỏng không trừ gì. Bán bút cũng không đụng tới kho vở. Tiền thu là bốn cây bút nhân giá năm nghìn."
- slots: {"terminal.command": "python3 product.py", "terminal.stdout": "Thu: 20000\nKhông bán được: chỉ còn 3 vở\nbút: còn 6\nvở: còn 3"}

## Scene 21 — Đoán khi nào cần lớp

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đọc một danh sách nhiệt độ rồi in ra, không có quy tắc hay thao tác nào đi kèm. Có nên viết class cho mỗi dòng nhiệt độ không, hay dùng thứ gì gọn hơn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán khi nào cần lớp", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "đọc rồi in", "at": "rồi in ra", "icon": "file", "c": 1}, {"t": "không có quy tắc", "at": "không có quy tắc", "icon": "data", "c": 2}, {"t": "cần class?", "at": "Có nên viết class", "icon": "question", "c": 6}]}
- beats: "rồi in ra" → đọc rồi in; "không có quy tắc" → không có quy tắc; "Có nên viết class" → cần class?

## Scene 22 — Khi nào cần lớp

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chưa cần. Dữ liệu chỉ đọc rồi in thì dict hoặc tuple là đủ. Khi có dữ liệu và các thao tác luôn đi cùng nó, như kho hàng với việc nhập và bán, thì viết lớp là đáng công. Ví dụ mỗi dòng chỉ là một cặp giờ và độ thì tuple gọn hơn."
- slots: {"board.layout": "versus", "board.title": "Khi nào cần lớp", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "dict / tuple", "at": "Chưa cần", "icon": "file", "c": 2, "l": ["chỉ đọc, in"]}, {"t": "class", "at": "Khi có dữ liệu", "icon": "check", "c": "ok", "l": ["dữ liệu + thao tác"]}]}
- beats: "Chưa cần" → dict / tuple; "Khi có dữ liệu" → class

## Scene 23 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không phải gì cũng cần một lớp!"
- slots: {"react.pose": "shrug", "react.caption": "Không phải gì cũng *cần lớp*!"}

## Scene 24 — Đoán chỗ trống

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm lớp Playlist. Init đặt tên, rồi tạo danh sách bài rỗng. Phương thức total minutes viết ở chỗ khác cần đọc danh sách đó. Danh sách phải cất vào đâu để nó thấy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chỗ trống", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "__init__: tạo list", "at": "Init đặt tên", "icon": "file", "c": 1}, {"t": "total_minutes cần đọc", "at": "cần đọc danh sách", "icon": "search", "c": 2}, {"t": "cất vào đâu?", "at": "cất vào đâu", "icon": "question", "c": 6}]}
- beats: "Init đặt tên" → __init__: tạo list; "cần đọc danh sách" → total_minutes cần đọc; "cất vào đâu" → cất vào đâu?

## Scene 25 — Lớp Playlist

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cất vào self chấm songs. Thêm bài thì append một cặp tên và số giây. total minutes cộng số giây rồi chia lấy phần nguyên cho sáu mươi, nên bốn trăm năm mươi giây thành bảy phút. Playlist thư giãn chưa thêm bài nào nên ra không."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/we_do_playlist.py", "code.highlight": "1-7,9-13,20-21", "code.lang": "python", "code.output": "Tập trung 7\nThư giãn 0"}

## Scene 26 — Đoán quên self

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lớp Lamp khai báo turn on với ngoặc rỗng, không có self. Bạn tạo lamp rồi gọi lamp chấm turn on, cũng ngoặc rỗng. Hai bên đều không có gì, vậy sao vẫn lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán quên self", "board.kicker": "TÌM LỖI", "board.items": [{"t": "def turn_on():", "at": "khai báo turn on", "icon": "file", "c": 1}, {"t": "lamp.turn_on()", "at": "gọi lamp chấm", "icon": "pencil", "c": 2}, {"t": "sao lỗi?", "at": "sao vẫn lỗi", "icon": "question", "c": 6}]}
- beats: "khai báo turn on" → def turn_on():; "gọi lamp chấm" → lamp.turn_on(); "sao vẫn lỗi" → sao lỗi?

## Scene 27 — Quên self

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vì lamp chấm turn on tự đưa lamp vào làm đối số đầu tiên, trong khi hàm khai báo không nhận gì. Lỗi nói nhận không đối số mà được đưa một. Thêm self vào ngoặc của def turn on là chạy được."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/broken_no_self.py", "code.highlight": "2,6-7", "code.lang": "python", "code.output": "TypeError: Lamp.turn_on() takes 0 positional arguments but 1 was given"}

## Scene 28 — Đoán quên self chấm

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi thứ hai. Init của Lamp nhận color rồi viết color bằng color. Sau đó in Lamp vàng chấm color. Dòng gán chạy êm, vậy lúc in thì thấy chữ vàng không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán quên self chấm", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "color = color", "at": "viết color bằng color", "icon": "pencil", "c": 1}, {"t": "Lamp(\"vàng\").color", "at": "in Lamp vàng", "icon": "bulb", "c": 2}, {"t": "thấy vàng không?", "at": "thấy chữ vàng không", "icon": "question", "c": 6}]}
- beats: "viết color bằng color" → color = color; "in Lamp vàng" → Lamp("vàng").color; "thấy chữ vàng không" → thấy vàng không?

## Scene 29 — Quên self chấm

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Python báo đối tượng Lamp không có thuộc tính color. Dòng gán chỉ gán biến cục bộ cho chính nó, hết hàm là mất. Sửa thành self chấm color bằng color thì đối tượng mới giữ được. Đọc lỗi AttributeError thì nhìn lại init trước."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/broken_missing_attribute.py", "code.highlight": "2-3,6", "code.lang": "python", "code.output": "AttributeError: 'Lamp' object has no attribute 'color'"}

## Scene 30 — Đoán list chung

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lớp Playlist này đặt songs bằng list rỗng ngay dưới dòng class, ngoài mọi phương thức. Tạo focus và relax, chỉ thêm bài Mưa vào focus. relax chấm songs in ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán list chung", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "class Playlist: songs = []", "at": "đặt songs bằng list rỗng", "icon": "file", "c": 1}, {"t": "focus.add(\"Mưa\")", "at": "chỉ thêm bài Mưa", "icon": "plug", "c": 2}, {"t": "relax.songs = ?", "at": "in ra gì", "icon": "question", "c": 6}]}
- beats: "đặt songs bằng list rỗng" → class Playlist: songs = []; "chỉ thêm bài Mưa" → focus.add("Mưa"); "in ra gì" → relax.songs = ?

## Scene 31 — List ở mức lớp

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In ra list có bài Mưa, dù relax chưa thêm gì. Tên gán ngoài phương thức là thuộc tính của lớp, mọi đối tượng dùng chung một list. Cách sửa: tạo self chấm songs trong init. Đoạn này không báo lỗi gì cả."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/wrong_shared_list.py", "code.highlight": "1-2,8-11", "code.lang": "python", "code.output": "['Mưa']"}

## Scene 32 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một cái list, hai người dùng chung!"
- slots: {"react.pose": "oops", "react.caption": "Một list, *hai người* chung!"}

## Scene 33 — Dùng chung khi nào

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thuộc tính của lớp không phải lúc nào cũng sai. Nó hợp với giá trị chung không đổi, ví dụ thuế tám phần trăm cho mọi món. Còn list và dict riêng của từng đối tượng phải tạo trong init. Nếu chúng khác nhau giữa các đối tượng thì đừng để ở mức lớp."
- slots: {"board.layout": "rows", "board.title": "Dùng chung khi nào", "board.kicker": "CHÚ Ý", "board.items": [{"t": "TAX_PERCENT = 8: chung", "at": "giá trị chung không đổi", "icon": "check", "c": "ok"}, {"t": "list, dict riêng: trong __init__", "at": "list và dict riêng", "icon": "warning", "c": "warn"}]}
- beats: "giá trị chung không đổi" → TAX_PERCENT = 8: chung; "list và dict riêng" → list, dict riêng: trong __init__

## Scene 34 — Đoán hai tên

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "a là một Box cỡ một. Viết b bằng a, rồi gán b chấm size bằng chín. Không có đối tượng nào được tạo thêm bằng tên lớp. Lúc này a chấm size là bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai tên", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "a = Box(1)", "at": "a là một Box", "icon": "data", "c": 1}, {"t": "b = a; b.size = 9", "at": "Viết b bằng a", "icon": "pencil", "c": 2}, {"t": "a.size = ?", "at": "a chấm size là", "icon": "question", "c": 6}]}
- beats: "a là một Box" → a = Box(1); "Viết b bằng a" → b = a; b.size = 9; "a chấm size là" → a.size = ?

## Scene 35 — Đáp án hai tên

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chín. b bằng a không sao chép, chỉ đặt thêm một tên cho cùng một đối tượng, giống như với list đã gặp. Muốn hai hộp riêng thì phải gọi Box hai lần. Sửa qua tên này thì đọc qua tên kia cũng thấy."
- slots: {"board.layout": "big", "board.title": "Đáp án hai tên", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "9", "s": "hai tên, một đối tượng", "at": "Chín.", "c": "ok"}]}
- beats: "Chín." → 9
- sound: sfx__ui__ding-success__v1 @ "Chín."

## Scene 36 — Tự làm Book

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Viết lớp Book có title và pages, thêm phương thức is long trả True khi trên ba trăm trang. Thân hàm chỉ cần một dòng. Dòng đó viết gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm Book", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Book(title, pages)", "at": "có title và pages", "icon": "file", "c": 1}, {"t": "is_long(): trên 300", "at": "trên ba trăm trang", "icon": "data", "c": 2}, {"t": "một dòng gì?", "at": "Dòng đó viết gì", "icon": "question", "c": 6}]}
- beats: "có title và pages" → Book(title, pages); "trên ba trăm trang" → is_long(): trên 300; "Dòng đó viết gì" → một dòng gì?

## Scene 37 — Đáp án Book

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Return self chấm pages lớn hơn ba trăm. Phép so sánh đã cho True hoặc False, không cần if. Sách một trăm hai mươi trang in False, sách bốn trăm năm mươi trang in True. Sách đúng ba trăm trang thì chưa tính là dài."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/you_do_1_book.py", "code.highlight": "1-7,10-11", "code.lang": "python", "code.output": "False\nTrue"}

## Scene 38 — Tự làm Counter

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài hai. Lớp Counter bắt đầu từ không, có increase và reset. Tăng bộ thứ nhất hai lần, bộ thứ hai một lần, rồi reset bộ thứ nhất. Hai giá trị in ra là bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm Counter", "board.kicker": "TỰ LÀM", "board.items": [{"t": "first: +1, +1, reset", "at": "bộ thứ nhất hai lần", "icon": "repeat", "c": 1}, {"t": "second: +1", "at": "bộ thứ hai một lần", "icon": "data", "c": 2}, {"t": "in ra mấy?", "at": "Hai giá trị in ra", "icon": "question", "c": 6}]}
- beats: "bộ thứ nhất hai lần" → first: +1, +1, reset; "bộ thứ hai một lần" → second: +1; "Hai giá trị in ra" → in ra mấy?

## Scene 39 — Đáp án Counter

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không rồi một. reset chỉ đặt value của chính đối tượng được gọi về không, bộ thứ hai không bị đụng tới, vì mỗi bộ đếm cất value riêng trong self của nó. Hai đối tượng cùng một khuôn nhưng dữ liệu tách nhau."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/you_do_2_counter.py", "code.highlight": "1-9,12-19", "code.lang": "python", "code.output": "0\n1"}

## Scene 40 — Tự làm nhiệt độ

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài ba. Thermostat chỉ cho nhiệt độ từ mười sáu đến ba mươi. Đang hai mươi tám, gọi change một rồi change năm. Sau lần gọi thứ hai, target là bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm nhiệt độ", "board.kicker": "TỰ LÀM", "board.items": [{"t": "target = 28", "at": "Đang hai mươi tám", "icon": "data", "c": 1}, {"t": "change(1), change(5)", "at": "gọi change một", "icon": "repeat", "c": 2}, {"t": "target = ?", "at": "target là bao nhiêu", "icon": "question", "c": 6}]}
- beats: "Đang hai mươi tám" → target = 28; "gọi change một" → change(1), change(5); "target là bao nhiêu" → target = ?

## Scene 41 — Đáp án nhiệt độ

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn là hai mươi chín. change tính giá trị mới vào new target trước, kiểm khoảng cho phép, ngoài khoảng thì ném ValueError. Chỉ khi qua được kiểm tra mới gán vào self. Vì thế giá trị cũ được giữ nguyên khi lỗi."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/you_do_3_temperature.py", "code.highlight": "5-9,12-19", "code.lang": "python", "code.output": "29\nLỗi: nhiệt độ phải từ 16 đến 30\n29"}

## Scene 42 — Tự làm giỏ hàng

- type: board
- duration: 16.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Cart chứa các dòng gồm tên, giá, số lượng. Mỗi dòng trong giỏ tính là một món. Thêm bút năm nghìn mua hai, vở mười hai nghìn mua ba, rồi print giỏ. dunder str trả về chuỗi ghi mấy món, bao nhiêu đồng?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm giỏ hàng", "board.kicker": "TỰ LÀM", "board.items": [{"t": "bút: 5000 × 2", "at": "bút năm nghìn", "icon": "money", "c": 1}, {"t": "vở: 12000 × 3", "at": "vở mười hai nghìn", "icon": "money", "c": 2}, {"t": "print(cart) = ?", "at": "rồi print giỏ", "icon": "question", "c": 6}]}
- beats: "bút năm nghìn" → bút: 5000 × 2; "vở mười hai nghìn" → vở: 12000 × 3; "rồi print giỏ" → print(cart) = ?

## Scene 43 — Đáp án giỏ hàng

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai món, bốn mươi sáu nghìn đồng. Món ở đây là số dòng trong giỏ, nên lấy len của lines, được hai, chứ không cộng số lượng bút với vở. dunder str gọi lại self chấm total để khỏi tính hai lần ở hai chỗ."
- slots: {"code.file": "tracks/python/core/L1-junior/027-classes/code/you_do_4_cart.py", "code.highlight": "8-15,18-21", "code.lang": "python", "code.output": "2 món, 46000 đồng"}

## Scene 44 — Ôn nhanh

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. self là cái gì? Muốn phương thức khác đọc được dữ liệu thì cất thế nào? Và list riêng của mỗi đối tượng tạo ở đâu? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "self là gì?", "at": "self là cái gì", "icon": "question", "c": 1}, {"t": "cất dữ liệu thế nào?", "at": "cất thế nào", "icon": "question", "c": 2}, {"t": "list riêng tạo ở đâu?", "at": "tạo ở đâu", "icon": "question", "c": 3}]}
- beats: "self là cái gì" → self là gì?; "cất thế nào" → cất dữ liệu thế nào?; "tạo ở đâu" → list riêng tạo ở đâu?

## Scene 45 — Tóm lại

- type: summary
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Lớp là khuôn, đối tượng là sản phẩm. self là đối tượng đang xử lý, dữ liệu cất ở self mới giữ được. Phương thức kiểm trước sửa sau. List riêng tạo trong init. In đối tượng cho dễ đọc thì viết dunder str."
- slots: {"summary.points": ["Lớp là khuôn, đối tượng là sản phẩm", "Cất dữ liệu vào self.tên", "Phương thức: kiểm trước, sửa sau", "List, dict riêng: tạo trong __init__"]}

## Scene 46 — Bài tiếp

- type: cta
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xe máy và ô tô gửi trong bãi đều có biển số và giờ vào, chỉ khác cách tính phí. Viết hai lớp riêng thì phần chung bị chép đôi. Làm sao viết phần chung một lần? Bài tiếp theo: kế thừa và đa hình. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Kế thừa và đa hình"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 15 | sfx__ui__ding-success__v1 | "Chỗ gọi cộng dồn" |
| 35 | sfx__ui__ding-success__v1 | "Chín." |
