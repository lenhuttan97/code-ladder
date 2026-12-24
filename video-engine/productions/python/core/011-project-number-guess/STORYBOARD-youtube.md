---
format: youtube
lesson: tracks/python/core/L0-beginner/011-project-number-guess/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã biết hỏi, biết chọn, biết lặp, biết cất vào danh sách. Ghép bốn thứ đó lại thì làm được cái gì? Một trò chơi thật."
- slots: {"hook.text": "Ghép lại thành game?"}

## Scene 2 — Hứa

- type: title
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn tự ráp được trò đoán số: máy giấu một số, gợi ý lớn hơn nhỏ hơn, nhớ những lần đã đoán, và biết báo thua khi hết lượt. Tất cả dùng lại những thứ bạn đã học."
- slots: {"title.kicker": "PYTHON #011", "title.title": "Trò chơi đoán số", "title.sub": "số bí mật → vòng chơi → lịch sử, giới hạn"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Chơi thử một ván

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem một ván trước đã. Máy hỏi bạn đoán số mấy, từ một tới một trăm. Bạn gõ năm mươi, máy đáp số bí mật nhỏ hơn. Bạn gõ mười, máy đáp số bí mật lớn hơn. Cứ thế tới khi trúng."
- slots: {"board.layout": "chat", "board.title": "Chơi thử một ván", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "Bạn đoán (1-100): 50", "at": "Bạn gõ năm mươi", "who": "you"}, {"t": "Số bí mật nhỏ hơn", "at": "số bí mật nhỏ hơn", "who": "ai"}, {"t": "Bạn đoán (1-100): 10", "at": "Bạn gõ mười", "who": "you"}, {"t": "Số bí mật lớn hơn", "at": "số bí mật lớn hơn", "who": "ai"}]}
- beats: "Bạn gõ năm mươi" → Bạn đoán (1-100): 50; "số bí mật nhỏ hơn" → Số bí mật nhỏ hơn; "Bạn gõ mười" → Bạn đoán (1-100): 10; "số bí mật lớn hơn" → Số bí mật lớn hơn

## Scene 5 — Bốn mảnh ghép

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trò này cần bốn việc bạn đều đã học. Hỏi người chơi bằng input và đổi ra số. So sánh bằng if, elif, else. Lặp bằng while và break. Và ghi nhớ bằng list. Thiếu việc nào thì ván chơi hỏng ngay ở chỗ đó."
- slots: {"board.layout": "cards", "board.title": "Bốn mảnh ghép", "board.kicker": "BẢN ĐỒ", "board.items": [{"t": "Hỏi", "s": "input và int", "at": "Hỏi người chơi", "icon": "chat", "c": 1}, {"t": "So sánh", "s": "if, elif, else", "at": "So sánh bằng", "icon": "scale", "c": 2}, {"t": "Lặp", "s": "while và break", "at": "Lặp bằng", "icon": "repeat", "c": 3}, {"t": "Nhớ", "s": "list", "at": "ghi nhớ bằng", "icon": "brain", "c": 4}]}
- beats: "Hỏi người chơi" → Hỏi; "So sánh bằng" → So sánh; "Lặp bằng" → Lặp; "ghi nhớ bằng" → Nhớ

## Scene 6 — Nạp module random

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trước tiên cần một con số. Module là file code viết sẵn đi kèm Python. Viết import random ở đầu chương trình để nạp module tạo số ngẫu nhiên. Thiếu dòng này thì máy không biết random là gì. Python mang sẵn module này, bạn không phải cài thêm gì cả."
- slots: {"board.layout": "flow", "board.title": "Nạp module random", "board.kicker": "SỐ BÍ MẬT", "board.items": [{"t": "Module: code sẵn", "at": "Module là file code", "icon": "file"}, {"t": "import random", "at": "Viết import random", "icon": "plug"}, {"t": "Đặt ở đầu file", "at": "ở đầu chương trình", "icon": "key"}]}
- beats: "Module là file code" → Module: code sẵn; "Viết import random" → import random; "ở đầu chương trình" → Đặt ở đầu file

## Scene 7 — randint lấy số

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau đó gọi random chấm randint, trong ngoặc là một và một trăm. Nó trả về một số nguyên ngẫu nhiên trong khoảng đó. Cất vào biến secret. Dòng này nằm trước vòng lặp, nên cả ván chỉ có một số bí mật. Đặt vào trong vòng thì mỗi lượt máy lại đổi số."
- slots: {"board.layout": "flow", "board.title": "randint lấy số", "board.kicker": "SỐ BÍ MẬT", "board.items": [{"t": "randint(1, 100)", "at": "random chấm randint", "icon": "data"}, {"t": "secret = ...", "at": "Cất vào biến secret", "icon": "lock", "c": 6}]}
- beats: "random chấm randint" → randint(1, 100); "Cất vào biến secret" → secret = ...

