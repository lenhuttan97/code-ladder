---
format: youtube
lesson: tracks/python/core/L1-junior/019-file-io/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.5s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sổ liên lạc ở bài trước chạy rất ổn, nhưng tắt chương trình là mất sạch. Gõ lại cả danh bạ mỗi lần mở máy thì ai chịu nổi?"
- slots: {"hook.text": "Tắt máy là mất hết?"}

## Scene 2 — Hứa

- type: title
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn ghi và đọc được file văn bản, biết chế độ mở nào xoá nội dung cũ, ghép đường dẫn bằng Path, và xử lý được trường hợp file chưa có. Cuối bài có bốn bài tập tự làm về file."
- slots: {"title.kicker": "PYTHON #019", "title.title": "Dữ liệu không mất nữa", "title.sub": "open → chế độ → Path → lỗi hay gặp"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Vì sao cần file

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Biến chỉ sống trong bộ nhớ của chương trình đang chạy, tắt đi là mất. File nằm trên ổ đĩa, nên lần chạy sau vẫn đọc lại được. Công việc luôn theo ba bước: mở file, đọc hoặc ghi, rồi đóng."
- slots: {"board.layout": "flow", "board.title": "Vì sao cần file", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "biến: trong bộ nhớ", "at": "Biến chỉ sống", "icon": "warning", "c": "warn"}, {"t": "file: trên ổ đĩa", "at": "File nằm trên ổ đĩa", "icon": "file", "c": 1}, {"t": "mở, dùng, đóng", "at": "ba bước", "icon": "repeat", "c": "ok"}]}
- beats: "Biến chỉ sống" → biến: trong bộ nhớ; "File nằm trên ổ đĩa" → file: trên ổ đĩa; "ba bước" → mở, dùng, đóng

## Scene 5 — with và open

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết with open, đưa tên file, chế độ và bảng mã, rồi as file. open trả về một đối tượng để đọc hoặc ghi. with bảo đảm file được đóng khi ra khỏi khối, kể cả khi bên trong có lỗi."
- slots: {"board.layout": "flow", "board.title": "with và open", "board.kicker": "CÚ PHÁP", "board.items": [{"t": "with open(...)", "at": "Viết with open", "icon": "file", "c": 1}, {"t": "as file", "at": "rồi as file", "icon": "pencil", "c": 6}, {"t": "tự đóng file", "at": "được đóng khi ra khỏi", "icon": "lock", "c": "ok"}]}
- beats: "Viết with open" → with open(...); "rồi as file" → as file; "được đóng khi ra khỏi" → tự đóng file
- sound: sfx__ui__ding-success__v1 @ "được đóng khi ra khỏi"

## Scene 6 — Đoán hai lần write

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong một khối with, bạn gọi write chữ sữa, rồi gọi write chữ bánh ngay sau đó, không thêm ký tự nào khác. Mở file ra, hai chữ nằm trên hai dòng, hay dính liền nhau? Đoán xong hãy bấm chạy tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai lần write", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "write(\"sữa\")", "at": "write chữ sữa", "icon": "pencil", "c": 1}, {"t": "write(\"bánh\")", "at": "write chữ bánh", "icon": "pencil", "c": 2}, {"t": "Hai dòng hay dính?", "at": "hai chữ nằm", "icon": "question", "c": 6}]}
- beats: "write chữ sữa" → write("sữa"); "write chữ bánh" → write("bánh"); "hai chữ nằm" → Hai dòng hay dính?

