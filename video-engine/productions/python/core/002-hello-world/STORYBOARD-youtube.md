---
format: youtube
lesson: tracks/python/core/L0-beginner/002-hello-world/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn viết tên mình ở ba chỗ trong chương trình. Đổi tên một cái, phải sửa đủ cả ba. Có cách nào chỉ sửa một chỗ không?"
- slots: {"hook.text": "Sửa một chỗ, đổi cả ba?"}

## Scene 2 — Hứa

- type: title
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn đặt được biến, gán lại được giá trị, in nhiều thứ trên một dòng, và tự sửa được lỗi hay gặp về tên. Không cần nhớ gì thêm ngoài chuyện chạy file ở bài trước."
- slots: {"title.kicker": "PYTHON #002", "title.title": "Biến và in ra màn hình", "title.sub": "đặt tên → dùng lại → sửa lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Viết lặp thì mệt

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử tưởng tượng bạn in tên Code Ladder ba lần bằng ba lệnh. Mỗi lệnh chép lại cả tên. Mai đổi tên, bạn phải lục từng dòng để sửa. Sót một chỗ là chương trình in sai. Chương trình càng dài, càng khó tìm cho đủ."
- slots: {"board.layout": "flow", "board.title": "Chép ba lần", "board.kicker": "VẤN ĐỀ", "board.items": [{"t": "Lệnh 1: chép tên", "at": "in tên", "icon": "file", "c": 1}, {"t": "Lệnh 2: chép lại", "at": "chép lại cả tên", "icon": "file", "c": 1}, {"t": "Sót một chỗ là sai", "at": "Sót một chỗ", "icon": "warning", "c": "err"}]}
- beats: "in tên" → Lệnh 1: chép tên; "chép lại cả tên" → Lệnh 2: chép lại; "Sót một chỗ" → Sót một chỗ là sai

## Scene 5 — Đặt tên một lần

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách gỡ: viết tên một lần, rồi đặt cho nó một cái nhãn. Một dòng duy nhất: name bằng, rồi Code Ladder trong dấu nháy. Từ đó, chỗ nào cần tên thì gọi name. Đổi tên chỉ sửa dòng đó."
- slots: {"board.layout": "flow", "board.title": "Một nhãn, dùng mãi", "board.kicker": "CÁCH GỠ", "board.items": [{"t": "name = ...", "s": "một dòng duy nhất", "at": "Một dòng duy nhất", "icon": "pencil", "c": 6}, {"t": "Dùng name", "s": "ở chỗ nào cũng được", "at": "gọi name", "icon": "repeat", "c": 6}, {"t": "Sửa một dòng", "s": "đổi cả ba chỗ", "at": "chỉ sửa dòng đó", "icon": "check", "c": "ok"}]}
- beats: "Một dòng duy nhất" → name = ...; "gọi name" → Dùng name; "chỉ sửa dòng đó" → Sửa một dòng
- sound: sfx__ui__ding-success__v1 @ "chỉ sửa dòng đó"

## Scene 6 — Biến là gì

- type: analogy
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cái nhãn đó tên là biến, tức là một cái tên trỏ tới một giá trị. Giá trị là món đồ: con số, hay đoạn chữ. Giống như nhãn dán lên hộp: nhìn nhãn là biết lấy hộp nào. Món đồ thì nằm trong máy, còn nhãn là thứ bạn gọi."
- slots: {"analogy.illustration": ["NEW: hai hộp dán nhãn name và age, mỗi hộp một món đồ (tự vẽ, CC0-1.0)"], "analogy.label": "Nhãn dán lên hộp", "analogy.kicker": "Giống như"}

## Scene 7 — Phép gán

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Việc dán nhãn gọi là phép gán, viết bằng dấu bằng. Ví dụ age bằng hai mươi, nghĩa là từ giờ tên age trỏ tới số hai mươi. Bạn không cần báo trước đó là số hay chữ. Lần gán đầu tiên cũng là lúc biến ra đời."
- slots: {"board.layout": "rows", "board.title": "Phép gán dùng dấu =", "board.kicker": "PHÉP GÁN", "board.items": [{"t": "age = 20", "at": "age bằng hai mươi", "icon": "pencil", "c": 6}, {"t": "Tên bên trái", "at": "tên age trỏ", "icon": "eye", "c": 6}, {"t": "Giá trị bên phải", "at": "số hai mươi", "icon": "data", "c": 1}]}
- beats: "age bằng hai mươi" → age = 20; "tên age trỏ" → Tên bên trái; "số hai mươi" → Giá trị bên phải

## Scene 8 — Nhãn chuyển chỗ

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một nhãn cũng không bị buộc mãi vào một món. Gán x bằng năm, rồi gán x bằng chữ năm trong dấu nháy, máy vẫn chịu. Cái nhãn x chỉ đơn giản chuyển sang món mới. Con số lúc nãy bị quên, như mọi lần gán lại."
- slots: {"board.layout": "rows", "board.title": "Một nhãn, đổi món được", "board.kicker": "LINH HOẠT", "board.items": [{"t": "x trỏ tới số 5", "at": "Gán x bằng năm", "icon": "data", "c": 1}, {"t": "x trỏ tới chữ \"năm\"", "at": "chữ năm trong", "icon": "chat", "c": 1}, {"t": "Nhãn x chuyển chỗ", "at": "chuyển sang món mới", "icon": "pencil", "c": 6}]}
- beats: "Gán x bằng năm" → x trỏ tới số 5; "chữ năm trong" → x trỏ tới chữ "năm"; "chuyển sang món mới" → Nhãn x chuyển chỗ

## Scene 9 — Đọc lại giá trị

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn xem lại, bạn in biến ra. Viết print, trong ngoặc là age, không có dấu nháy. Máy tìm nhãn age, lấy món đồ ra, và in số hai mươi. Có dấu nháy thì nó in nguyên chữ age. Đây là chỗ hay gõ nhầm."
- slots: {"board.layout": "chat", "board.title": "In biến, không nháy", "board.kicker": "LẤY RA DÙNG", "board.items": [{"t": "print(age)", "at": "print, trong ngoặc", "who": "you"}, {"t": "20", "at": "in số hai mươi", "who": "ai", "mark": "ok"}, {"t": "Có nháy: in ra chữ age", "at": "in nguyên chữ age", "who": "ai", "mark": "err"}]}
- beats: "print, trong ngoặc" → print(age); "in số hai mươi" → 20; "in nguyên chữ age" → Có nháy: in ra chữ age

## Scene 10 — Đoán: nháy hay không

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử ngay. Bạn đã gán name là Code Ladder. Bây giờ lệnh in có chữ name nằm trong dấu nháy. Màn hình hiện chữ Code Ladder, hay hiện chữ name? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Màn hình hiện gì?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "print(\"name\")", "at": "lệnh in", "icon": "search", "c": 6}, {"t": "Code Ladder?", "at": "chữ Code Ladder", "icon": "question", "c": 1}, {"t": "Hay chữ name?", "at": "hiện chữ name", "icon": "question", "c": 6}]}
- beats: "lệnh in" → print("name"); "chữ Code Ladder" → Code Ladder?; "hiện chữ name" → Hay chữ name?