## Scene 8 — Đoán đầu mút

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khác với range ở bài vòng lặp. Gọi randint một và năm, những số nào có thể ra? Số năm có nằm trong đó không, hay dừng trước như range? Bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán đầu mút", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "randint(1, 5)", "at": "randint một và năm", "icon": "data", "c": 1}, {"t": "Những số nào?", "at": "những số nào", "icon": "question", "c": 1}, {"t": "Có số 5 không?", "at": "Số năm có nằm", "icon": "question", "c": 6}]}
- beats: "randint một và năm" → randint(1, 5); "những số nào" → Những số nào?; "Số năm có nằm" → Có số 5 không?

## Scene 9 — Đáp án đầu mút

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "randint một và năm có thể ra một, hai, ba, bốn hoặc năm. Còn range một phẩy năm thì dừng ở bốn. Hai lệnh nhìn giống nhau mà khác nhau ở đầu cuối. Khi viết game, nhầm chỗ này là số lớn nhất không bao giờ xuất hiện."
- slots: {"board.layout": "versus", "board.title": "Đáp án đầu mút", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "randint(1, 5)", "at": "randint một và năm", "icon": "check", "c": "ok", "l": ["1 đến 5", "có cả 5"]}, {"t": "range(1, 5)", "at": "Còn range", "icon": "warning", "c": "warn", "l": ["1 đến 4", "không có 5"]}]}
- beats: "randint một và năm" → randint(1, 5); "Còn range" → range(1, 5)
- sound: sfx__ui__ding-success__v1 @ "khác nhau ở đầu cuối"

## Scene 10 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giống nhau mà khác ở đuôi!"
- slots: {"react.pose": "point", "react.caption": "Khác nhau ở *đuôi* đó!"}

## Scene 11 — Hạt giống seed

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy không tự nghĩ ra số. Nó tính từ một hạt giống gọi là seed. Gọi random chấm seed với một số, thì dãy số sinh ra sau đó do chính con số đó quyết định. Không đặt seed thì máy tự lấy hạt giống khác cho mỗi lần chạy."
- slots: {"board.layout": "flow", "board.title": "Hạt giống seed", "board.kicker": "SEED", "board.items": [{"t": "Hạt giống: seed", "at": "gọi là seed", "icon": "bulb"}, {"t": "random.seed(2026)", "at": "random chấm seed", "icon": "key"}, {"t": "Seed định dãy số", "at": "quyết định", "icon": "data", "c": 1}]}
- beats: "gọi là seed" → Hạt giống: seed; "random chấm seed" → random.seed(2026); "quyết định" → Seed định dãy số

## Scene 12 — Đoán chạy lại

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình đặt seed hai nghìn không trăm hai mươi sáu, lần đầu chạy ra số mười sáu. Bạn tắt đi rồi chạy lại đúng file đó. Lần này số bí mật là bao nhiêu? Bấm dừng và đoán."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán chạy lại", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "seed(2026) ra 16", "at": "lần đầu chạy ra", "icon": "lock", "c": 1}, {"t": "Chạy lại lần nữa", "at": "chạy lại đúng file", "icon": "repeat"}, {"t": "Số bí mật là mấy?", "at": "Lần này số bí mật", "icon": "question", "c": 6}]}
- beats: "lần đầu chạy ra" → seed(2026) ra 16; "chạy lại đúng file" → Chạy lại lần nữa; "Lần này số bí mật" → Số bí mật là mấy?

## Scene 13 — Đáp án chạy lại

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn là mười sáu. Cùng hạt giống thì cùng dãy số. Nhờ vậy người viết kiểm tra được chương trình vì biết trước đáp án. Khi chơi thật, xoá dòng seed đi. Ai đoán số mới là đang nghĩ ngẫu nhiên nghĩa là không đoán trước được."
- slots: {"board.layout": "big", "board.title": "Đáp án chạy lại", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "16", "s": "cùng seed, cùng số", "at": "Vẫn là mười sáu", "c": "ok"}]}
- beats: "Vẫn là mười sáu" → 16
- sound: sfx__ui__ding-success__v1 @ "Vẫn là mười sáu"

## Scene 14 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Biết trước đáp án thì hết vui!"
- slots: {"react.pose": "shrug", "react.caption": "Biết trước thì *hết vui*!"}

