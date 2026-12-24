---
format: youtube
lesson: tracks/python/core/L0-beginner/001-install-and-run/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một ngôn ngữ lập trình nghe như tên một con rắn. Nhưng người đặt tên chẳng nghĩ gì tới rắn. Vậy ông nghĩ tới cái gì?"
- slots: {"hook.text": "Python: tên con rắn?"}

## Scene 2 — Hứa

- type: title
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đừng vội đoán, ta sẽ tới đó. Xem xong video này, bạn nói được Python là gì, biết máy chạy nó ra sao, chạy được chương trình đầu tiên, và đọc được hai loại lỗi đầu tiên để tự sửa."
- slots: {"title.kicker": "PYTHON #001", "title.title": "Chạy Python lần đầu", "title.sub": "hiểu → cài → chạy"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Python là gì

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python là một ngôn ngữ lập trình, tức là cách viết lệnh cho máy tính. Người ta gọi nó là bậc cao, vì gần với cách người nói hơn cách máy nghĩ. Nó đa mục đích, và khá dễ đọc."
- slots: {"board.layout": "cards", "board.title": "Python là gì?", "board.kicker": "MỘT CÂU", "board.items": [{"t": "Ngôn ngữ lập trình", "s": "cách viết lệnh cho máy", "at": "ngôn ngữ lập trình", "icon": "file"}, {"t": "Bậc cao", "s": "gần cách người nói", "at": "bậc cao", "icon": "person"}, {"t": "Đa mục đích", "s": "làm được nhiều loại việc", "at": "đa mục đích", "icon": "globe"}, {"t": "Dễ đọc", "s": "nhìn là đoán được ý", "at": "dễ đọc", "icon": "eye"}]}
- beats: "ngôn ngữ lập trình" → Ngôn ngữ lập trình; "bậc cao" → Bậc cao; "đa mục đích" → Đa mục đích; "dễ đọc" → Dễ đọc

## Scene 5 — Công thức và đầu bếp

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có thể hiểu thế này. Bạn viết công thức nấu ăn ra giấy, còn đầu bếp đọc và làm theo. Tờ giấy là file chứa code, đuôi chấm pi y. Đầu bếp là trình thông dịch, chương trình đọc và chạy code. Máy tính không tự hiểu tờ giấy, nên phải có đầu bếp trước."
- slots: {"board.layout": "flow", "board.title": "Giống như một bếp ăn", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Công thức", "s": "file đuôi .py", "at": "công thức nấu ăn", "icon": "file"}, {"t": "Đầu bếp", "s": "trình thông dịch", "at": "đầu bếp đọc", "icon": "person"}, {"t": "Món ăn", "s": "kết quả", "at": "làm theo", "icon": "check", "c": "ok"}]}
- beats: "công thức nấu ăn" → Công thức; "đầu bếp đọc" → Đầu bếp; "làm theo" → Món ăn

## Scene 6 — Một dòng chạy thử

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem trước một ví dụ thật. Bạn viết đúng một dòng, bảo máy in ra lời xin chào. Chạy dòng đó, màn hình hiện ngay chữ Xin chào. Lát nữa bạn sẽ tự cài Python rồi tự gõ đúng dòng này."
- slots: {"board.layout": "flow", "board.title": "Một dòng, một lời chào", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "print(\"Xin chào\")", "s": "bạn viết", "at": "đúng một dòng", "icon": "pencil"}, {"t": "Chạy", "s": "máy đọc và làm", "at": "Chạy dòng đó", "icon": "gear"}, {"t": "Xin chào", "s": "trên màn hình", "at": "hiện ngay", "icon": "check", "c": "ok"}]}
- beats: "đúng một dòng" → print("Xin chào"); "Chạy dòng đó" → Chạy; "hiện ngay" → Xin chào
- sound: sfx__ui__ding-success__v1 @ "hiện ngay"

## Scene 7 — Hai cái tên hay lẫn

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai cái tên hay bị lẫn. Python là ngôn ngữ, gồm cú pháp và quy tắc viết. Còn C Python là bản cài đặt phổ biến nhất của nó, viết bằng ngôn ngữ C. Lệnh bạn gõ thường chạy đúng bản này."
- slots: {"board.layout": "versus", "board.title": "Python và CPython", "board.kicker": "DỄ LẪN", "board.items": [{"t": "Python", "at": "Python là ngôn ngữ", "icon": "book", "c": 1, "l": ["Ngôn ngữ", "Cú pháp và quy tắc"]}, {"t": "CPython", "at": "C Python là bản", "icon": "gear", "c": 3, "l": ["Bản cài phổ biến nhất", "Viết bằng C"]}]}
- beats: "Python là ngôn ngữ" → Python; "C Python là bản" → CPython

## Scene 8 — Kho đồ kèm theo

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đi kèm còn có thư viện chuẩn, giống một hộp đồ nghề có sẵn: tính toán, sinh số ngẫu nhiên, đọc dữ liệu. Cần thêm nữa thì có kho gói bên ngoài, tên là Py P I, mình học ở bài sau."
- slots: {"board.layout": "cards", "board.title": "Cài xong đã có gì?", "board.kicker": "HỘP ĐỒ NGHỀ", "board.items": [{"t": "Thư viện chuẩn", "s": "cài xong là có", "at": "thư viện chuẩn", "icon": "shield"}, {"t": "math, random, json", "s": "dùng ngay, không cài thêm", "at": "tính toán", "icon": "data"}, {"t": "PyPI", "s": "gói của người khác, học sau", "at": "kho gói", "icon": "globe"}]}
- beats: "thư viện chuẩn" → Thư viện chuẩn; "tính toán" → math, random, json; "kho gói" → PyPI