## Scene 7 — Đáp án hai lần write

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dính liền thành sữabánh. write ghi đúng những gì bạn đưa, không tự xuống dòng như print. Muốn mỗi món một dòng thì tự viết dấu xuống dòng, gạch chéo ngược n, ở cuối mỗi chuỗi. Đọc lại cả file là thấy ngay."
- slots: {"board.layout": "big", "board.title": "Đáp án hai lần write", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Dính liền", "s": "write không tự xuống dòng", "at": "Dính liền", "c": "ok"}]}
- beats: "Dính liền" → Dính liền
- sound: sfx__ui__ding-success__v1 @ "Dính liền"

## Scene 8 — Ba chế độ

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chế độ là một chữ cái. r là đọc, cũng là mặc định khi bạn không ghi gì. w là ghi, tạo file nếu chưa có, còn đã có thì xoá sạch trước. a là ghi thêm vào cuối, giữ nguyên phần cũ."
- slots: {"board.layout": "cards", "board.title": "Ba chế độ", "board.kicker": "BA CHỮ CÁI", "board.items": [{"t": "\"r\"", "s": "đọc, mặc định", "at": "r là đọc", "icon": "search"}, {"t": "\"w\"", "s": "xoá rồi ghi", "at": "w là ghi", "icon": "warning"}, {"t": "\"a\"", "s": "ghi vào cuối", "at": "a là ghi thêm", "icon": "check"}]}
- beats: "r là đọc" → "r"; "w là ghi" → "w"; "a là ghi thêm" → "a"

## Scene 9 — Đoán thư mục chưa có

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn ghi file mới a chấm txt vào thư mục out, mà thư mục out chưa tồn tại. Chế độ w tạo được file mới. Vậy lệnh open này chạy được, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thư mục chưa có", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "open(\"out/a.txt\", \"w\")", "at": "ghi file mới", "icon": "pencil", "c": 6}, {"t": "chưa có thư mục out", "at": "thư mục out chưa tồn tại", "icon": "warning", "c": "warn"}, {"t": "Chạy hay lỗi?", "at": "chạy được, hay", "icon": "question", "c": 6}]}
- beats: "ghi file mới" → open("out/a.txt", "w"); "thư mục out chưa tồn tại" → chưa có thư mục out; "chạy được, hay" → Chạy hay lỗi?

## Scene 10 — Đáp án thư mục

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo File Not Found Error. open tạo được file, nhưng không tạo thư mục chứa nó. Phải tạo thư mục trước bằng mkdir, thêm exist ok bằng True để lần chạy sau không lỗi vì thư mục đã có. parents bằng True thì tạo cả chuỗi thư mục."
- slots: {"board.layout": "big", "board.title": "Đáp án thư mục", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Lỗi", "s": "open không tạo thư mục", "at": "Báo File Not Found", "c": "ok"}]}
- beats: "Báo File Not Found" → Lỗi
- sound: sfx__ui__ding-success__v1 @ "Báo File Not Found"

## Scene 11 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tạo file được, thư mục thì không!"
- slots: {"react.pose": "oops", "react.caption": "File *được*, thư mục *không*!"}

## Scene 12 — Nhật ký: ghi

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là diary. Đầu tiên tạo thư mục diary bằng mkdir, rồi ghép đường dẫn tới study chấm txt. Lần mở đầu dùng w để bắt đầu file mới. Lần mở sau dùng a để ghi thêm hai dòng nữa."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/diary.py", "code.highlight": "1-12", "code.lang": "python", "code.output": "1. Học hàm"}

## Scene 13 — Đoán bỏ strip

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đọc lại bằng vòng for, mỗi dòng in bằng print. Giả sử bạn in thẳng biến line, không gọi strip. Màn hình vẫn như cũ, hay có gì khác lạ? Nghĩ xem line đang chứa gì."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bỏ strip", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "for line in file:", "at": "bằng vòng for", "icon": "repeat", "c": 1}, {"t": "print(line)", "at": "in thẳng biến line", "icon": "pencil", "c": 6}, {"t": "Có gì khác?", "at": "vẫn như cũ", "icon": "question", "c": 6}]}
- beats: "bằng vòng for" → for line in file:; "in thẳng biến line" → print(line); "vẫn như cũ" → Có gì khác?

