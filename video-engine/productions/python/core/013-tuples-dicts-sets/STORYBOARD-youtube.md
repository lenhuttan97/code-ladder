---
format: youtube
lesson: tracks/python/core/L1-junior/013-tuples-dicts-sets/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có tên món phở trong tay và cần biết giá. Với list, bạn phải biết nó nằm ở vị trí số mấy. Chẳng lẽ thuộc lòng từng vị trí?"
- slots: {"hook.text": "Tra giá bằng tên được không?"}

## Scene 2 — Hứa

- type: title
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn dùng được tuple, dict và set, biết kiểu nào hợp việc nào, và gỡ được bốn lỗi người mới hay mắc. Bạn cần nhớ list, vòng for và hàm ở các bài trước. Ví dụ xuyên suốt là một quầy gọi món."
- slots: {"title.kicker": "PYTHON #013", "title.title": "Ba cách chứa dữ liệu", "title.sub": "tuple → dict → set → chọn kiểu"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Mỗi kiểu một câu hỏi

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "List giữ một dãy có thứ tự và tìm theo vị trí. Ba kiểu mới trả lời câu hỏi khác: tuple gom vài giá trị đi liền nhau, dict tra giá trị theo tên, còn set lo chuyện trùng lặp."
- slots: {"board.layout": "cards", "board.title": "Mỗi kiểu một câu hỏi", "board.kicker": "BẢN ĐỒ", "board.items": [{"t": "list", "s": "theo vị trí", "at": "List giữ một dãy", "icon": "data"}, {"t": "tuple", "s": "nhóm đi liền", "at": "tuple gom", "icon": "lock"}, {"t": "dict", "s": "theo tên", "at": "dict tra", "icon": "key"}, {"t": "set", "s": "không trùng", "at": "còn set", "icon": "check"}]}
- beats: "List giữ một dãy" → list; "tuple gom" → tuple; "dict tra" → dict; "còn set" → set

## Scene 5 — Tạo và đọc tuple

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tuple viết giống list nhưng dùng ngoặc tròn, ví dụ point bằng ba phẩy năm. Đọc phần tử cũng bằng chỉ số trong ngoặc vuông, point vị trí không là ba. Nó hợp với toạ độ, hay cặp tên và năm sinh."
- slots: {"board.layout": "flow", "board.title": "Tạo và đọc tuple", "board.kicker": "TUPLE", "board.items": [{"t": "point = (3, 5)", "at": "point bằng ba phẩy năm", "icon": "pencil", "c": 6}, {"t": "point[0] là 3", "at": "point vị trí không", "icon": "target", "c": 1}, {"t": "toạ độ, tên + năm", "at": "Nó hợp với", "icon": "person"}]}
- beats: "point bằng ba phẩy năm" → point = (3, 5); "point vị trí không" → point[0] là 3; "Nó hợp với" → toạ độ, tên + năm

## Scene 6 — Đoán sửa tuple

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu đầu tiên. point đang là ba phẩy năm, bạn viết point ngoặc vuông không bằng bốn, giống hệt cách sửa list. Python làm theo, hay báo lỗi? Bấm dừng và chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sửa tuple", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "point = (3, 5)", "at": "point đang là", "icon": "lock", "c": 6}, {"t": "point[0] = 4", "at": "bằng bốn", "icon": "pencil", "c": 1}, {"t": "Sửa hay lỗi?", "at": "làm theo", "icon": "question", "c": 6}]}
- beats: "point đang là" → point = (3, 5); "bằng bốn" → point[0] = 4; "làm theo" → Sửa hay lỗi?

## Scene 7 — Sửa phần tử tuple

- type: mistake
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python báo Type Error: tuple không cho gán vào phần tử. Tuple đã tạo thì không thêm, xoá hay thay được. Muốn đổi, bạn tạo tuple mới rồi gán lại vào point, lấy số bốn và giữ số thứ hai cũ."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/broken_tuple_assign.py", "mistake.error": "TypeError: 'tuple' object does not support item assignment", "mistake.code_fix": "video-engine/productions/python/core/013-tuples-dicts-sets/snippets/fixed_tuple_assign.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đã đóng gói là không cạy được!"
- slots: {"react.pose": "shrug", "react.caption": "Đóng rồi thì *khỏi sửa*!"}

## Scene 9 — Tách tuple

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tuple còn có một mẹo rất tiện gọi là tách tuple. Viết name phẩy year ở bên trái, một tuple gồm Lan và hai nghìn không trăm lẻ năm ở bên phải. Một dòng là name nhận Lan, year nhận con số đó."
- slots: {"board.layout": "flow", "board.title": "Tách tuple", "board.kicker": "UNPACKING", "board.items": [{"t": "name, year = (...)", "at": "Viết name phẩy year", "icon": "pencil", "c": 6}, {"t": "name = \"Lan\"", "at": "name nhận Lan", "icon": "data", "c": 1}, {"t": "year = 2005", "at": "year nhận con số", "icon": "data", "c": 1}]}
- beats: "Viết name phẩy year" → name, year = (...); "name nhận Lan" → name = "Lan"; "year nhận con số" → year = 2005

## Scene 10 — Đoán thiếu biến

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tuple person có ba phần tử: tên, tuổi và thành phố. Bên trái bạn chỉ viết hai biến. Python bỏ bớt phần tử thừa, nhét hai thứ vào một biến, hay báo lỗi? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thiếu biến", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "person: 3 phần tử", "at": "có ba phần tử", "icon": "data", "c": 1}, {"t": "a, b = person", "at": "chỉ viết hai biến", "icon": "pencil", "c": 6}, {"t": "Chuyện gì xảy ra?", "at": "bỏ bớt phần tử", "icon": "question", "c": 6}]}
- beats: "có ba phần tử" → person: 3 phần tử; "chỉ viết hai biến" → a, b = person; "bỏ bớt phần tử" → Chuyện gì xảy ra?

## Scene 11 — Đáp án thiếu biến

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python báo Value Error vì số biến không khớp số phần tử. Nó không tự bỏ bớt giùm bạn. Ba phần tử thì bên trái phải có đúng ba tên biến, mỗi tên nhận một giá trị theo thứ tự."
- slots: {"board.layout": "big", "board.title": "Đáp án thiếu biến", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "ValueError", "s": "3 phần tử cần 3 biến", "at": "báo Value Error", "c": "ok"}]}
- beats: "báo Value Error" → ValueError
- sound: sfx__ui__ding-success__v1 @ "báo Value Error"

