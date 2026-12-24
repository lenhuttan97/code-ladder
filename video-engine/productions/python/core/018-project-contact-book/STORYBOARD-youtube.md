---
format: youtube
lesson: tracks/python/core/L1-junior/018-project-contact-book/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã biết hàm, dict, sắp xếp, ngoại lệ và module. Ghép cả năm thứ lại, bạn làm được một chương trình người khác dùng được thật không?"
- slots: {"hook.text": "Ghép thành app thật?"}

## Scene 2 — Hứa

- type: title
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn dựng được sổ liên lạc trong terminal, tách phần xử lý khỏi phần hỏi đáp, kiểm tra dữ liệu trước khi lưu, và gỡ được ba lỗi hay gặp. Bản đầu có ba lệnh thêm, tìm và thoát, rồi bạn tự mở rộng."
- slots: {"title.kicker": "PYTHON #018", "title.title": "Sổ liên lạc", "title.sub": "chia việc → xử lý → kiểm tra → giao tiếp"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Chia việc trước khi viết

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình chia làm hai file. contacts giữ quy tắc: thêm, tìm, kiểm tra số, không có input hay print. contact app chỉ hỏi người dùng, in kết quả và in lỗi, không tự kiểm tra số điện thoại. Chia như vậy vì hai phần đổi theo lý do khác nhau."
- slots: {"board.layout": "versus", "board.title": "Chia việc trước khi viết", "board.kicker": "THIẾT KẾ", "board.items": [{"t": "contacts.py", "at": "contacts giữ quy tắc", "icon": "file", "c": 1, "l": ["thêm, tìm, kiểm tra", "không input/print"]}, {"t": "contact_app.py", "at": "contact app chỉ hỏi", "icon": "chat", "c": 2, "l": ["hỏi, in, báo lỗi", "không tự kiểm"]}]}
- beats: "contacts giữ quy tắc" → contacts.py; "contact app chỉ hỏi" → contact_app.py

## Scene 5 — Đoán vì sao tách

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mai này giao diện dòng lệnh được thay bằng một trang web. Trong hai file đó, file nào phải viết lại, file nào giữ nguyên được, và nhờ đâu? Bấm dừng và nghĩ."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao tách", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "đổi sang trang web", "at": "trang web", "icon": "gear", "c": 1}, {"t": "file nào viết lại?", "at": "phải viết lại", "icon": "question", "c": 1}, {"t": "file nào giữ?", "at": "giữ nguyên được", "icon": "question", "c": 2}]}
- beats: "trang web" → đổi sang trang web; "phải viết lại" → file nào viết lại?; "giữ nguyên được" → file nào giữ?

## Scene 6 — Đáp án tách file

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "contacts giữ nguyên, chỉ phần giao tiếp phải viết lại. Nhờ contacts không có input hay print, nó không biết ai gọi nó. Cũng nhờ vậy, nó được kiểm tra tự động mà không cần gõ tay. File kiểm tra chỉ việc gọi hàm rồi xem kết quả."
- slots: {"board.layout": "big", "board.title": "Đáp án tách file", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "contacts", "s": "không biết ai gọi nó", "at": "contacts giữ nguyên", "c": "ok"}]}
- beats: "contacts giữ nguyên" → contacts
- sound: sfx__ui__ding-success__v1 @ "contacts giữ nguyên"

## Scene 7 — Dữ liệu

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dữ liệu là một dict, tên là khoá, số điện thoại là giá trị. Tên làm khoá vì người dùng tìm theo tên. Số điện thoại thì lưu bằng chuỗi, lý do sẽ rõ ở phần lỗi hay gặp. Muốn đổi số của ai thì chỉ việc gán lại đúng khoá đó."
- slots: {"board.layout": "flow", "board.title": "Dữ liệu", "board.kicker": "CẤU TRÚC", "board.items": [{"t": "{tên: số}", "at": "Dữ liệu là một dict", "icon": "file", "c": 1}, {"t": "tìm theo tên", "at": "tìm theo tên", "icon": "search"}, {"t": "số là chuỗi", "at": "lưu bằng chuỗi", "icon": "lock", "c": 2}]}
- beats: "Dữ liệu là một dict" → {tên: số}; "tìm theo tên" → tìm theo tên; "lưu bằng chuỗi" → số là chuỗi