## Scene 14 — Đáp án bỏ strip

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giữa các dòng hiện thêm dòng trống. Mỗi line còn ký tự xuống dòng ở cuối, mà print cũng tự xuống dòng thêm lần nữa. strip bỏ ký tự thừa đó đi nên các dòng nằm sát nhau. Đây là lỗi trình bày, dữ liệu trong file vẫn đúng."
- slots: {"board.layout": "big", "board.title": "Đáp án bỏ strip", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Dòng trống", "s": "xuống dòng hai lần", "at": "dòng trống", "c": "ok"}]}
- beats: "dòng trống" → Dòng trống
- sound: sfx__ui__ding-success__v1 @ "dòng trống"

## Scene 15 — Phản ứng

- type: react
- duration: 2.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một ký tự ẩn làm thưa cả màn hình!"
- slots: {"react.pose": "surprised", "react.caption": "Ký tự *ẩn* làm thưa dòng!"}

## Scene 16 — Chạy nhật ký

- type: terminal
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy diary. Ba dòng được đánh số, đúng thứ tự đã ghi: dòng đầu từ lần mở w, hai dòng sau từ lần mở a. Cuối cùng là tên file và thư mục chứa nó, lấy ra từ chính đường dẫn."
- slots: {"terminal.command": "python3 diary.py", "terminal.stdout": "1. Học hàm\n2. Học dict\n3. Học đọc file\nTên file: study.txt\nThư mục: diary"}

## Scene 17 — Bảng mã

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File trên ổ đĩa là các byte, bảng mã là quy tắc đổi giữa byte và chữ. Tiếng Việt nên dùng UTF-8. Từ Python ba chấm mười lăm, open mặc định UTF-8, còn bản trước theo hệ điều hành, nên trên Windows chữ có dấu dễ hỏng. Ghi rõ encoding thì máy nào cũng đúng."
- slots: {"board.layout": "flow", "board.title": "Bảng mã", "board.kicker": "TIẾNG VIỆT", "board.items": [{"t": "byte ↔ chữ", "at": "quy tắc đổi", "icon": "data", "c": 1}, {"t": "dùng utf-8", "at": "Tiếng Việt nên dùng", "icon": "check", "c": "ok"}, {"t": "bản cũ: theo máy", "at": "bản trước theo", "icon": "warning", "c": "warn"}, {"t": "ghi rõ encoding", "at": "Ghi rõ encoding", "icon": "pencil"}]}
- beats: "quy tắc đổi" → byte ↔ chữ; "Tiếng Việt nên dùng" → dùng utf-8; "bản trước theo" → bản cũ: theo máy; "Ghi rõ encoding" → ghi rõ encoding

## Scene 18 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghi rõ bảng mã cho chắc!"
- slots: {"react.pose": "point", "react.caption": "Ghi *utf-8* cho chắc!"}

## Scene 19 — pathlib

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Path là đối tượng đại diện cho một đường dẫn. Dấu gạch chéo ghép các phần, đúng trên cả Windows và Linux. exists hỏi file có chưa, mkdir tạo thư mục, glob tìm file theo mẫu. File nhỏ còn có read text và write text."
- slots: {"board.layout": "cards", "board.title": "pathlib", "board.kicker": "ĐƯỜNG DẪN", "board.items": [{"t": "folder / \"a.txt\"", "s": "ghép đường dẫn", "at": "gạch chéo ghép", "icon": "plug"}, {"t": "exists()", "s": "có file chưa", "at": "exists hỏi", "icon": "search"}, {"t": "glob(\"*.txt\")", "s": "tìm theo mẫu", "at": "glob tìm file", "icon": "data"}]}
- beats: "gạch chéo ghép" → folder / "a.txt"; "exists hỏi" → exists(); "glob tìm file" → glob("*.txt")

## Scene 20 — Đoán name và parent

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Path photos, gạch chéo hai nghìn không trăm hai mươi sáu, gạch chéo tet chấm jpg. Bạn print path chấm name, rồi print path chấm parent chấm name. Hai dòng ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán name và parent", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "photos/2026/tet.jpg", "at": "Path photos", "icon": "file", "c": 1}, {"t": "path.name", "at": "print path chấm name", "icon": "search", "c": 1}, {"t": "path.parent.name", "at": "parent chấm name", "icon": "question", "c": 6}]}
- beats: "Path photos" → photos/2026/tet.jpg; "print path chấm name" → path.name; "parent chấm name" → path.parent.name

## Scene 21 — Đáp án name

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra tet chấm jpg rồi hai nghìn không trăm hai mươi sáu. name là phần cuối của đường dẫn, còn parent là đường dẫn thư mục chứa nó, nên name của parent chỉ là tên thư mục đó. Cả hai dòng này không cần file thật phải tồn tại."
- slots: {"board.layout": "big", "board.title": "Đáp án name", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "tet.jpg", "s": "rồi 2026", "at": "Ra tet", "c": "ok"}]}
- beats: "Ra tet" → tet.jpg
- sound: sfx__ui__ding-success__v1 @ "Ra tet"