## Scene 12 — Đổi chỗ bằng tách

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tách tuple giúp đổi chỗ rất gọn. Ở file này, point được tách thành x và y, rồi in ra một tuple mới viết y trước x sau. Ba và tám đổi vị trí mà không cần biến tạm nào cả."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/you_do_1_swap.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "(8, 3)"}

## Scene 13 — Dict: khoá và giá trị

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới câu hỏi về giá phở. Dict lưu các cặp khoá và giá trị trong ngoặc nhọn. Trong prices, tên món là khoá, giá tiền là giá trị. Viết prices ngoặc vuông phở là lấy ngay được bốn mươi lăm nghìn."
- slots: {"board.layout": "flow", "board.title": "Dict: khoá và giá trị", "board.kicker": "DICT", "board.items": [{"t": "khoá : giá trị", "at": "cặp khoá và giá trị", "icon": "key"}, {"t": "{\"phở\": 45000}", "at": "Trong prices", "icon": "file", "c": 1}, {"t": "prices[\"phở\"]", "at": "ngoặc vuông phở", "icon": "search", "c": 6}]}
- beats: "cặp khoá và giá trị" → khoá : giá trị; "Trong prices" → {"phở": 45000}; "ngoặc vuông phở" → prices["phở"]

## Scene 14 — Đoán món không có

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thực đơn prices chỉ có phở và bún. Một khách hỏi giá cơm, và bạn in prices ngoặc vuông cơm. Máy in ra không, in None, hay dừng vì lỗi? Bấm dừng rồi đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán món không có", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "prices: phở, bún", "at": "chỉ có phở và bún", "icon": "file", "c": 1}, {"t": "prices[\"cơm\"]", "at": "ngoặc vuông cơm", "icon": "search", "c": 6}, {"t": "In gì?", "at": "Máy in ra", "icon": "question", "c": 6}]}
- beats: "chỉ có phở và bún" → prices: phở, bún; "ngoặc vuông cơm" → prices["cơm"]; "Máy in ra" → In gì?

## Scene 15 — Khoá không tồn tại