## Scene 11 — Đáp án nháy

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án: hiện chữ name. Thứ nằm trong dấu nháy là chuỗi, máy in y nguyên, không đi tìm nhãn. Muốn thấy món đồ, bạn bỏ dấu nháy đi. Nhớ cặp này: có nháy là chữ, không nháy là tên."
- slots: {"board.layout": "flow", "board.title": "Nháy là chữ thường", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "In ra: name", "s": "vì có nháy", "at": "hiện chữ name", "icon": "cross", "c": "warn"}, {"t": "Trong nháy: chuỗi", "s": "in y nguyên", "at": "là chuỗi", "icon": "chat"}, {"t": "Bỏ nháy: ra món đồ", "s": "máy tìm nhãn", "at": "bỏ dấu nháy", "icon": "check", "c": "ok"}]}
- beats: "hiện chữ name" → In ra: name; "là chuỗi" → Trong nháy: chuỗi; "bỏ dấu nháy" → Bỏ nháy: ra món đồ

## Scene 12 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai dấu nháy mà khác hẳn!"
- slots: {"react.pose": "surprised", "react.caption": "Hai dấu *nháy*, khác hẳn!"}

## Scene 13 — Không phải dấu bằng

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dấu bằng này không phải dấu bằng trong toán. Trong toán nó khẳng định hai bên như nhau. Ở đây nó ra lệnh: tính bên phải, rồi đặt kết quả vào tên bên trái. Đọc là gán, đừng đọc là bằng."
- slots: {"board.layout": "versus", "board.title": "Hai kiểu dấu bằng", "board.kicker": "DỄ NHẦM", "board.items": [{"t": "Toán", "at": "Trong toán", "icon": "scale", "c": 5, "l": ["Khẳng định", "hai bên như nhau"]}, {"t": "Python", "at": "Ở đây", "icon": "pencil", "c": 1, "l": ["Mệnh lệnh", "phải trước, trái sau"]}]}
- beats: "Trong toán" → Toán; "Ở đây" → Python

## Scene 14 — age cộng một

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nhờ vậy, dòng age bằng age cộng một chạy được. Máy đọc age đang là hai mươi, cộng một thành hai mươi mốt, rồi dán nhãn age sang số mới. Số hai mươi bị quên. Vế phải xong rồi mới tới vế trái."
- slots: {"board.layout": "flow", "board.title": "Vì sao chạy được?", "board.kicker": "TỪNG BƯỚC", "board.items": [{"t": "age = age + 1", "at": "dòng age bằng age cộng một", "icon": "pencil", "c": 6}, {"t": "Đọc ra 20", "at": "đang là hai mươi", "icon": "eye", "c": 1}, {"t": "Cộng thành 21", "at": "thành hai mươi mốt", "icon": "data", "c": 1}, {"t": "Nhãn sang số mới", "at": "dán nhãn age sang", "icon": "repeat", "c": 6}]}
- beats: "dòng age bằng age cộng một" → age = age + 1; "đang là hai mươi" → Đọc ra 20; "thành hai mươi mốt" → Cộng thành 21; "dán nhãn age sang" → Nhãn sang số mới

## Scene 15 — Ghi đè

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gán lại gọi là ghi đè. Giá trị cũ bị quên, giá trị mới thay vào, và máy không hỏi lại. Nếu bạn bỏ dòng gán lại, in age ra vẫn thấy hai mươi. Đó là khác nhau giữa trước và sau một dòng."
- slots: {"board.layout": "versus", "board.title": "Gán lại là ghi đè", "board.kicker": "BẤT NGỜ", "board.items": [{"t": "Có dòng gán lại", "at": "ghi đè", "icon": "repeat", "c": "warn", "l": ["In ra 21", "20 đã bị quên"]}, {"t": "Bỏ dòng gán lại", "at": "bỏ dòng gán lại", "icon": "eye", "c": 1, "l": ["In ra 20", "nhãn giữ nguyên"]}]}
- beats: "ghi đè" → Có dòng gán lại; "bỏ dòng gán lại" → Bỏ dòng gán lại

