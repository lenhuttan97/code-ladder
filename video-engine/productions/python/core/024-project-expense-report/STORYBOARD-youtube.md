---
format: youtube
lesson: tracks/python/core/L1-junior/024-project-expense-report/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.5s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ứng dụng chi tiêu xuất ra một file CSV cả nghìn dòng, có ô viết sai. Bạn muốn biết mỗi tháng tiêu bao nhiêu, vào việc gì. Làm sao?"
- slots: {"hook.text": "Tháng này tiêu vào đâu?"}

## Scene 2 — Hứa

- type: title
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn dựng được một dự án nhiều file: đọc CSV, bỏ dòng hỏng mà vẫn báo lại, gom tiền theo tháng và nhóm, rồi xuất báo cáo JSON. Đầu vào là file chi tiêu mẫu có vài dòng hỏng."
- slots: {"title.kicker": "PYTHON #024", "title.title": "Báo cáo chi tiêu", "title.sub": "đọc → làm sạch → tính → ghi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Bốn bước

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình xử lý dữ liệu nào cũng theo bốn bước: đọc, làm sạch, tính, rồi ghi, mỗi bước một hàm. Đầu vào của ta là expenses chấm csv, đầu ra là report chấm json. Mỗi hàm nhận đầu vào rồi trả ra kết quả."
- slots: {"board.layout": "flow", "board.title": "Bốn bước", "board.kicker": "KHUNG CHƯƠNG TRÌNH", "board.items": [{"t": "đọc, làm sạch", "at": "đọc, làm sạch", "icon": "search", "c": 1}, {"t": "tính", "at": "tính, rồi ghi", "icon": "gear", "c": 2}, {"t": "ghi: report.json", "at": "đầu ra là report", "icon": "file", "c": "ok"}]}
- beats: "đọc, làm sạch" → đọc, làm sạch; "tính, rồi ghi" → tính; "đầu ra là report" → ghi: report.json

## Scene 5 — Đoán vì sao tách hàm

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bước tính chỉ nhận một list các khoản, không tự mở file CSV. Viết vậy thì dài hơn một chút. Đổi lại, khi muốn kiểm tra bước tính, bạn được lợi gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao tách hàm", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "bước tính nhận list", "at": "chỉ nhận một list", "icon": "file", "c": 1}, {"t": "không tự mở CSV", "at": "không tự mở file", "icon": "lock", "c": 2}, {"t": "Được lợi gì?", "at": "được lợi gì", "icon": "question", "c": 6}]}
- beats: "chỉ nhận một list" → bước tính nhận list; "không tự mở file" → không tự mở CSV; "được lợi gì" → Được lợi gì?

## Scene 6 — Đáp án tách hàm

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kiểm tra được bằng một list viết tay, không cần file CSV nào. Sau này dữ liệu đến từ nơi khác, ví dụ một trang web, thì bước tính vẫn giữ nguyên, chỉ viết lại bước đọc. Cuối bài có bài tập đưa list vào hàm như thế."
- slots: {"board.layout": "big", "board.title": "Đáp án tách hàm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Dễ test", "s": "list viết tay là đủ", "at": "Kiểm tra được", "c": "ok"}]}
- beats: "Kiểm tra được" → Dễ test
- sound: sfx__ui__ding-success__v1 @ "Kiểm tra được"

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Test mà không cần đụng tới file!"
- slots: {"react.pose": "point", "react.caption": "Test *khỏi cần* file!"}

## Scene 8 — Dữ liệu bẩn

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File thật hay có ô trống, ngày viết sai, số lẫn chữ. Gặp dòng như vậy có ba cách: dừng ngay, bỏ qua im lặng, hoặc bỏ qua và báo lại. Hãy nghĩ xem báo cáo tiền nên chọn cách nào."
- slots: {"board.layout": "cards", "board.title": "Dữ liệu bẩn", "board.kicker": "BA LỰA CHỌN", "board.items": [{"t": "dừng ngay", "s": "cả file", "at": "dừng ngay", "icon": "cross"}, {"t": "bỏ im lặng", "s": "không ai biết", "at": "bỏ qua im lặng", "icon": "eye"}, {"t": "bỏ và báo", "s": "ghi lý do", "at": "bỏ qua và báo lại", "icon": "chat"}]}
- beats: "dừng ngay" → dừng ngay; "bỏ qua im lặng" → bỏ im lặng; "bỏ qua và báo lại" → bỏ và báo