- type: mistake
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy dừng và báo Key Error, kèm đúng cái khoá bạn đã hỏi là cơm. Đọc dòng lỗi là biết thiếu khoá nào. Một cách sửa là dùng get, đưa thêm giá trị thay thế, khi thiếu khoá thì nhận giá trị đó."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/broken_missing_key.py", "mistake.error": "KeyError: 'cơm'", "mistake.code_fix": "video-engine/productions/python/core/013-tuples-dicts-sets/snippets/fixed_missing_key.py"}
- sound: sfx__ui__error-buzz__v1 @ "Key Error"

## Scene 16 — Hai cách đọc

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ngoặc vuông dùng khi khoá bắt buộc phải có, thiếu là dữ liệu sai và nên báo lỗi ngay. get dùng khi thiếu khoá là chuyện bình thường và bạn có sẵn giá trị thay thế hợp lý. Ví dụ tính tiền thì món không có giá là lỗi thật."
- slots: {"board.layout": "versus", "board.title": "Hai cách đọc", "board.kicker": "SO SÁNH", "board.items": [{"t": "d[k]", "at": "Ngoặc vuông dùng khi", "icon": "key", "c": 1, "l": ["khoá phải có", "thiếu thì báo lỗi"]}, {"t": "d.get(k, x)", "at": "get dùng khi", "icon": "shield", "c": 2, "l": ["thiếu là thường", "trả về x"]}], "board.verdict": "Chọn theo ý nghĩa của việc thiếu", "board.verdict_at": "giá trị thay thế hợp lý"}
- beats: "Ngoặc vuông dùng khi" → d[k]; "get dùng khi" → d.get(k, x)

## Scene 17 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi còn tử tế hơn tính giá không!"
- slots: {"react.pose": "point", "react.caption": "Báo lỗi còn hơn *tính sai*!"}

## Scene 18 — Đoán get một đối số

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lần này bạn gọi get với đúng một đối số: prices chấm get chè. Trong prices không có chè, và bạn cũng không đưa giá trị thay thế. In ra sẽ là số không, chữ None, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán get một đối số", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "prices.get(\"chè\")", "at": "đúng một đối số", "icon": "search", "c": 6}, {"t": "prices: phở, bún", "at": "Trong prices", "icon": "file", "c": 1}, {"t": "In ra gì?", "at": "In ra sẽ là", "icon": "question", "c": 6}]}
- beats: "đúng một đối số" → prices.get("chè"); "Trong prices" → prices: phở, bún; "In ra sẽ là" → In ra gì?

## Scene 19 — Đáp án get một đối số

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In None. get không bao giờ báo lỗi vì thiếu khoá, còn khi bạn không đưa giá trị thay thế thì nó trả về None. Muốn ra số không để còn cộng tiền thì phải viết số không làm đối số thứ hai."
- slots: {"board.layout": "big", "board.title": "Đáp án get một đối số", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "None", "s": "thiếu đối số 2", "at": "In None", "c": "ok"}]}
- beats: "In None" → None
- sound: sfx__ui__ding-success__v1 @ "In None"

## Scene 20 — Đoán số cặp

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "d đang có một cặp: khoá a, giá trị một. Bạn gán d khoá a bằng năm, rồi gán d khoá b bằng hai. Cuối cùng dict có mấy cặp, và khoá a giữ số nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số cặp", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "d = {\"a\": 1}", "at": "đang có một cặp", "icon": "file", "c": 1}, {"t": "d[\"a\"] = 5", "at": "khoá a bằng năm", "icon": "pencil"}, {"t": "d[\"b\"] = 2", "at": "khoá b bằng hai", "icon": "pencil"}, {"t": "Mấy cặp?", "at": "có mấy cặp", "icon": "question", "c": 6}]}
- beats: "đang có một cặp" → d = {"a": 1}; "khoá a bằng năm" → d["a"] = 5; "khoá b bằng hai" → d["b"] = 2; "có mấy cặp" → Mấy cặp?

## Scene 21 — Đáp án số cặp

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai cặp. Gán vào khoá chưa có thì thêm cặp mới, còn gán vào khoá đã có thì ghi đè giá trị cũ. Vì mỗi khoá chỉ xuất hiện một lần, a giờ giữ năm chứ không còn một. Dict không tự giữ cả giá trị cũ lẫn mới."
- slots: {"board.layout": "big", "board.title": "Đáp án số cặp", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "2 cặp", "s": "a: 5, b: 2", "at": "Hai cặp", "c": "ok"}]}
- beats: "Hai cặp" → 2 cặp
- sound: sfx__ui__ding-success__v1 @ "Hai cặp"