## Scene 22 — Đoán file ở đâu

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File code nằm trong thư mục app của Lan. Nhưng Lan đứng ở thư mục home của mình, gõ python3 app gạch chéo main chấm py. Trong code có open data chấm txt. Python tìm file đó ở đâu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán file ở đâu", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "code: /home/lan/app/", "at": "thư mục app", "icon": "file", "c": 1}, {"t": "đang đứng: /home/lan", "at": "đứng ở thư mục home", "icon": "person", "c": 2}, {"t": "open(\"data.txt\") ở đâu?", "at": "tìm file đó ở đâu", "icon": "question", "c": 6}]}
- beats: "thư mục app" → code: /home/lan/app/; "đứng ở thư mục home" → đang đứng: /home/lan; "tìm file đó ở đâu" → open("data.txt") ở đâu?

## Scene 23 — Đường dẫn tương đối

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ở ngay thư mục home của Lan. Đường dẫn không bắt đầu từ gốc được tính từ thư mục bạn đang đứng khi gõ lệnh, không phải thư mục chứa file code. Không chắc đang ở đâu thì in Path chấm cwd."
- slots: {"board.layout": "flow", "board.title": "Đường dẫn tương đối", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "/home/lan/data.txt", "at": "Ở ngay thư mục home", "icon": "file", "c": "ok"}, {"t": "tính từ chỗ đứng", "at": "bạn đang đứng", "icon": "person"}, {"t": "Path.cwd()", "at": "in Path chấm cwd", "icon": "search"}]}
- beats: "Ở ngay thư mục home" → /home/lan/data.txt; "bạn đang đứng" → tính từ chỗ đứng; "in Path chấm cwd" → Path.cwd()
- sound: sfx__ui__ding-success__v1 @ "Ở ngay"

## Scene 24 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đứng đâu thì Python tìm ở đó!"
- slots: {"react.pose": "point", "react.caption": "*Đứng đâu*, tìm ở đó!"}

## Scene 25 — Đoán đọc file không có

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một tình huống hay gặp. Đoạn này mở file tên chua co chấm txt ở chế độ mặc định rồi in nội dung. Trong thư mục không có file đó. Python tự tạo file rỗng, in ra chuỗi rỗng, hay dừng vì lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đọc file không có", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "open(\"chua_co.txt\")", "at": "mở file tên", "icon": "search", "c": 6}, {"t": "file không có", "at": "không có file đó", "icon": "warning", "c": "warn"}, {"t": "Lỗi gì hay rỗng?", "at": "tự tạo file rỗng", "icon": "question", "c": 6}]}
- beats: "mở file tên" → open("chua_co.txt"); "không có file đó" → file không có; "tự tạo file rỗng" → Lỗi gì hay rỗng?

## Scene 26 — Đọc file không có

- type: mistake
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo File Not Found Error, kèm đúng tên file nó tìm. Hoặc bạn gõ sai tên, hoặc đang đứng ở thư mục khác. Nếu thiếu file là chuyện có thể xảy ra, hãy bắt lỗi này và xử lý. In Path chấm cwd để xem đang đứng đâu."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/019-file-io/snippets/broken_not_found.py", "mistake.error": "FileNotFoundError: [Errno 2] No such file or directory: 'chua_co.txt'", "mistake.code_fix": "video-engine/productions/python/core/019-file-io/snippets/fixed_not_found.py"}
- sound: sfx__ui__error-buzz__v1 @ "File Not Found"

## Scene 27 — Đoán write số

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn mở age chấm txt để ghi, rồi gọi write với số hai mươi, không đặt trong ngoặc kép. print thì in số thoải mái. write có nhận số này không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán write số", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "file.write(20)", "at": "write với số hai mươi", "icon": "pencil", "c": 6}, {"t": "print(20) thì được", "at": "in số thoải mái", "icon": "data"}, {"t": "write có nhận?", "at": "có nhận số này", "icon": "question", "c": 6}]}
- beats: "write với số hai mươi" → file.write(20); "in số thoải mái" → print(20) thì được; "có nhận số này" → write có nhận?

## Scene 28 — write cần chuỗi