## Scene 9 — Đoán thông báo lỗi

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thông báo cho người dùng cần giúp họ sửa file. Ngoài lý do lỗi, bạn muốn ghi thêm điều gì, và DictReader có sẵn thứ gì cho việc đó?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thông báo lỗi", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "problems.append(...)", "at": "Thông báo cho người dùng", "icon": "chat", "c": 1}, {"t": "thêm thông tin gì?", "at": "ghi thêm điều gì", "icon": "question", "c": 1}, {"t": "DictReader có gì?", "at": "DictReader có sẵn", "icon": "question", "c": 2}]}
- beats: "Thông báo cho người dùng" → problems.append(...); "ghi thêm điều gì" → thêm thông tin gì?; "DictReader có sẵn" → DictReader có gì?

## Scene 10 — Báo số dòng

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số dòng. reader chấm line num cho biết đang đọc tới dòng nào trong file, nên người dùng mở file lên là tới đúng chỗ cần sửa, không phải dò cả nghìn dòng bằng mắt. Sửa xong chạy lại là biết còn dòng nào hỏng."
- slots: {"board.layout": "big", "board.title": "Báo số dòng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "line_num", "s": "mở đúng chỗ để sửa", "at": "Số dòng", "c": "ok"}]}
- beats: "Số dòng" → line_num
- sound: sfx__ui__ding-success__v1 @ "Số dòng"

## Scene 11 — Đoán dòng hỏng

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File mẫu có sáu khoản. Bốn dòng đầu là của tháng một, hai dòng cuối là của tháng hai. Nhìn kỹ từng dòng, cả ngày lẫn số tiền, rồi bấm dừng: chương trình đọc được mấy khoản sạch?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dòng hỏng", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "01-05 ăn uống 80000", "at": "sáu khoản", "icon": "file", "c": 1}, {"t": "01-20 đi lại 30000", "at": "Bốn dòng đầu", "icon": "file", "c": 1}, {"t": "01-32 ăn uống 50000", "at": "tháng một", "icon": "file", "c": 1}, {"t": "01-28 ăn uống 40000", "at": "hai dòng cuối", "icon": "file", "c": 1}, {"t": "02-02 nhà ở hai triệu", "at": "tháng hai", "icon": "file", "c": 2}, {"t": "02-03 nhà ở 2000000", "at": "Nhìn kỹ từng dòng", "icon": "file", "c": 2}]}
- beats: "sáu khoản" → 01-05 ăn uống 80000; "Bốn dòng đầu" → 01-20 đi lại 30000; "tháng một" → 01-32 ăn uống 50000; "hai dòng cuối" → 01-28 ăn uống 40000; "tháng hai" → 02-02 nhà ở hai triệu; "Nhìn kỹ từng dòng" → 02-03 nhà ở 2000000

## Scene 12 — load_expenses

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Được bốn. Hàm load expenses trả về hai thứ: các khoản sạch và danh sách vấn đề. Mỗi dòng đổi ngay kiểu ngày và số trong try. Hỏng thì ghi vào problems, chỗ gọi quyết định in hay dừng. Hai dòng hỏng không làm mất các dòng tốt."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/expenses.py", "code.highlight": "5-21", "code.lang": "python"}

## Scene 13 — Đoán ngày 29 tháng 2

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dòng trong CSV ghi ngày hai mươi chín tháng hai năm hai nghìn hai mươi sáu. Hàm date fromisoformat có nhận dòng này không, hay đưa nó vào problems?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ngày 29 tháng 2", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "2026-02-29", "at": "ngày hai mươi chín", "icon": "data", "c": 1}, {"t": "date.fromisoformat", "at": "date fromisoformat", "icon": "search", "c": 6}, {"t": "Nhận hay không?", "at": "có nhận dòng này", "icon": "question", "c": 6}]}
- beats: "ngày hai mươi chín" → 2026-02-29; "date fromisoformat" → date.fromisoformat; "có nhận dòng này" → Nhận hay không?