## Scene 22 — Xoá và duyệt

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xoá một cặp thì viết del, rồi tên dict với khoá trong ngoặc vuông. Muốn đi qua từng cặp, dùng for với items. Mỗi vòng, khoá và giá trị được tách vào hai biến, đúng mẹo tách tuple vừa học."
- slots: {"board.layout": "flow", "board.title": "Xoá và duyệt", "board.kicker": "THAO TÁC", "board.items": [{"t": "del prices[\"bún\"]", "at": "viết del", "icon": "trash", "c": 6}, {"t": "for ... items()", "at": "for với items", "icon": "repeat"}, {"t": "tách khoá, giá trị", "at": "được tách vào hai biến", "icon": "check", "c": "ok"}]}
- beats: "viết del" → del prices["bún"]; "for với items" → for ... items(); "được tách vào hai biến" → tách khoá, giá trị

## Scene 23 — Đoán từ in

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dict ages lưu Lan hai mươi tuổi và Minh hai mươi hai. Bạn in hai mươi in ages. Hai mươi đang nằm trong dict đó, vậy máy trả True hay False? Nghĩ kỹ rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán từ in", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "ages: Lan 20, Minh 22", "at": "lưu Lan hai mươi", "icon": "file", "c": 1}, {"t": "20 in ages", "at": "in hai mươi in ages", "icon": "search", "c": 6}, {"t": "True hay False?", "at": "trả True hay False", "icon": "question", "c": 6}]}
- beats: "lưu Lan hai mươi" → ages: Lan 20, Minh 22; "in hai mươi in ages" → 20 in ages; "trả True hay False" → True hay False?

## Scene 24 — Đáp án từ in

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "False. Từ in trên dict chỉ tìm trong các khoá, không tìm trong giá trị. Khoá ở đây là Lan và Minh, nên hỏi Lan in ages mới ra True. Con số hai mươi là giá trị, không được xét."
- slots: {"board.layout": "big", "board.title": "Đáp án từ in", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "False", "s": "in chỉ xét khoá", "at": "tìm trong các khoá", "c": "ok"}]}
- beats: "tìm trong các khoá" → False
- sound: sfx__ui__ding-success__v1 @ "tìm trong các khoá"

## Scene 25 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có đó mà hỏi không thấy!"
- slots: {"react.pose": "surprised", "react.caption": "Có đó mà *không thấy*!"}

## Scene 26 — Đoán đếm món

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bếp đếm món bằng dict counts đang rỗng. Gặp bát phở đầu tiên, bạn viết counts khoá phở bằng counts khoá phở cộng một. Dòng đó chạy được không, khi chưa ai đặt khoá phở? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đếm món", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "counts = {}", "at": "đang rỗng", "icon": "file", "c": 6}, {"t": "counts[d] = counts[d] + 1", "at": "bằng counts khoá phở cộng một", "icon": "pencil", "c": 1}, {"t": "Chạy được không?", "at": "chạy được không", "icon": "question", "c": 6}]}
- beats: "đang rỗng" → counts = {}; "bằng counts khoá phở cộng một" → counts[d] = counts[d] + 1; "chạy được không" → Chạy được không?

## Scene 27 — Mẫu đếm bằng get

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không chạy được, vì vế phải đọc khoá chưa có và báo Key Error. File này viết counts get dish phẩy không, rồi cộng một. Lần đầu get cho không, những lần sau cho số đã đếm. Kết quả là phở được đếm đủ ba bát."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/order_bill.py", "code.highlight": "4-6", "code.lang": "python", "code.output": "phở: 3 x 45000 = 135000"}

## Scene 28 — Tính tiền từng món

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vòng lặp thứ hai duyệt counts bằng items, mỗi lần nhận tên món và số lượng. Giá lấy bằng ngoặc vuông, không dùng get, vì món không có giá là dữ liệu sai. cost bằng giá nhân số lượng, rồi cộng dồn vào total."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/order_bill.py", "code.highlight": "9-12", "code.lang": "python", "code.output": "phở: 3 x 45000 = 135000\nbún: 2 x 40000 = 80000\ncơm: 1 x 35000 = 35000"}

## Scene 29 — Đoán set từ list

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh sách gọi món có sáu mục: ba lần phở, hai lần bún, một lần cơm. Bạn đưa cả list vào set rồi hỏi len. Con số nhận được là sáu, ba, hay số khác? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán set từ list", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "orders: 6 mục", "at": "có sáu mục", "icon": "data", "c": 1}, {"t": "len(set(orders))", "at": "vào set rồi hỏi len", "icon": "search", "c": 6}, {"t": "Bằng mấy?", "at": "Con số nhận được", "icon": "question", "c": 6}]}
- beats: "có sáu mục" → orders: 6 mục; "vào set rồi hỏi len" → len(set(orders)); "Con số nhận được" → Bằng mấy?

