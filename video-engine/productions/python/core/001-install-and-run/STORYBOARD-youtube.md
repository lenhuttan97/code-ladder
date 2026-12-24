---
format: youtube
lesson: tracks/python/core/L1-junior/001-install-and-run/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn cài xong Python, gõ một lệnh, và máy bảo không tìm thấy. Hoặc gõ y như sách mà màn hình vẫn báo lỗi. Kẹt ở đâu?"
- slots: {"hook.text": "Cài rồi, sao chưa chạy?"}

## Scene 2 — Hứa

- type: title
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn cài được Python và kiểm tra nó, chạy được chương trình đầu tiên bằng hai cách, và đọc được hai loại lỗi đầu tiên để tự sửa. Làm tới đâu chắc tới đó. Ta đi từng bước một."
- slots: {"title.kicker": "PYTHON #001", "title.title": "Chạy Python lần đầu", "title.sub": "cài → chạy → đọc lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Nhắc lại: bếp ăn

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài trước ta có hình ảnh này: file đuôi chấm pi y là tờ công thức, còn trình thông dịch là đầu bếp đọc và làm theo. Máy chưa có đầu bếp thì việc đầu tiên là mời một người vào."
- slots: {"board.layout": "flow", "board.title": "Nhắc lại: bếp ăn", "board.kicker": "BÀI TRƯỚC", "board.items": [{"t": "Công thức", "s": "file .py", "at": "tờ công thức", "icon": "file"}, {"t": "Đầu bếp", "s": "trình thông dịch", "at": "là đầu bếp", "icon": "person"}, {"t": "Cài Python", "s": "mời đầu bếp", "at": "mời một người vào", "icon": "plug", "c": "ok"}]}
- beats: "tờ công thức" → Công thức; "là đầu bếp" → Đầu bếp; "mời một người vào" → Cài Python

## Scene 5 — Một dòng chạy thử

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem trước một ví dụ thật. Bạn viết đúng một dòng, bảo máy in ra lời xin chào. Chạy dòng đó, màn hình hiện ngay chữ Xin chào. Lát nữa bạn sẽ tự cài Python rồi tự gõ đúng dòng này."
- slots: {"board.layout": "flow", "board.title": "Một dòng, một lời chào", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "print(\"Xin chào\")", "s": "bạn viết", "at": "đúng một dòng", "icon": "pencil"}, {"t": "Chạy", "s": "máy đọc và làm", "at": "Chạy dòng đó", "icon": "gear"}, {"t": "Xin chào", "s": "trên màn hình", "at": "hiện ngay", "icon": "check", "c": "ok"}]}
- beats: "đúng một dòng" → print("Xin chào"); "Chạy dòng đó" → Chạy; "hiện ngay" → Xin chào
- sound: sfx__ui__ding-success__v1 @ "hiện ngay"

## Scene 6 — Bản nào đang mới

- type: board
- duration: 16.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bây giờ cài đặt. Học mới thì chọn bản ba, vì bản hai đã hết được hỗ trợ. Lúc làm video này, bản ổn định mới nhất trên trang chủ là ba chấm mười lăm chấm ba. Bản ba chấm mười bốn vẫn được sửa lỗi. Code của cả loạt bài được chạy thử trên bản ba chấm mười bốn, nên bạn dùng bản đó cũng theo được."
- slots: {"board.layout": "rows", "board.title": "Cài bản nào?", "board.kicker": "PHIÊN BẢN", "board.items": [{"t": "Bản 3", "s": "bản hai đã nghỉ", "at": "chọn bản ba", "c": "ok"}, {"t": "3.15.3", "s": "bản ổn định, 8/12/2026", "at": "ba chấm mười lăm chấm ba", "c": "ok"}, {"t": "3.14", "s": "vẫn được sửa lỗi", "at": "Bản ba chấm mười bốn", "c": 1}], "board.note": "Nguồn: python.org/downloads"}
- beats: "chọn bản ba" → Bản 3; "ba chấm mười lăm chấm ba" → 3.15.3; "Bản ba chấm mười bốn" → 3.14

