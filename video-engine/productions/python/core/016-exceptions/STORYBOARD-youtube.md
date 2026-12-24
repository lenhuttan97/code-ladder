---
format: youtube
lesson: tracks/python/core/L1-junior/016-exceptions/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh sách một trăm dòng nhập tay, chỉ một dòng gõ chữ thay vì số. Chẳng lẽ chín mươi chín dòng còn lại cũng phải bỏ?"
- slots: {"hook.text": "Một dòng sai, hỏng cả?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn bắt được đúng loại lỗi, biết else và finally chạy khi nào, tự báo dữ liệu sai bằng raise, và viết được ngoại lệ của riêng mình. Ví dụ chính là cộng một danh sách số lượng nhập tay."
- slots: {"title.kicker": "PYTHON #016", "title.title": "Sai mà không sập", "title.sub": "try → else/finally → raise → lỗi riêng"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Ngoại lệ là gì

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ngoại lệ là tín hiệu báo một thao tác không làm được. Đổi chữ thành số, chia cho không, hay lấy phần tử không có đều phát ra tín hiệu đó. Không ai bắt nó thì chương trình dừng lại và in ra lỗi."
- slots: {"board.layout": "flow", "board.title": "Ngoại lệ là gì", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "tín hiệu báo lỗi", "at": "tín hiệu báo", "icon": "warning", "c": "warn"}, {"t": "chia cho không", "at": "chia cho không", "icon": "data"}, {"t": "không ai bắt: dừng", "at": "Không ai bắt", "icon": "cross", "c": "warn"}]}
- beats: "tín hiệu báo" → tín hiệu báo lỗi; "chia cho không" → chia cho không; "Không ai bắt" → không ai bắt: dừng

## Scene 5 — Đoán dòng sau lỗi

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong khối try có ba dòng: in chữ Một, rồi int của chữ hai mươi, rồi in chữ Ba. Dưới đó là except Value Error in Sai. Chạy lên, chữ Ba có được in ra không? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dòng sau lỗi", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "print(\"Một\")", "at": "in chữ Một", "icon": "file", "c": 1}, {"t": "int(\"hai mươi\")", "at": "int của chữ hai mươi", "icon": "warning", "c": 6}, {"t": "print(\"Ba\") có chạy?", "at": "chữ Ba có được in", "icon": "question", "c": 6}]}
- beats: "in chữ Một" → print("Một"); "int của chữ hai mươi" → int("hai mươi"); "chữ Ba có được in" → print("Ba") có chạy?

## Scene 6 — Đáp án dòng sau lỗi

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Gặp lỗi, Python bỏ luôn các dòng còn lại trong try và nhảy tới except đúng loại. Màn hình hiện Một rồi Sai. Sau khối except, chương trình chạy tiếp bình thường. Muốn in Ba thì phải đặt nó ngoài khối try."
- slots: {"board.layout": "big", "board.title": "Đáp án dòng sau lỗi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Một, Sai", "s": "chữ Ba bị bỏ qua", "at": "Python bỏ luôn", "c": "ok"}]}
- beats: "Python bỏ luôn" → Một, Sai
- sound: sfx__ui__ding-success__v1 @ "Python bỏ luôn"

## Scene 7 — Giữ lại thông báo

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết except Value Error as error để giữ lại lỗi trong biến error. In biến đó ra là thấy thông báo. Chỉ bắt loại lỗi bạn biết cách xử lý, và để trong try càng ít dòng càng tốt. Ít dòng thì khi lỗi xảy ra, bạn biết chắc dòng nào gây ra."
- slots: {"board.layout": "cards", "board.title": "Giữ lại thông báo", "board.kicker": "CÚ PHÁP", "board.items": [{"t": "as error", "s": "giữ lại lỗi", "at": "as error", "icon": "file"}, {"t": "in error", "s": "thấy thông báo", "at": "In biến đó ra", "icon": "search"}, {"t": "try ít dòng", "s": "chỉ dòng rủi ro", "at": "càng ít dòng", "icon": "target"}]}
- beats: "as error" → as error; "In biến đó ra" → in error; "càng ít dòng" → try ít dòng