## Scene 15 — Vòng lặp trò chơi

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới vòng chơi. Không biết người ta đoán mấy lần thì trúng, nên dùng while True. Mỗi vòng làm ba việc: đọc dự đoán và đổi ra số, so sánh với secret, và nếu đúng thì break. Lời nhắc trong input nên ghi rõ khoảng số để người chơi khỏi đoán ra ngoài."
- slots: {"board.layout": "flow", "board.title": "Vòng lặp trò chơi", "board.kicker": "VÒNG CHƠI", "board.items": [{"t": "while True:", "at": "dùng while True", "icon": "repeat"}, {"t": "Đọc và đổi ra số", "at": "đọc dự đoán", "icon": "chat"}, {"t": "So với secret", "at": "so sánh với secret", "icon": "scale"}, {"t": "Đúng thì break", "at": "nếu đúng thì break", "icon": "check", "c": "ok"}]}
- beats: "dùng while True" → while True:; "đọc dự đoán" → Đọc và đổi ra số; "so sánh với secret" → So với secret; "nếu đúng thì break" → Đúng thì break

## Scene 16 — Ba nhánh gợi ý

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "So sánh có ba nhánh. Đoán nhỏ hơn secret thì in Số bí mật lớn hơn. Đoán lớn hơn thì in Số bí mật nhỏ hơn. Còn lại chỉ có thể là trúng, nên in Đúng rồi và break. Ba trường hợp này không chồng lên nhau, nên mỗi lượt chỉ in một câu."
- slots: {"board.layout": "rows", "board.title": "Ba nhánh gợi ý", "board.kicker": "VÒNG CHƠI", "board.items": [{"t": "guess < secret: lớn hơn", "at": "Đoán nhỏ hơn", "icon": "scale", "c": 1}, {"t": "guess > secret: nhỏ hơn", "at": "Đoán lớn hơn", "icon": "scale", "c": 2}, {"t": "else: Đúng rồi, break", "at": "Còn lại", "icon": "check", "c": "ok"}]}
- beats: "Đoán nhỏ hơn" → guess < secret: lớn hơn; "Đoán lớn hơn" → guess > secret: nhỏ hơn; "Còn lại" → else: Đúng rồi, break

## Scene 17 — Đoán gợi ý

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số bí mật là mười sáu. Người chơi gõ năm mươi. Máy in Số bí mật lớn hơn, hay Số bí mật nhỏ hơn? Để ý câu in ra nói về số bí mật, không nói về số bạn đoán. Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gợi ý", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "secret = 16", "at": "Số bí mật là mười sáu", "icon": "lock", "c": 1}, {"t": "Bạn gõ 50", "at": "gõ năm mươi", "icon": "pencil", "c": 1}, {"t": "Máy in câu nào?", "at": "Máy in Số bí mật", "icon": "question", "c": 6}]}
- beats: "Số bí mật là mười sáu" → secret = 16; "gõ năm mươi" → Bạn gõ 50; "Máy in Số bí mật" → Máy in câu nào?

## Scene 18 — Đáp án gợi ý

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In Số bí mật nhỏ hơn. Năm mươi lớn hơn mười sáu, nên số cần tìm nhỏ hơn số bạn vừa đoán. Viết ngược hai câu này là người chơi đi lạc hướng. Điều kiện chạy ở đây là guess lớn hơn secret."
- slots: {"board.layout": "big", "board.title": "Đáp án gợi ý", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Nhỏ hơn", "s": "vì 50 > 16", "at": "Số bí mật nhỏ hơn", "c": "ok"}]}
- beats: "Số bí mật nhỏ hơn" → Nhỏ hơn
- sound: sfx__ui__ding-success__v1 @ "số cần tìm"

## Scene 19 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết ngược là người chơi lạc!"
- slots: {"react.pose": "oops", "react.caption": "Viết ngược là *lạc* đường!"}

## Scene 20 — Đoán quên int

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết guess bằng input, quên bọc int, rồi so guess nhỏ hơn secret. Người chơi gõ hai mươi. Chương trình chạy bình thường hay báo lỗi gì? Nhớ input đưa lại kiểu gì rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán quên int", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "guess = input(...)", "at": "viết guess bằng input", "icon": "chat", "c": 5}, {"t": "guess < secret", "at": "so guess nhỏ hơn", "icon": "scale"}, {"t": "Chạy hay lỗi?", "at": "chạy bình thường hay", "icon": "question", "c": 6}]}
- beats: "viết guess bằng input" → guess = input(...); "so guess nhỏ hơn" → guess < secret; "chạy bình thường hay" → Chạy hay lỗi?

## Scene 21 — Đáp án quên int

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Type Error, vì chuỗi và số không so lớn nhỏ được. Sửa bằng cách bọc int quanh input ngay lúc đọc dự đoán. Đổi một lần lúc nhập thì cả hai phép so sánh phía dưới đều chạy đúng."
- slots: {"board.layout": "chat", "board.title": "Đáp án quên int", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "guess = input(\"Bạn đoán: \")", "at": "Máy báo", "who": "you", "mark": "err"}, {"t": "TypeError: '<' not supported between instances of 'str' and 'int'", "at": "Type Error", "who": "ai", "mark": "err"}, {"t": "guess = int(input(...))", "at": "bọc int quanh input", "who": "you", "mark": "ok"}]}
- beats: "Máy báo" → guess = input("Bạn đoán: "); "Type Error" → TypeError: '<' not supported between instances of 'str' and 'int'; "bọc int quanh input" → guess = int(input(...))
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 22 — Đoán gõ chữ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bản đã bọc int rồi. Lần này người chơi không gõ chữ số, mà gõ chữ mười. Chương trình hỏi lại, bỏ qua lượt đó, hay dừng vì lỗi? Bấm dừng và chọn."
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Đoán gõ chữ", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "int(input(...))", "at": "bọc int rồi", "icon": "file"}, {"t": "Gõ: mười", "at": "gõ chữ mười", "icon": "pencil", "c": 1}, {"t": "Chuyện gì xảy ra?", "at": "Chương trình hỏi lại", "icon": "question", "c": 6}]}
- beats: "bọc int rồi" → int(input(...)); "gõ chữ mười" → Gõ: mười; "Chương trình hỏi lại" → Chuyện gì xảy ra?