## Scene 7 — Ba hệ máy

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách cài tùy máy. Windows thì tải trình quản lý cài đặt Python từ trang chủ. Máy Mac thì tải gói cài rồi bấm đúp. Linux thì dùng trình quản lý gói có sẵn của hệ máy. Lệnh chi tiết mình để ở phần mô tả."
- slots: {"board.layout": "cards", "board.title": "Ba hệ máy, ba cách", "board.kicker": "CÀI ĐẶT", "board.items": [{"t": "Windows", "s": "Python install manager", "at": "Windows thì tải", "icon": "plug"}, {"t": "macOS", "s": "gói .pkg, bấm đúp", "at": "Máy Mac", "icon": "plug"}, {"t": "Linux", "s": "trình quản lý gói", "at": "Linux thì dùng", "icon": "gear"}]}
- beats: "Windows thì tải" → Windows; "Máy Mac" → macOS; "Linux thì dùng" → Linux

## Scene 8 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba hệ máy, mỗi nơi một lối cài!"
- slots: {"react.pose": "point", "react.caption": "Mỗi máy *một lối cài*!"}

## Scene 9 — Đoán cài trên Linux

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn dùng Linux, và một bài trên mạng bảo tải file đuôi chấm e x e về bấm đúp. Làm theo có được không, và nên cài Python bằng cách nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cài trên Linux", "board.kicker": "THỬ NGHĨ", "board.items": [{"t": "máy chạy Linux", "at": "dùng Linux", "icon": "gear", "c": 1}, {"t": "\"tải file .exe\"", "at": "bảo tải file", "icon": "chat", "c": "warn"}, {"t": "cài cách nào?", "at": "bằng cách nào", "icon": "question", "c": 6}]}
- beats: "dùng Linux" → máy chạy Linux; "bảo tải file" → "tải file .exe"; "bằng cách nào" → cài cách nào?

## Scene 10 — Đáp án Linux

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không được. File đuôi chấm e x e là của Windows. Trên Linux, bạn gọi trình quản lý gói của hệ máy, ví dụ sudo apt install python ba, và không cần tự biên dịch gì cả. Python ở đó đã được đóng gói sẵn."
- slots: {"board.layout": "versus", "board.title": "Đáp án Linux", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "file .exe", "at": "File đuôi chấm", "icon": "cross", "c": "err", "l": ["của Windows"]}, {"t": "trình quản lý gói", "at": "bạn gọi trình quản lý", "icon": "check", "c": "ok", "l": ["sudo apt install", "python3"]}]}
- beats: "File đuôi chấm" → file .exe; "bạn gọi trình quản lý" → trình quản lý gói

## Scene 11 — Hỏi phiên bản

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cài xong rồi thì kiểm tra. Mở cửa sổ gõ lệnh, gọi là terminal, rồi hỏi phiên bản: gõ python ba, gạch gạch version. Máy trả lời tên Python kèm một con số là xong, đó là bản đang cài trên máy bạn."
- slots: {"board.layout": "big", "board.title": "Kiểm tra đã cài chưa", "board.kicker": "MỘT LỆNH", "board.items": [{"t": "Hỏi bản", "s": "python3 --version", "at": "gõ python ba", "c": 1}, {"t": "3.14.4", "s": "tên Python kèm số bản", "at": "kèm một con số", "c": 2}]}
- beats: "gõ python ba" → Hỏi bản; "kèm một con số" → 3.14.4

## Scene 12 — Máy không tìm thấy

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nếu máy báo không tìm thấy lệnh, đừng hoảng. Trước tiên mở một cửa sổ mới rồi thử lại. Vẫn lỗi thì cài lại, và bật tuỳ chọn thêm Python vào PATH. Đó là danh sách những chỗ máy đi tìm lệnh mỗi khi bạn gõ."
- slots: {"board.layout": "flow", "board.title": "Lỡ máy không thấy?", "board.kicker": "GỠ RỐI", "board.items": [{"t": "Không thấy lệnh", "at": "không tìm thấy lệnh", "icon": "warning", "c": "err"}, {"t": "Mở cửa sổ mới", "s": "thử lại", "at": "mở một cửa sổ mới", "icon": "repeat"}, {"t": "Cài lại, bật PATH", "s": "danh sách chỗ tìm lệnh", "at": "cài lại", "icon": "gear", "c": "ok"}]}
- beats: "không tìm thấy lệnh" → Không thấy lệnh; "mở một cửa sổ mới" → Mở cửa sổ mới; "cài lại" → Cài lại, bật PATH

## Scene 13 — Đoán lệnh trên Windows

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn dùng Windows. Gõ python ba kèm gạch gạch version thì máy bảo không nhận ra lệnh. Trước khi cài lại, còn hai tên lệnh nào đáng thử?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lệnh trên Windows", "board.kicker": "THỬ NGHĨ", "board.items": [{"t": "Windows", "at": "dùng Windows", "icon": "plug", "c": 1}, {"t": "python3: không nhận ra", "at": "không nhận ra lệnh", "icon": "warning", "c": "err"}, {"t": "thử tên nào?", "at": "tên lệnh nào", "icon": "question", "c": 6}]}
- beats: "dùng Windows" → Windows; "không nhận ra lệnh" → python3: không nhận ra; "tên lệnh nào" → thử tên nào?