## Scene 16 — Đoán điểm số

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn đoán. Gán score bằng năm. Dòng sau, gán score bằng chính nó nhân hai. Dòng nữa, gán score bằng chính nó trừ ba. Cuối cùng in score. Số mấy? Bấm dừng và nhẩm."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Màn hình in số mấy?", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "score = 5", "at": "bằng năm", "icon": "pencil", "c": 6}, {"t": "Nhân hai", "at": "nhân hai", "icon": "data", "c": 1}, {"t": "Trừ ba", "at": "trừ ba", "icon": "data", "c": 1}, {"t": "In ra số mấy?", "at": "Số mấy", "icon": "question", "c": 6}]}
- beats: "bằng năm" → score = 5; "nhân hai" → Nhân hai; "trừ ba" → Trừ ba; "Số mấy" → In ra số mấy?

## Scene 17 — Đáp án điểm số

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án là bảy. Năm nhân hai thành mười, score đổi thành mười. Mười trừ ba còn bảy. Ai trả lời mười là quên mất bước trừ ở cuối. Mỗi dòng dùng giá trị mới nhất. Cứ lần từng dòng là ra."
- slots: {"board.layout": "flow", "board.title": "Đi từng dòng một", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "5", "s": "lúc đầu", "at": "Năm nhân hai", "icon": "data", "c": 1}, {"t": "10", "s": "sau khi nhân", "at": "đổi thành mười", "icon": "data", "c": 1}, {"t": "7", "s": "kết quả in ra", "at": "còn bảy", "icon": "check", "c": "ok"}]}
- beats: "Năm nhân hai" → 5; "đổi thành mười" → 10; "còn bảy" → 7
- sound: sfx__ui__ding-success__v1 @ "còn bảy"

## Scene 18 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Quên một bước là lệch ngay!"
- slots: {"react.pose": "oops", "react.caption": "Quên một *bước* là lệch!"}

## Scene 19 — Ba luật đặt tên

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đặt tên biến có ba luật. Một: chỉ dùng chữ cái, chữ số, và dấu gạch dưới. Hai: không được bắt đầu bằng số. Ba: không trùng từ khoá, tức là những chữ Python đã giữ riêng, như class hay for. Gạch ngang và dấu cách đều không được."
- slots: {"board.layout": "rows", "board.title": "Ba luật đặt tên", "board.kicker": "LUẬT", "board.items": [{"t": "Chữ, số, gạch dưới", "at": "chữ cái, chữ số", "icon": "check", "c": "ok"}, {"t": "Không bắt đầu bằng số", "at": "bắt đầu bằng số", "icon": "cross", "c": "err"}, {"t": "Không trùng từ khoá", "at": "trùng từ khoá", "icon": "cross", "c": "err"}]}
- beats: "chữ cái, chữ số" → Chữ, số, gạch dưới; "bắt đầu bằng số" → Không bắt đầu bằng số; "trùng từ khoá" → Không trùng từ khoá

## Scene 20 — Hoa và thường

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn một điều dễ vấp. Python phân biệt chữ hoa với chữ thường. Name viết hoa chữ đầu, name viết thường, và NAME viết hoa hết là ba biến khác nhau. Mỗi cái một món đồ riêng. Vì vậy nên chọn một kiểu viết rồi giữ nguyên."
- slots: {"board.layout": "cards", "board.title": "Ba tên, ba biến", "board.kicker": "PHÂN BIỆT", "board.items": [{"t": "Name", "s": "hoa chữ đầu", "at": "Name viết hoa", "icon": "pencil", "c": 6}, {"t": "name", "s": "thường hết", "at": "name viết thường", "icon": "pencil", "c": 6}, {"t": "NAME", "s": "hoa hết", "at": "NAME viết hoa hết", "icon": "pencil", "c": 6}]}
- beats: "Name viết hoa" → Name; "name viết thường" → name; "NAME viết hoa hết" → NAME

## Scene 21 — Đặt tên cho dễ đọc

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hợp lệ chưa đủ, còn phải dễ hiểu. Đặt x thì tuần sau bạn cũng quên nó chứa gì. Đặt price thì đọc là biết giá. Tên nhiều chữ thì viết thường, nối bằng gạch dưới, như total price. Đó cũng là quy ước mà người viết Python hay theo."
- slots: {"board.layout": "versus", "board.title": "Tên rõ, tìm nhanh", "board.kicker": "THÓI QUEN", "board.items": [{"t": "x", "at": "Đặt x", "icon": "question", "c": "warn", "l": ["Không biết chứa gì"]}, {"t": "total_price", "at": "Đặt price", "icon": "check", "c": "ok", "l": ["price: đọc là hiểu", "nối bằng gạch dưới"]}]}
- beats: "Đặt x" → x; "Đặt price" → total_price

## Scene 22 — Tên nào hợp lệ

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chọn thử. Ba tên sau, tên nào dùng được? Tên thứ nhất: total gạch dưới price. Tên thứ hai: total gạch ngang price. Tên thứ ba: hai price, bắt đầu bằng số hai. Bấm dừng và chọn."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Tên nào dùng được?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "total_price", "at": "Tên thứ nhất", "icon": "question", "c": 6}, {"t": "total-price", "at": "Tên thứ hai", "icon": "question", "c": 6}, {"t": "2price", "at": "Tên thứ ba", "icon": "question", "c": 6}]}
- beats: "Tên thứ nhất" → total_price; "Tên thứ hai" → total-price; "Tên thứ ba" → 2price