## Scene 8 — Đoán bắt sai loại

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong try là print int của None, còn except chỉ ghi Value Error và in Không phải số. Chạy lên, chương trình in câu đó, hay dừng vì lỗi? Nhớ tên lỗi nằm ở đâu rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bắt sai loại", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "int(None)", "at": "print int của None", "icon": "data", "c": 1}, {"t": "except ValueError", "at": "chỉ ghi Value Error", "icon": "shield", "c": 6}, {"t": "In câu hay dừng?", "at": "in câu đó, hay", "icon": "question", "c": 6}]}
- beats: "print int của None" → int(None); "chỉ ghi Value Error" → except ValueError; "in câu đó, hay" → In câu hay dừng?

## Scene 9 — Bắt sai loại

- type: mistake
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình dừng với Type Error. int của chữ abc là sai giá trị, còn int của None là sai kiểu, hai loại khác nhau. except chỉ bắt đúng loại nó ghi. Nên tìm xem vì sao có None, thay vì bắt thêm."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/016-exceptions/code/broken_wrong_type.py", "mistake.error": "TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'", "mistake.code_fix": "video-engine/productions/python/core/016-exceptions/snippets/fixed_wrong_type.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 10 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi lọt lưới vì ghi sai tên!"
- slots: {"react.pose": "oops", "react.caption": "Ghi sai tên là *lọt lưới*!"}

## Scene 11 — Đoán chuỗi gọi

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm a gọi b, b gọi c. Lỗi xảy ra trong c. Chỉ riêng a có try và except đúng loại, b và c không có gì. Chương trình dừng, hay a bắt được? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chuỗi gọi", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "a → b → c", "at": "a gọi b", "icon": "gear", "c": 1}, {"t": "lỗi ở c", "at": "Lỗi xảy ra trong c", "icon": "warning", "c": "warn"}, {"t": "a có bắt được?", "at": "a bắt được", "icon": "question", "c": 6}]}
- beats: "a gọi b" → a → b → c; "Lỗi xảy ra trong c" → lỗi ở c; "a bắt được" → a có bắt được?

## Scene 12 — Lỗi đi ngược lên

- type: diagram
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "a bắt được. Lỗi thoát khỏi c, rồi thoát khỏi b, và được bắt ở a. Phần còn lại của c và b không chạy nữa. Nhờ vậy, hàm ở sâu chỉ cần báo lỗi, còn chỗ biết cách xử lý thì đặt try."
- slots: {"diagram.nodes": [{"id": "n0", "label": "lỗi trong c"}, {"id": "n1", "label": "thoát khỏi c"}, {"id": "n2", "label": "thoát khỏi b"}, {"id": "n3", "label": "a bắt được"}], "diagram.edges": [["n0", "n1"], ["n1", "n2"], ["n2", "n3"]]}

## Scene 13 — else và finally

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau except còn hai nhánh. else chạy khi try không có lỗi nào. finally thì luôn chạy, dù có lỗi hay không, nên hợp để dọn dẹp, ví dụ đóng một kết nối đang mở. Hai nhánh này viết hay không tuỳ bạn."
- slots: {"board.layout": "versus", "board.title": "else và finally", "board.kicker": "HAI NHÁNH", "board.items": [{"t": "else", "at": "else chạy khi", "icon": "check", "c": "ok", "l": ["chỉ khi không lỗi"]}, {"t": "finally", "at": "finally thì luôn chạy", "icon": "repeat", "c": 2, "l": ["luôn chạy", "để dọn dẹp"]}]}
- beats: "else chạy khi" → else; "finally thì luôn chạy" → finally

## Scene 14 — Đoán bốn dòng

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm test nhận một chuỗi: try đổi sang số, except in sai, else in đúng, finally in hết. Bạn gọi test với chữ số năm, rồi test với chữ x. Màn hình in ra những dòng nào, theo thứ tự nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bốn dòng", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "test(\"5\")", "at": "test với chữ số năm", "icon": "data", "c": 1}, {"t": "test(\"x\")", "at": "test với chữ x", "icon": "data", "c": 2}, {"t": "In gì?", "at": "Màn hình in ra", "icon": "question", "c": 6}]}
- beats: "test với chữ số năm" → test("5"); "test với chữ x" → test("x"); "Màn hình in ra" → In gì?