## Scene 9 — Chuyện năm 1989

- type: board
- duration: 14.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cuối năm một nghìn chín trăm tám mươi chín, ở Hà Lan, Guido van Rossum cần quản trị một hệ điều hành. Viết bằng ngôn ngữ C thì dài và nặng. Viết bằng shell, tức là ngôn ngữ của cửa sổ lệnh, thì khó xử lý lỗi. Nên trong kỳ nghỉ Giáng sinh, ông tự viết một ngôn ngữ mới."
- slots: {"board.layout": "flow", "board.title": "Python sinh ra để làm gì?", "board.kicker": "NĂM 1989", "board.items": [{"t": "C quá dài", "s": "dài và nặng", "at": "Viết bằng ngôn ngữ C", "icon": "clock", "c": "err"}, {"t": "Shell khó xử lỗi", "s": "khó khi có sự cố", "at": "Viết bằng shell", "icon": "warning", "c": "err"}, {"t": "Ngôn ngữ mới", "s": "Giáng sinh 1989", "at": "tự viết một ngôn ngữ mới", "icon": "bulb", "c": "ok"}]}
- beats: "Viết bằng ngôn ngữ C" → C quá dài; "Viết bằng shell" → Shell khó xử lỗi; "tự viết một ngôn ngữ mới" → Ngôn ngữ mới

## Scene 10 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ông tự viết luôn một ngôn ngữ!"
- slots: {"react.pose": "surprised", "react.caption": "Tự viết *luôn*!"}