## Scene 23 — Đáp án gõ chữ

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình dừng và báo Value Error, vì int không đọc ra số từ chữ đó. Trò chơi bản này chưa biết hỏi lại. Lịch sử đoán cũng mất theo, vì list chỉ sống trong lúc chương trình chạy. Vì vậy lời nhắc nên ghi rõ là gõ chữ số."
- slots: {"board.layout": "chat", "board.title": "Đáp án gõ chữ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "mười", "at": "Chương trình dừng", "who": "you"}, {"t": "ValueError", "at": "báo Value Error", "who": "ai", "mark": "err"}]}
- beats: "Chương trình dừng" → mười; "báo Value Error" → ValueError
- sound: sfx__ui__error-buzz__v1 @ "Value Error"

## Scene 24 — Đoán quên break

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn khác viết đủ ba nhánh nhưng quên lệnh break ở nhánh đúng. Người chơi đoán trúng. Màn hình hiện gì tiếp theo, và trò chơi có kết thúc không? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán quên break", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Nhánh đúng: thiếu break", "at": "quên lệnh break", "icon": "trash", "c": 5}, {"t": "Người chơi đoán trúng", "at": "đoán trúng", "icon": "person"}, {"t": "Chuyện gì tiếp theo?", "at": "Màn hình hiện gì", "icon": "question", "c": 6}]}
- beats: "quên lệnh break" → Nhánh đúng: thiếu break; "đoán trúng" → Người chơi đoán trúng; "Màn hình hiện gì" → Chuyện gì tiếp theo?

## Scene 25 — Đáp án quên break

- type: board
- duration: 13.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in Đúng rồi, rồi lại hỏi bạn đoán tiếp. Vòng while True chỉ tự kết thúc khi gặp break. Thêm break ngay dưới dòng in là xong. Nếu lỡ chạy bản thiếu, nhấn Control C để thoát ra. Ai đoán trò chơi tự kết thúc là quên rằng đoán trúng không làm while True đổi."
- slots: {"board.layout": "flow", "board.title": "Đáp án quên break", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "In Đúng rồi", "at": "Máy in Đúng rồi", "icon": "check", "c": "ok"}, {"t": "Lại hỏi tiếp mãi", "at": "lại hỏi bạn đoán", "icon": "repeat", "c": "warn"}, {"t": "Thêm break", "at": "Thêm break", "icon": "key", "c": "ok"}]}
- beats: "Máy in Đúng rồi" → In Đúng rồi; "lại hỏi bạn đoán" → Lại hỏi tiếp mãi; "Thêm break" → Thêm break
- sound: sfx__ui__ding-success__v1 @ "là xong"

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thắng rồi mà vẫn bị hỏi tiếp!"
- slots: {"react.pose": "oops", "react.caption": "Thắng rồi vẫn *hỏi tiếp*!"}

## Scene 27 — Nhớ lịch sử đoán

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn biết đã đoán những gì, tạo danh sách rỗng tên guesses trước vòng lặp. Mỗi lần đoán, append số vừa đoán vào. Khi trúng, len của guesses chính là số lần bạn đã đoán. Cuối ván bạn in danh sách ra là thấy lại cả hành trình của mình."
- slots: {"board.layout": "flow", "board.title": "Nhớ lịch sử đoán", "board.kicker": "LỊCH SỬ", "board.items": [{"t": "guesses = []", "at": "danh sách rỗng", "icon": "file", "c": 6}, {"t": "append mỗi lần", "at": "append số vừa đoán", "icon": "pencil"}, {"t": "len = số lần đoán", "at": "len của guesses", "icon": "data", "c": 1}]}
- beats: "danh sách rỗng" → guesses = []; "append số vừa đoán" → append mỗi lần; "len của guesses" → len = số lần đoán