## Scene 14 — Đáp án ngày 29

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không nhận. Năm hai nghìn hai mươi sáu không nhuận, nên hàm báo Value Error. fromisoformat vừa đổi kiểu vừa kiểm tra ngày có thật hay không, khỏi phải tự viết quy tắc. Dòng đó được ghi vào problems kèm lý do."
- slots: {"board.layout": "big", "board.title": "Đáp án ngày 29", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "2026 không nhuận", "at": "Không nhận", "c": "ok"}]}
- beats: "Không nhận" → Không
- sound: sfx__ui__ding-success__v1 @ "Không nhận"

## Scene 15 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lịch sai thì máy không cho qua!"
- slots: {"react.pose": "point", "react.caption": "Ngày *không có thật* là loại!"}

## Scene 16 — Đoán khoá con

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn gom hai tầng, tháng rồi tới nhóm. Bạn có dict totals rỗng và viết thẳng: totals tháng một, nhóm ăn uống, bằng tám mươi nghìn. Chạy được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán khoá con", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "totals = {}", "at": "dict totals rỗng", "icon": "file", "c": 1}, {"t": "totals[\"2026-01\"][\"ăn uống\"]", "at": "viết thẳng", "icon": "pencil", "c": 6}, {"t": "Chạy được không?", "at": "Chạy được không", "icon": "question", "c": 6}]}
- beats: "dict totals rỗng" → totals = {}; "viết thẳng" → totals["2026-01"]["ăn uống"]; "Chạy được không" → Chạy được không?

## Scene 17 — Dict con chưa có

- type: mistake
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Key Error với khoá là tháng. Python phải đọc totals của tháng đó trước, mà khoá này chưa tồn tại. Tạo một dict rỗng cho tháng trước, rồi mới thêm nhóm vào bên trong. Đây là bước hay bị quên khi gom hai tầng."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/024-project-expense-report/code/broken_nested_key.py", "mistake.error": "KeyError: '2026-01'", "mistake.code_fix": "video-engine/productions/python/core/024-project-expense-report/snippets/fixed_nested_key.py"}
- sound: sfx__ui__error-buzz__v1 @ "Key Error"

## Scene 18 — total_by_month

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm total by month làm đúng vậy. Tháng lấy bằng strftime dạng năm gạch tháng. Chưa có tháng đó thì tạo dict con. Sau đó get nhóm với mặc định là không, rồi cộng thêm số tiền. Kết quả là dict lồng trong dict."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/expenses.py", "code.highlight": "24-33", "code.lang": "python"}

## Scene 19 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai tầng dict mà gọn gàng!"
- slots: {"react.pose": "happy", "react.caption": "Hai *tầng dict* mà gọn!"}

## Scene 20 — Đoán dạng tháng

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vì sao tháng viết thành hai nghìn hai mươi sáu gạch không một, chứ không viết một gạch chéo hai nghìn hai mươi sáu? Nghĩ tới lúc sắp xếp các khoá."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dạng tháng", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "\"2026-01\"", "at": "gạch không một", "icon": "file", "c": 1}, {"t": "\"1/2026\"", "at": "một gạch chéo", "icon": "file", "c": 2}, {"t": "Sao chọn cách đầu?", "at": "Nghĩ tới lúc", "icon": "question", "c": 6}]}
- beats: "gạch không một" → "2026-01"; "một gạch chéo" → "1/2026"; "Nghĩ tới lúc" → Sao chọn cách đầu?

## Scene 21 — Đáp án dạng tháng

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vì sắp theo chữ sẽ trùng đúng thứ tự thời gian. Năm đứng trước, tháng luôn đủ hai chữ số. Thiếu số không ở đầu tháng là thứ tự lộn ngay, tháng mười chen lên trước tháng hai. Dạng này cũng giống ngày ISO đã gặp."
- slots: {"board.layout": "big", "board.title": "Đáp án dạng tháng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Năm-tháng", "s": "sắp chữ là đúng giờ", "at": "Vì sắp theo chữ", "c": "ok"}]}
- beats: "Vì sắp theo chữ" → Năm-tháng
- sound: sfx__ui__ding-success__v1 @ "Vì sắp theo chữ"