## Scene 11 — Cái tên từ đâu

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trở lại câu hỏi đầu. Ông đặt tên theo nhóm hài Monty Python, vì muốn một cái tên ngắn, dễ nhớ, và hơi bí ẩn. Con rắn chỉ là người ta liên tưởng thêm, vì nghe tên thì dễ nghĩ tới rắn."
- slots: {"board.layout": "cards", "board.title": "Tên lấy từ đâu?", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Monty Python", "s": "nhóm hài", "at": "Monty Python", "icon": "people", "c": "ok"}, {"t": "Con rắn?", "s": "chỉ là liên tưởng", "at": "Con rắn", "icon": "cross", "c": "err"}], "board.note": "Nguồn: docs.python.org, FAQ"}
- beats: "Monty Python" → Monty Python; "Con rắn" → Con rắn?

## Scene 12 — Ba câu kim chỉ nam

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách nghĩ đằng sau Python được gói trong một bản gọi là Zen of Python. Ví dụ: tính dễ đọc rất quan trọng. Đơn giản thì hơn phức tạp. Và nói rõ ra thì hơn là bắt người đọc tự ngầm hiểu."
- slots: {"board.layout": "rows", "board.title": "Zen of Python: ba câu", "board.kicker": "TRIẾT LÝ", "board.items": [{"t": "Readability counts", "s": "dễ đọc là quan trọng", "at": "tính dễ đọc", "icon": "eye"}, {"t": "Simple > complex", "s": "đơn giản hơn phức tạp", "at": "Đơn giản thì hơn", "icon": "bulb"}, {"t": "Explicit > implicit", "s": "rõ ràng hơn ngầm hiểu", "at": "nói rõ ra", "icon": "chat"}]}
- beats: "tính dễ đọc" → Readability counts; "Đơn giản thì hơn" → Simple > complex; "nói rõ ra" → Explicit > implicit

## Scene 13 — Từ triết lý ra cách làm

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Triết lý đó hiện ra ngay trong cách viết. Cú pháp gần tiếng Anh, ít dấu câu. Đầu dòng lùi vào để gom lệnh thành nhóm. Và cùng một file chạy được trên Windows, máy Mac, hay Linux, không phải viết lại cho từng máy."
- slots: {"board.layout": "rows", "board.title": "Triết lý thành cách viết", "board.kicker": "CỤ THỂ", "board.items": [{"t": "Gần tiếng Anh", "s": "ít dấu câu", "at": "gần tiếng Anh", "icon": "book"}, {"t": "Thụt đầu dòng", "s": "gom lệnh thành nhóm", "at": "lùi vào", "icon": "file"}, {"t": "Một file, ba hệ máy", "s": "Windows, macOS, Linux", "at": "cùng một file", "icon": "globe"}]}
- beats: "gần tiếng Anh" → Gần tiếng Anh; "lùi vào" → Thụt đầu dòng; "cùng một file" → Một file, ba hệ máy

## Scene 14 — Một bước nhìn thấy

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới chuyện máy chạy code thế nào. Bạn chỉ gõ một lệnh. Nhưng bên trong có hai bước: biên dịch rồi thông dịch. Trước hết, Python đọc cả file, soát cú pháp, rồi đổi nó ra một dạng trung gian gọi là bytecode."
- slots: {"board.layout": "flow", "board.title": "Bước một: biên dịch", "board.kicker": "BÊN TRONG", "board.items": [{"t": "File .py", "s": "code bạn viết", "at": "một lệnh", "icon": "file"}, {"t": "Soát cú pháp", "s": "sai là dừng ở đây", "at": "soát cú pháp", "icon": "search", "c": "warn"}, {"t": "Bytecode", "s": "lệnh trung gian", "at": "bytecode", "icon": "data"}]}
- beats: "một lệnh" → File .py; "soát cú pháp" → Soát cú pháp; "bytecode" → Bytecode

## Scene 15 — Bước thông dịch

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bước hai, trình thông dịch cầm bytecode lên, đọc từng lệnh và làm ngay. Bytecode không phải ngôn ngữ của con chip. Nó là ghi chú riêng cho đầu bếp của Python. Cái ghi chú ấy có thể đổi giữa các phiên bản."
- slots: {"board.layout": "flow", "board.title": "Bước hai: chạy", "board.kicker": "BÊN TRONG", "board.items": [{"t": "Bytecode", "s": "ghi chú của Python", "at": "cầm bytecode lên", "icon": "data"}, {"t": "Thông dịch", "s": "làm lần lượt", "at": "đọc từng lệnh", "icon": "gear"}, {"t": "Kết quả", "s": "hiện ra màn hình", "at": "làm ngay", "icon": "check", "c": "ok"}]}
- beats: "cầm bytecode lên" → Bytecode; "đọc từng lệnh" → Thông dịch; "làm ngay" → Kết quả

## Scene 16 — Bản nào đang mới

- type: board
- duration: 16.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bây giờ cài đặt. Học mới thì chọn bản ba, vì bản hai đã hết được hỗ trợ. Lúc làm video này, bản ổn định mới nhất trên trang chủ là ba chấm mười lăm chấm ba. Bản ba chấm mười bốn vẫn được sửa lỗi. Code của cả loạt bài được chạy thử trên bản ba chấm mười bốn, nên bạn dùng bản đó cũng theo được."
- slots: {"board.layout": "rows", "board.title": "Cài bản nào?", "board.kicker": "PHIÊN BẢN", "board.items": [{"t": "Bản 3", "s": "bản hai đã nghỉ", "at": "chọn bản ba", "c": "ok"}, {"t": "3.15.3", "s": "bản ổn định, 8/12/2026", "at": "ba chấm mười lăm chấm ba", "c": "ok"}, {"t": "3.14", "s": "vẫn được sửa lỗi", "at": "Bản ba chấm mười bốn", "c": 1}], "board.note": "Nguồn: python.org/downloads"}
- beats: "chọn bản ba" → Bản 3; "ba chấm mười lăm chấm ba" → 3.15.3; "Bản ba chấm mười bốn" → 3.14

## Scene 17 — Ba hệ máy

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách cài tùy máy. Windows thì tải trình quản lý cài đặt Python từ trang chủ. Máy Mac thì tải gói cài rồi bấm đúp. Linux thì dùng trình quản lý gói có sẵn của hệ máy. Lệnh chi tiết mình để ở phần mô tả."
- slots: {"board.layout": "cards", "board.title": "Ba hệ máy, ba cách", "board.kicker": "CÀI ĐẶT", "board.items": [{"t": "Windows", "s": "Python install manager", "at": "Windows thì tải", "icon": "plug"}, {"t": "macOS", "s": "gói .pkg, bấm đúp", "at": "Máy Mac", "icon": "plug"}, {"t": "Linux", "s": "trình quản lý gói", "at": "Linux thì dùng", "icon": "gear"}]}
- beats: "Windows thì tải" → Windows; "Máy Mac" → macOS; "Linux thì dùng" → Linux

## Scene 18 — Hỏi phiên bản

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cài xong rồi thì kiểm tra. Mở cửa sổ gõ lệnh, gọi là terminal, rồi hỏi phiên bản: gõ python ba, gạch gạch version. Máy trả lời tên Python kèm một con số là xong. Trên Windows, có khi lệnh là py thay cho python ba."
- slots: {"board.layout": "big", "board.title": "Kiểm tra đã cài chưa", "board.kicker": "MỘT LỆNH", "board.items": [{"t": "Hỏi bản", "s": "python3 --version", "at": "gõ python ba", "c": 1}, {"t": "Windows", "s": "đôi khi dùng lệnh py", "at": "lệnh là py", "c": 2}]}
- beats: "gõ python ba" → Hỏi bản; "lệnh là py" → Windows

## Scene 19 — Máy không tìm thấy

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nếu máy báo không tìm thấy lệnh, đừng hoảng. Trước tiên mở một cửa sổ mới rồi thử lại. Vẫn lỗi thì cài lại, và bật tuỳ chọn thêm Python vào PATH. Đó là danh sách những chỗ máy đi tìm lệnh mỗi khi bạn gõ."
- slots: {"board.layout": "flow", "board.title": "Lỡ máy không thấy?", "board.kicker": "GỠ RỐI", "board.items": [{"t": "Không thấy lệnh", "at": "không tìm thấy lệnh", "icon": "warning", "c": "err"}, {"t": "Mở cửa sổ mới", "s": "thử lại", "at": "mở một cửa sổ mới", "icon": "repeat"}, {"t": "Cài lại, bật PATH", "s": "danh sách chỗ tìm lệnh", "at": "cài lại", "icon": "gear", "c": "ok"}]}
- beats: "không tìm thấy lệnh" → Không thấy lệnh; "mở một cửa sổ mới" → Mở cửa sổ mới; "cài lại" → Cài lại, bật PATH

## Scene 20 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cài được rồi, giờ chạy thôi!"
- slots: {"react.pose": "cheer", "react.caption": "Cài xong, *chạy* thôi!"}

## Scene 21 — Hai nơi để gõ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hai nơi để viết code. Một là R E P L: gõ từng dòng, Enter một cái là thấy kết quả ngay, hợp để thử nhanh. Hai là file: viết nhiều dòng, lưu lại, rồi chạy cả file. Đó là cách viết chương trình thật."
- slots: {"board.layout": "versus", "board.title": "REPL hay file?", "board.kicker": "HAI CÁCH", "board.items": [{"t": "REPL", "at": "Một là R E P L", "icon": "chat", "c": 1, "l": ["Gõ một dòng", "thấy kết quả ngay", "để thử nhanh"]}, {"t": "File .py", "at": "Hai là file", "icon": "file", "c": 2, "l": ["Nhiều dòng", "lưu lại rồi chạy", "chương trình thật"]}]}
- beats: "Một là R E P L" → REPL; "Hai là file" → File .py

## Scene 22 — Vào và ra REPL

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn vào R E P L, gõ python ba rồi Enter. Ba dấu lớn hơn hiện ra, đó là lời mời bạn gõ. Gõ lệnh in lời chào, nó in ra ngay, khỏi cần lưu file nào. Muốn ra thì gõ lệnh exit."
- slots: {"board.layout": "chat", "board.title": "Vào, thử, rồi ra", "board.kicker": "LÀM THỬ", "board.items": [{"t": "python3", "at": "gõ python ba", "who": "you"}, {"t": ">>> print(\"Xin chào\")", "at": "lệnh in lời chào", "who": "you"}, {"t": "Xin chào", "at": "in ra ngay", "who": "ai", "mark": "ok"}, {"t": "exit()", "at": "lệnh exit", "who": "you"}]}
- beats: "gõ python ba" → python3; "lệnh in lời chào" → >>> print("Xin chào"); "in ra ngay" → Xin chào; "lệnh exit" → exit()

## Scene 23 — Chọn nơi để gõ

- type: board
- duration: 14.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chọn thử nhé. Việc một: bạn chỉ muốn thử nhanh một phép tính. Việc hai: bạn viết một chương trình nhiều dòng, mai còn chạy lại. Việc nào dùng R E P L, việc nào dùng file? Bấm dừng và chọn."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Việc nào dùng cái nào?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Thử nhanh một phép tính", "at": "Việc một", "icon": "bulb", "c": 1}, {"t": "Chương trình nhiều dòng", "at": "Việc hai", "icon": "file", "c": 2}, {"t": "REPL hay file?", "at": "Việc nào dùng", "icon": "question", "c": 6}]}
- beats: "Việc một" → Thử nhanh một phép tính; "Việc hai" → Chương trình nhiều dòng; "Việc nào dùng" → REPL hay file?