## Scene 23 — Đáp án tên

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ tên thứ nhất hợp lệ. Gạch ngang không nằm trong danh sách được phép. Còn tên thứ ba mở đầu bằng số, nên phạm luật thứ hai. Đổi gạch ngang thành gạch dưới là xong. Luật số một và luật số hai lo hết chỗ này."
- slots: {"board.layout": "rows", "board.title": "Một tên được, hai tên hỏng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "total_price: được", "at": "tên thứ nhất hợp lệ", "icon": "check", "c": "ok"}, {"t": "total-price: không", "at": "Gạch ngang", "icon": "cross", "c": "err"}, {"t": "2price: không", "at": "tên thứ ba mở đầu", "icon": "cross", "c": "err"}]}
- beats: "tên thứ nhất hợp lệ" → total_price: được; "Gạch ngang" → total-price: không; "tên thứ ba mở đầu" → 2price: không

## Scene 24 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một gạch ngang đủ làm hỏng tên!"
- slots: {"react.pose": "oops", "react.caption": "Một *gạch ngang* là hỏng!"}

## Scene 25 — In nhiều thứ

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới chuyện in. Một lệnh print nhận được nhiều thứ, cách nhau bằng dấu phẩy. Nó in tất cả trên một dòng, tự chèn một dấu cách vào giữa, rồi xuống dòng. Bạn không cần viết nhiều lệnh cho một dòng."
- slots: {"board.layout": "flow", "board.title": "print nhận nhiều thứ", "board.kicker": "IN RA", "board.items": [{"t": "Nhiều giá trị", "s": "cách nhau dấu phẩy", "at": "nhiều thứ", "icon": "data"}, {"t": "Một dòng", "s": "tự chèn dấu cách", "at": "trên một dòng", "icon": "file"}, {"t": "Xuống dòng", "s": "khi in xong", "at": "rồi xuống dòng", "icon": "check"}]}
- beats: "nhiều thứ" → Nhiều giá trị; "trên một dòng" → Một dòng; "rồi xuống dòng" → Xuống dòng

## Scene 26 — Ghép chữ và biến

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ví dụ: in chữ Tên hai chấm, rồi tới biến name. Màn hình hiện Tên hai chấm Code Ladder, có sẵn dấu cách ở giữa. Bạn không phải tự gõ dấu cách vào trong chuỗi. Đổi name thành tên khác, dòng in tự đổi theo."
- slots: {"board.layout": "chat", "board.title": "Chữ và biến chung dòng", "board.kicker": "LÀM THỬ", "board.items": [{"t": "print(\"Tên:\", name)", "at": "in chữ Tên", "who": "you"}, {"t": "Tên: Code Ladder", "at": "Màn hình hiện", "who": "ai", "mark": "ok"}]}
- beats: "in chữ Tên" → print("Tên:", name); "Màn hình hiện" → Tên: Code Ladder

## Scene 27 — Đổi dấu ngăn

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn thay dấu cách bằng ký tự khác, thêm sep. Ví dụ in A và B với sep là dấu gạch ngang, ra A gạch B. Không thêm gì thì giữa chúng là dấu cách. Sep viết trong ngoặc, ngay sau các giá trị cần in."
- slots: {"board.layout": "versus", "board.title": "sep: thứ nằm giữa", "board.kicker": "TUỲ CHỈNH", "board.items": [{"t": "Mặc định", "at": "Muốn thay", "icon": "file", "c": 1, "l": ["Giữa là dấu cách", "A B"]}, {"t": "sep=\"-\"", "at": "thêm sep", "icon": "pencil", "c": 2, "l": ["Giữa là gạch ngang", "A-B"]}]}
- beats: "Muốn thay" → Mặc định; "thêm sep" → sep="-"

## Scene 28 — Đổi cuối dòng

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn end là thứ in ra sau cùng. Bình thường nó là xuống dòng. Đặt end thành một dấu cách, thì lệnh print kế tiếp viết nối ngay trên dòng đó, không nhảy xuống. Dùng khi muốn ghép nhiều lần in vào chung một dòng."
- slots: {"board.layout": "flow", "board.title": "end: thứ ở cuối", "board.kicker": "TUỲ CHỈNH", "board.items": [{"t": "end: in sau cùng", "at": "Còn end", "icon": "target"}, {"t": "Thường: xuống dòng", "at": "Bình thường", "icon": "repeat"}, {"t": "end=\" \": viết nối", "at": "lệnh print kế tiếp", "icon": "check", "c": "ok"}]}
- beats: "Còn end" → end: in sau cùng; "Bình thường" → Thường: xuống dòng; "lệnh print kế tiếp" → end=" ": viết nối

## Scene 29 — Đoán dòng in

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán thử. Lệnh thứ nhất in chữ A, có end là chuỗi rỗng, tức là không thêm gì ở cuối. Lệnh thứ hai in chữ B. Màn hình hiện một dòng hay hai dòng? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Mấy dòng hiện ra?", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Lệnh 1: in A, end rỗng", "at": "Lệnh thứ nhất", "icon": "file", "c": 1}, {"t": "Lệnh 2: in B", "at": "Lệnh thứ hai", "icon": "file", "c": 2}, {"t": "Một dòng hay hai?", "at": "một dòng hay hai", "icon": "question", "c": 6}]}
- beats: "Lệnh thứ nhất" → Lệnh 1: in A, end rỗng; "Lệnh thứ hai" → Lệnh 2: in B; "một dòng hay hai" → Một dòng hay hai?