## Scene 28 — Đoán lịch sử

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số bí mật là mười sáu. Người chơi lần lượt gõ năm mươi, mười, rồi mười sáu. Danh sách guesses cuối ván gồm những gì, và máy báo đoán đúng sau mấy lần? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lịch sử", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Gõ 50, 10, 16", "at": "gõ năm mươi, mười", "icon": "pencil", "c": 1}, {"t": "guesses gồm gì?", "at": "guesses cuối ván", "icon": "question", "c": 6}, {"t": "Sau mấy lần?", "at": "sau mấy lần", "icon": "question", "c": 1}]}
- beats: "gõ năm mươi, mười" → Gõ 50, 10, 16; "guesses cuối ván" → guesses gồm gì?; "sau mấy lần" → Sau mấy lần?

## Scene 29 — Đáp án lịch sử

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "guesses là năm mươi, mười, mười sáu, và máy báo đúng sau ba lần. Lần đoán trúng cũng được tính, vì append đứng trước phần so sánh. Không cần một biến đếm riêng, vì độ dài danh sách đã cho biết."
- slots: {"board.layout": "flow", "board.title": "Đáp án lịch sử", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "[50, 10, 16]", "at": "guesses là năm mươi", "icon": "file", "c": 1}, {"t": "Sau 3 lần", "at": "sau ba lần", "icon": "check", "c": "ok"}, {"t": "append rồi mới so", "at": "append đứng trước", "icon": "key"}]}
- beats: "guesses là năm mươi" → [50, 10, 16]; "sau ba lần" → Sau 3 lần; "append đứng trước" → append rồi mới so
- sound: sfx__ui__ding-success__v1 @ "sau ba lần"

## Scene 30 — Đặt list ở đâu

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng tạo guesses phải nằm ngoài vòng lặp, ở phía trên. Nếu đặt trong vòng, mỗi lượt lại có một danh sách rỗng mới, và lịch sử lúc nào cũng chỉ còn một số. Lỗi này giống hệt chuyện đặt tổng bằng không ở trong vòng lặp."
- slots: {"board.layout": "versus", "board.title": "Đặt list ở đâu", "board.kicker": "DỄ SAI", "board.items": [{"t": "Ngoài vòng lặp", "at": "phải nằm ngoài", "icon": "check", "c": "ok", "l": ["Một list cho cả ván", "giữ đủ lịch sử"]}, {"t": "Trong vòng lặp", "at": "đặt trong vòng", "icon": "cross", "c": "err", "l": ["Mỗi lượt list mới", "chỉ còn một số"]}]}
- beats: "phải nằm ngoài" → Ngoài vòng lặp; "đặt trong vòng" → Trong vòng lặp

## Scene 31 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mỗi vòng một trang giấy trắng!"
- slots: {"react.pose": "surprised", "react.caption": "Mỗi vòng lại *trắng tinh*!"}

## Scene 32 — Đoán số trùng

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn khi người chơi gõ lại một số đã đoán thì nhắc họ, không tính lượt. Cần kiểm tra bằng từ gì, và dùng lệnh nào để bỏ qua lượt đó? Nhớ bài vòng lặp và bài list."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số trùng", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "Gõ lại số cũ", "at": "gõ lại một số", "icon": "repeat", "c": 1}, {"t": "Kiểm bằng từ gì?", "at": "kiểm tra bằng từ gì", "icon": "question", "c": 1}, {"t": "Bỏ lượt bằng lệnh nào?", "at": "lệnh nào để bỏ qua", "icon": "question", "c": 2}]}
- beats: "gõ lại một số" → Gõ lại số cũ; "kiểm tra bằng từ gì" → Kiểm bằng từ gì?; "lệnh nào để bỏ qua" → Bỏ lượt bằng lệnh nào?