## Scene 8 — Đoán trùng tên

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong danh bạ đã có Lan. Người dùng thêm một người khác cũng tên Lan với số khác. Với cách lưu này, chuyện gì sẽ xảy ra nếu gán thẳng vào dict mà không kiểm tra?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trùng tên", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "đã có \"Lan\"", "at": "đã có Lan", "icon": "person", "c": 1}, {"t": "thêm Lan khác", "at": "tên Lan với số khác", "icon": "person", "c": 2}, {"t": "gán thẳng thì sao?", "at": "gán thẳng vào dict", "icon": "question", "c": 6}]}
- beats: "đã có Lan" → đã có "Lan"; "tên Lan với số khác" → thêm Lan khác; "gán thẳng vào dict" → gán thẳng thì sao?

## Scene 9 — Đáp án trùng tên

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số cũ bị ghi đè mà không ai hay, vì mỗi khoá chỉ có một. Vì thế add contact kiểm tra tên trước, thấy trùng thì báo lỗi. Muốn cho hai người cùng tên thì phải chọn khoá khác. Python coi đó là một lần cập nhật bình thường."
- slots: {"board.layout": "big", "board.title": "Đáp án trùng tên", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Ghi đè", "s": "nên phải kiểm trước", "at": "bị ghi đè", "c": "ok"}]}
- beats: "bị ghi đè" → Ghi đè
- sound: sfx__ui__ding-success__v1 @ "bị ghi đè"

## Scene 10 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Người cũ mất số mà chẳng hay!"
- slots: {"react.pose": "oops", "react.caption": "Số cũ *bay mất* lặng lẽ!"}

## Scene 11 — Lỗi riêng và add contact

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là contacts. ContactError là loại lỗi riêng. add contact cắt khoảng trắng ở tên, rồi lần lượt kiểm tra: tên rỗng, số không đủ mười chữ số, tên đã có. Mỗi chỗ sai thì raise ContactError kèm câu giải thích."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/contacts.py", "code.highlight": "1-2,5-13", "code.lang": "python"}

## Scene 12 — Đoán vị trí dòng gán

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng gán contacts name bằng phone nằm ở cuối hàm, sau mọi kiểm tra. Nếu đưa nó lên đầu hàm, rồi số điện thoại bị sai và hàm raise, thì danh bạ còn lại gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vị trí dòng gán", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "gán ở cuối hàm", "at": "nằm ở cuối hàm", "icon": "file", "c": 1}, {"t": "nếu gán ở đầu", "at": "đưa nó lên đầu", "icon": "warning", "c": "warn"}, {"t": "danh bạ còn lại gì?", "at": "danh bạ còn lại", "icon": "question", "c": 6}]}
- beats: "nằm ở cuối hàm" → gán ở cuối hàm; "đưa nó lên đầu" → nếu gán ở đầu; "danh bạ còn lại" → danh bạ còn lại gì?

## Scene 13 — Kiểm rồi mới sửa

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số sai đã nằm trong danh bạ rồi mới báo lỗi, dữ liệu bị sửa dở. Kiểm tra hết rồi mới gán thì có lỗi giữa chừng, danh bạ vẫn nguyên như cũ. Vì thế add contact chỉ gán ở dòng cuối cùng, khi mọi điều kiện đã qua."
- slots: {"board.layout": "flow", "board.title": "Kiểm rồi mới sửa", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "gán trước: dở", "at": "dữ liệu bị sửa dở", "icon": "cross", "c": "warn"}, {"t": "kiểm trước", "at": "rồi mới gán", "icon": "check", "c": "ok"}, {"t": "gán ở dòng cuối", "at": "chỉ gán ở dòng cuối", "icon": "pencil"}]}
- beats: "dữ liệu bị sửa dở" → gán trước: dở; "rồi mới gán" → kiểm trước; "chỉ gán ở dòng cuối" → gán ở dòng cuối
- sound: sfx__ui__ding-success__v1 @ "vẫn nguyên"