## Scene 24 — Đáp án chọn nơi

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử nhanh thì dùng R E P L, vì gõ xong là thấy kết quả ngay. Chương trình nhiều dòng thì viết vào file, vì lưu lại được và chạy lại lúc nào cũng được. Gõ trong R E P L rồi đóng cửa sổ là phải gõ lại."
- slots: {"board.layout": "flow", "board.title": "Nhanh thì REPL, lâu dài thì file", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "REPL: thử nhanh", "at": "Thử nhanh", "icon": "chat", "c": 1}, {"t": "File: nhiều dòng", "at": "viết vào file", "icon": "file", "c": 2}, {"t": "Lưu và chạy lại", "at": "lưu lại được", "icon": "repeat", "c": "ok"}]}
- beats: "Thử nhanh" → REPL: thử nhanh; "viết vào file" → File: nhiều dòng; "lưu lại được" → Lưu và chạy lại
- sound: sfx__ui__ding-success__v1 @ "lưu lại được"

## Scene 25 — Chương trình đầu tiên

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ là chương trình đầu tiên. Mở một file mới, đặt tên hello. Viết một dòng gọi hàm print, bên trong là lời chào đặt trong dấu nháy. Lưu lại, rồi chạy file đó. Lời chào hiện ra, còn dấu nháy thì không."
- slots: {"board.layout": "flow", "board.title": "Viết lời chào đầu tiên", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "hello.py", "s": "file mới", "at": "đặt tên hello", "icon": "file"}, {"t": "print(\"Xin chào\")", "s": "một dòng code", "at": "gọi hàm print", "icon": "pencil"}, {"t": "Chạy file", "s": "trong terminal", "at": "chạy file đó", "icon": "gear"}, {"t": "Xin chào", "s": "không có dấu nháy", "at": "Lời chào hiện ra", "icon": "check", "c": "ok"}]}
- beats: "đặt tên hello" → hello.py; "gọi hàm print" → print("Xin chào"); "chạy file đó" → Chạy file; "Lời chào hiện ra" → Xin chào
- sound: sfx__ui__ding-success__v1 @ "Lời chào hiện ra"

## Scene 26 — Từ khoá trong một dòng

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong một dòng đó có ba thứ. Hàm là một việc làm sẵn, ở đây là in ra. Chuỗi là đoạn chữ đặt trong dấu nháy. Câu lệnh là một chỉ dẫn trọn vẹn cho máy. Cả dòng vừa viết chính là một câu lệnh."
- slots: {"board.layout": "cards", "board.title": "Ba từ cần nhớ", "board.kicker": "THUẬT NGỮ", "board.items": [{"t": "Hàm", "s": "việc làm sẵn, như print", "at": "Hàm là", "icon": "gear"}, {"t": "Chuỗi", "s": "chữ trong dấu nháy", "at": "Chuỗi là", "icon": "chat"}, {"t": "Câu lệnh", "s": "một chỉ dẫn trọn vẹn", "at": "Câu lệnh là", "icon": "file"}]}
- beats: "Hàm là" → Hàm; "Chuỗi là" → Chuỗi; "Câu lệnh là" → Câu lệnh