## Scene 30 — Đáp án set

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bằng ba. Set giữ mỗi giá trị đúng một lần, nên các bát phở lặp lại chỉ còn một. orders vẫn là list vì ta cần thứ tự gọi và số lần gọi, còn set chỉ dùng để đếm loại món."
- slots: {"board.layout": "big", "board.title": "Đáp án set", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "3", "s": "phở, bún, cơm", "at": "Bằng ba", "c": "ok"}]}
- beats: "Bằng ba" → 3
- sound: sfx__ui__ding-success__v1 @ "Bằng ba"

## Scene 31 — Hai dòng tổng kết

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cuối file in hai dòng tổng kết. Dòng đầu là tổng tiền cả bàn, hai trăm năm mươi nghìn. Dòng sau dùng len của set orders để ra số món khác nhau, là ba. Hai việc khác nhau, hai kiểu chứa khác nhau."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/order_bill.py", "code.highlight": "14-15", "code.lang": "python", "code.output": "Tổng: 250000\nSố món khác nhau: 3"}

## Scene 32 — Chạy cả file

- type: terminal
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy file order bill trong terminal. Ba dòng đầu là từng món theo thứ tự xuất hiện lần đầu, đúng thứ tự khoá được thêm vào dict. Sau đó là tổng tiền và số món khác nhau. Cơm đứng cuối vì lần đầu xuất hiện muộn nhất."
- slots: {"terminal.command": "python3 order_bill.py", "terminal.stdout": "phở: 3 x 45000 = 135000\nbún: 2 x 40000 = 80000\ncơm: 1 x 35000 = 35000\nTổng: 250000\nSố món khác nhau: 3"}

## Scene 33 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba kiểu chứa phối hợp ăn ý!"
- slots: {"react.pose": "cheer", "react.caption": "Ba kiểu, *một đội* ăn ý!"}

## Scene 34 — So hai nhóm

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Set còn so được hai nhóm. Dấu và cho phần tử có ở cả hai bên. Dấu gạch đứng cho phần tử có ở ít nhất một bên. Dấu trừ cho phần tử có ở bên trái mà không có ở bên phải. Thêm một phần tử thì gọi add."
- slots: {"board.layout": "flow", "board.title": "So hai nhóm", "board.kicker": "PHÉP TOÁN SET", "board.items": [{"t": "a & b: cả hai", "at": "Dấu và cho", "icon": "check", "c": "ok"}, {"t": "a | b: một bên", "at": "Dấu gạch đứng", "icon": "data", "c": 1}, {"t": "a - b: chỉ ở a", "at": "Dấu trừ cho", "icon": "cross", "c": 2}, {"t": "s.add(x)", "at": "gọi add", "icon": "pencil"}]}
- beats: "Dấu và cho" → a & b: cả hai; "Dấu gạch đứng" → a | b: một bên; "Dấu trừ cho" → a - b: chỉ ở a; "gọi add" → s.add(x)

## Scene 35 — Đoán sở thích

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lan thích đọc sách, bơi và vẽ. Minh thích bơi và cờ vua. Hai người có mấy sở thích chung, gộp lại có mấy sở thích khác nhau, và chữ vẽ có nằm trong set của Minh không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sở thích", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "lan: đọc sách, bơi, vẽ", "at": "Lan thích", "icon": "person", "c": 1}, {"t": "minh: bơi, cờ vua", "at": "Minh thích", "icon": "person", "c": 1}, {"t": "Chung mấy? Tất cả mấy?", "at": "mấy sở thích chung", "icon": "question", "c": 6}, {"t": "\"vẽ\" in minh?", "at": "chữ vẽ", "icon": "question", "c": 1}]}
- beats: "Lan thích" → lan: đọc sách, bơi, vẽ; "Minh thích" → minh: bơi, cờ vua; "mấy sở thích chung" → Chung mấy? Tất cả mấy?; "chữ vẽ" → "vẽ" in minh?