## Scene 14 — Đoán chỗ gọi thấy không

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "add contact không có return nào cả. Ở ngoài bạn gọi nó với danh bạ của mình, rồi nhìn lại danh bạ đó. Người mới có ở đó không, hay phải nhận dict trả về mới thấy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chỗ gọi thấy không", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "add_contact không return", "at": "không có return", "icon": "file", "c": 1}, {"t": "gọi với danh bạ của bạn", "at": "gọi nó với danh bạ", "icon": "plug"}, {"t": "thấy người mới không?", "at": "Người mới có ở đó", "icon": "question", "c": 6}]}
- beats: "không có return" → add_contact không return; "gọi nó với danh bạ" → gọi với danh bạ của bạn; "Người mới có ở đó" → thấy người mới không?

## Scene 15 — Đáp án không return

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có. Tham số contacts và biến ở ngoài cùng trỏ tới một dict, hàm sửa ngay trên dict đó nên bên ngoài thấy. Gọi hàm không chép dict ra bản mới, nên hàm chẳng cần trả dict đó về cho chỗ gọi."
- slots: {"board.layout": "flow", "board.title": "Đáp án không return", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Có", "at": "Có. Tham số", "icon": "check", "c": "ok"}, {"t": "hai tên, một dict", "at": "cùng trỏ tới", "icon": "eye", "c": 1}, {"t": "sửa tại chỗ", "at": "sửa ngay trên dict", "icon": "pencil"}]}
- beats: "Có. Tham số" → Có; "cùng trỏ tới" → hai tên, một dict; "sửa ngay trên dict" → sửa tại chỗ
- sound: sfx__ui__ding-success__v1 @ "bên ngoài thấy"

## Scene 16 — find phone

- type: code
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm thứ hai là find phone. Không thấy tên trong danh bạ thì raise ContactError, còn thấy thì trả về số. Chỗ gọi chỉ việc dùng con số, còn lỗi thì chuyển cho nơi nào biết cách nói với người dùng. Hàm này cũng không in gì ra màn hình, nên giao diện nào cũng gọi được."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/contacts.py", "code.highlight": "16-19", "code.lang": "python"}

## Scene 17 — Đoán file kiểm tra

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File check contacts thêm Lan một lần đúng, rồi thử thêm ba lần sai: tên rỗng, số mười hai ab, và Lan lần nữa. Cuối cùng in số người trong danh bạ. Ra mấy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán file kiểm tra", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "thêm Lan một lần", "at": "thêm Lan một lần đúng", "icon": "person", "c": 1}, {"t": "thử thêm 3 lần nữa", "at": "ba lần sai", "icon": "warning", "c": 2}, {"t": "Còn mấy người?", "at": "Ra mấy", "icon": "question", "c": 6}]}
- beats: "thêm Lan một lần đúng" → thêm Lan một lần; "ba lần sai" → thử thêm 3 lần nữa; "Ra mấy" → Còn mấy người?

## Scene 18 — Kiểm tra không cần gõ tay

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra một. Ba lần sai đều bị từ chối và không để lại gì. File kiểm tra này chạy lại bao nhiêu lần cũng cho kết quả như nhau, không phải gõ từng lệnh vào chương trình để thử các trường hợp sai."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/check_contacts.py", "code.highlight": "3-11,13", "code.lang": "python", "code.output": "Số người: 1"}