## Scene 22 — Đoán sys argv

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn chạy uv run report chấm py, theo sau là expenses chấm csv và report chấm json. Trong chương trình, sys argv là gì, và có mấy phần tử?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sys argv", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "uv run report.py ...", "at": "uv run report", "icon": "pencil", "c": 1}, {"t": "expenses.csv report.json", "at": "theo sau là", "icon": "file", "c": 2}, {"t": "sys.argv = ?", "at": "sys argv là gì", "icon": "question", "c": 6}]}
- beats: "uv run report" → uv run report.py ...; "theo sau là" → expenses.csv report.json; "sys argv là gì" → sys.argv = ?

## Scene 23 — Đáp án sys argv

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là list ba chuỗi: tên chương trình, file vào, và file ra. Chữ uv run không nằm trong đó. Nhờ vậy một chương trình dùng cho nhiều file mà không phải sửa code. Phần tử nào cũng là chuỗi, kể cả khi bạn gõ số."
- slots: {"board.layout": "big", "board.title": "Đáp án sys argv", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "3 phần tử", "s": "tên, vào, ra", "at": "Là list ba", "c": "ok"}]}
- beats: "Là list ba" → 3 phần tử
- sound: sfx__ui__ding-success__v1 @ "Là list ba"

## Scene 24 — Đoán thiếu đối số

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có người chạy report chấm py mà chỉ đưa đúng một tên file vào, quên tên file ra. Chương trình sẽ làm gì: báo IndexError, tự đặt tên file, hay chuyện khác?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thiếu đối số", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "report.py a.csv", "at": "đúng một tên file", "icon": "pencil", "c": 6}, {"t": "thiếu file ra", "at": "quên tên file ra", "icon": "warning", "c": "warn"}, {"t": "Làm gì?", "at": "Chương trình sẽ làm gì", "icon": "question", "c": 6}]}
- beats: "đúng một tên file" → report.py a.csv; "quên tên file ra" → thiếu file ra; "Chương trình sẽ làm gì" → Làm gì?

## Scene 25 — Đáp án thiếu đối số

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In dòng cách dùng rồi thoát với mã một. sys argv lúc này chỉ có hai phần tử, khác ba, nên câu if chặn lại. Mã khác không là cách báo cho chương trình gọi nó rằng chạy không thành công."
- slots: {"board.layout": "big", "board.title": "Đáp án thiếu đối số", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "exit(1)", "s": "in cách dùng", "at": "In dòng cách dùng", "c": "ok"}]}
- beats: "In dòng cách dùng" → exit(1)
- sound: sfx__ui__ding-success__v1 @ "In dòng cách dùng"

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gõ thiếu thì máy nhắc ngay liền!"
- slots: {"react.pose": "shrug", "react.caption": "Gõ thiếu, máy *nhắc ngay*!"}

## Scene 27 — Chương trình chính

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "report chấm py ghép các bước. Đọc, gom theo tháng, thêm số dòng bị bỏ vào báo cáo để người đọc JSON biết số liệu chưa đủ, ghi ra file, rồi in từng vấn đề. Thiếu đối số thì in cách dùng và thoát mã một."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/report.py", "code.highlight": "7-21", "code.lang": "python", "code.output": "Đã ghi 4 khoản vào report.json"}

## Scene 28 — Chạy báo cáo

- type: terminal
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy report với hai tên file. Dòng bốn bị bỏ vì ngày ba mươi hai, dòng sáu bị bỏ vì số tiền viết bằng chữ, còn bốn khoản được ghi vào report chấm json. File report được tạo ngay ở thư mục đang đứng."
- slots: {"terminal.command": "uv run report.py expenses.csv report.json", "terminal.stdout": "Bỏ qua dòng 4: day 32 must be in range 1..31 for month 1 in year 2026\nBỏ qua dòng 6: invalid literal for int() with base 10: 'hai triệu'\nĐã ghi 4 khoản vào report.json"}