## Scene 15 — Đáp án bốn dòng

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bốn dòng: đúng, hết, sai, hết. Với số năm thì không lỗi nên else chạy. Với chữ x thì except chạy. Cả hai lần, finally đều chạy sau cùng. Thứ tự luôn là try, rồi except hoặc else, cuối cùng là finally."
- slots: {"board.layout": "big", "board.title": "Đáp án bốn dòng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "4 dòng", "s": "finally luôn chạy", "at": "đúng, hết, sai, hết", "c": "ok"}]}
- beats: "đúng, hết, sai, hết" → 4 dòng
- sound: sfx__ui__ding-success__v1 @ "đúng, hết, sai, hết"

## Scene 16 — Đoán finally với return

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu khó hơn. Hàm f có try return chữ A, và finally print chữ B. Bạn print kết quả gọi f. Màn hình hiện mỗi A, hay cả hai chữ, và chữ nào trước? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán finally với return", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "try: return \"A\"", "at": "try return chữ A", "icon": "file", "c": 1}, {"t": "finally: print(\"B\")", "at": "finally print chữ B", "icon": "repeat", "c": 6}, {"t": "Chữ nào trước?", "at": "chữ nào trước", "icon": "question", "c": 6}]}
- beats: "try return chữ A" → try: return "A"; "finally print chữ B" → finally: print("B"); "chữ nào trước" → Chữ nào trước?

## Scene 17 — Đáp án finally

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "B trước, rồi A. return đã chọn giá trị A, nhưng finally vẫn chạy trước khi hàm trả nó về. B được in ngay trong hàm, còn A được in sau, ở dòng print bên ngoài. Vì thế finally hợp cho việc bắt buộc phải làm."
- slots: {"board.layout": "big", "board.title": "Đáp án finally", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "B rồi A", "s": "finally chạy trước khi trả", "at": "B trước", "c": "ok"}]}
- beats: "B trước" → B rồi A
- sound: sfx__ui__ding-success__v1 @ "B trước"

## Scene 18 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Return rồi vẫn phải dọn đã!"
- slots: {"react.pose": "point", "react.caption": "Return rồi vẫn *dọn* đã!"}

## Scene 19 — Đoán báo sai bằng -1

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm find price không thấy món thì trả về số âm một, thay vì báo lỗi. Chỗ gọi quên kiểm tra kết quả và cộng nó vào hoá đơn. Python có báo gì không, và hoá đơn ra sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán báo sai bằng -1", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "không thấy → return -1", "at": "trả về số âm một", "icon": "money", "c": 1}, {"t": "quên kiểm tra", "at": "quên kiểm tra", "icon": "warning", "c": "warn"}, {"t": "Python có báo không?", "at": "Python có báo gì", "icon": "question", "c": 6}]}
- beats: "trả về số âm một" → không thấy → return -1; "quên kiểm tra" → quên kiểm tra; "Python có báo gì" → Python có báo không?

## Scene 20 — Vì sao nên raise

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python không báo gì, âm một bị cộng như giá thật và hoá đơn sai. Vì vậy khi hàm nhận giá trị không dùng được, hãy raise ngay. raise dừng hàm như return, nhưng chỗ gọi nhận lỗi, không thể lờ đi trong im lặng."
- slots: {"board.layout": "flow", "board.title": "Vì sao nên raise", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "-1 thành giá", "at": "cộng như giá thật", "icon": "money", "c": "warn"}, {"t": "raise ngay", "at": "hãy raise ngay", "icon": "key"}, {"t": "không lờ đi được", "at": "không thể lờ đi", "icon": "check", "c": "ok"}]}
- beats: "cộng như giá thật" → -1 thành giá; "hãy raise ngay" → raise ngay; "không thể lờ đi" → không lờ đi được
- sound: sfx__ui__ding-success__v1 @ "hãy raise ngay"