## Scene 19 — Chạy kiểm tra

- type: terminal
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy check contacts. Dòng đầu là số của Lan tìm được, ba dòng từ chối là ba lý do khác nhau, và dòng cuối cho biết danh bạ vẫn chỉ có một người. Không cần giao diện mà đã biết phần lõi đúng."
- slots: {"terminal.command": "python3 check_contacts.py", "terminal.stdout": "0901234567\nTừ chối: tên không được để trống\nTừ chối: số điện thoại phải gồm đúng 10 chữ số\nTừ chối: Lan đã có trong danh bạ\nSố người: 1"}

## Scene 20 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lõi đúng rồi mới làm giao diện!"
- slots: {"react.pose": "cheer", "react.caption": "Lõi đúng rồi *mới* vẽ giao diện!"}

## Scene 21 — Đoán try đặt đâu

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "contact app có vòng while True đọc lệnh. Bạn muốn một lệnh bị lỗi thì in lỗi rồi hỏi lệnh tiếp theo. Khối try nên bọc cả vòng lặp, hay nằm trong vòng lặp? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán try đặt đâu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "while True đọc lệnh", "at": "vòng while True", "icon": "repeat", "c": 1}, {"t": "try ngoài hay trong?", "at": "Khối try nên bọc", "icon": "question", "c": 6}]}
- beats: "vòng while True" → while True đọc lệnh; "Khối try nên bọc" → try ngoài hay trong?

## Scene 22 — Phần giao tiếp

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nằm trong vòng lặp. Lỗi ở lệnh này chỉ in ra một dòng rồi vòng lặp đọc lệnh mới, còn nếu bọc ngoài thì lỗi đầu tiên đá văng khỏi vòng và chương trình kết thúc. Chỉ có một except ContactError cho mọi lệnh."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/contact_app.py", "code.highlight": "5-22", "code.lang": "python", "code.output": "Lỗi: không tìm thấy Minh"}

## Scene 23 — Đoán except rộng

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn đổi except ContactError thành except Exception cho chắc. Sau đó họ gõ sai tên một biến trong code. Người dùng sẽ thấy gì, và bạn có biết đó là lỗi code không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán except rộng", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "except Exception", "at": "except Exception", "icon": "shield", "c": "warn"}, {"t": "gõ sai tên biến", "at": "gõ sai tên một biến", "icon": "pencil", "c": 1}, {"t": "Ai biết lỗi?", "at": "bạn có biết", "icon": "question", "c": 6}]}
- beats: "except Exception" → except Exception; "gõ sai tên một biến" → gõ sai tên biến; "bạn có biết" → Ai biết lỗi?

## Scene 24 — Đáp án except rộng

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Người dùng thấy một dòng Lỗi như thể họ nhập sai, còn lỗi lập trình bị che đi. Chỉ bắt ContactError thì NameError vẫn hiện ra đầy đủ, bạn biết ngay chỗ nào phải sửa. Còn bắt rộng thì người dùng nhập lại bao nhiêu lần cũng vẫn lỗi."
- slots: {"board.layout": "big", "board.title": "Đáp án except rộng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Bị che", "s": "chỉ bắt ContactError", "at": "lỗi lập trình bị che", "c": "ok"}]}
- beats: "lỗi lập trình bị che" → Bị che
- sound: sfx__ui__ding-success__v1 @ "lỗi lập trình bị che"

## Scene 25 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Che lỗi là tự giấu bug!"
- slots: {"react.pose": "shrug", "react.caption": "Che lỗi, *giấu* cả bug!"}

## Scene 26 — Phiên chạy thật