## Scene 29 — Báo cáo JSON

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong report chấm json: tháng một có ăn uống một trăm hai mươi nghìn và đi lại ba mươi nghìn. Tháng hai có nhà ở hai triệu. Cuối cùng là skipped bằng hai. indent bằng hai giúp mở ra đọc được. Tên nhóm có dấu vẫn đọc được trong file."
- slots: {"board.layout": "rows", "board.title": "Báo cáo JSON", "board.kicker": "KẾT QUẢ", "board.items": [{"t": "01: ăn uống 120000", "at": "tháng một có", "icon": "money", "c": 1}, {"t": "02: nhà ở 2000000", "at": "Tháng hai có", "icon": "money", "c": 2}, {"t": "\"skipped\": 2", "at": "skipped bằng hai", "icon": "warning", "c": "warn"}, {"t": "indent=2", "at": "indent bằng hai", "icon": "eye", "c": 4}]}
- beats: "tháng một có" → 01: ăn uống 120000; "Tháng hai có" → 02: nhà ở 2000000; "skipped bằng hai" → "skipped": 2; "indent bằng hai" → indent=2

## Scene 30 — Đoán bỏ im lặng

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết vòng cộng ba chuỗi: tám mươi nghìn, ba mươi nghìn có dấu phẩy, và bốn mươi nghìn. except chỉ có chữ pass. Dòng in cuối ra tổng bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bỏ im lặng", "board.kicker": "TÌM LỖI", "board.items": [{"t": "\"80000\", \"30,000\", \"40000\"", "at": "vòng cộng ba chuỗi", "icon": "money", "c": 1}, {"t": "except: pass", "at": "chỉ có chữ pass", "icon": "eye", "c": 6}, {"t": "Tổng mấy?", "at": "ra tổng bao nhiêu", "icon": "question", "c": 6}]}
- beats: "vòng cộng ba chuỗi" → "80000", "30,000", "40000"; "chỉ có chữ pass" → except: pass; "ra tổng bao nhiêu" → Tổng mấy?

## Scene 31 — Bỏ im lặng

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra một trăm hai mươi nghìn, thiếu mất ba mươi nghìn. Số có dấu phẩy là tiền thật, chỉ viết khác kiểu. Gom lại vào problems rồi in ra, thấy nhiều dòng cùng kiểu thì bổ sung cách đọc cho kiểu đó."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/wrong_silent_skip.py", "code.highlight": "1-7", "code.lang": "python", "code.output": "Tổng: 120000"}

## Scene 32 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mất tiền trong im lặng mới đáng sợ!"
- slots: {"react.pose": "surprised", "react.caption": "Im lặng mới *đáng sợ*!"}

## Scene 33 — Đoán đưa date vào JSON

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn ghi cả ngày của từng khoản vào báo cáo, nên đưa thẳng một đối tượng date vào json dumps. Nó tự đổi thành chuỗi, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đưa date vào JSON", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "date(2026, 1, 5)", "at": "một đối tượng date", "icon": "data", "c": 1}, {"t": "json.dumps(...)", "at": "vào json dumps", "icon": "gear", "c": 6}, {"t": "Đổi được hay lỗi?", "at": "tự đổi thành chuỗi", "icon": "question", "c": 6}]}
- beats: "một đối tượng date" → date(2026, 1, 5); "vào json dumps" → json.dumps(...); "tự đổi thành chuỗi" → Đổi được hay lỗi?

## Scene 34 — JSON không có kiểu ngày

- type: mistake
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: đối tượng kiểu date không ghi ra JSON được. JSON không có kiểu ngày. Đổi ngày thành chuỗi bằng isoformat trước khi đưa vào, lúc đọc lại thì fromisoformat. Số, chuỗi, list và dict thì ghi được bình thường."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/024-project-expense-report/snippets/broken_json_date.py", "mistake.error": "TypeError: Object of type date is not JSON serializable", "mistake.code_fix": "video-engine/productions/python/core/024-project-expense-report/snippets/fixed_json_date.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 35 — Đoán tháng tiêu nhiều

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm hàm top month. Bạn có list các cặp tháng và tổng tiền. Gọi max trên list đó mà không đưa key, nó trả về cặp nào: tiền lớn nhất, hay cái khác?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tháng tiêu nhiều", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "[(tháng, tổng), ...]", "at": "list các cặp", "icon": "file", "c": 1}, {"t": "max() không key", "at": "không đưa key", "icon": "warning", "c": 6}, {"t": "Cặp nào?", "at": "trả về cặp nào", "icon": "question", "c": 6}]}
- beats: "list các cặp" → [(tháng, tổng), ...]; "không đưa key" → max() không key; "trả về cặp nào" → Cặp nào?