## Scene 14 — Đáp án tên lệnh

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử py, hoặc python không có số ba. Windows đôi khi đặt tên lệnh như thế. Một trong các lệnh trả về số bản là bạn đã cài đúng, từ đó dùng tên lệnh ấy. Lệnh chạy file cũng dùng đúng tên đó."
- slots: {"board.layout": "versus", "board.title": "Đáp án tên lệnh", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "py --version", "at": "Thử py", "icon": "check", "c": "ok", "l": ["Windows hay dùng"]}, {"t": "python --version", "at": "hoặc python", "icon": "check", "c": 1, "l": ["cũng thử được"]}]}
- beats: "Thử py" → py --version; "hoặc python" → python --version

## Scene 15 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cài được rồi, giờ chạy thôi!"
- slots: {"react.pose": "cheer", "react.caption": "Cài xong, *chạy* thôi!"}

## Scene 16 — Hai nơi để gõ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hai nơi để viết code. Một là R E P L: gõ từng dòng, Enter một cái là thấy kết quả ngay, hợp để thử nhanh. Hai là file: viết nhiều dòng, lưu lại, rồi chạy cả file. Đó là cách viết chương trình thật."
- slots: {"board.layout": "versus", "board.title": "REPL hay file?", "board.kicker": "HAI CÁCH", "board.items": [{"t": "REPL", "at": "Một là R E P L", "icon": "chat", "c": 1, "l": ["Gõ một dòng", "thấy kết quả ngay", "để thử nhanh"]}, {"t": "File .py", "at": "Hai là file", "icon": "file", "c": 2, "l": ["Nhiều dòng", "lưu lại rồi chạy", "chương trình thật"]}]}
- beats: "Một là R E P L" → REPL; "Hai là file" → File .py

## Scene 17 — Terminal ở đâu

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cả hai cách đều bắt đầu từ cửa sổ gõ lệnh. Trên Mac và Linux, nó tên là Terminal. Trên Windows, bạn mở PowerShell. Muốn chạy một file thì mở cửa sổ ngay tại thư mục đang chứa file đó."
- slots: {"board.layout": "versus", "board.title": "Terminal ở đâu", "board.kicker": "TRƯỚC KHI GÕ", "board.items": [{"t": "Mac, Linux", "at": "Trên Mac và Linux", "icon": "gear", "c": 1, "l": ["Terminal"]}, {"t": "Windows", "at": "Trên Windows", "icon": "plug", "c": 2, "l": ["PowerShell"]}]}
- beats: "Trên Mac và Linux" → Mac, Linux; "Trên Windows" → Windows

## Scene 18 — Vào và ra REPL

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn vào R E P L, gõ python ba rồi Enter. Ba dấu lớn hơn hiện ra, đó là lời mời bạn gõ. Gõ lệnh in lời chào, nó in ra ngay, khỏi cần lưu file nào. Muốn ra thì gõ lệnh exit."
- slots: {"board.layout": "chat", "board.title": "Vào, thử, rồi ra", "board.kicker": "LÀM THỬ", "board.items": [{"t": "python3", "at": "gõ python ba", "who": "you"}, {"t": ">>> print(\"Xin chào\")", "at": "lệnh in lời chào", "who": "you"}, {"t": "Xin chào", "at": "in ra ngay", "who": "ai", "mark": "ok"}, {"t": "exit()", "at": "lệnh exit", "who": "you"}]}
- beats: "gõ python ba" → python3; "lệnh in lời chào" → >>> print("Xin chào"); "in ra ngay" → Xin chào; "lệnh exit" → exit()

## Scene 19 — Đoán cách thoát khác

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đang ở trong R E P L mà quên mất lệnh exit. Đóng cả cửa sổ thì được, nhưng còn một tổ hợp phím để thoát. Trên Mac, Linux và trên Windows, tổ hợp đó có giống nhau không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cách thoát khác", "board.kicker": "THỬ NGHĨ", "board.items": [{"t": ">>> đang mở", "at": "đang ở trong", "icon": "chat", "c": 1}, {"t": "Mac, Linux", "at": "Trên Mac", "icon": "gear", "c": 2}, {"t": "Windows", "at": "trên Windows", "icon": "plug", "c": 3}, {"t": "giống nhau?", "at": "có giống nhau", "icon": "question", "c": 6}]}
- beats: "đang ở trong" → >>> đang mở; "Trên Mac" → Mac, Linux; "trên Windows" → Windows; "có giống nhau" → giống nhau?