- type: terminal
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là một phiên chạy. Gõ thêm, nhập tên Lan và số điện thoại, chương trình báo đã lưu. Gõ tìm rồi nhập Minh thì báo không tìm thấy, và chương trình không chết mà hỏi lệnh tiếp theo. Đó là nhờ try nằm trong vòng lặp."
- slots: {"terminal.command": "python3 contact_app.py", "terminal.stdout": "Lệnh (thêm/tìm/thoát): thêm\nTên: Lan\nSố: 0901234567\nĐã lưu\nLệnh (thêm/tìm/thoát): tìm\nTên: Minh\nLỗi: không tìm thấy Minh"}

## Scene 27 — Đoán lệnh xoá

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm lệnh xoá. remove contact phải xoá một người và trả lại số vừa xoá để in. Người không có thì báo lỗi giống lệnh tìm. Bạn dùng lại hàm nào để đỡ phải viết kiểm tra mới?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lệnh xoá", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "xoá và trả số", "at": "trả lại số vừa xoá", "icon": "trash", "c": 1}, {"t": "không có: báo lỗi", "at": "báo lỗi giống lệnh tìm", "icon": "warning"}, {"t": "Dùng lại hàm nào?", "at": "dùng lại hàm nào", "icon": "question", "c": 6}]}
- beats: "trả lại số vừa xoá" → xoá và trả số; "báo lỗi giống lệnh tìm" → không có: báo lỗi; "dùng lại hàm nào" → Dùng lại hàm nào?

## Scene 28 — Đáp án lệnh xoá

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng lại find phone. Nó vừa kiểm tra tên vừa trả về số, rồi del contacts name, rồi return số đó. Nhờ vậy thông báo lỗi của lệnh xoá giống hệt lệnh tìm, và không phải viết hai lần cùng một kiểm tra."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/we_do_remove.py", "code.highlight": "4-7,11-16", "code.lang": "python", "code.output": "Đã xóa số: 0901234567\n{'Minh': '0907654321'}\nLỗi: không tìm thấy Lan"}

## Scene 29 — Đoán int số điện thoại

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn lưu int của chuỗi không chín không một hai ba bốn năm sáu bảy vào dict, rồi in số ra. Máy in đủ mười chữ số, hay khác đi? Bấm dừng rồi đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán int số điện thoại", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "int(\"0901234567\")", "at": "int của chuỗi", "icon": "data", "c": 1}, {"t": "In đủ 10 số?", "at": "Máy in đủ", "icon": "question", "c": 6}]}
- beats: "int của chuỗi" → int("0901234567"); "Máy in đủ" → In đủ 10 số?

## Scene 30 — Đáp án int

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In thiếu số không đầu, chỉ còn chín chữ số, mà không có lỗi nào. Bấm gọi bằng số điện thoại thiếu số không này thì sẽ gọi sai. Với số nguyên, số không ở đầu không có nghĩa. Giữ nguyên chuỗi là xong. Mã sinh viên, số tài khoản cũng vậy."
- slots: {"board.layout": "chat", "board.title": "Đáp án int", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "print → 901234567", "at": "In thiếu", "who": "ai", "mark": "err"}, {"t": "không báo lỗi", "at": "không có lỗi", "who": "ai"}, {"t": "lưu nguyên chuỗi", "at": "Giữ nguyên chuỗi", "who": "you", "mark": "ok"}]}
- beats: "In thiếu" → print → 901234567; "không có lỗi" → không báo lỗi; "Giữ nguyên chuỗi" → lưu nguyên chuỗi
- sound: sfx__ui__error-buzz__v1 @ "không có lỗi"

## Scene 31 — Đoán isdecimal

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "add contact dựa vào isdecimal để lọc số. Bạn print isdecimal của ba chuỗi: không chín không một, không chín a một, và một chuỗi rỗng. Ba giá trị in ra là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán isdecimal", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "\"0901\", \"09a1\", \"\"", "at": "ba chuỗi", "icon": "data", "c": 1}, {"t": "True hay False?", "at": "Ba giá trị in ra", "icon": "question", "c": 6}]}
- beats: "ba chuỗi" → "0901", "09a1", ""; "Ba giá trị in ra" → True hay False?