## Scene 21 — Đoán raise chữ

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm set age thấy tuổi âm thì viết raise rồi một chuỗi tuổi không được âm. Gọi set age âm một. Chương trình dừng với chính câu đó, hay một lỗi khác? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán raise chữ", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "raise \"tuổi không được âm\"", "at": "raise rồi một chuỗi", "icon": "pencil", "c": 6}, {"t": "set_age(-1)", "at": "set age âm một", "icon": "data", "c": 1}, {"t": "Lỗi nào?", "at": "một lỗi khác", "icon": "question", "c": 6}]}
- beats: "raise rồi một chuỗi" → raise "tuổi không được âm"; "set age âm một" → set_age(-1); "một lỗi khác" → Lỗi nào?

## Scene 22 — Raise một chuỗi

- type: mistake
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: ngoại lệ phải thuộc dòng BaseException. raise cần một ngoại lệ, còn chuỗi chỉ là nội dung thông báo. Đưa chuỗi đó vào Value Error rồi raise là đúng, và thông báo của bạn hiện ra. Dòng raise sai chỉ chạy khi tuổi âm."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/016-exceptions/code/broken_raise_text.py", "mistake.error": "TypeError: exceptions must derive from BaseException", "mistake.code_fix": "video-engine/productions/python/core/016-exceptions/snippets/fixed_raise_text.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 23 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chuỗi thì đâu phải là lỗi!"
- slots: {"react.pose": "shrug", "react.caption": "Chuỗi *đâu phải* ngoại lệ!"}

## Scene 24 — Đoán cách loại số âm

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới ví dụ chính: cộng số lượng nhập tay từ các chuỗi ba, chữ ba, âm hai và năm. int của chữ ba tự báo lỗi, còn âm hai thì int chạy được. Muốn loại cả âm hai thì làm sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cách loại số âm", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "\"3\", \"ba\", \"-2\", \"5\"", "at": "các chuỗi ba", "icon": "data", "c": 1}, {"t": "int(\"-2\") chạy được", "at": "int chạy được", "icon": "data"}, {"t": "Loại -2 cách nào?", "at": "Muốn loại cả", "icon": "question", "c": 6}]}
- beats: "các chuỗi ba" → "3", "ba", "-2", "5"; "int chạy được" → int("-2") chạy được; "Muốn loại cả" → Loại -2 cách nào?

## Scene 25 — Hàm tự báo lỗi

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm parse quantity đổi chuỗi sang số, nếu số nhỏ hơn hoặc bằng không thì raise Value Error kèm thông báo. Dùng cùng loại lỗi với int, nên một except ở chỗ gọi bắt được cả hai. Hàm này chỉ báo, không tự in."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/parse_quantities.py", "code.highlight": "1-5,11-13", "code.lang": "python", "code.output": "Bỏ '-2': số lượng phải lớn hơn 0, nhận được -2"}

## Scene 26 — Đoán try ngoài vòng

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn đặt try bao cả vòng lặp, thay vì đặt bên trong. Danh sách vẫn là ba, chữ ba, âm hai, năm. Số năm ở cuối có được cộng vào tổng không? Bấm dừng rồi giải thích."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán try ngoài vòng", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "try bao cả vòng lặp", "at": "try bao cả vòng lặp", "icon": "repeat", "c": 6}, {"t": "lỗi ở \"ba\"", "at": "chữ ba, âm hai", "icon": "warning", "c": "warn"}, {"t": "Số 5 có được cộng?", "at": "Số năm ở cuối", "icon": "question", "c": 6}]}
- beats: "try bao cả vòng lặp" → try bao cả vòng lặp; "chữ ba, âm hai" → lỗi ở "ba"; "Số năm ở cuối" → Số 5 có được cộng?