## Scene 30 — Đáp án dòng in

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dòng, hiện chữ A và B dính liền nhau. Lệnh đầu không xuống dòng, nên lệnh sau viết tiếp ngay chỗ đó. Và vì end rỗng, giữa hai chữ cũng không có dấu cách. Muốn hai dòng thì bỏ end đi là được."
- slots: {"board.layout": "big", "board.title": "Một dòng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "AB", "s": "một dòng, không dấu cách", "at": "dính liền nhau", "c": "ok"}]}
- beats: "dính liền nhau" → AB
- sound: sfx__ui__ding-success__v1 @ "Một dòng"

## Scene 31 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chữ sau dính luôn chữ trước!"
- slots: {"react.pose": "cheer", "react.caption": "Chữ sau *dính* chữ trước!"}

## Scene 32 — Tự in dấu nối

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn viết. Chỉ dùng một lệnh print, sao cho màn hình hiện A gạch B gạch C. Bạn đưa vào mấy chuỗi, và thêm gì ở cuối ngoặc? Bấm dừng, gõ thử rồi xem tiếp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "In ra A-B-C", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Màn hình: A-B-C", "at": "A gạch B gạch C", "icon": "eye", "c": 1}, {"t": "Đưa vào mấy chuỗi?", "at": "mấy chuỗi", "icon": "question", "c": 6}, {"t": "Thêm gì cuối ngoặc?", "at": "thêm gì ở cuối", "icon": "pencil", "c": 2}]}
- beats: "A gạch B gạch C" → Màn hình: A-B-C; "mấy chuỗi" → Đưa vào mấy chuỗi?; "thêm gì ở cuối" → Thêm gì cuối ngoặc?

## Scene 33 — Đáp án dấu nối

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba chuỗi A, B và C, cách nhau bằng dấu phẩy, rồi thêm sep bằng dấu gạch ngang trong nháy. Sep chen vào giữa từng cặp, không thêm ở đầu hay ở cuối. Không thêm sep thì ba chữ cách nhau bằng dấu cách."
- slots: {"board.layout": "flow", "board.title": "Ba chuỗi và một sep", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Ba chuỗi", "at": "Ba chuỗi A", "icon": "data", "c": 1}, {"t": "sep=\"-\"", "at": "thêm sep bằng", "icon": "pencil", "c": 2}, {"t": "A-B-C", "s": "chỉ ở giữa", "at": "chen vào giữa", "icon": "check", "c": "ok"}]}
- beats: "Ba chuỗi A" → Ba chuỗi; "thêm sep bằng" → sep="-"; "chen vào giữa" → A-B-C
- sound: sfx__ui__ding-success__v1 @ "chen vào giữa"

## Scene 34 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một sep mà chen được hai chỗ!"
- slots: {"react.pose": "point", "react.caption": "Một *sep*, chen hai chỗ!"}

## Scene 35 — Chương trình đầu có biến

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghép lại thành một chương trình nhỏ. Đặt ba biến: tên, tuổi, thành phố. In từng cái kèm nhãn chữ. Rồi cộng tuổi thêm một, và in ra tuổi của sang năm. Với tuổi hai mươi, máy in hai mươi mốt. Bỏ dòng cộng tuổi đi thì số in ra vẫn là hai mươi."
- slots: {"board.layout": "rows", "board.title": "Một chương trình nhỏ", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "Ba biến", "at": "Đặt ba biến", "icon": "data", "c": 6}, {"t": "In kèm nhãn chữ", "at": "In từng cái", "icon": "file", "c": 1}, {"t": "Cộng tuổi thêm một", "at": "cộng tuổi", "icon": "repeat", "c": 1}, {"t": "Sang năm: 21", "at": "máy in hai mươi mốt", "icon": "check", "c": "ok"}]}
- beats: "Đặt ba biến" → Ba biến; "In từng cái" → In kèm nhãn chữ; "cộng tuổi" → Cộng tuổi thêm một; "máy in hai mươi mốt" → Sang năm: 21

## Scene 36 — Đổi chỗ hai món

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài khó hơn chút. Nhãn left đang trỏ tới chữ trái, nhãn right trỏ tới chữ phải. Bạn muốn đổi chỗ. Cách vội vàng là gán left bằng right, rồi gán right bằng left. Nghe hợp lý, nhưng hãy xem chuyện gì xảy ra."
- slots: {"board.layout": "flow", "board.title": "Đổi chỗ kiểu vội", "board.kicker": "BÀI KHÓ HƠN", "board.items": [{"t": "left: trái", "at": "Nhãn left", "icon": "pencil", "c": 6}, {"t": "right: phải", "at": "nhãn right", "icon": "pencil", "c": 6}, {"t": "Gán qua, gán lại", "at": "Cách vội vàng", "icon": "repeat", "c": "warn"}]}
- beats: "Nhãn left" → left: trái; "nhãn right" → right: phải; "Cách vội vàng" → Gán qua, gán lại

## Scene 37 — Đoán sau khi đổi

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trước khi xem đáp án, hãy đoán. Sau hai dòng gán vội đó, left đang là chữ gì, và right đang là chữ gì? Có đổi chỗ thật không? Bấm dừng, lần theo từng dòng một."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đổi được không?", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "left là gì?", "at": "left đang là", "icon": "question", "c": 6}, {"t": "right là gì?", "at": "right đang là", "icon": "question", "c": 6}, {"t": "Có đổi chỗ không?", "at": "Có đổi chỗ", "icon": "question", "c": 6}]}
- beats: "left đang là" → left là gì?; "right đang là" → right là gì?; "Có đổi chỗ" → Có đổi chỗ không?