## Scene 32 — Đáp án isdecimal

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "True, False, False. Chuỗi có chữ a thì sai, chuỗi rỗng cũng sai vì không có chữ số nào. Nhờ vậy số điện thoại bỏ trống không lọt qua được bước kiểm tra trước khi lưu. Đi cùng nó còn có điều kiện đủ mười ký tự."
- slots: {"board.layout": "big", "board.title": "Đáp án isdecimal", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "T, F, F", "s": "chuỗi rỗng là False", "at": "True, False, False", "c": "ok"}]}
- beats: "True, False, False" → T, F, F
- sound: sfx__ui__ding-success__v1 @ "True, False, False"

## Scene 33 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chuỗi rỗng cũng bị chặn luôn!"
- slots: {"react.pose": "cheer", "react.caption": "Rỗng cũng *bị chặn*!"}

## Scene 34 — Đoán xoá khi duyệt

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn xoá mọi người có tên bắt đầu bằng L. Bạn viết vòng for đi qua contacts, và ngay trong vòng gọi del. Chương trình xoá sạch đúng ý, hay dừng vì lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán xoá khi duyệt", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "for name in contacts:", "at": "vòng for đi qua contacts", "icon": "repeat", "c": 1}, {"t": "del contacts[name]", "at": "gọi del", "icon": "trash", "c": 6}, {"t": "Đúng ý hay lỗi?", "at": "xoá sạch đúng ý", "icon": "question", "c": 6}]}
- beats: "vòng for đi qua contacts" → for name in contacts:; "gọi del" → del contacts[name]; "xoá sạch đúng ý" → Đúng ý hay lỗi?

## Scene 35 — Đổi dict khi đang duyệt

- type: mistake
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Runtime Error: kích thước dict đổi trong lúc đang duyệt. Vòng lặp đang đi trên chính dict bị sửa. Cách sửa là duyệt trên một bản sao các khoá, viết list của contacts trong vòng for. Bản sao đứng yên, còn dict thì được sửa thoải mái."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/018-project-contact-book/code/broken_delete_in_loop.py", "mistake.error": "RuntimeError: dictionary changed size during iteration", "mistake.code_fix": "video-engine/productions/python/core/018-project-contact-book/snippets/fixed_delete_in_loop.py"}
- sound: sfx__ui__error-buzz__v1 @ "Runtime Error"

## Scene 36 — Đoán try sau lời gọi

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoạn này gọi find phone ở dòng riêng, rồi mới mở try để in kết quả, có except ContactError. Danh bạ đang trống. Lỗi có được bắt không? Để ý dòng nào nằm trong try."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán try sau lời gọi", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "phone = find_phone(...)", "at": "gọi find phone ở dòng riêng", "icon": "search", "c": 6}, {"t": "try: print(phone)", "at": "mới mở try", "icon": "shield", "c": 1}, {"t": "Có bắt được không?", "at": "Lỗi có được bắt", "icon": "question", "c": 6}]}
- beats: "gọi find phone ở dòng riêng" → phone = find_phone(...); "mới mở try" → try: print(phone); "Lỗi có được bắt" → Có bắt được không?

## Scene 37 — Lời gọi nằm ngoài try

- type: mistake
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không bắt được, chương trình dừng với ContactError. Lời gọi gây lỗi nằm trước try, nên lỗi đi thẳng ra ngoài. Đưa dòng gọi vào trong try là xong. Tên lỗi có thêm contacts chấm vì nó định nghĩa ở module đó."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/018-project-contact-book/snippets/broken_uncaught.py", "mistake.error": "contacts.ContactError: không tìm thấy Lan", "mistake.code_fix": "video-engine/productions/python/core/018-project-contact-book/snippets/fixed_uncaught.py"}
- sound: sfx__ui__error-buzz__v1 @ "Không bắt được"