## Scene 27 — Đoán thứ tự

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử ngay. File có hai dòng in: dòng đầu in xin chào, dòng sau in tạm biệt. Bấm dừng và đoán xem màn hình hiện gì, theo thứ tự nào."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Máy sẽ in gì?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Dòng 1: in Xin chào", "at": "in xin chào", "icon": "file", "c": 1}, {"t": "Dòng 2: in Tạm biệt", "at": "in tạm biệt", "icon": "file", "c": 2}, {"t": "Màn hình hiện gì?", "at": "đoán xem màn hình", "icon": "question", "c": 6}]}
- beats: "in xin chào" → Dòng 1: in Xin chào; "in tạm biệt" → Dòng 2: in Tạm biệt; "đoán xem màn hình" → Màn hình hiện gì?

## Scene 28 — Đáp án thứ tự

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án: xin chào trước, tạm biệt sau, mỗi lời một dòng. Python đọc file từ trên xuống, xong lệnh này mới sang lệnh kế. Đổi chỗ hai dòng trong file thì thứ tự in trên màn hình cũng đổi theo."
- slots: {"board.layout": "flow", "board.title": "Từ trên xuống dưới", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Xin chào", "at": "xin chào trước", "icon": "check", "c": "ok"}, {"t": "Tạm biệt", "at": "tạm biệt sau", "icon": "check", "c": "ok"}]}
- beats: "xin chào trước" → Xin chào; "tạm biệt sau" → Tạm biệt

## Scene 29 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi chỗ dòng là đổi thứ tự!"
- slots: {"react.pose": "point", "react.caption": "Đổi dòng, *đổi* thứ tự!"}

## Scene 30 — Tự giới thiệu

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tự viết hai dòng của riêng bạn. Dòng đầu cho máy in tên bạn, dòng sau in chuyện bạn đang học Python. Lưu vào một file rồi chạy. Bấm dừng, làm xong hãy xem tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đến lượt bạn viết", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Dòng 1: tên bạn", "at": "Dòng đầu", "icon": "person", "c": 1}, {"t": "Dòng 2: đang học Python", "at": "dòng sau", "icon": "book", "c": 2}, {"t": "Lưu rồi chạy", "at": "Lưu vào", "icon": "gear", "c": 6}]}
- beats: "Dòng đầu" → Dòng 1: tên bạn; "dòng sau" → Dòng 2: đang học Python; "Lưu vào" → Lưu rồi chạy

## Scene 31 — Đáp án tự giới thiệu

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một đáp án mẫu: hai lệnh print. Lệnh đầu in câu Mình tên là Code Ladder. Lệnh sau in câu Mình đang học lập trình Python. Bạn đổi thành tên mình là được. Màn hình hiện đúng hai dòng, đúng thứ tự bạn viết."
- slots: {"board.layout": "rows", "board.title": "So với bài của bạn", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Mình tên là Code Ladder.", "at": "Lệnh đầu", "icon": "person", "c": 1}, {"t": "Mình đang học lập trình Python.", "at": "Lệnh sau", "icon": "book", "c": 2}, {"t": "Hai dòng hiện ra", "at": "đúng hai dòng", "icon": "check", "c": "ok"}]}
- beats: "Lệnh đầu" → Mình tên là Code Ladder.; "Lệnh sau" → Mình đang học lập trình Python.; "đúng hai dòng" → Hai dòng hiện ra

## Scene 32 — Không cần dấu cuối dòng

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Để ý thêm hai điều nhỏ. Cuối dòng không cần dấu chấm phẩy, xuống dòng là hết câu lệnh. Còn chuỗi thì bọc bằng nháy kép hay nháy đơn đều được, miễn mở loại nào thì đóng đúng loại đó."
- slots: {"board.layout": "versus", "board.title": "Hai điều nhỏ", "board.kicker": "ĐỂ Ý", "board.items": [{"t": "Cuối dòng", "at": "Cuối dòng không cần", "icon": "pencil", "c": 1, "l": ["Không cần dấu ;", "Xuống dòng là hết"]}, {"t": "Dấu nháy", "at": "chuỗi thì bọc", "icon": "chat", "c": 2, "l": ["Nháy kép hoặc đơn", "Mở sao đóng vậy"]}]}
- beats: "Cuối dòng không cần" → Cuối dòng; "chuỗi thì bọc" → Dấu nháy

## Scene 33 — Cùng làm danh thiếp

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ cùng làm một tấm danh thiếp ba dòng. Dòng một in chữ danh thiếp làm tiêu đề. Dòng hai in tên. Dòng ba in lớp đang học. Mỗi dòng trên màn hình là một lệnh print, viết theo đúng thứ tự muốn hiện."
- slots: {"board.layout": "rows", "board.title": "Danh thiếp ba dòng", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "=== DANH THIẾP ===", "at": "chữ danh thiếp", "icon": "file", "c": 1}, {"t": "Tên: Code Ladder", "at": "in tên", "icon": "person", "c": 2}, {"t": "Lớp: Python L0", "at": "in lớp", "icon": "book", "c": 3}]}
- beats: "chữ danh thiếp" → === DANH THIẾP ===; "in tên" → Tên: Code Ladder; "in lớp" → Lớp: Python L0