## Scene 20 — Đáp án thoát REPL

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không giống. Trên Mac và Linux, giữ Ctrl rồi bấm D. Trên Windows, giữ Ctrl rồi bấm Z, sau đó Enter. Còn lệnh exit có ngoặc thì ở đâu cũng dùng được, nên nhớ nó trước. Thoát xong là về lại cửa sổ lệnh thường."
- slots: {"board.layout": "versus", "board.title": "Đáp án thoát REPL", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Mac, Linux", "at": "Trên Mac và Linux", "icon": "gear", "c": 1, "l": ["Ctrl-D"]}, {"t": "Windows", "at": "Trên Windows", "icon": "plug", "c": 2, "l": ["Ctrl-Z, Enter"]}], "board.verdict": "exit() dùng được ở mọi máy", "board.verdict_at": "lệnh exit"}
- beats: "Trên Mac và Linux" → Mac, Linux; "Trên Windows" → Windows

## Scene 21 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Quên phím thì cứ gõ exit thôi!"
- slots: {"react.pose": "shrug", "react.caption": "Quên phím thì *gõ exit*!"}

## Scene 22 — Việc nào dùng cái nào?

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chọn thử nhé. Việc một: xem mười bảy nhân hai mươi ba bằng mấy. Việc hai: viết chương trình tính tiền chợ, mai còn dùng lại. Việc nào dùng R E P L, việc nào dùng file?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Việc nào dùng cái nào?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "17 × 23 = ?", "at": "Việc một", "icon": "bulb", "c": 1}, {"t": "tính tiền chợ, mai dùng lại", "at": "Việc hai", "icon": "file", "c": 2}, {"t": "REPL hay file?", "at": "Việc nào dùng", "icon": "question", "c": 6}]}
- beats: "Việc một" → 17 × 23 = ?; "Việc hai" → tính tiền chợ, mai dùng lại; "Việc nào dùng" → REPL hay file?

## Scene 23 — Nhanh thì REPL, lâu dài thì file

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phép nhân thì gõ trong R E P L, Enter là thấy ba trăm chín mươi mốt. Tính tiền chợ thì viết vào file, lưu lại, mai mở ra chạy tiếp. Gõ trong R E P L rồi đóng cửa sổ là phải gõ lại."
- slots: {"board.layout": "flow", "board.title": "Nhanh thì REPL, lâu dài thì file", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "REPL: 391", "at": "Phép nhân", "icon": "chat", "c": 1}, {"t": "File: tiền chợ", "at": "Tính tiền chợ", "icon": "file", "c": 2}, {"t": "Lưu và chạy lại", "at": "lưu lại", "icon": "repeat", "c": "ok"}]}
- beats: "Phép nhân" → REPL: 391; "Tính tiền chợ" → File: tiền chợ; "lưu lại" → Lưu và chạy lại

## Scene 24 — Chương trình đầu tiên

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ là chương trình đầu tiên. Mở một file mới, đặt tên hello. Viết một dòng gọi hàm print, bên trong là lời chào đặt trong dấu nháy. Lưu lại, rồi chạy file đó. Lời chào hiện ra, còn dấu nháy thì không."
- slots: {"board.layout": "flow", "board.title": "Viết lời chào đầu tiên", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "hello.py", "s": "file mới", "at": "đặt tên hello", "icon": "file"}, {"t": "print(\"Xin chào\")", "s": "một dòng code", "at": "gọi hàm print", "icon": "pencil"}, {"t": "Chạy file", "s": "trong terminal", "at": "chạy file đó", "icon": "gear"}, {"t": "Xin chào", "s": "không có dấu nháy", "at": "Lời chào hiện ra", "icon": "check", "c": "ok"}]}
- beats: "đặt tên hello" → hello.py; "gọi hàm print" → print("Xin chào"); "chạy file đó" → Chạy file; "Lời chào hiện ra" → Xin chào
- sound: sfx__ui__ding-success__v1 @ "Lời chào hiện ra"