## Scene 27 — Try trong vòng lặp

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không được cộng. Lỗi đầu tiên nhảy ra khỏi cả vòng lặp, các phần tử sau không được xét. Trong file, try nằm bên trong vòng, nên mỗi dòng sai chỉ bỏ chính nó. Phép cộng để ở else, và tổng ra tám."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/parse_quantities.py", "code.highlight": "9-16", "code.lang": "python", "code.output": "Tổng: 8"}

## Scene 28 — Chạy cả file

- type: terminal
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy parse quantities. Dòng chữ ba bị bỏ với thông báo của int, dòng âm hai bị bỏ với thông báo mà mình tự viết, và tổng là tám. Đọc hai dòng đầu là biết từng dòng sai vì sao."
- slots: {"terminal.command": "python3 parse_quantities.py", "terminal.stdout": "Bỏ 'ba': invalid literal for int() with base 10: 'ba'\nBỏ '-2': số lượng phải lớn hơn 0, nhận được -2\nTổng: 8"}

## Scene 29 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dòng hỏng, chỉ bỏ một dòng!"
- slots: {"react.pose": "cheer", "react.caption": "Hỏng dòng nào, *bỏ dòng đó*!"}

## Scene 30 — Lỗi của riêng bạn

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python cho tạo loại lỗi mới bằng hai dòng: class Not Enough Money Error, trong ngoặc là Exception, rồi pass. class sẽ học ở bài sau, giờ chỉ cần nhớ mẫu. Tên nên kết thúc bằng Error, để người đọc nhận ra ngay đó là lỗi."
- slots: {"board.layout": "flow", "board.title": "Lỗi của riêng bạn", "board.kicker": "TỰ ĐẶT LỖI", "board.items": [{"t": "class ...Error", "at": "class Not Enough", "icon": "pencil", "c": 6}, {"t": "pass", "at": "rồi pass", "icon": "check"}, {"t": "tên kết thúc Error", "at": "kết thúc bằng Error", "icon": "key"}]}
- beats: "class Not Enough" → class ...Error; "rồi pass" → pass; "kết thúc bằng Error" → tên kết thúc Error

## Scene 31 — Rút tiền

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm withdraw trả số dư mới. Trước khi trừ, nó kiểm tra hai trường hợp sai, mỗi trường hợp raise một loại lỗi, bạn đọc kỹ hai câu if trên màn hình. Vòng lặp thử ba mươi nghìn, rồi chín mươi nghìn trên số dư năm mươi nghìn."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/we_do_withdraw.py", "code.highlight": "1-2,5-10,13-19", "code.lang": "python", "code.output": "Còn lại: 20000\nKết thúc giao dịch\nKhông rút được: thiếu 40000 đồng\nKết thúc giao dịch"}

## Scene 32 — Đoán rút số âm

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn đoạn code đó, except chỉ ghi Not Enough Money Error. Giờ có người rút âm năm. Chương trình in Không rút được, hay chuyện gì khác xảy ra? Nghĩ xem hàm raise loại nào."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán rút số âm", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "except NotEnoughMoneyError", "at": "chỉ ghi Not Enough", "icon": "shield", "c": 6}, {"t": "withdraw(50000, -5)", "at": "rút âm năm", "icon": "money", "c": 1}, {"t": "Chuyện gì xảy ra?", "at": "chuyện gì khác", "icon": "question", "c": 6}]}
- beats: "chỉ ghi Not Enough" → except NotEnoughMoneyError; "rút âm năm" → withdraw(50000, -5); "chuyện gì khác" → Chuyện gì xảy ra?