## Scene 38 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi chạy trước khi giăng lưới!"
- slots: {"react.pose": "surprised", "react.caption": "Lỗi chạy *trước* khi giăng lưới!"}

## Scene 39 — Đoán danh sách xếp

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh bạ có Minh, lan viết thường và Lan Anh. Bài tự làm: liệt kê xếp theo tên, không phân biệt hoa thường. Ba người in ra theo thứ tự nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán danh sách xếp", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Minh, lan, Lan Anh", "at": "có Minh, lan", "icon": "person", "c": 1}, {"t": "xếp không phân biệt hoa", "at": "không phân biệt hoa thường", "icon": "search"}, {"t": "Thứ tự ra sao?", "at": "theo thứ tự nào", "icon": "question", "c": 6}]}
- beats: "có Minh, lan" → Minh, lan, Lan Anh; "không phân biệt hoa thường" → xếp không phân biệt hoa; "theo thứ tự nào" → Thứ tự ra sao?

## Scene 40 — Liệt kê và xếp

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "lan, rồi Lan Anh, rồi Minh. list contacts gọi sorted trên các cặp, key là tên đã đổi thành chữ thường, nên chữ L hoa và thường được coi như nhau. Phần chạy thử nằm trong khối name bằng main."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/you_do_1_list.py", "code.highlight": "1-2,5-8", "code.lang": "python", "code.output": "lan: 0901234567\nLan Anh: 0912345678\nMinh: 0907654321"}

## Scene 41 — Đoán tìm chuỗi con

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lệnh tìm theo một phần tên: nhập LAN viết hoa. Danh bạ vẫn có Minh, lan và Lan Anh. Hàm nên trả về những tên nào, và có tính cả Lan Anh không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tìm chuỗi con", "board.kicker": "TỰ LÀM", "board.items": [{"t": "search(\"LAN\")", "at": "nhập LAN viết hoa", "icon": "search", "c": 6}, {"t": "tính Lan Anh không?", "at": "có tính cả", "icon": "question", "c": 6}]}
- beats: "nhập LAN viết hoa" → search("LAN"); "có tính cả" → tính Lan Anh không?

## Scene 42 — Tìm theo phần tên

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trả về hai tên: lan và Lan Anh. search đổi cả chuỗi tìm lẫn tên sang chữ thường, rồi dùng từ in xem chuỗi tìm có nằm trong tên không. Minh không chứa lan nên bị bỏ qua. Kết quả giữ đúng cách viết hoa gốc."
- slots: {"code.file": "tracks/python/core/L1-junior/018-project-contact-book/code/you_do_2_search.py", "code.highlight": "1-6,10", "code.lang": "python", "code.output": "['lan', 'Lan Anh']"}

## Scene 43 — Thêm lệnh mới

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn thêm lệnh xoá và xem, bạn chỉ thêm hai nhánh elif vào vòng lặp, gọi các hàm đã viết. Danh bạ trống thì xem in Danh bạ trống. Phần báo lỗi giữ nguyên, không viết thêm except nào. Hai lệnh mới cũng báo lỗi theo đúng một đường."
- slots: {"board.layout": "flow", "board.title": "Thêm lệnh mới", "board.kicker": "MỞ RỘNG", "board.items": [{"t": "elif xóa / xem", "at": "hai nhánh elif", "icon": "pencil", "c": 1}, {"t": "dùng hàm đã viết", "at": "các hàm đã viết", "icon": "plug", "c": "ok"}, {"t": "except giữ nguyên", "at": "Phần báo lỗi giữ", "icon": "shield"}]}
- beats: "hai nhánh elif" → elif xóa / xem; "các hàm đã viết" → dùng hàm đã viết; "Phần báo lỗi giữ" → except giữ nguyên