## Scene 25 — Từ khoá trong một dòng

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong một dòng đó có ba thứ. Hàm là một việc làm sẵn, ở đây là in ra. Chuỗi là đoạn chữ đặt trong dấu nháy. Câu lệnh là một chỉ dẫn trọn vẹn cho máy. Cả dòng vừa viết chính là một câu lệnh."
- slots: {"board.layout": "cards", "board.title": "Ba từ cần nhớ", "board.kicker": "THUẬT NGỮ", "board.items": [{"t": "Hàm", "s": "việc làm sẵn, như print", "at": "Hàm là", "icon": "gear"}, {"t": "Chuỗi", "s": "chữ trong dấu nháy", "at": "Chuỗi là", "icon": "chat"}, {"t": "Câu lệnh", "s": "một chỉ dẫn trọn vẹn", "at": "Câu lệnh là", "icon": "file"}]}
- beats: "Hàm là" → Hàm; "Chuỗi là" → Chuỗi; "Câu lệnh là" → Câu lệnh

## Scene 26 — Đoán thứ tự

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử ngay. File có hai dòng in: dòng đầu in xin chào, dòng sau in tạm biệt. Bấm dừng và đoán xem màn hình hiện gì, theo thứ tự nào."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Máy sẽ in gì?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Dòng 1: in Xin chào", "at": "in xin chào", "icon": "file", "c": 1}, {"t": "Dòng 2: in Tạm biệt", "at": "in tạm biệt", "icon": "file", "c": 2}, {"t": "Màn hình hiện gì?", "at": "đoán xem màn hình", "icon": "question", "c": 6}]}
- beats: "in xin chào" → Dòng 1: in Xin chào; "in tạm biệt" → Dòng 2: in Tạm biệt; "đoán xem màn hình" → Màn hình hiện gì?

## Scene 27 — Đáp án thứ tự

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án: xin chào trước, tạm biệt sau, mỗi lời một dòng. Python đọc file từ trên xuống, xong lệnh này mới sang lệnh kế. Đổi chỗ hai dòng trong file thì thứ tự in trên màn hình cũng đổi theo."
- slots: {"board.layout": "flow", "board.title": "Từ trên xuống dưới", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Xin chào", "at": "xin chào trước", "icon": "check", "c": "ok"}, {"t": "Tạm biệt", "at": "tạm biệt sau", "icon": "check", "c": "ok"}]}
- beats: "xin chào trước" → Xin chào; "tạm biệt sau" → Tạm biệt

## Scene 28 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi chỗ dòng là đổi thứ tự!"
- slots: {"react.pose": "point", "react.caption": "Đổi dòng, *đổi* thứ tự!"}

## Scene 29 — Tự giới thiệu

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tự viết hai dòng của riêng bạn. Dòng đầu cho máy in tên bạn, dòng sau in chuyện bạn đang học Python. Lưu vào một file rồi chạy. Bấm dừng, làm xong hãy xem tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đến lượt bạn viết", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Dòng 1: tên bạn", "at": "Dòng đầu", "icon": "person", "c": 1}, {"t": "Dòng 2: đang học Python", "at": "dòng sau", "icon": "book", "c": 2}, {"t": "Lưu rồi chạy", "at": "Lưu vào", "icon": "gear", "c": 6}]}
- beats: "Dòng đầu" → Dòng 1: tên bạn; "dòng sau" → Dòng 2: đang học Python; "Lưu vào" → Lưu rồi chạy