## Scene 33 — Đáp án rút số âm

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình dừng với Value Error, vì số âm làm hàm raise loại này, mà except không nhận. Dòng finally vẫn kịp in Kết thúc giao dịch trước khi dừng. Muốn bắt cả hai, viết hai loại trong ngoặc ở except."
- slots: {"board.layout": "flow", "board.title": "Đáp án rút số âm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "không bị bắt", "at": "Chương trình dừng", "icon": "cross", "c": "warn"}, {"t": "finally vẫn in", "at": "vẫn kịp in", "icon": "check", "c": "ok"}, {"t": "except (A, B)", "at": "hai loại trong ngoặc", "icon": "shield"}]}
- beats: "Chương trình dừng" → không bị bắt; "vẫn kịp in" → finally vẫn in; "hai loại trong ngoặc" → except (A, B)
- sound: sfx__ui__ding-success__v1 @ "hai loại trong ngoặc"

## Scene 34 — Đoán tên lỗi

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn tên lỗi nhé. Lấy phần tử số chín của list hai phần tử, đọc khoá b của dict chỉ có khoá a, và lấy năm chia không. Ba dòng này báo ba loại lỗi nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tên lỗi", "board.kicker": "ÔN TÊN LỖI", "board.items": [{"t": "[1, 2][9]", "at": "phần tử số chín", "icon": "data", "c": 1}, {"t": "{\"a\": 1}[\"b\"]", "at": "đọc khoá b", "icon": "data", "c": 2}, {"t": "5 / 0", "at": "năm chia không", "icon": "money", "c": 3}, {"t": "Lỗi gì?", "at": "ba loại lỗi nào", "icon": "question", "c": 6}]}
- beats: "phần tử số chín" → [1, 2][9]; "đọc khoá b" → {"a": 1}["b"]; "năm chia không" → 5 / 0; "ba loại lỗi nào" → Lỗi gì?

## Scene 35 — Đáp án tên lỗi

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "List ra Index Error, dict ra Key Error, còn chia cho không ra Zero Division Error. Biết tên lỗi mới viết được except đúng loại, thay vì bắt đại cho qua. Tên lỗi nằm ở dòng cuối của thông báo."
- slots: {"board.layout": "rows", "board.title": "Đáp án tên lỗi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "IndexError", "at": "Index Error", "icon": "data", "c": 1}, {"t": "KeyError", "at": "Key Error", "icon": "key", "c": 2}, {"t": "ZeroDivisionError", "at": "Zero Division Error", "icon": "money", "c": 3}, {"t": "xem dòng cuối", "at": "dòng cuối", "icon": "search"}]}
- beats: "Index Error" → IndexError; "Key Error" → KeyError; "Zero Division Error" → ZeroDivisionError; "dòng cuối" → xem dòng cuối
- sound: sfx__ui__ding-success__v1 @ "Index Error"

## Scene 36 — Đoán except trống

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "average viết return tổng của scores chia len của score, thiếu một chữ s. Bên dưới là except trống trả về không. Gọi average với tám và mười thì ra số mấy, hay hiện lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán except trống", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "len(score)", "at": "thiếu một chữ s", "icon": "pencil", "c": 6}, {"t": "except: return 0", "at": "except trống", "icon": "shield", "c": "warn"}, {"t": "average([8, 10]) ra gì?", "at": "ra số mấy", "icon": "question", "c": 6}]}
- beats: "thiếu một chữ s" → len(score); "except trống" → except: return 0; "ra số mấy" → average([8, 10]) ra gì?

## Scene 37 — Except trống

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra không, và không lỗi nào hiện. score không tồn tại nên Python báo Name Error, nhưng except trống bắt tất cả, kể cả lỗi gõ sai. Chương trình vẫn chạy, chỉ có kết quả là sai, rất khó lần ra."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/wrong_bare_except.py", "code.highlight": "1-5,8", "code.lang": "python", "code.output": "0"}

## Scene 38 — Sửa except

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sửa bằng cách ghi đúng loại bạn đoán trước, ở đây là Zero Division Error cho list rỗng. Khi đó lỗi gõ sai hiện ra ngay với tên biến thiếu chữ, sửa xong tên biến thì trung bình ra chín chấm không."
- slots: {"board.layout": "versus", "board.title": "Sửa except", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "except:", "at": "Sửa bằng cách", "icon": "cross", "c": "warn", "l": ["bắt tất cả"]}, {"t": "đúng loại", "at": "ghi đúng loại", "icon": "check", "c": "ok", "l": ["đúng trường hợp", "lỗi khác hiện ra"]}]}
- beats: "Sửa bằng cách" → except:; "ghi đúng loại" → đúng loại