## Scene 36 — top_month

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trả về tháng muộn nhất, vì tuple được so theo phần tử đầu là tháng. Phải đưa key lấy phần tử thứ hai, tức tổng tiền. Tổng mỗi tháng tính bằng sum trên các giá trị của dict con. max nhận key giống hệt sorted."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/we_do_top_month.py", "code.highlight": "1-5,8-13", "code.lang": "python", "code.output": "2026-02: 2000000"}

## Scene 37 — Tự làm cộng theo nhóm

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Viết total by category, cộng tiền theo nhóm trên mọi tháng. Ăn uống có hai khoản sạch là tám mươi nghìn và bốn mươi nghìn. Cần dict mấy tầng?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm cộng theo nhóm", "board.kicker": "TỰ LÀM", "board.items": [{"t": "total_by_category", "at": "Viết total by category", "icon": "gear", "c": 1}, {"t": "ăn uống: 80000, 40000", "at": "hai khoản sạch", "icon": "money", "c": 2}, {"t": "Mấy tầng?", "at": "dict mấy tầng", "icon": "question", "c": 6}]}
- beats: "Viết total by category" → total_by_category; "hai khoản sạch" → ăn uống: 80000, 40000; "dict mấy tầng" → Mấy tầng?

## Scene 38 — Đáp án theo nhóm

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một tầng là đủ, vì không tách theo tháng nữa. Mỗi khoản lấy nhóm, get với mặc định không rồi cộng. Ăn uống gộp thành một trăm hai mươi nghìn, đi lại ba mươi nghìn, nhà ở hai triệu. Hàm này cũng chỉ nhận list, không đụng file."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/you_do_1_category.py", "code.highlight": "4-9,12-13", "code.lang": "python", "code.output": "{'ăn uống': 120000, 'đi lại': 30000, 'nhà ở': 2000000}"}

## Scene 39 — Tự làm lọc ngày

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài tiếp. Lấy các khoản từ ngày mười tháng một tới ngày hai tháng hai, tính cả hai đầu. Trong bốn khoản sạch, còn lại mấy khoản? Nhìn lại các ngày."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm lọc ngày", "board.kicker": "TỰ LÀM", "board.items": [{"t": "10/1 → 2/2", "at": "ngày mười tháng một", "icon": "data", "c": 1}, {"t": "tính cả hai đầu", "at": "tính cả hai đầu", "icon": "target"}, {"t": "Còn mấy khoản?", "at": "còn lại mấy khoản", "icon": "question", "c": 6}]}
- beats: "ngày mười tháng một" → 10/1 → 2/2; "tính cả hai đầu" → tính cả hai đầu; "còn lại mấy khoản" → Còn mấy khoản?

## Scene 40 — Đáp án lọc ngày

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn hai: ngày hai mươi và ngày hai mươi tám tháng một. date so được bằng dấu bé hơn hoặc bằng, nên viết một chuỗi so sánh start, ngày, end là đủ, gọn và đọc như toán. Khoản tháng hai là ngày ba, nằm ngoài đoạn."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/you_do_2_filter.py", "code.highlight": "6-11,14-15", "code.lang": "python", "code.output": "2"}

## Scene 41 — Tự làm ghi CSV

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài này ghi ngược ra CSV: file summary có cột month và total, mỗi tháng một dòng. Tổng tháng một gồm mấy khoản sạch, và ra bao nhiêu? Tự cộng trước khi xem."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm ghi CSV", "board.kicker": "TỰ LÀM", "board.items": [{"t": "month,total", "at": "cột month và total", "icon": "file", "c": 1}, {"t": "tổng tháng 1?", "at": "Tổng tháng một", "icon": "question", "c": 6}]}
- beats: "cột month và total" → month,total; "Tổng tháng một" → tổng tháng 1?