## Scene 30 — Đáp án tự giới thiệu

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một đáp án mẫu: hai lệnh print. Lệnh đầu in câu Mình tên là Code Ladder. Lệnh sau in câu Mình đang học lập trình Python. Bạn đổi thành tên mình là được. Màn hình hiện đúng hai dòng, đúng thứ tự bạn viết."
- slots: {"board.layout": "rows", "board.title": "So với bài của bạn", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Mình tên là Code Ladder.", "at": "Lệnh đầu", "icon": "person", "c": 1}, {"t": "Mình đang học lập trình Python.", "at": "Lệnh sau", "icon": "book", "c": 2}, {"t": "Hai dòng hiện ra", "at": "đúng hai dòng", "icon": "check", "c": "ok"}]}
- beats: "Lệnh đầu" → Mình tên là Code Ladder.; "Lệnh sau" → Mình đang học lập trình Python.; "đúng hai dòng" → Hai dòng hiện ra

## Scene 31 — Không cần dấu cuối dòng

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Để ý thêm hai điều nhỏ. Cuối dòng không cần dấu chấm phẩy, xuống dòng là hết câu lệnh. Còn chuỗi thì bọc bằng nháy kép hay nháy đơn đều được, miễn mở loại nào thì đóng đúng loại đó."
- slots: {"board.layout": "versus", "board.title": "Hai điều nhỏ", "board.kicker": "ĐỂ Ý", "board.items": [{"t": "Cuối dòng", "at": "Cuối dòng không cần", "icon": "pencil", "c": 1, "l": ["Không cần dấu ;", "Xuống dòng là hết"]}, {"t": "Dấu nháy", "at": "chuỗi thì bọc", "icon": "chat", "c": 2, "l": ["Nháy kép hoặc đơn", "Mở sao đóng vậy"]}]}
- beats: "Cuối dòng không cần" → Cuối dòng; "chuỗi thì bọc" → Dấu nháy

## Scene 32 — Cùng làm danh thiếp

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ cùng làm một tấm danh thiếp ba dòng. Dòng một in chữ danh thiếp làm tiêu đề. Dòng hai in tên. Dòng ba in lớp đang học. Mỗi dòng trên màn hình là một lệnh print, viết theo đúng thứ tự muốn hiện."
- slots: {"board.layout": "rows", "board.title": "Danh thiếp ba dòng", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "=== DANH THIẾP ===", "at": "chữ danh thiếp", "icon": "file", "c": 1}, {"t": "Tên: Code Ladder", "at": "in tên", "icon": "person", "c": 2}, {"t": "Lớp: Python L0", "at": "in lớp", "icon": "book", "c": 3}]}
- beats: "chữ danh thiếp" → === DANH THIẾP ===; "in tên" → Tên: Code Ladder; "in lớp" → Lớp: Python L0

## Scene 33 — Điền chỗ trống

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn. Dòng in tên đang thiếu phần trong ngoặc. Dòng in lớp lại thiếu tên hàm đứng trước ngoặc. Bạn điền gì vào mỗi chỗ? Bấm dừng, nói ra cả hai đáp án trước khi xem tiếp."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Bạn điền gì?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "print(____)", "at": "thiếu phần trong ngoặc", "icon": "question", "c": 6}, {"t": "Dòng in lớp: tên hàm?", "at": "thiếu tên hàm", "icon": "question", "c": 6}]}
- beats: "thiếu phần trong ngoặc" → print(____); "thiếu tên hàm" → Dòng in lớp: tên hàm?

## Scene 34 — Đáp án chỗ trống

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỗ thứ nhất là một chuỗi, tên đặt giữa hai dấu nháy. Chỗ thứ hai là print. Chỉ cần thiếu một dấu nháy, hoặc gõ print thành chữ P hoa, là máy báo lỗi hoặc ra kết quả lệch ngay."
- slots: {"board.layout": "rows", "board.title": "Hai chỗ đã điền", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "print(\"Tên: Code Ladder\")", "at": "là một chuỗi", "icon": "check", "c": "ok"}, {"t": "Chỗ hai: tên hàm print", "at": "Chỗ thứ hai", "icon": "check", "c": "ok"}, {"t": "Print: chữ hoa là sai", "at": "chữ P hoa", "icon": "cross", "c": "err"}]}
- beats: "là một chuỗi" → print("Tên: Code Ladder"); "Chỗ thứ hai" → Chỗ hai: tên hàm print; "chữ P hoa" → Print: chữ hoa là sai

## Scene 35 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chữ hoa thôi cũng hỏng!"
- slots: {"react.pose": "surprised", "react.caption": "Một chữ *hoa* cũng hỏng!"}