## Scene 34 — Điền chỗ trống

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn. Dòng in tên đang thiếu phần trong ngoặc. Dòng in lớp lại thiếu tên hàm đứng trước ngoặc. Bạn điền gì vào mỗi chỗ? Bấm dừng, nói ra cả hai đáp án trước khi xem tiếp."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Bạn điền gì?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "print(____)", "at": "thiếu phần trong ngoặc", "icon": "question", "c": 6}, {"t": "Dòng in lớp: tên hàm?", "at": "thiếu tên hàm", "icon": "question", "c": 6}]}
- beats: "thiếu phần trong ngoặc" → print(____); "thiếu tên hàm" → Dòng in lớp: tên hàm?

## Scene 35 — Đáp án chỗ trống

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỗ thứ nhất là một chuỗi, tên đặt giữa hai dấu nháy. Chỗ thứ hai là print. Chỉ cần thiếu một dấu nháy, hoặc gõ print thành chữ P hoa, là máy báo lỗi hoặc ra kết quả lệch ngay."
- slots: {"board.layout": "rows", "board.title": "Hai chỗ đã điền", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "print(\"Tên: Code Ladder\")", "at": "là một chuỗi", "icon": "check", "c": "ok"}, {"t": "Chỗ hai: tên hàm print", "at": "Chỗ thứ hai", "icon": "check", "c": "ok"}, {"t": "Print: chữ hoa là sai", "at": "chữ P hoa", "icon": "cross", "c": "err"}]}
- beats: "là một chuỗi" → print("Tên: Code Ladder"); "Chỗ thứ hai" → Chỗ hai: tên hàm print; "chữ P hoa" → Print: chữ hoa là sai

## Scene 36 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chữ hoa thôi cũng hỏng!"
- slots: {"react.pose": "surprised", "react.caption": "Một chữ *hoa* cũng hỏng!"}

## Scene 37 — Lỗi đầu tiên: gõ sai

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới lỗi. Bạn gõ thiếu một chữ, print thành prnt. Máy báo Name Error, nghĩa là nó không biết cái tên đó là gì. Nó còn gợi ý luôn: có phải ý bạn là print không? Đọc hết dòng là thấy."
- slots: {"board.layout": "chat", "board.title": "Gõ thiếu một chữ", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "prnt(\"Xin chào\")", "at": "print thành prnt", "who": "you", "mark": "err"}, {"t": "NameError: name 'prnt' is not defined", "at": "Name Error", "who": "ai", "mark": "err"}, {"t": "Did you mean: 'print'?", "at": "ý bạn là print", "who": "ai", "mark": "ok"}]}
- beats: "print thành prnt" → prnt("Xin chào"); "Name Error" → NameError: name 'prnt' is not defined; "ý bạn là print" → Did you mean: 'print'?
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 38 — Tìm lỗi: lời chào

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn tìm lỗi. Dòng này in lời chào bạn, nhưng chạy là hỏng. Máy sẽ báo loại lỗi nào, ở dòng số mấy, và bạn sửa ra sao? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Dòng này sai ở đâu?", "board.kicker": "TÌM LỖI", "board.items": [{"t": "print(\"Chào bạn)", "at": "Dòng này", "icon": "search", "c": 6}, {"t": "Loại lỗi nào? Dòng mấy?", "at": "loại lỗi nào", "icon": "question", "c": 1}, {"t": "Sửa thế nào?", "at": "sửa ra sao", "icon": "pencil", "c": 2}]}
- beats: "Dòng này" → print("Chào bạn); "loại lỗi nào" → Loại lỗi nào? Dòng mấy?; "sửa ra sao" → Sửa thế nào?

## Scene 39 — Đáp án lời chào

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án: Syntax Error, nghĩa là viết sai cú pháp, ở dòng số một. Máy báo chuỗi chưa kết thúc, vì dấu nháy mở ra mà chưa đóng. Sửa bằng cách thêm một dấu nháy kép ngay sau chữ bạn, trước dấu ngoặc đóng. Lỗi này bị bắt trước khi chạy, nên không dòng nào hiện ra."
- slots: {"board.layout": "rows", "board.title": "Thiếu một dấu nháy", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "SyntaxError, dòng 1", "at": "Syntax Error", "icon": "warning", "c": "err"}, {"t": "Chuỗi chưa đóng", "at": "chưa đóng", "icon": "lock", "c": "warn"}, {"t": "Thêm nháy sau chữ bạn", "at": "thêm một dấu nháy", "icon": "check", "c": "ok"}]}
- beats: "Syntax Error" → SyntaxError, dòng 1; "chưa đóng" → Chuỗi chưa đóng; "thêm một dấu nháy" → Thêm nháy sau chữ bạn
- sound: sfx__ui__ding-success__v1 @ "thêm một dấu nháy"

## Scene 40 — Chuyện gì xảy ra

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán tiếp nhé. File tên bai chấm pi y chỉ có một dòng, chép nguyên từ R E P L, còn cả ba dấu lớn hơn ở đầu. Bạn chạy file đó. Chữ Hi có hiện ra không? Vì sao?"
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Chữ Hi có hiện ra?", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": ">>> print(\"Hi\")", "at": "chỉ có một dòng", "icon": "file", "c": 6}, {"t": "Chạy file thì sao?", "at": "Bạn chạy file", "icon": "question", "c": 1}, {"t": "Vì sao?", "at": "Vì sao", "icon": "bulb", "c": 2}]}
- beats: "chỉ có một dòng" → >>> print("Hi"); "Bạn chạy file" → Chạy file thì sao?; "Vì sao" → Vì sao?