## Scene 38 — Đáp án đổi chỗ

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không đổi được. Cả hai đều thành chữ phải. Dòng đầu chép chữ phải sang left, chữ trái bị quên. Dòng sau lấy chính chữ vừa chép đó đưa về right. Chữ trái không còn nhãn nào giữ nữa. Vì vậy cả hai nhãn cùng nói một chữ."
- slots: {"board.layout": "flow", "board.title": "Mất một món", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "left: phải", "at": "Dòng đầu", "icon": "pencil", "c": 6}, {"t": "Chữ trái bị quên", "at": "chữ trái bị quên", "icon": "trash", "c": "err"}, {"t": "right: phải", "at": "Dòng sau", "icon": "pencil", "c": 6}]}
- beats: "Dòng đầu" → left: phải; "chữ trái bị quên" → Chữ trái bị quên; "Dòng sau" → right: phải
- sound: sfx__ui__error-buzz__v1 @ "chữ trái bị quên"

## Scene 39 — Thêm nhãn tạm

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách sửa là mượn thêm một nhãn tạm, tên temp. Trước hết cho temp giữ món của left. Sau đó left lấy món của right. Cuối cùng right lấy món temp đang giữ. Thử bỏ dòng temp đi là thấy sai ngay."
- slots: {"board.layout": "flow", "board.title": "Ba bước đổi chỗ", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "temp giữ món cũ", "at": "cho temp giữ", "icon": "shield", "c": 6}, {"t": "left lấy của right", "at": "left lấy món", "icon": "repeat", "c": 1}, {"t": "right lấy của temp", "at": "right lấy món", "icon": "check", "c": "ok"}]}
- beats: "cho temp giữ" → temp giữ món cũ; "left lấy món" → left lấy của right; "right lấy món" → right lấy của temp

## Scene 40 — Lần theo nhãn tạm

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lần lại cho chắc. Lúc đầu left là trái, right là phải. Sau dòng một, temp giữ chữ trái. Sau dòng hai, left thành chữ phải. Sau dòng ba, right nhận chữ trái từ temp. Vậy là đổi xong. Lần từng dòng như vậy là cách kiểm chắc nhất."
- slots: {"board.layout": "rows", "board.title": "Đổi chỗ thành công", "board.kicker": "KIỂM LẠI", "board.items": [{"t": "temp: trái", "at": "temp giữ chữ trái", "icon": "shield", "c": 6}, {"t": "left: phải", "at": "left thành chữ phải", "icon": "check", "c": "ok"}, {"t": "right: trái", "at": "right nhận chữ trái", "icon": "check", "c": "ok"}]}
- beats: "temp giữ chữ trái" → temp: trái; "left thành chữ phải" → left: phải; "right nhận chữ trái" → right: trái

## Scene 41 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cái nhãn tạm cứu cả bài!"
- slots: {"react.pose": "happy", "react.caption": "Nhãn *tạm* cứu cả bài!"}

## Scene 42 — Lỗi: chưa gán

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới lỗi hay gặp. Bạn in biến city, mà trước đó chưa có dòng nào gán cho nó. Máy báo Name Error, nghĩa là tên này chưa được định nghĩa. Gán city trước rồi hãy in. Xoá mất dòng gán cũng ra đúng lỗi này."
- slots: {"board.layout": "chat", "board.title": "Dùng trước khi gán", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "print(city)", "at": "in biến city", "who": "you", "mark": "err"}, {"t": "NameError: name 'city' is not defined", "at": "Name Error", "who": "ai", "mark": "err"}, {"t": "Gán city trước, rồi in", "at": "Gán city trước", "who": "you", "mark": "ok"}]}
- beats: "in biến city" → print(city); "Name Error" → NameError: name 'city' is not defined; "Gán city trước" → Gán city trước, rồi in
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 43 — Lỗi: tên mở đầu bằng số

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi thứ hai: đặt tên bắt đầu bằng số, như hai en đê gạch dưới name. Máy báo Syntax Error ngay khi soát file, chưa chạy dòng nào. Đổi thành second gạch dưới name là được. Nhớ sửa cả dòng in, không chỉ dòng gán."
- slots: {"board.layout": "chat", "board.title": "Tên mở đầu bằng số", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "2nd_name = \"Code Ladder\"", "at": "bắt đầu bằng số", "who": "you", "mark": "err"}, {"t": "SyntaxError: invalid decimal literal", "at": "Syntax Error", "who": "ai", "mark": "err"}, {"t": "Đổi thành second_name", "at": "Đổi thành second", "who": "you", "mark": "ok"}]}
- beats: "bắt đầu bằng số" → 2nd_name = "Code Ladder"; "Syntax Error" → SyntaxError: invalid decimal literal; "Đổi thành second" → Đổi thành second_name

## Scene 44 — Tìm lỗi một dòng

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn thử bắt lỗi. Một bạn muốn lưu tên lớp, nên đặt biến tên class rồi gán chuỗi sáu A. Máy không chịu. Lỗi gì, và nên đổi tên thành gì? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Dòng này sai ở đâu?", "board.kicker": "TÌM LỖI", "board.items": [{"t": "class = \"6A\"", "at": "biến tên class", "icon": "search", "c": 6}, {"t": "Lỗi gì?", "at": "Lỗi gì", "icon": "question", "c": 1}, {"t": "Đổi tên thành gì?", "at": "đổi tên thành", "icon": "pencil", "c": 2}]}
- beats: "biến tên class" → class = "6A"; "Lỗi gì" → Lỗi gì?; "đổi tên thành" → Đổi tên thành gì?