## Scene 33 — Đáp án số trùng

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng từ in: nếu guess có trong guesses thì in lời nhắc, rồi continue. continue nhảy sang lượt sau ngay, nên số trùng không bị append thêm lần nữa. Nhờ vậy người chơi không bị mất lượt oan vì gõ nhầm số cũ."
- slots: {"board.layout": "flow", "board.title": "Đáp án số trùng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "guess in guesses", "at": "Dùng từ in", "icon": "search"}, {"t": "In lời nhắc", "at": "in lời nhắc", "icon": "chat"}, {"t": "continue", "at": "rồi continue", "icon": "repeat", "c": 2}, {"t": "Không thêm trùng", "at": "không bị append", "icon": "check", "c": "ok"}]}
- beats: "Dùng từ in" → guess in guesses; "in lời nhắc" → In lời nhắc; "rồi continue" → continue; "không bị append" → Không thêm trùng
- sound: sfx__ui__ding-success__v1 @ "không bị append"

## Scene 34 — Giới hạn năm lượt

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cho đoán mãi thì không còn hồi hộp. Thay while True bằng while len của guesses nhỏ hơn năm. Đủ năm số trong danh sách là vòng lặp tự dừng. Đoán trúng thì break thoát sớm. Danh sách vừa nhớ lịch sử, vừa làm luôn việc đếm lượt cho bạn."
- slots: {"board.layout": "flow", "board.title": "Giới hạn năm lượt", "board.kicker": "GIỚI HẠN", "board.items": [{"t": "len(guesses) < 5", "at": "nhỏ hơn năm", "icon": "clock"}, {"t": "Đủ 5 số: dừng", "at": "vòng lặp tự dừng", "icon": "cross", "c": "warn"}, {"t": "Trúng: break sớm", "at": "break thoát sớm", "icon": "check", "c": "ok"}]}
- beats: "nhỏ hơn năm" → len(guesses) < 5; "vòng lặp tự dừng" → Đủ 5 số: dừng; "break thoát sớm" → Trúng: break sớm

## Scene 35 — Đoán báo thua

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau vòng lặp, một bạn in ngay dòng Hết lượt, không kiểm tra gì. Người chơi đoán trúng ở lượt thứ hai. Màn hình có hiện Hết lượt không? Vì sao? Nghĩ xem break đi tới đâu."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán báo thua", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Sau vòng: in Hết lượt", "at": "in ngay dòng Hết lượt", "icon": "file", "c": 5}, {"t": "Trúng ở lượt 2", "at": "lượt thứ hai", "icon": "person", "c": 1}, {"t": "Có hiện Hết lượt?", "at": "Màn hình có hiện", "icon": "question", "c": 6}]}
- beats: "in ngay dòng Hết lượt" → Sau vòng: in Hết lượt; "lượt thứ hai" → Trúng ở lượt 2; "Màn hình có hiện" → Có hiện Hết lượt?

## Scene 36 — Đáp án báo thua

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hiện, và đó là lỗi. break chỉ thoát vòng lặp, rồi máy chạy tiếp dòng bên dưới. Phải hỏi trước: nếu secret không có trong guesses thì mới in Hết lượt. Người thắng thì số bí mật đã nằm sẵn trong danh sách."
- slots: {"board.layout": "flow", "board.title": "Đáp án báo thua", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "break chỉ thoát", "at": "break chỉ thoát vòng lặp", "icon": "warning", "c": "warn"}, {"t": "secret not in ...", "at": "nếu secret không có", "icon": "search"}, {"t": "Thua mới báo", "at": "mới in Hết lượt", "icon": "check", "c": "ok"}]}
- beats: "break chỉ thoát vòng lặp" → break chỉ thoát; "nếu secret không có" → secret not in ...; "mới in Hết lượt" → Thua mới báo
- sound: sfx__ui__ding-success__v1 @ "mới in Hết lượt"

## Scene 37 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thắng rồi mà vẫn bị báo thua!"
- slots: {"react.pose": "oops", "react.caption": "Thắng mà bị báo *thua*!"}

## Scene 38 — Đoán một ván thắng

- type: board
- duration: 11.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn bản năm lượt, số bí mật là bốn mươi mốt. Người chơi gõ hai mươi lăm, rồi gõ bốn mươi mốt. Máy in những câu nào, và có in Hết lượt không? Bấm dừng."
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Đoán một ván thắng", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Số bí mật: 41", "at": "là bốn mươi mốt", "icon": "lock", "c": 1}, {"t": "Gõ 25 rồi 41", "at": "gõ hai mươi lăm", "icon": "pencil", "c": 1}, {"t": "Máy in gì?", "at": "Máy in những câu nào", "icon": "question", "c": 6}]}
- beats: "là bốn mươi mốt" → Số bí mật: 41; "gõ hai mươi lăm" → Gõ 25 rồi 41; "Máy in những câu nào" → Máy in gì?