## Scene 44 — Đoán sửa quy tắc

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sếp muốn tên dài tối đa năm mươi ký tự. Bạn sửa file nào, thêm dòng gì, và contact app có cần đổi theo không? Nghĩ rồi mới bấm xem tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sửa quy tắc", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "tên tối đa 50 ký tự", "at": "tối đa năm mươi", "icon": "data", "c": 1}, {"t": "sửa file nào?", "at": "sửa file nào", "icon": "question", "c": 1}, {"t": "app có đổi không?", "at": "contact app có cần", "icon": "question", "c": 2}]}
- beats: "tối đa năm mươi" → tên tối đa 50 ký tự; "sửa file nào" → sửa file nào?; "contact app có cần" → app có đổi không?

## Scene 45 — Đáp án quy tắc mới

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ sửa contacts, thêm vào add contact một điều kiện len của name lớn hơn năm mươi thì raise ContactError. contact app không phải đổi, vì nó đã bắt ContactError và in câu lỗi ra. Mọi giao diện gọi hàm này đều nhận quy tắc mới."
- slots: {"board.layout": "flow", "board.title": "Đáp án quy tắc mới", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "sửa contacts.py", "at": "Chỉ sửa contacts", "icon": "pencil", "c": 1}, {"t": "len > 50: raise", "at": "len của name", "icon": "key"}, {"t": "app không đổi", "at": "không phải đổi", "icon": "check", "c": "ok"}]}
- beats: "Chỉ sửa contacts" → sửa contacts.py; "len của name" → len > 50: raise; "không phải đổi" → app không đổi
- sound: sfx__ui__ding-success__v1 @ "không phải đổi"

## Scene 46 — Ôn nhanh

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Vì sao contacts không có print? Vì sao số điện thoại lưu chuỗi? Và đang duyệt dict mà muốn xoá thì duyệt cái gì? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Sao không có print?", "at": "không có print", "icon": "question", "c": 1}, {"t": "Sao số là chuỗi?", "at": "số điện thoại lưu chuỗi", "icon": "question", "c": 2}, {"t": "Xoá khi duyệt: sao?", "at": "muốn xoá thì duyệt", "icon": "question", "c": 3}]}
- beats: "không có print" → Sao không có print?; "số điện thoại lưu chuỗi" → Sao số là chuỗi?; "muốn xoá thì duyệt" → Xoá khi duyệt: sao?

## Scene 47 — Tóm lại

- type: summary
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Phần xử lý không hỏi không in. Kiểm tra hết rồi mới sửa dữ liệu. Một loại lỗi riêng với một chỗ bắt. Số bắt đầu bằng không thì lưu chuỗi. Và xoá khi duyệt thì duyệt bản sao."
- slots: {"summary.points": ["Xử lý riêng, giao tiếp riêng", "Kiểm hết rồi mới sửa", "Một lỗi riêng, một chỗ bắt", "Số có 0 đầu: lưu chuỗi"]}

## Scene 48 — Bài tiếp

- type: cta
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Code của bạn đã chia thành hai phần rõ ràng. Nhưng tắt chương trình là mất hết danh bạ. Vậy làm sao giữ lại sau khi tắt? Bài tiếp theo: đọc ghi file. Nhớ tự thêm lệnh xoá trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Đọc ghi file"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "contacts giữ nguyên" |
| 9 | sfx__ui__ding-success__v1 | "bị ghi đè" |
| 13 | sfx__ui__ding-success__v1 | "vẫn nguyên" |
| 15 | sfx__ui__ding-success__v1 | "bên ngoài thấy" |
| 24 | sfx__ui__ding-success__v1 | "lỗi lập trình bị che" |
| 30 | sfx__ui__error-buzz__v1 | "không có lỗi" |
| 32 | sfx__ui__ding-success__v1 | "True, False, False" |
| 35 | sfx__ui__error-buzz__v1 | "Runtime Error" |
| 37 | sfx__ui__error-buzz__v1 | "Không bắt được" |
| 45 | sfx__ui__ding-success__v1 | "không phải đổi" |