- type: mistake
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không nhận. Báo Type Error: đối số của write phải là chuỗi, không phải int. print tự đổi kiểu giúp bạn, còn write thì không. Bọc số trong f-string, thêm dấu xuống dòng, là ghi được. Muốn nối số vào câu cũng làm vậy."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/019-file-io/snippets/broken_write_int.py", "mistake.error": "TypeError: write() argument must be str, not int", "mistake.code_fix": "video-engine/productions/python/core/019-file-io/snippets/fixed_write_int.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 29 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "write khó tính hơn print nhiều!"
- slots: {"react.pose": "shrug", "react.caption": "write *khó tính* hơn print!"}

## Scene 30 — Đoán đọc file thiếu

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bảng điểm cao. Hàm load scores đọc mỗi dòng một số. Lần chạy đầu tiên chưa hề có file điểm nào. Theo bạn, hàm nên để chương trình báo lỗi, hay trả về cái gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đọc file thiếu", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "load_scores(path)", "at": "Hàm load scores", "icon": "gear", "c": 1}, {"t": "lần đầu chưa có file", "at": "Lần chạy đầu tiên", "icon": "warning", "c": 6}, {"t": "Nên trả về gì?", "at": "trả về cái gì", "icon": "question", "c": 6}]}
- beats: "Hàm load scores" → load_scores(path); "Lần chạy đầu tiên" → lần đầu chưa có file; "trả về cái gì" → Nên trả về gì?

## Scene 31 — load_scores

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trả về list rỗng, vì lần đầu chưa có file là chuyện bình thường. try mở file, mỗi dòng đổi sang int rồi thêm vào list. int tự bỏ ký tự xuống dòng. except File Not Found Error trả về list rỗng. Đó không phải lỗi của người dùng."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/we_do_high_scores.py", "code.highlight": "4-12", "code.lang": "python", "code.output": "Lần đầu: []"}

## Scene 32 — Đoán ghi số

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ lưu hai điểm, chín mươi và bảy mươi lăm, mỗi điểm một dòng. score là số nguyên, còn file văn bản làm việc với chữ. Bạn đưa gì vào write để mỗi điểm một dòng?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ghi số", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "[90, 75]", "at": "hai điểm", "icon": "data", "c": 1}, {"t": "score là int", "at": "score là số nguyên", "icon": "warning", "c": 6}, {"t": "write(???)", "at": "đưa gì vào write", "icon": "question", "c": 6}]}
- beats: "hai điểm" → [90, 75]; "score là số nguyên" → score là int; "đưa gì vào write" → write(???)

## Scene 33 — save_scores

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đưa một f-string: score trong ngoặc nhọn, theo sau là dấu xuống dòng. f-string đổi số thành chuỗi luôn. Hàm mở bằng w, vì ta muốn thay toàn bộ bảng điểm cũ bằng bảng mới chứ không nối thêm. Đọc lại thì int đổi từng dòng về số."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/we_do_high_scores.py", "code.highlight": "15-23", "code.lang": "python", "code.output": "Đọc lại: [90, 75]"}

## Scene 34 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lần này w lại đúng việc!"
- slots: {"react.pose": "cheer", "react.caption": "Đúng chỗ thì *w* lại hay!"}

## Scene 35 — Đoán log năm lần

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn mở log chấm txt bằng w, ghi dòng đã chạy. Bạn ấy chạy chương trình năm lần, rồi mở file đếm. Trong file có năm dòng, một dòng, hay không dòng nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán log năm lần", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "open(\"log.txt\", \"w\")", "at": "mở log chấm txt", "icon": "pencil", "c": 6}, {"t": "chạy 5 lần", "at": "năm lần", "icon": "repeat", "c": 1}, {"t": "Mấy dòng?", "at": "có năm dòng", "icon": "question", "c": 6}]}
- beats: "mở log chấm txt" → open("log.txt", "w"); "năm lần" → chạy 5 lần; "có năm dòng" → Mấy dòng?

## Scene 36 — w giữa các lần chạy

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ một dòng. Lần chạy nào cũng mở bằng w, nên nội dung của lần trước bị xoá ngay khi mở. Nhật ký phải dùng a, khi đó mỗi lần chạy nối thêm một dòng, sau năm lần có đủ năm."
- slots: {"board.layout": "chat", "board.title": "w giữa các lần chạy", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "còn 1 dòng", "at": "Chỉ một dòng", "who": "ai", "mark": "err"}, {"t": "mỗi lần mở w là xoá", "at": "nội dung của lần trước", "who": "ai"}, {"t": "đổi thành \"a\"", "at": "phải dùng a", "who": "you", "mark": "ok"}]}
- beats: "Chỉ một dòng" → còn 1 dòng; "nội dung của lần trước" → mỗi lần mở w là xoá; "phải dùng a" → đổi thành "a"
- sound: sfx__ui__error-buzz__v1 @ "Chỉ một dòng"