## Scene 39 — Đáp án ván thắng

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lượt đầu máy in Số bí mật lớn hơn. Lượt hai in Đúng rồi, đúng sau hai lần, rồi break. Số bí mật có trong guesses nên không in Hết lượt. Ba lượt còn lại không dùng tới, vì break đã thoát vòng."
- slots: {"board.layout": "flow", "board.title": "Đáp án ván thắng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "25: lớn hơn", "at": "Lượt đầu", "icon": "scale"}, {"t": "41: đúng sau 2 lần", "at": "Lượt hai", "icon": "check", "c": "ok"}, {"t": "Không in Hết lượt", "at": "không in Hết lượt", "icon": "file"}]}
- beats: "Lượt đầu" → 25: lớn hơn; "Lượt hai" → 41: đúng sau 2 lần; "không in Hết lượt" → Không in Hết lượt

## Scene 40 — Đoán lỗi randint

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết randint một trăm phẩy một, tức đầu lớn đặt trước đầu nhỏ. Máy tự đảo lại cho đúng, hay báo lỗi? Nếu là lỗi thì sửa ra sao? Bấm dừng và chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lỗi randint", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "randint(100, 1)", "at": "randint một trăm phẩy một", "icon": "search", "c": 6}, {"t": "Tự đảo hay báo lỗi?", "at": "Máy tự đảo", "icon": "question", "c": 1}, {"t": "Sửa thế nào?", "at": "sửa ra sao", "icon": "pencil", "c": 2}]}
- beats: "randint một trăm phẩy một" → randint(100, 1); "Máy tự đảo" → Tự đảo hay báo lỗi?; "sửa ra sao" → Sửa thế nào?

## Scene 41 — randint ngược, quên import

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Value Error, khoảng rỗng, chứ không tự đảo. Viết số nhỏ trước, số lớn sau: một rồi một trăm. Lỗi nữa: dùng random mà chưa import. Máy báo Name Error và còn nhắc luôn: bạn quên import random phải không. Thêm dòng đó lên đầu file."
- slots: {"board.layout": "chat", "board.title": "randint ngược, quên import", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "randint(100, 1)", "at": "Máy báo", "who": "you", "mark": "err"}, {"t": "ValueError: empty range in randint(100, 1)", "at": "khoảng rỗng", "who": "ai", "mark": "err"}, {"t": "Gọi random khi chưa nạp", "at": "chưa import", "who": "you", "mark": "err"}, {"t": "NameError: name 'random' is not defined. Did you forget to import 'random'?", "at": "Name Error", "who": "ai", "mark": "err"}]}
- beats: "Máy báo" → randint(100, 1); "khoảng rỗng" → ValueError: empty range in randint(100, 1); "chưa import" → Gọi random khi chưa nạp; "Name Error" → NameError: name 'random' is not defined. Did you forget to import 'random'?
- sound: sfx__ui__error-buzz__v1 @ "Value Error"

## Scene 42 — Ráp theo thứ tự

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ráp cả chương trình theo thứ tự. Nạp random, tạo số bí mật, tạo list rỗng. Vào vòng: đọc, kiểm trùng, thêm vào list, so sánh. Ra vòng: kiểm xem có thua không, rồi in lịch sử. Đưa dòng tạo list xuống trong vòng thì lịch sử mất sau mỗi lượt."
- slots: {"board.layout": "rows", "board.title": "Ráp theo thứ tự", "board.kicker": "TỔNG KẾT", "board.items": [{"t": "Chuẩn bị: số và list", "at": "Nạp random", "icon": "file", "c": 1}, {"t": "Trong vòng: đọc, nhớ, so", "at": "Vào vòng", "icon": "repeat", "c": 2}, {"t": "Sau vòng: kết quả", "at": "Ra vòng", "icon": "check", "c": 3}]}
- beats: "Nạp random" → Chuẩn bị: số và list; "Vào vòng" → Trong vòng: đọc, nhớ, so; "Ra vòng" → Sau vòng: kết quả

## Scene 43 — Đoán ván thua

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bản giới hạn năm lượt dùng seed bốn mươi hai với khoảng một tới năm mươi, số bí mật là bốn mươi mốt. Người chơi gõ mười, hai mươi, ba mươi, bốn mươi, năm mươi. Cuối ván máy in gì? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ván thua", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Số bí mật: 41", "at": "số bí mật là bốn mươi mốt", "icon": "lock", "c": 1}, {"t": "Gõ 10, 20, 30, 40, 50", "at": "Người chơi gõ mười", "icon": "pencil", "c": 1}, {"t": "Cuối ván in gì?", "at": "Cuối ván máy in", "icon": "question", "c": 6}]}
- beats: "số bí mật là bốn mươi mốt" → Số bí mật: 41; "Người chơi gõ mười" → Gõ 10, 20, 30, 40, 50; "Cuối ván máy in" → Cuối ván in gì?