## Scene 36 — Lỗi đầu tiên: gõ sai

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới lỗi. Bạn gõ thiếu một chữ, print thành prnt. Máy báo Name Error, nghĩa là nó không biết cái tên đó là gì. Nó còn gợi ý luôn: có phải ý bạn là print không? Đọc hết dòng là thấy."
- slots: {"board.layout": "chat", "board.title": "Gõ thiếu một chữ", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "prnt(\"Xin chào\")", "at": "print thành prnt", "who": "you", "mark": "err"}, {"t": "NameError: name 'prnt' is not defined", "at": "Name Error", "who": "ai", "mark": "err"}, {"t": "Did you mean: 'print'?", "at": "ý bạn là print", "who": "ai", "mark": "ok"}]}
- beats: "print thành prnt" → prnt("Xin chào"); "Name Error" → NameError: name 'prnt' is not defined; "ý bạn là print" → Did you mean: 'print'?
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 37 — Tìm lỗi: lời chào

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn tìm lỗi. Dòng này in lời chào bạn, nhưng chạy là hỏng. Máy sẽ báo loại lỗi nào, ở dòng số mấy, và bạn sửa ra sao? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Dòng này sai ở đâu?", "board.kicker": "TÌM LỖI", "board.items": [{"t": "print(\"Chào bạn)", "at": "Dòng này", "icon": "search", "c": 6}, {"t": "Loại lỗi nào? Dòng mấy?", "at": "loại lỗi nào", "icon": "question", "c": 1}, {"t": "Sửa thế nào?", "at": "sửa ra sao", "icon": "pencil", "c": 2}]}
- beats: "Dòng này" → print("Chào bạn); "loại lỗi nào" → Loại lỗi nào? Dòng mấy?; "sửa ra sao" → Sửa thế nào?

## Scene 38 — Đáp án lời chào

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án: Syntax Error, nghĩa là viết sai cú pháp, ở dòng số một. Máy báo chuỗi chưa kết thúc, vì dấu nháy mở ra mà chưa đóng. Sửa bằng cách thêm một dấu nháy kép ngay sau chữ bạn, trước dấu ngoặc đóng. Lỗi này bị bắt trước khi chạy, nên không dòng nào hiện ra."
- slots: {"board.layout": "rows", "board.title": "Thiếu một dấu nháy", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "SyntaxError, dòng 1", "at": "Syntax Error", "icon": "warning", "c": "err"}, {"t": "Chuỗi chưa đóng", "at": "chưa đóng", "icon": "lock", "c": "warn"}, {"t": "Thêm nháy sau chữ bạn", "at": "thêm một dấu nháy", "icon": "check", "c": "ok"}]}
- beats: "Syntax Error" → SyntaxError, dòng 1; "chưa đóng" → Chuỗi chưa đóng; "thêm một dấu nháy" → Thêm nháy sau chữ bạn
- sound: sfx__ui__ding-success__v1 @ "thêm một dấu nháy"

## Scene 39 — Chuyện gì xảy ra

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán tiếp nhé. File tên bai chấm pi y chỉ có một dòng, chép nguyên từ R E P L, còn cả ba dấu lớn hơn ở đầu. Bạn chạy file đó. Chữ Hi có hiện ra không? Vì sao?"
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Chữ Hi có hiện ra?", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": ">>> print(\"Hi\")", "at": "chỉ có một dòng", "icon": "file", "c": 6}, {"t": "Chạy file thì sao?", "at": "Bạn chạy file", "icon": "question", "c": 1}, {"t": "Vì sao?", "at": "Vì sao", "icon": "bulb", "c": 2}]}
- beats: "chỉ có một dòng" → >>> print("Hi"); "Bạn chạy file" → Chạy file thì sao?; "Vì sao" → Vì sao?

## Scene 40 — Đáp án chữ Hi

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không hiện. Máy báo Syntax Error, cú pháp không hợp lệ, ngay khi soát file. Ba dấu lớn hơn là của R E P L, nên trong file phải xoá đi, chỉ giữ lệnh print. Sửa xong chạy lại là thấy chữ Hi."
- slots: {"board.layout": "rows", "board.title": "Không hiện chữ nào", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không in gì cả", "at": "Không hiện", "icon": "cross", "c": "err"}, {"t": "SyntaxError: invalid syntax", "at": "Syntax Error", "icon": "warning", "c": "err"}, {"t": "Xoá ba dấu lớn hơn", "at": "phải xoá đi", "icon": "check", "c": "ok"}]}
- beats: "Không hiện" → Không in gì cả; "Syntax Error" → SyntaxError: invalid syntax; "phải xoá đi" → Xoá ba dấu lớn hơn

## Scene 41 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba dấu nhỏ mà gây chuyện!"
- slots: {"react.pose": "oops", "react.caption": "Ba dấu nhỏ, *lỗi* to!"}

## Scene 42 — Đoán dòng đầu có in không

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một file có hai dòng. Dòng đầu in xin chào, viết đúng. Dòng sau gõ thiếu chữ, thành prnt. Bạn chạy file. Chữ xin chào có hiện ra trước khi máy báo lỗi không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dòng đầu có in không", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "dòng 1: print đúng", "at": "Dòng đầu", "icon": "check", "c": 1}, {"t": "dòng 2: prnt", "at": "Dòng sau", "icon": "warning", "c": 6}, {"t": "dòng 1 có in?", "at": "có hiện ra", "icon": "question", "c": 6}]}
- beats: "Dòng đầu" → dòng 1: print đúng; "Dòng sau" → dòng 2: prnt; "có hiện ra" → dòng 1 có in?

## Scene 43 — Đáp án dòng đầu

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có. Python chạy dòng đầu, in xin chào, tới dòng hai mới gặp cái tên lạ và báo Name Error. Nếu dòng hai thiếu dấu nháy thì khác: không dòng nào được chạy. Thấy chữ in ra rồi vẫn có thể còn lỗi phía sau."
- slots: {"board.layout": "big", "board.title": "Đáp án dòng đầu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Có in", "s": "lỗi tới sau", "at": "Có. Python", "c": "ok"}]}
- beats: "Có. Python" → Có in
- sound: sfx__ui__ding-success__v1 @ "Có. Python"