## Scene 41 — Đáp án chữ Hi

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không hiện. Máy báo Syntax Error, cú pháp không hợp lệ, ngay khi soát file. Ba dấu lớn hơn là của R E P L, nên trong file phải xoá đi, chỉ giữ lệnh print. Sửa xong chạy lại là thấy chữ Hi."
- slots: {"board.layout": "rows", "board.title": "Không hiện chữ nào", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không in gì cả", "at": "Không hiện", "icon": "cross", "c": "err"}, {"t": "SyntaxError: invalid syntax", "at": "Syntax Error", "icon": "warning", "c": "err"}, {"t": "Xoá ba dấu lớn hơn", "at": "phải xoá đi", "icon": "check", "c": "ok"}]}
- beats: "Không hiện" → Không in gì cả; "Syntax Error" → SyntaxError: invalid syntax; "phải xoá đi" → Xoá ba dấu lớn hơn

## Scene 42 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba dấu nhỏ mà gây chuyện!"
- slots: {"react.pose": "oops", "react.caption": "Ba dấu nhỏ, *lỗi* to!"}

## Scene 43 — Trước hay trong khi chạy

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai lỗi này khác nhau ở thời điểm. Syntax Error bị bắt ngay khi soát file, chưa dòng nào chạy. Name Error chỉ hiện khi đang chạy tới cái tên lạ đó. Nên đọc dòng lỗi từ đầu tới cuối là kỹ năng quan trọng nhất của người mới."
- slots: {"board.layout": "versus", "board.title": "Khác nhau lúc nào?", "board.kicker": "SO SÁNH", "board.items": [{"t": "SyntaxError", "at": "bị bắt ngay", "icon": "search", "c": 5, "l": ["Sai cách viết", "bắt trước khi chạy"]}, {"t": "NameError", "at": "Name Error chỉ hiện", "icon": "warning", "c": 3, "l": ["Tên không biết", "hiện lúc đang chạy"]}], "board.verdict": "Đọc hết dòng lỗi trước khi sửa", "board.verdict_at": "đọc dòng lỗi"}
- beats: "bị bắt ngay" → SyntaxError; "Name Error chỉ hiện" → NameError

## Scene 44 — Đọc dòng báo lỗi

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đọc dòng báo lỗi theo ba bước. Một, xem tên lỗi để biết loại. Hai, xem số dòng, máy chỉ ra chỗ nó vấp, có khi kèm dấu mũ ngay bên dưới. Ba, đọc phần giải thích, đôi khi có luôn gợi ý sửa."
- slots: {"board.layout": "flow", "board.title": "Đọc lỗi ba bước", "board.kicker": "KỸ NĂNG", "board.items": [{"t": "Tên lỗi", "s": "loại gì", "at": "xem tên lỗi", "icon": "search"}, {"t": "Số dòng và dấu ^", "s": "ở đâu", "at": "xem số dòng", "icon": "target"}, {"t": "Lời giải thích", "s": "sửa sao", "at": "đọc phần giải thích", "icon": "book"}]}
- beats: "xem tên lỗi" → Tên lỗi; "xem số dòng" → Số dòng và dấu ^; "đọc phần giải thích" → Lời giải thích

## Scene 45 — Làm chung: ba dòng

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Làm chung một bài. Màn hình cần hiện ba dòng: Bắt đầu, rồi một câu nói Python chạy file từ trên xuống, cuối cùng là Kết thúc. Bạn cần mấy lệnh print, xếp theo thứ tự nào? Bấm dừng và thử viết."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "In ba dòng đúng thứ tự", "board.kicker": "LÀM CHUNG", "board.items": [{"t": "Bắt đầu", "at": "Bắt đầu, rồi", "icon": "file", "c": 1}, {"t": "Python chạy từ trên xuống", "at": "một câu nói", "icon": "repeat", "c": 2}, {"t": "Kết thúc", "at": "cuối cùng là", "icon": "check", "c": 3}]}
- beats: "Bắt đầu, rồi" → Bắt đầu; "một câu nói" → Python chạy từ trên xuống; "cuối cùng là" → Kết thúc

## Scene 46 — Đáp án ba dòng

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cần ba lệnh print, mỗi lệnh một dòng. Lệnh in chữ Bắt đầu đứng trên cùng, câu ở giữa đứng thứ hai, lệnh in Kết thúc đứng cuối. Mỗi chuỗi nhớ đủ hai dấu nháy. Xếp sai chỗ là màn hình in sai thứ tự."
- slots: {"board.layout": "flow", "board.title": "Ba lệnh print", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Lệnh 1: Bắt đầu", "at": "trên cùng", "icon": "file", "c": 1}, {"t": "Lệnh 2: câu giữa", "at": "đứng thứ hai", "icon": "file", "c": 2}, {"t": "Lệnh 3: Kết thúc", "at": "đứng cuối", "icon": "file", "c": 3}]}
- beats: "trên cùng" → Lệnh 1: Bắt đầu; "đứng thứ hai" → Lệnh 2: câu giữa; "đứng cuối" → Lệnh 3: Kết thúc

## Scene 47 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thứ tự dòng là thứ tự in ra!"
- slots: {"react.pose": "cheer", "react.caption": "Viết *trước*, in trước!"}

## Scene 48 — Trong thực tế

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong thực tế, Python có mặt ở phần máy chủ của trang web, phân tích dữ liệu, trí tuệ nhân tạo, tự động hoá, và giáo dục. Trang chủ còn liệt kê dự án thật ở khoa học, phim ảnh và y tế."
- slots: {"board.layout": "cards", "board.title": "Python đang ở đâu?", "board.kicker": "THỰC TẾ", "board.items": [{"t": "Máy chủ web", "at": "máy chủ", "icon": "globe"}, {"t": "Phân tích dữ liệu", "at": "phân tích dữ liệu", "icon": "data"}, {"t": "Trí tuệ nhân tạo", "at": "trí tuệ nhân tạo", "icon": "robot"}, {"t": "Tự động hoá", "at": "tự động hoá", "icon": "gear"}, {"t": "Giáo dục", "at": "giáo dục", "icon": "book"}], "board.note": "Nguồn: python.org/about/success"}
- beats: "máy chủ" → Máy chủ web; "phân tích dữ liệu" → Phân tích dữ liệu; "trí tuệ nhân tạo" → Trí tuệ nhân tạo; "tự động hoá" → Tự động hoá; "giáo dục" → Giáo dục

## Scene 49 — Được gì, mất gì

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không gì miễn phí. Được: viết ngắn, dễ đọc, đồ nghề có sẵn. Mất: vòng tính toán nặng thường chậm hơn ngôn ngữ C hay Java, và nhiều lỗi phải chạy tới nơi mới lộ ra. Thêm thư viện ngoài thì còn phải lo quản lý phiên bản."
- slots: {"board.layout": "versus", "board.title": "Cái giá của Python", "board.kicker": "ƯU VÀ NHƯỢC", "board.items": [{"t": "Được", "at": "Được", "icon": "check", "c": "ok", "l": ["Viết ngắn, dễ đọc", "Đồ nghề có sẵn"]}, {"t": "Mất", "at": "Mất", "icon": "warning", "c": "warn", "l": ["Tính toán nặng chậm hơn", "Lỗi lộ lúc chạy"]}]}
- beats: "Được" → Được; "Mất" → Mất

## Scene 50 — Khi nào chọn thứ khác

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vậy khi nào chọn thứ khác? Viết hệ điều hành hay trình điều khiển thiết bị thì người ta chọn C hoặc Rust. Làm giao diện chạy trong trình duyệt thì chọn JavaScript. Còn học lập trình lần đầu, Python rất hợp."
- slots: {"board.layout": "rows", "board.title": "Lúc nào dùng cái khác?", "board.kicker": "CHỌN CÔNG CỤ", "board.items": [{"t": "Hệ điều hành, driver", "s": "C, C++, Rust", "at": "hệ điều hành", "icon": "chip"}, {"t": "Giao diện trình duyệt", "s": "JavaScript, TypeScript", "at": "giao diện", "icon": "globe"}, {"t": "Học lần đầu", "s": "Python hợp", "at": "lần đầu", "icon": "bulb", "c": "ok"}]}
- beats: "hệ điều hành" → Hệ điều hành, driver; "giao diện" → Giao diện trình duyệt; "lần đầu" → Học lần đầu

## Scene 51 — Ôn nhanh

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Cái tên Python từ đâu ra? Hai cách chạy code là gì? Và lỗi nào bị bắt trước khi chạy? Nói thành tiếng, rồi nghe phần tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Bạn còn nhớ không?", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Tên Python từ đâu?", "at": "Cái tên Python", "icon": "question", "c": 1}, {"t": "Hai cách chạy?", "at": "Hai cách chạy", "icon": "question", "c": 2}, {"t": "Lỗi nào bắt trước?", "at": "lỗi nào bị bắt", "icon": "question", "c": 3}]}
- beats: "Cái tên Python" → Tên Python từ đâu?; "Hai cách chạy" → Hai cách chạy?; "lỗi nào bị bắt" → Lỗi nào bắt trước?