## Scene 37 — Tự làm đếm ký tự

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Ghi ba tên Lan, Minh và Hoa, mỗi tên một dòng, rồi đọc cả file bằng read và in len của chuỗi. Ra mấy? Đếm kỹ, đừng quên thứ gì."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm đếm ký tự", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Lan, Minh, Hoa", "at": "Ghi ba tên", "icon": "person", "c": 1}, {"t": "len(file.read())", "at": "in len", "icon": "data"}, {"t": "Ra mấy?", "at": "Ra mấy", "icon": "question", "c": 6}]}
- beats: "Ghi ba tên" → Lan, Minh, Hoa; "in len" → len(file.read()); "Ra mấy" → Ra mấy?

## Scene 38 — Đáp án đếm ký tự

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mười ba. Lan ba chữ, Minh bốn, Hoa ba, cộng lại mười, rồi thêm ba ký tự xuống dòng. Ký tự xuống dòng không nhìn thấy trên màn hình nhưng vẫn nằm trong file và vẫn được đếm. len đếm ký tự, không đếm byte."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/you_do_1_write.py", "code.highlight": "1-7", "code.lang": "python", "code.output": "13"}

## Scene 39 — Tự làm lọc dòng lỗi

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File log có ba dòng: OK a, lỗi b và lỗi c. Bạn cần chép các dòng bắt đầu bằng chữ lỗi sang errors chấm txt. Cần mở mấy file cùng lúc, và mỗi file chế độ gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm lọc dòng lỗi", "board.kicker": "TỰ LÀM", "board.items": [{"t": "OK a, LỖI b, LỖI c", "at": "ba dòng", "icon": "file", "c": 1}, {"t": "chép dòng LỖI", "at": "chép các dòng", "icon": "pencil"}, {"t": "mấy file, chế độ gì?", "at": "mở mấy file", "icon": "question", "c": 6}]}
- beats: "ba dòng" → OK a, LỖI b, LỖI c; "chép các dòng" → chép dòng LỖI; "mở mấy file" → mấy file, chế độ gì?

## Scene 40 — Đáp án lọc dòng

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai file: nguồn mở để đọc, đích mở bằng w để ghi. Duyệt từng dòng của nguồn, dòng nào startswith lỗi thì write sang đích. Dòng đã có sẵn ký tự xuống dòng, nên không cần thêm. Hai khối with lồng nhau đóng cả hai file."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/you_do_2_filter.py", "code.highlight": "5-11", "code.lang": "python", "code.output": "LỖI b\nLỖI c"}

## Scene 41 — Tự làm tìm file txt

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thư mục docs có a chấm txt, b chấm md và c chấm txt. Bạn muốn in tên các file đuôi txt theo thứ tự chữ cái. Hai hàm nào ghép lại làm được việc này?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm tìm file txt", "board.kicker": "TỰ LÀM", "board.items": [{"t": "a.txt, b.md, c.txt", "at": "Thư mục docs", "icon": "file", "c": 1}, {"t": "chỉ .txt, theo thứ tự", "at": "đuôi txt", "icon": "target"}, {"t": "Hàm nào?", "at": "Hai hàm nào", "icon": "question", "c": 6}]}
- beats: "Thư mục docs" → a.txt, b.md, c.txt; "đuôi txt" → chỉ .txt, theo thứ tự; "Hai hàm nào" → Hàm nào?

## Scene 42 — Đáp án tìm file

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng glob với mẫu sao chấm txt để lọc, rồi sorted để xếp theo tên. Dấu sao khớp mọi tên, nên b chấm md bị bỏ. Cần sorted vì glob không hứa trả file theo thứ tự nào. Còn lại a chấm txt và c chấm txt."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/you_do_3_find.py", "code.highlight": "3-6,8-9", "code.lang": "python", "code.output": "a.txt\nc.txt"}