## Scene 42 — Đáp án ghi CSV

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tháng một ra một trăm năm mươi nghìn, tháng hai hai triệu. DictWriter nhận fieldnames là month và total, ghi dòng tên cột, rồi mỗi tháng một writerow với tổng của dict con. File CSV này mở được bằng bảng tính."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/you_do_3_csv_summary.py", "code.highlight": "6-12", "code.lang": "python", "code.output": "month,total\n2026-01,150000\n2026-02,2000000"}

## Scene 43 — Tự làm số tiền âm

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Thêm quy tắc: số tiền nhỏ hơn hoặc bằng không là dòng hỏng. int của chữ âm một vẫn chạy êm. Bạn viết parse amount thế nào để nó bị loại?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm số tiền âm", "board.kicker": "TỰ LÀM", "board.items": [{"t": "amount <= 0: hỏng", "at": "nhỏ hơn hoặc bằng không", "icon": "warning", "c": 1}, {"t": "int(\"-1\") chạy được", "at": "vẫn chạy êm", "icon": "data", "c": 2}, {"t": "parse_amount?", "at": "viết parse amount", "icon": "question", "c": 6}]}
- beats: "nhỏ hơn hoặc bằng không" → amount <= 0: hỏng; "vẫn chạy êm" → int("-1") chạy được; "viết parse amount" → parse_amount?

## Scene 44 — Đáp án số tiền âm

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi bằng int xong thì kiểm tra, nhỏ hơn hoặc bằng không thì raise Value Error. Cùng loại lỗi với chữ sai, nên chỗ gọi bắt một lần là xong. Thử năm nghìn thì qua, âm một thì in lời nhắc. Quy tắc mới chỉ thêm đúng hai dòng."
- slots: {"code.file": "tracks/python/core/L1-junior/024-project-expense-report/code/you_do_4_check_amount.py", "code.highlight": "1-5,8-12", "code.lang": "python", "code.output": "5000\nsố tiền phải lớn hơn 0"}

## Scene 45 — Ôn nhanh

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Bốn bước xử lý dữ liệu là gì? Dòng hỏng thì bỏ, nhưng phải làm thêm việc gì? Và trước khi gán vào dict con, phải làm gì? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Bốn bước?", "at": "Bốn bước", "icon": "question", "c": 1}, {"t": "Bỏ dòng: thêm gì?", "at": "làm thêm việc gì", "icon": "question", "c": 2}, {"t": "Trước khi gán?", "at": "gán vào dict con", "icon": "question", "c": 3}]}
- beats: "Bốn bước" → Bốn bước?; "làm thêm việc gì" → Bỏ dòng: thêm gì?; "gán vào dict con" → Trước khi gán?

## Scene 46 — Tóm lại

- type: summary
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Đọc, làm sạch, tính, ghi, mỗi bước một hàm. Dòng hỏng thì bỏ nhưng phải ghi số dòng và lý do. Gom hai tầng thì tạo dict con trước. sys argv nhận tên file. Và luôn thử bằng dữ liệu bẩn."
- slots: {"summary.points": ["đọc → làm sạch → tính → ghi", "Bỏ dòng hỏng thì phải báo", "Tạo dict con trước khi gán", "sys.argv nhận tên file"]}

## Scene 47 — Bài tiếp

- type: cta
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn vừa làm xong một công cụ dùng được thật. Dữ liệu của nó nằm trong file trên máy. Còn dữ liệu nằm trên Internet thì lấy thế nào? Bài tiếp theo: gọi API qua HTTP bằng httpx. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Gọi API qua HTTP bằng httpx"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "Kiểm tra được" |
| 10 | sfx__ui__ding-success__v1 | "Số dòng" |
| 14 | sfx__ui__ding-success__v1 | "Không nhận" |
| 17 | sfx__ui__error-buzz__v1 | "Key Error" |
| 21 | sfx__ui__ding-success__v1 | "Vì sắp theo chữ" |
| 23 | sfx__ui__ding-success__v1 | "Là list ba" |
| 25 | sfx__ui__ding-success__v1 | "In dòng cách dùng" |
| 34 | sfx__ui__error-buzz__v1 | "Type Error" |