## Scene 39 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nuốt hết lỗi là tự bịt mắt!"
- slots: {"react.pose": "surprised", "react.caption": "Nuốt hết lỗi, *tự bịt mắt*!"}

## Scene 40 — Tự làm chia an toàn

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Viết safe divide nhận a và b, trả về a chia b, hoặc None khi b bằng không. Dùng except đúng loại. Gọi với sáu, ba rồi sáu, không, bạn mong in ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm chia an toàn", "board.kicker": "TỰ LÀM", "board.items": [{"t": "safe_divide(a, b)", "at": "Viết safe divide", "icon": "pencil", "c": 6}, {"t": "except đúng loại", "at": "except đúng loại", "icon": "shield"}, {"t": "Gọi (6,3), (6,0)", "at": "sáu, ba rồi sáu", "icon": "question", "c": 6}]}
- beats: "Viết safe divide" → safe_divide(a, b); "except đúng loại" → except đúng loại; "sáu, ba rồi sáu" → Gọi (6,3), (6,0)

## Scene 41 — Đáp án chia an toàn

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In hai chấm không, rồi None. try chỉ chứa đúng phép chia, except Zero Division Error trả về None. Lời gọi đầu chạy bình thường, lời gọi sau rơi vào except. Vì chỉ bắt đúng loại đó, chia cho một chuỗi vẫn báo lỗi."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/you_do_1_divide.py", "code.highlight": "1-5,8-9", "code.lang": "python", "code.output": "2.0\nNone"}

## Scene 42 — Tự làm danh sách điểm

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Điểm nhập tay gồm bốn chuỗi: tám, chín phẩy năm viết bằng dấu phẩy, bảy, và một chuỗi rỗng. Đổi từng chuỗi bằng float, chuỗi sai thì bỏ qua. Còn lại những điểm nào, và bỏ mấy chuỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm danh sách điểm", "board.kicker": "TỰ LÀM", "board.items": [{"t": "\"8\", \"9,5\", \"7\", \"\"", "at": "bốn chuỗi", "icon": "data", "c": 1}, {"t": "float từng chuỗi", "at": "bằng float", "icon": "gear"}, {"t": "Bỏ mấy chuỗi?", "at": "bỏ mấy chuỗi", "icon": "question", "c": 6}]}
- beats: "bốn chuỗi" → "8", "9,5", "7", ""; "bằng float" → float từng chuỗi; "bỏ mấy chuỗi" → Bỏ mấy chuỗi?

## Scene 43 — Đáp án danh sách điểm

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn tám và bảy, bỏ hai chuỗi. float chỉ nhận dấu chấm thập phân, nên chín phẩy năm viết bằng dấu phẩy báo Value Error, chuỗi rỗng cũng vậy. Người Việt hay gõ dấu phẩy, nên chỗ này cần bắt lỗi."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/you_do_2_scores.py", "code.highlight": "1-9", "code.lang": "python", "code.output": "[8.0, 7.0]\n2"}

## Scene 44 — Tự làm hỏi tuổi

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài tiếp. Chương trình hỏi tuổi cho tới khi người dùng gõ được số nguyên. Gõ sai thì in Hãy nhập một số. Bạn đặt vòng lặp, try và break ở đâu? Phác ra giấy rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm hỏi tuổi", "board.kicker": "TỰ LÀM", "board.items": [{"t": "hỏi tới khi đúng", "at": "hỏi tuổi cho tới khi", "icon": "repeat"}, {"t": "sai: báo nhập số", "at": "Gõ sai thì in", "icon": "chat"}, {"t": "vòng, try, break ở đâu?", "at": "Bạn đặt vòng lặp", "icon": "question", "c": 6}]}
- beats: "hỏi tuổi cho tới khi" → hỏi tới khi đúng; "Gõ sai thì in" → sai: báo nhập số; "Bạn đặt vòng lặp" → vòng, try, break ở đâu?