## Scene 36 — Đáp án sở thích

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chung một sở thích là bơi. Gộp lại được bốn, vì bơi chỉ tính một lần. Còn vẽ không nằm trong set của Minh nên ra False. Ba dòng in cuối file làm đúng ba câu đó bằng dấu và, dấu gạch đứng, và từ in."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/you_do_3_hobbies.py", "code.highlight": "3-5", "code.lang": "python", "code.output": "1\n4\nFalse"}

## Scene 37 — Đoán lấy đầu set

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn muốn lấy phần tử đầu tiên của set, nên viết my set ngoặc vuông không, y như với list và tuple. Python đưa ra phần tử nào, hay báo lỗi? Nghĩ xem set có vị trí không."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lấy đầu set", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "my_set[0]", "at": "ngoặc vuông không", "icon": "search", "c": 6}, {"t": "Phần tử nào?", "at": "đưa ra phần tử nào", "icon": "question", "c": 1}, {"t": "Hay báo lỗi?", "at": "hay báo lỗi", "icon": "question", "c": 6}]}
- beats: "ngoặc vuông không" → my_set[0]; "đưa ra phần tử nào" → Phần tử nào?; "hay báo lỗi" → Hay báo lỗi?

## Scene 38 — Đáp án lấy đầu

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: set không lấy được bằng chỉ số. Set không có vị trí, cũng không hứa thứ tự khi in ra. Cần lấy theo vị trí hay giữ thứ tự thì dùng list hoặc tuple. Muốn đi qua hết set thì vẫn dùng vòng for được."
- slots: {"board.layout": "big", "board.title": "Đáp án lấy đầu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "TypeError", "s": "set không có vị trí", "at": "Báo Type Error", "c": "ok"}]}
- beats: "Báo Type Error" → TypeError
- sound: sfx__ui__ding-success__v1 @ "Báo Type Error"

## Scene 39 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không xếp hàng thì không có số một!"
- slots: {"react.pose": "shrug", "react.caption": "Không xếp hàng, *không số một*!"}

## Scene 40 — Đoán hộp rỗng

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn tạo seen bằng cặp ngoặc nhọn trống, định dùng làm set rỗng, rồi gọi seen chấm add với tên Lan. Dòng add chạy êm, hay báo lỗi? Bấm dừng và đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hộp rỗng", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "seen = {}", "at": "ngoặc nhọn trống", "icon": "file", "c": 6}, {"t": "seen.add(\"Lan\")", "at": "gọi seen chấm add", "icon": "pencil", "c": 1}, {"t": "Êm hay lỗi?", "at": "chạy êm", "icon": "question", "c": 6}]}
- beats: "ngoặc nhọn trống" → seen = {}; "gọi seen chấm add" → seen.add("Lan"); "chạy êm" → Êm hay lỗi?

## Scene 41 — Ngoặc trống là dict

- type: mistake
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Attribute Error: đối tượng dict không có add. Cặp ngoặc nhọn trống tạo ra dict rỗng, vì dict có trước và đã dùng cách viết này. Muốn set rỗng thì viết set và ngoặc tròn. Trong thông báo, chữ dict cho biết biến đang là kiểu gì."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/broken_empty_set.py", "mistake.error": "AttributeError: 'dict' object has no attribute 'add'", "mistake.code_fix": "video-engine/productions/python/core/013-tuples-dicts-sets/snippets/fixed_empty_set.py"}
- sound: sfx__ui__error-buzz__v1 @ "Attribute Error"

## Scene 42 — Đoán khoá là list

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Rạp phim muốn lưu chỗ ngồi gồm hàng A, ghế số năm. Bạn dùng list A phẩy năm làm khoá của dict seats. Python nhận khoá đó, hay từ chối? Bấm dừng rồi chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán khoá là list", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "chỗ ngồi: A, 5", "at": "lưu chỗ ngồi", "icon": "target", "c": 1}, {"t": "seats[[\"A\", 5]]", "at": "dùng list", "icon": "pencil", "c": 6}, {"t": "Nhận hay từ chối?", "at": "nhận khoá đó", "icon": "question", "c": 6}]}
- beats: "lưu chỗ ngồi" → chỗ ngồi: A, 5; "dùng list" → seats[["A", 5]]; "nhận khoá đó" → Nhận hay từ chối?

## Scene 43 — List không làm khoá