## Scene 45 — Đáp án class

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Syntax Error, cú pháp không hợp lệ, vì class là từ khoá Python đã giữ riêng. Đổi thành class gạch dưới name, hoặc grade, là chạy. Muốn lưu tên lớp thì tên nào rõ nghĩa đều được. Lỗi này cũng bị bắt trước khi chạy."
- slots: {"board.layout": "flow", "board.title": "Từ khoá thì tránh ra", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "SyntaxError", "at": "Syntax Error", "icon": "warning", "c": "err"}, {"t": "class là từ khoá", "at": "là từ khoá", "icon": "lock", "c": "warn"}, {"t": "class_name", "at": "Đổi thành class", "icon": "check", "c": "ok"}]}
- beats: "Syntax Error" → SyntaxError; "là từ khoá" → class là từ khoá; "Đổi thành class" → class_name
- sound: sfx__ui__ding-success__v1 @ "là chạy"

## Scene 46 — Tìm lỗi thứ tự

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm một câu. Chương trình có hai dòng: dòng đầu in số lượng từ biến quantity, dòng sau mới gán quantity bằng bốn. Chạy thì sao? Bấm dừng và đoán trước."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Hai dòng, chạy được không?", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Dòng 1: in quantity", "at": "dòng đầu in", "icon": "file", "c": 1}, {"t": "Dòng 2: gán bằng 4", "at": "dòng sau mới gán", "icon": "file", "c": 2}, {"t": "Chạy thì sao?", "at": "Chạy thì sao", "icon": "question", "c": 6}]}
- beats: "dòng đầu in" → Dòng 1: in quantity; "dòng sau mới gán" → Dòng 2: gán bằng 4; "Chạy thì sao" → Chạy thì sao?

## Scene 47 — Đáp án thứ tự

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Name Error ở dòng đầu. Python chạy từ trên xuống, tới lệnh in thì nhãn quantity chưa được dán. Đưa dòng gán lên trên là chạy được. Máy không nhìn trước xuống dòng dưới đâu. Thứ tự các dòng quyết định mọi thứ."
- slots: {"board.layout": "flow", "board.title": "Gán trước, dùng sau", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "NameError ở dòng 1", "at": "Name Error", "icon": "warning", "c": "err"}, {"t": "Chưa dán nhãn", "at": "chưa được dán", "icon": "clock", "c": "warn"}, {"t": "Gán trước, in sau", "at": "lên trên", "icon": "check", "c": "ok"}]}
- beats: "Name Error" → NameError ở dòng 1; "chưa được dán" → Chưa dán nhãn; "lên trên" → Gán trước, in sau

## Scene 48 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đúng biến mà sai chỗ đứng!"
- slots: {"react.pose": "shrug", "react.caption": "Đúng tên mà *sai chỗ*!"}

## Scene 49 — Lỗi: sai hoa thường

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi thứ ba rất dễ lọt mắt. Bạn gán cho Name viết hoa, rồi in name viết thường. Máy báo Name Error, vì đó là hai biến khác nhau. Sửa: dùng đúng một cách viết ở cả hai chỗ. Mắt người dễ bỏ qua, còn máy thì không."
- slots: {"board.layout": "chat", "board.title": "Sai một chữ hoa", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "Gán Name, in name", "at": "gán cho Name", "who": "you", "mark": "err"}, {"t": "NameError: name 'name' is not defined", "at": "Name Error", "who": "ai", "mark": "err"}, {"t": "Dùng một cách viết", "at": "đúng một cách viết", "who": "you", "mark": "ok"}]}
- beats: "gán cho Name" → Gán Name, in name; "Name Error" → NameError: name 'name' is not defined; "đúng một cách viết" → Dùng một cách viết

## Scene 50 — Gặp lỗi thì xem gì

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gặp Name Error, bạn làm ba việc. Nhìn số dòng máy chỉ. Kiểm biến đó đã được gán trước dòng ấy chưa. Rồi soi từng chữ, cả chữ hoa lẫn chữ thường. Phần lớn lỗi tên lộ ra ở một trong ba chỗ này."
- slots: {"board.layout": "flow", "board.title": "Ba việc khi thấy lỗi", "board.kicker": "KỸ NĂNG", "board.items": [{"t": "Xem số dòng", "at": "Nhìn số dòng", "icon": "target"}, {"t": "Đã gán chưa?", "at": "đã được gán", "icon": "question"}, {"t": "Đúng từng chữ?", "at": "soi từng chữ", "icon": "search"}]}
- beats: "Nhìn số dòng" → Xem số dòng; "đã được gán" → Đã gán chưa?; "soi từng chữ" → Đúng từng chữ?