## Scene 45 — Đáp án hỏi tuổi

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "while True bao ngoài, trong đó try đọc tuổi và đổi sang số. except Value Error báo người dùng nhập lại. break đặt ở else, nghĩa là chỉ thoát khi không có lỗi. Gõ abc rồi hai mươi thì kết thúc bằng bạn hai mươi tuổi."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/you_do_3_ask_age.py", "code.highlight": "1-8", "code.lang": "python", "code.output": "Hãy nhập một số\nBạn 20 tuổi"}

## Scene 46 — Tự làm tên đăng nhập

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Tên đăng nhập ngắn hơn ba ký tự hoặc có dấu cách thì báo lỗi riêng. Thử ba tên: an, lan anh viết cách, và lananh viết liền. Mỗi tên in ra câu gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm tên đăng nhập", "board.kicker": "TỰ LÀM", "board.items": [{"t": "\"an\"", "at": "ba tên: an", "icon": "person", "c": 1}, {"t": "\"lan anh\"", "at": "lan anh viết cách", "icon": "person", "c": 2}, {"t": "\"lananh\"", "at": "lananh viết liền", "icon": "person", "c": 3}, {"t": "In gì?", "at": "Mỗi tên in ra", "icon": "question", "c": 6}]}
- beats: "ba tên: an" → "an"; "lan anh viết cách" → "lan anh"; "lananh viết liền" → "lananh"; "Mỗi tên in ra" → In gì?

## Scene 47 — Đáp án tên đăng nhập

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "an thì quá ngắn, lan anh thì có dấu cách, lananh thì hợp lệ. Hàm chỉ raise InvalidUsernameError, còn vòng lặp quyết định in gì: except in lỗi, else in hợp lệ. Một tên lỗi riêng giúp chỗ gọi hiểu đúng chuyện."
- slots: {"code.file": "tracks/python/core/L1-junior/016-exceptions/code/you_do_4_username.py", "code.highlight": "5-9,12-18", "code.lang": "python", "code.output": "an: quá ngắn\nlan anh: có dấu cách\nlananh: hợp lệ"}

## Scene 48 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Nhánh nào chạy cả khi có lỗi lẫn không? Vì sao không viết except trống? Và báo dữ liệu sai thì dùng từ khoá nào? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Nhánh luôn chạy?", "at": "Nhánh nào chạy", "icon": "question", "c": 1}, {"t": "Vì sao không except: ?", "at": "except trống", "icon": "question", "c": 2}, {"t": "Báo sai bằng gì?", "at": "dùng từ khoá nào", "icon": "question", "c": 3}]}
- beats: "Nhánh nào chạy" → Nhánh luôn chạy?; "except trống" → Vì sao không except: ?; "dùng từ khoá nào" → Báo sai bằng gì?

## Scene 49 — Tóm lại

- type: summary
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. except bắt đúng loại nó ghi. else chạy khi không lỗi, finally luôn chạy. raise báo dữ liệu sai ngay tại chỗ phát hiện. Muốn phân biệt thì tạo lỗi riêng, và đừng viết except trống. Lỗi lạ thì cứ để nó hiện ra."
- slots: {"summary.points": ["except đúng loại, try ít dòng", "else: không lỗi; finally: luôn", "raise báo dữ liệu sai", "Đừng dùng except trống"]}

## Scene 50 — Bài tiếp

- type: cta
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Code của bạn đã đứng vững trước dữ liệu xấu. Nhưng file ngày một dài, chia ra nhiều file thì làm sao? Bài tiếp theo: module và thư viện chuẩn. Nhớ tự viết bài tên đăng nhập trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Module và thư viện chuẩn"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "Python bỏ luôn" |
| 9 | sfx__ui__error-buzz__v1 | "Type Error" |
| 15 | sfx__ui__ding-success__v1 | "đúng, hết, sai, hết" |
| 17 | sfx__ui__ding-success__v1 | "B trước" |
| 20 | sfx__ui__ding-success__v1 | "hãy raise ngay" |
| 22 | sfx__ui__error-buzz__v1 | "Type Error" |
| 33 | sfx__ui__ding-success__v1 | "hai loại trong ngoặc" |
| 35 | sfx__ui__ding-success__v1 | "Index Error" |