## Scene 52 — Tóm lại

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Tên lấy từ một nhóm hài. File code được dịch ra bytecode rồi mới chạy. Thử nhanh thì dùng R E P L, viết thật thì dùng file. Và gặp lỗi thì đọc cả dòng báo lỗi."
- slots: {"board.layout": "rows", "board.title": "Mang về bốn ý", "board.kicker": "TÓM LẠI", "board.items": [{"t": "Tên từ nhóm hài", "at": "nhóm hài", "icon": "bulb"}, {"t": ".py → bytecode → chạy", "at": "dịch ra bytecode", "icon": "gear"}, {"t": "REPL thử, file làm thật", "at": "Thử nhanh", "icon": "file"}, {"t": "Đọc cả dòng lỗi", "at": "đọc cả dòng", "icon": "search"}]}
- beats: "nhóm hài" → Tên từ nhóm hài; "dịch ra bytecode" → .py → bytecode → chạy; "Thử nhanh" → REPL thử, file làm thật; "đọc cả dòng" → Đọc cả dòng lỗi

## Scene 53 — Bài tiếp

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
| 6 | sfx__ui__ding-success__v1 | "hiện ngay" |
| 24 | sfx__ui__ding-success__v1 | "lưu lại được" |
| 25 | sfx__ui__ding-success__v1 | "Lời chào hiện ra" |
| 37 | sfx__ui__error-buzz__v1 | "Name Error" |
| 39 | sfx__ui__ding-success__v1 | "thêm một dấu nháy" |