## Scene 51 — Tự làm ở nhà

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cho bạn. Tạo hai biến cho một con thú cưng: tên là Miu, tuổi là hai. In ra hai dòng, mỗi dòng có nhãn chữ đứng trước. Xong thì đổi tuổi và chạy lại, chỉ sửa đúng một chỗ."
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Thú cưng của bạn", "board.kicker": "TỰ LÀM", "board.items": [{"t": "pet_name: Miu", "at": "tên là Miu", "icon": "heart", "c": 6}, {"t": "pet_age: 2", "at": "tuổi là hai", "icon": "data", "c": 6}, {"t": "In hai dòng có nhãn", "at": "In ra hai dòng", "icon": "file", "c": 1}, {"t": "Đổi tuổi, sửa một chỗ", "at": "đổi tuổi", "icon": "repeat", "c": "ok"}]}
- beats: "tên là Miu" → pet_name: Miu; "tuổi là hai" → pet_age: 2; "In ra hai dòng" → In hai dòng có nhãn; "đổi tuổi" → Đổi tuổi, sửa một chỗ

## Scene 52 — Giá và số lượng

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Làm chung thêm một bài. Cửa hàng cần hiện hai dòng: giá là mười lăm nghìn đồng, và số lượng là bốn. Bạn đặt hai biến tên gì, và viết hai lệnh print ra sao? Bấm dừng, viết thử đã."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Hai biến, hai dòng", "board.kicker": "LÀM CHUNG", "board.items": [{"t": "Giá: 15000 đồng", "at": "giá là mười lăm nghìn", "icon": "money", "c": 1}, {"t": "Số lượng: 4", "at": "số lượng là bốn", "icon": "data", "c": 1}, {"t": "Tên biến là gì?", "at": "hai biến tên gì", "icon": "question", "c": 6}]}
- beats: "giá là mười lăm nghìn" → Giá: 15000 đồng; "số lượng là bốn" → Số lượng: 4; "hai biến tên gì" → Tên biến là gì?

## Scene 53 — Đáp án giá và số

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đặt price bằng mười lăm nghìn, và quantity bằng bốn. Lệnh đầu in chữ Giá, rồi price, rồi chữ đồng, ba thứ cách nhau dấu phẩy. Lệnh sau in chữ Số lượng kèm quantity. Đổi giá thì chỉ sửa đúng dòng gán price, khỏi đụng dòng in."
- slots: {"board.layout": "flow", "board.title": "Tên nói rõ món đồ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "price, quantity", "s": "tên đọc là hiểu", "at": "Đặt price", "icon": "pencil", "c": 6}, {"t": "In giá, ba thứ", "s": "chữ, biến, chữ", "at": "Lệnh đầu in", "icon": "file", "c": 1}, {"t": "In số lượng", "s": "chữ và biến", "at": "Lệnh sau in", "icon": "file", "c": 1}]}
- beats: "Đặt price" → price, quantity; "Lệnh đầu in" → In giá, ba thứ; "Lệnh sau in" → In số lượng
- sound: sfx__ui__ding-success__v1 @ "Đặt price"

## Scene 54 — Ôn nhanh

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Dấu bằng trong Python nghĩa là gì? Ba luật đặt tên là gì? Và Name Error thường do đâu? Nói thành tiếng, rồi nghe phần tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Bạn còn nhớ không?", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Dấu = làm gì?", "at": "Dấu bằng trong", "icon": "question", "c": 1}, {"t": "Ba luật đặt tên?", "at": "Ba luật đặt tên", "icon": "question", "c": 2}, {"t": "NameError do đâu?", "at": "Name Error thường", "icon": "question", "c": 3}]}
- beats: "Dấu bằng trong" → Dấu = làm gì?; "Ba luật đặt tên" → Ba luật đặt tên?; "Name Error thường" → NameError do đâu?

## Scene 55 — Tóm lại

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Biến là nhãn dán lên giá trị. Dấu bằng là đặt vào, gán lại là ghi đè. Tên không mở đầu bằng số, không trùng từ khoá, và phân biệt hoa thường. print in nhiều thứ, có sep và end."
- slots: {"board.layout": "rows", "board.title": "Mang về bốn ý", "board.kicker": "TÓM LẠI", "board.items": [{"t": "Biến: nhãn dán", "at": "Biến là nhãn", "icon": "pencil", "c": 6}, {"t": "= là gán, gán lại ghi đè", "at": "Dấu bằng là", "icon": "repeat"}, {"t": "Đặt tên đúng luật", "at": "Tên không mở đầu", "icon": "check"}, {"t": "print: sep và end", "at": "print in nhiều", "icon": "file"}]}
- beats: "Biến là nhãn" → Biến: nhãn dán; "Dấu bằng là" → = là gán, gán lại ghi đè; "Tên không mở đầu" → Đặt tên đúng luật; "print in nhiều" → print: sep và end

## Scene 56 — Bài tiếp

- type: cta
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã gắn nhãn cho số và chữ. Nhưng số bốn mươi hai và chữ bốn mươi hai có giống nhau không? Bài tiếp theo, mình xem các kiểu dữ liệu. Nhớ tự gõ thử bài đổi chỗ trước đã nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Kiểu dữ liệu cơ bản"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- NEW: hai hộp dán nhãn name và age, mỗi hộp một món đồ (tự vẽ, CC0-1.0) — chưa vẽ, lead lo khi tới lượt dựng
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 5 | sfx__ui__ding-success__v1 | "chỉ sửa dòng đó" |
| 17 | sfx__ui__ding-success__v1 | "còn bảy" |
| 30 | sfx__ui__ding-success__v1 | "Một dòng" |
| 33 | sfx__ui__ding-success__v1 | "chen vào giữa" |
| 38 | sfx__ui__error-buzz__v1 | "chữ trái bị quên" |
| 42 | sfx__ui__error-buzz__v1 | "Name Error" |
| 45 | sfx__ui__ding-success__v1 | "là chạy" |
| 53 | sfx__ui__ding-success__v1 | "Đặt price" |