## Scene 44 — Trước hay trong khi chạy

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai lỗi này khác nhau ở thời điểm. Syntax Error bị bắt ngay khi soát file, chưa dòng nào chạy. Name Error chỉ hiện khi đang chạy tới cái tên lạ đó. Nên đọc dòng lỗi từ đầu tới cuối là kỹ năng quan trọng nhất của người mới."
- slots: {"board.layout": "versus", "board.title": "Khác nhau lúc nào?", "board.kicker": "SO SÁNH", "board.items": [{"t": "SyntaxError", "at": "bị bắt ngay", "icon": "search", "c": 5, "l": ["Sai cách viết", "bắt trước khi chạy"]}, {"t": "NameError", "at": "Name Error chỉ hiện", "icon": "warning", "c": 3, "l": ["Tên không biết", "hiện lúc đang chạy"]}], "board.verdict": "Đọc hết dòng lỗi trước khi sửa", "board.verdict_at": "đọc dòng lỗi"}
- beats: "bị bắt ngay" → SyntaxError; "Name Error chỉ hiện" → NameError

## Scene 45 — Đọc dòng báo lỗi

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đọc dòng báo lỗi theo ba bước. Một, xem tên lỗi để biết loại. Hai, xem số dòng, máy chỉ ra chỗ nó vấp, có khi kèm dấu mũ ngay bên dưới. Ba, đọc phần giải thích, đôi khi có luôn gợi ý sửa."
- slots: {"board.layout": "flow", "board.title": "Đọc lỗi ba bước", "board.kicker": "KỸ NĂNG", "board.items": [{"t": "Tên lỗi", "s": "loại gì", "at": "xem tên lỗi", "icon": "search"}, {"t": "Số dòng và dấu ^", "s": "ở đâu", "at": "xem số dòng", "icon": "target"}, {"t": "Lời giải thích", "s": "sửa sao", "at": "đọc phần giải thích", "icon": "book"}]}
- beats: "xem tên lỗi" → Tên lỗi; "xem số dòng" → Số dòng và dấu ^; "đọc phần giải thích" → Lời giải thích

## Scene 46 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Lệnh nào hỏi bản Python đã cài? Hai cách chạy code khác nhau ra sao? Và lỗi nào bị bắt trước khi dòng đầu được chạy? Nói thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Hỏi bản bằng gì?", "at": "Lệnh nào hỏi bản", "icon": "question", "c": 1}, {"t": "Hai cách chạy?", "at": "Hai cách chạy", "icon": "question", "c": 2}, {"t": "Lỗi nào bắt trước?", "at": "lỗi nào bị bắt", "icon": "question", "c": 3}]}
- beats: "Lệnh nào hỏi bản" → Hỏi bản bằng gì?; "Hai cách chạy" → Hai cách chạy?; "lỗi nào bị bắt" → Lỗi nào bắt trước?

## Scene 47 — Tóm lại

- type: summary
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Cài theo hệ máy rồi hỏi bản để kiểm. Thử nhanh thì dùng R E P L, viết thật thì dùng file, và đừng chép ba dấu lớn hơn vào file. Gặp lỗi thì đọc cả dòng báo lỗi."
- slots: {"summary.points": ["Cài xong: python3 --version", "REPL thử, file làm thật", "Không chép >>> vào file", "Đọc cả dòng lỗi"]}

## Scene 48 — Bài tiếp

- type: cta
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình của bạn mới chỉ nói được câu có sẵn. Bài tiếp theo, mình dạy nó nhớ một giá trị bằng biến, rồi in ra nhiều thứ hơn. Nhớ tự gõ thử lời chào trước đã nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Biến và in ra màn hình"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "hiện ngay" |
| 24 | sfx__ui__ding-success__v1 | "Lời chào hiện ra" |
| 36 | sfx__ui__error-buzz__v1 | "Name Error" |
| 38 | sfx__ui__ding-success__v1 | "thêm một dấu nháy" |
| 43 | sfx__ui__ding-success__v1 | "Có. Python" |