- type: mistake
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python từ chối và báo Type Error, nói list không dùng làm khoá được. Dict tìm chỗ của khoá dựa vào nội dung, mà list thì sửa được. Đổi sang tuple là xong, vì tuple chứa chữ và số không đổi nội dung."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/broken_list_key.py", "mistake.error": "TypeError: cannot use 'list' as a dict key (unhashable type: 'list')", "mistake.code_fix": "video-engine/productions/python/core/013-tuples-dicts-sets/snippets/fixed_list_key.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 44 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tuple vào được, list đứng ngoài!"
- slots: {"react.pose": "point", "react.caption": "Tuple vào, *list đứng ngoài*!"}

## Scene 45 — Đoán ai vắng

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bài điểm danh. students là dict mã sinh viên, gồm ba mã. checked in là list mã đã quét, trong đó có một mã quét hai lần. Muốn ra tập mã vắng mặt thì dùng phép nào trong ba phép set?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ai vắng", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "students: SV01, 02, 03", "at": "dict mã sinh viên", "icon": "file", "c": 1}, {"t": "checked_in: 03, 01, 03", "at": "list mã đã quét", "icon": "data", "c": 1}, {"t": "&, | hay - ?", "at": "dùng phép nào", "icon": "question", "c": 6}]}
- beats: "dict mã sinh viên" → students: SV01, 02, 03; "list mã đã quét" → checked_in: 03, 01, 03; "dùng phép nào" → &, | hay - ?

## Scene 46 — Đáp án điểm danh

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng dấu trừ: set của students trừ set của checked in còn lại mã không quét. set của một dict lấy ra các khoá. Số người có mặt thì đếm trên set của checked in, để mã quét hai lần chỉ tính một."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/we_do_attendance.py", "code.highlight": "8-9", "code.lang": "python", "code.output": "Số người có mặt: 2"}

## Scene 47 — In tên người vắng

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Với mỗi mã vắng, students ngoặc vuông mã cho một tuple gồm tên và năm sinh, được tách ngay vào hai biến. Máy in Vắng Minh, kèm năm sinh. Nếu nhiều người vắng thì thứ tự in không cố định, vì absent là set."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/we_do_attendance.py", "code.highlight": "10-12", "code.lang": "python", "code.output": "Vắng: Minh (2004)"}

## Scene 48 — Đoán chọn kiểu

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn cần lưu email đã đăng ký, và việc làm nhiều nhất là hỏi một email đã có chưa. Danh sách rất dài. List hay set hợp hơn, và vì sao? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chọn kiểu", "board.kicker": "CHỌN KIỂU", "board.items": [{"t": "email đã đăng ký", "at": "lưu email", "icon": "mail", "c": 1}, {"t": "hỏi: đã có chưa?", "at": "hỏi một email", "icon": "search"}, {"t": "list hay set?", "at": "List hay set", "icon": "question", "c": 6}]}
- beats: "lưu email" → email đã đăng ký; "hỏi một email" → hỏi: đã có chưa?; "List hay set" → list hay set?