## Scene 43 — Tự làm sao lưu

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Viết backup: chép nội dung một file sang file cùng thư mục, thêm đuôi chấm bak. Gọi với note chấm txt đang có và none chấm txt không có. Mỗi lần in gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm sao lưu", "board.kicker": "TỰ LÀM", "board.items": [{"t": "backup(path)", "at": "Viết backup", "icon": "gear", "c": 1}, {"t": "note.txt: có", "at": "note chấm txt đang có", "icon": "file"}, {"t": "none.txt: không có", "at": "none chấm txt không có", "icon": "warning"}, {"t": "In gì?", "at": "Mỗi lần in gì", "icon": "question", "c": 6}]}
- beats: "Viết backup" → backup(path); "note chấm txt đang có" → note.txt: có; "none chấm txt không có" → none.txt: không có; "Mỗi lần in gì" → In gì?

## Scene 44 — Đáp án sao lưu

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đọc toàn bộ bằng read text, ghép tên đích từ parent và name cộng chấm bak, rồi write text. File gốc không có thì read text tự báo File Not Found Error, nên chỗ gọi bắt lỗi đó và báo rõ tên."
- slots: {"code.file": "tracks/python/core/L1-junior/019-file-io/code/you_do_4_backup.py", "code.highlight": "4-8,11-16", "code.lang": "python", "code.output": "Đã chép sang note.txt.bak\nKhông có file none.txt"}

## Scene 45 — for hay read

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hai cách đọc. read lấy cả file thành một chuỗi, gọn với file nhỏ. Vòng for đưa ra từng dòng, không nạp cả file vào bộ nhớ, nên hợp với file lớn hoặc khi xử lý được từng dòng một."
- slots: {"board.layout": "versus", "board.title": "for hay read", "board.kicker": "CHỌN CÁCH ĐỌC", "board.items": [{"t": "file.read()", "at": "read lấy cả file", "icon": "file", "c": 1, "l": ["cả file một chuỗi"]}, {"t": "for line in file", "at": "Vòng for đưa ra", "icon": "repeat", "c": 2, "l": ["từng dòng, ít bộ nhớ"]}]}
- beats: "read lấy cả file" → file.read(); "Vòng for đưa ra" → for line in file

## Scene 46 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Chế độ nào xoá nội dung cũ? Đường dẫn tương đối tính từ đâu? Và write muốn nhận một con số thì phải làm gì? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Chế độ nào xoá?", "at": "Chế độ nào xoá", "icon": "question", "c": 1}, {"t": "Tương đối từ đâu?", "at": "tính từ đâu", "icon": "question", "c": 2}, {"t": "write số: làm gì?", "at": "muốn nhận một con số", "icon": "question", "c": 3}]}
- beats: "Chế độ nào xoá" → Chế độ nào xoá?; "tính từ đâu" → Tương đối từ đâu?; "muốn nhận một con số" → write số: làm gì?

## Scene 47 — Tóm lại

- type: summary
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. with open tự đóng file. r đọc, w xoá rồi ghi, a ghi thêm. write cần chuỗi và không tự xuống dòng. Path ghép đường dẫn, tính từ thư mục bạn đang đứng. Và nhớ ghi rõ utf-8."
- slots: {"summary.points": ["with open(...) tự đóng file", "r đọc, w xoá, a ghi thêm", "write cần chuỗi, tự thêm \\n", "Đường dẫn tính từ chỗ đứng"]}

## Scene 48 — Bài tiếp

- type: cta
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dữ liệu của bạn giờ sống qua được lần tắt máy. Nhưng danh bạ có nhiều cột, ghi bằng từng dòng chữ thì đọc lại rất cực. Bài tiếp theo: CSV và JSON. Nhớ làm bài sao lưu trước nhé! Hẹn gặp lại!"
- slots: {"cta.next_lesson": "CSV và JSON"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "được đóng khi ra khỏi" |
| 7 | sfx__ui__ding-success__v1 | "Dính liền" |
| 10 | sfx__ui__ding-success__v1 | "Báo File Not Found" |
| 14 | sfx__ui__ding-success__v1 | "dòng trống" |
| 21 | sfx__ui__ding-success__v1 | "Ra tet" |
| 23 | sfx__ui__ding-success__v1 | "Ở ngay" |
| 26 | sfx__ui__error-buzz__v1 | "File Not Found" |
| 28 | sfx__ui__error-buzz__v1 | "Type Error" |
| 36 | sfx__ui__error-buzz__v1 | "Chỉ một dòng" |