## Scene 44 — Đáp án ván thua

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in Hết lượt, số bí mật là bốn mươi mốt. Cả năm số đều không trúng, danh sách đã đủ năm nên vòng lặp dừng. Số bí mật không có trong đó nên dòng báo thua chạy. Lượt thứ sáu không bao giờ được hỏi."
- slots: {"board.layout": "flow", "board.title": "Đáp án ván thua", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không số nào trúng", "at": "không trúng", "icon": "cross", "c": "warn"}, {"t": "Đủ 5 số: dừng", "at": "danh sách đã đủ năm", "icon": "clock"}, {"t": "In Hết lượt", "at": "dòng báo thua", "icon": "file"}]}
- beats: "không trúng" → Không số nào trúng; "danh sách đã đủ năm" → Đủ 5 số: dừng; "dòng báo thua" → In Hết lượt
- sound: sfx__ui__ding-success__v1 @ "dòng báo thua"

## Scene 45 — Tự nâng cấp

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử nâng cấp. Đổi khoảng số thành một tới hai mươi, và chỉ cho tối đa bốn lượt. Bạn phải sửa những dòng nào, và lời nhắc trong input có cần đổi theo không? Liệt kê rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự nâng cấp", "board.kicker": "TỰ LÀM", "board.items": [{"t": "1 đến 20, 4 lượt", "at": "một tới hai mươi", "icon": "data", "c": 1}, {"t": "Sửa dòng nào?", "at": "sửa những dòng nào", "icon": "question", "c": 1}, {"t": "Lời nhắc có đổi?", "at": "lời nhắc trong input", "icon": "question", "c": 2}]}
- beats: "một tới hai mươi" → 1 đến 20, 4 lượt; "sửa những dòng nào" → Sửa dòng nào?; "lời nhắc trong input" → Lời nhắc có đổi?

## Scene 46 — Đáp án nâng cấp

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sửa hai số trong randint, sửa điều kiện của while để giới hạn bốn lượt, và sửa câu lời nhắc cho khớp khoảng mới. Phần so sánh không phải đụng tới. Quên lời nhắc thì game vẫn chạy, nhưng người chơi đoán theo khoảng cũ."
- slots: {"board.layout": "flow", "board.title": "Đáp án nâng cấp", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "randint(1, 20)", "at": "hai số trong randint", "icon": "data", "c": 1}, {"t": "len(guesses) < 4", "at": "điều kiện của while", "icon": "clock"}, {"t": "Sửa lời nhắc", "at": "câu lời nhắc", "icon": "chat"}]}
- beats: "hai số trong randint" → randint(1, 20); "điều kiện của while" → len(guesses) < 4; "câu lời nhắc" → Sửa lời nhắc
- sound: sfx__ui__ding-success__v1 @ "không phải đụng tới"

## Scene 47 — Ôn nhanh

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. seed cố định để làm gì? Vì sao cần break? Và guesses phải tạo ở đâu? Trả lời thành tiếng, rồi nghe phần tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "seed để làm gì?", "at": "seed cố định", "icon": "question", "c": 1}, {"t": "break để làm gì?", "at": "cần break", "icon": "question", "c": 2}, {"t": "guesses tạo ở đâu?", "at": "guesses phải tạo", "icon": "question", "c": 3}]}
- beats: "seed cố định" → seed để làm gì?; "cần break" → break để làm gì?; "guesses phải tạo" → guesses tạo ở đâu?

## Scene 48 — Tóm lại

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. random cho số bí mật, seed làm nó lặp lại. while và break tạo vòng chơi. if, elif, else gợi ý. List nhớ lịch sử. Và giới hạn lượt thì nhớ kiểm trước khi báo thua. Game hỏi mãi không dừng thì hãy xem có quên lệnh break không."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "random và seed", "at": "random cho số", "icon": "data"}, {"t": "while và break", "at": "while và break", "icon": "repeat"}, {"t": "if, elif, else", "at": "gợi ý", "icon": "scale"}, {"t": "List nhớ lịch sử", "at": "List nhớ", "icon": "file"}]}
- beats: "random cho số" → random và seed; "while và break" → while và break; "gợi ý" → if, elif, else; "List nhớ" → List nhớ lịch sử

## Scene 49 — Bài tiếp

- type: cta
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã đi hết chặng nhập môn, và có một trò chơi do chính mình ráp. Chặng tiếp theo, mình học cách gói code thành hàm để dùng lại. Ví dụ phần so sánh đoán có thể gói thành một hàm riêng. Nhớ tự chơi vài ván trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Hàm"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 9 | sfx__ui__ding-success__v1 | "khác nhau ở đầu cuối" |
| 13 | sfx__ui__ding-success__v1 | "Vẫn là mười sáu" |
| 18 | sfx__ui__ding-success__v1 | "số cần tìm" |
| 21 | sfx__ui__error-buzz__v1 | "Type Error" |
| 23 | sfx__ui__error-buzz__v1 | "Value Error" |
| 25 | sfx__ui__ding-success__v1 | "là xong" |
| 29 | sfx__ui__ding-success__v1 | "sau ba lần" |
| 33 | sfx__ui__ding-success__v1 | "không bị append" |
| 36 | sfx__ui__ding-success__v1 | "mới in Hết lượt" |
| 41 | sfx__ui__error-buzz__v1 | "Value Error" |
| 44 | sfx__ui__ding-success__v1 | "dòng báo thua" |
| 46 | sfx__ui__ding-success__v1 | "không phải đụng tới" |