## Scene 49 — Đáp án chọn kiểu

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chọn set. List phải dò lần lượt từng phần tử, danh sách càng dài càng lâu. Set tìm thẳng tới chỗ cần, và còn tự bỏ email trùng. Dict cũng tìm khoá theo cách nhanh như vậy. Nhưng dict thì hợp khi mỗi email còn kèm thêm dữ liệu."
- slots: {"board.layout": "versus", "board.title": "Đáp án chọn kiểu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "list", "at": "List phải dò", "icon": "search", "c": "warn", "l": ["dò từng phần tử", "dài thì lâu"]}, {"t": "set", "at": "Set tìm thẳng", "icon": "check", "c": "ok", "l": ["tìm thẳng chỗ cần", "tự bỏ trùng"]}]}
- beats: "List phải dò" → list; "Set tìm thẳng" → set
- sound: sfx__ui__ding-success__v1 @ "Chọn set"

## Scene 50 — Bảng chọn nhanh

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gom lại thành bảng chọn. Dãy có thứ tự và sẽ thêm bớt thì list. Vài giá trị cố định đi cùng nhau thì tuple. Tra theo tên hoặc mã thì dict. Bỏ trùng hay so hai nhóm thì set."
- slots: {"board.layout": "rows", "board.title": "Bảng chọn nhanh", "board.kicker": "CHỌN KIỂU", "board.items": [{"t": "thêm bớt, có thứ tự: list", "at": "Dãy có thứ tự", "icon": "data"}, {"t": "cố định đi cùng: tuple", "at": "Vài giá trị cố định", "icon": "lock"}, {"t": "tra theo tên: dict", "at": "Tra theo tên", "icon": "key"}, {"t": "bỏ trùng, so nhóm: set", "at": "Bỏ trùng", "icon": "check"}]}
- beats: "Dãy có thứ tự" → thêm bớt, có thứ tự: list; "Vài giá trị cố định" → cố định đi cùng: tuple; "Tra theo tên" → tra theo tên: dict; "Bỏ trùng" → bỏ trùng, so nhóm: set

## Scene 51 — Tự viết min max

- type: board
- duration: 17s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Viết hàm min max nhận list số, trả về cả số nhỏ nhất lẫn lớn nhất, chỉ dùng một vòng lặp, không gọi hàm min hay max có sẵn. Trong vòng lặp bạn cần theo dõi những gì, và bắt đầu chúng bằng số nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự viết min max", "board.kicker": "TỰ LÀM", "board.items": [{"t": "min_max(numbers)", "at": "Viết hàm min max", "icon": "pencil", "c": 6}, {"t": "một vòng lặp", "at": "chỉ dùng một vòng lặp", "icon": "repeat"}, {"t": "theo dõi những gì?", "at": "cần theo dõi những gì", "icon": "question", "c": 6}]}
- beats: "Viết hàm min max" → min_max(numbers); "chỉ dùng một vòng lặp" → một vòng lặp; "cần theo dõi những gì" → theo dõi những gì?

## Scene 52 — Trả về một tuple

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trả về một tuple. Hàm đặt smallest và largest bằng phần tử đầu, đi qua từng số để cập nhật, rồi return cặp hai số đó. Bên ngoài tách thẳng vào low và high. Với bốn, chín, hai, bảy, ra hai và chín."
- slots: {"code.file": "tracks/python/core/L1-junior/013-tuples-dicts-sets/code/you_do_4_min_max.py", "code.highlight": "1-9,12", "code.lang": "python", "code.output": "Nhỏ nhất: 2, lớn nhất: 9"}

## Scene 53 — Ôn nhanh

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. get khác ngoặc vuông chỗ nào khi thiếu khoá? Set rỗng viết thế nào? Và muốn dùng một cặp giá trị làm khoá thì chọn list hay tuple? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "get khác [ ] chỗ nào?", "at": "get khác ngoặc vuông", "icon": "question", "c": 1}, {"t": "Set rỗng viết sao?", "at": "Set rỗng viết", "icon": "question", "c": 2}, {"t": "Khoá: list hay tuple?", "at": "cặp giá trị làm khoá", "icon": "question", "c": 3}]}
- beats: "get khác ngoặc vuông" → get khác [ ] chỗ nào?; "Set rỗng viết" → Set rỗng viết sao?; "cặp giá trị làm khoá" → Khoá: list hay tuple?

## Scene 54 — Tóm lại

- type: summary
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Tuple là nhóm cố định và tách được. Dict tra theo khoá, thiếu khoá thì get giúp bạn. Set bỏ trùng và so hai nhóm. Ngoặc nhọn trống là dict, còn khoá thì không dùng list. Thấy Key Error thì kiểm khoá, thấy Attribute Error thì kiểm kiểu của biến."
- slots: {"summary.points": ["Tuple: cố định, tách được", "Dict: tra theo khoá, có get", "Set: không trùng, & | -", "{} là dict, set() là set rỗng"]}

## Scene 55 — Bài tiếp

- type: cta
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã có đủ hộp để đựng dữ liệu. Nhưng một cái tên biến đặt trong hàm thì bên ngoài có thấy không? Bài tiếp theo: phạm vi biến và lambda. Nhớ tự viết hàm min max trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Scope và lambda"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__error-buzz__v1 | "Type Error" |
| 11 | sfx__ui__ding-success__v1 | "báo Value Error" |
| 15 | sfx__ui__error-buzz__v1 | "Key Error" |
| 19 | sfx__ui__ding-success__v1 | "In None" |
| 21 | sfx__ui__ding-success__v1 | "Hai cặp" |
| 24 | sfx__ui__ding-success__v1 | "tìm trong các khoá" |
| 30 | sfx__ui__ding-success__v1 | "Bằng ba" |
| 38 | sfx__ui__ding-success__v1 | "Báo Type Error" |
| 41 | sfx__ui__error-buzz__v1 | "Attribute Error" |
| 43 | sfx__ui__error-buzz__v1 | "Type Error" |
| 49 | sfx__ui__ding-success__v1 | "Chọn set" |
