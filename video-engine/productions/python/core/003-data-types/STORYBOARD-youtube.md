---
format: youtube
lesson: tracks/python/core/L0-beginner/003-data-types/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bốn mươi hai viết trần, và bốn mươi hai nằm trong dấu nháy. Nhìn gần như một, vậy máy có coi hai thứ đó là một không?"
- slots: {"hook.text": "42 khác \"42\" ?"}

## Scene 2 — Hứa

- type: title
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn nhận ra bốn kiểu dữ liệu cơ bản, đổi qua đổi lại được giữa chúng, và tự sửa được những lỗi sai kiểu hay gặp. Bạn chỉ cần nhớ cách tạo biến ở bài trước."
- slots: {"title.kicker": "PYTHON #003", "title.title": "Mỗi giá trị một kiểu", "title.sub": "nhận kiểu → đổi kiểu → sửa lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Tiền và chữ

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bắt đầu bằng một chuyện quen. Một tờ tiền thật và mấy chữ năm mươi nghìn viết trên giấy cùng nói một con số. Nhưng ra quầy, chỉ tờ tiền mới trả được. Máy tính cũng phân biệt như vậy."
- slots: {"board.layout": "versus", "board.title": "Tiền và chữ", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Tờ tiền", "at": "tờ tiền thật", "icon": "money", "c": "ok", "l": ["Trả được ở quầy"]}, {"t": "Chữ trên giấy", "at": "mấy chữ năm mươi nghìn", "icon": "pencil", "c": 5, "l": ["Chỉ để đọc"]}]}
- beats: "tờ tiền thật" → Tờ tiền; "mấy chữ năm mươi nghìn" → Chữ trên giấy

## Scene 5 — Hai thứ nhìn giống nhau

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong Python, bốn mươi hai viết trần là một con số, đem tính được. Bọc nó trong dấu nháy thì thành chuỗi, tức là hai ký tự bốn và hai đứng cạnh nhau, giống chữ trên giấy. Nhìn qua giống nhau, nhưng máy xử lý khác hẳn."
- slots: {"board.layout": "versus", "board.title": "Hai thứ nhìn giống nhau", "board.kicker": "TRONG PYTHON", "board.items": [{"t": "42", "at": "viết trần", "icon": "data", "c": 1, "l": ["Con số", "tính được"]}, {"t": "\"42\"", "at": "trong dấu nháy", "icon": "chat", "c": 3, "l": ["Chuỗi hai ký tự", "chỉ là chữ"]}]}
- beats: "viết trần" → 42; "trong dấu nháy" → "42"

## Scene 6 — Kiểu dữ liệu là gì

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Loại của một giá trị gọi là kiểu dữ liệu. Kiểu quyết định bạn làm được gì với giá trị đó. Số thì cộng trừ được, chữ thì nối vào nhau. Biết kiểu rồi, đọc lỗi cũng nhanh hơn. Mỗi giá trị luôn có đúng một kiểu."
- slots: {"board.layout": "flow", "board.title": "Kiểu dữ liệu là gì", "board.kicker": "MỘT CÂU", "board.items": [{"t": "Giá trị", "at": "một giá trị", "icon": "data", "c": 1}, {"t": "Kiểu của nó", "at": "kiểu dữ liệu", "icon": "key"}, {"t": "Làm được gì", "at": "làm được gì", "icon": "gear", "c": "ok"}]}
- beats: "một giá trị" → Giá trị; "kiểu dữ liệu" → Kiểu của nó; "làm được gì" → Làm được gì

## Scene 7 — Bốn kiểu cơ bản

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài này có bốn kiểu. Int là số nguyên. Float là số có phần thập phân. Str là chuỗi, tức là chữ trong nháy. Bool là đúng hoặc sai. Mỗi kiểu mình xem kỹ một lượt. Tên viết tắt từ tiếng Anh, nghe vài lần là quen."
- slots: {"board.layout": "cards", "board.title": "Bốn kiểu cơ bản", "board.kicker": "BẢN ĐỒ", "board.items": [{"t": "int", "s": "số nguyên", "at": "Int là số nguyên", "icon": "data", "c": 1}, {"t": "float", "s": "số có phần thập phân", "at": "Float là số", "icon": "data", "c": 2}, {"t": "str", "s": "chữ trong nháy", "at": "Str là chuỗi", "icon": "chat", "c": 3}, {"t": "bool", "s": "đúng hoặc sai", "at": "Bool là đúng", "icon": "check", "c": 4}]}
- beats: "Int là số nguyên" → int; "Float là số" → float; "Str là chuỗi" → str; "Bool là đúng" → bool

## Scene 8 — Số nguyên: int

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Int viết tắt của integer, nghĩa là số nguyên. Hai mươi, âm ba, số không, hay năm hai nghìn không trăm hai mươi sáu đều là int. Đặc điểm nhận ra: không có dấu chấm thập phân nào cả. Số âm vẫn là số nguyên, miễn không có phần lẻ."
- slots: {"board.layout": "rows", "board.title": "Số nguyên: int", "board.kicker": "KIỂU 1", "board.items": [{"t": "20", "at": "Hai mươi", "icon": "data", "c": 1}, {"t": "-3", "at": "âm ba", "icon": "data", "c": 1}, {"t": "0 và 2026", "at": "số không", "icon": "data", "c": 1}, {"t": "Không có dấu chấm", "at": "không có dấu chấm", "icon": "check", "c": "ok"}]}
- beats: "Hai mươi" → 20; "âm ba" → -3; "số không" → 0 và 2026; "không có dấu chấm" → Không có dấu chấm

## Scene 9 — Số thập phân: float

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Float là số có phần thập phân, như mười chín chấm năm. Trong Python, dấu chấm đóng vai dấu phẩy thập phân. Ba chấm không tuy bằng ba, máy vẫn xếp nó là float vì có dấu chấm. Số âm có phần lẻ cũng là float."
- slots: {"board.layout": "rows", "board.title": "Số thập phân: float", "board.kicker": "KIỂU 2", "board.items": [{"t": "19.5", "at": "mười chín chấm năm", "icon": "data", "c": 1}, {"t": "Dấu chấm là dấu thập phân", "at": "dấu chấm đóng vai", "icon": "pencil"}, {"t": "3.0 vẫn là float", "at": "Ba chấm không", "icon": "check", "c": "warn"}]}
- beats: "mười chín chấm năm" → 19.5; "dấu chấm đóng vai" → Dấu chấm là dấu thập phân; "Ba chấm không" → 3.0 vẫn là float

## Scene 10 — Chuỗi: str

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Str là viết tắt của string, tức là chuỗi chữ đặt trong dấu nháy. Tên người trong nháy là chuỗi. Con số trong nháy cũng là chuỗi. Kể cả hai dấu nháy không có gì ở giữa, đó là chuỗi rỗng. Dấu nháy chính là tấm biển báo đây là chữ."
- slots: {"board.layout": "rows", "board.title": "Chuỗi: str", "board.kicker": "KIỂU 3", "board.items": [{"t": "\"Code Ladder\"", "at": "Tên người", "icon": "chat", "c": 1}, {"t": "Số trong nháy", "at": "Con số trong nháy", "icon": "chat", "c": 1}, {"t": "Chuỗi rỗng", "at": "chuỗi rỗng", "icon": "eye", "c": 1}]}
- beats: "Tên người" → "Code Ladder"; "Con số trong nháy" → Số trong nháy; "chuỗi rỗng" → Chuỗi rỗng

## Scene 11 — Đúng sai: bool

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bool chỉ có đúng hai giá trị: True nghĩa là đúng, False nghĩa là sai. Chữ đầu viết hoa, và không có dấu nháy. Bạn sẽ gặp chúng rất nhiều khi bắt máy so sánh ở bài sau. Gõ sai chữ hoa là máy không nhận ra."
- slots: {"board.layout": "versus", "board.title": "Đúng sai: bool", "board.kicker": "KIỂU 4", "board.items": [{"t": "True", "at": "True nghĩa là đúng", "icon": "check", "c": "ok", "l": ["Đúng"]}, {"t": "False", "at": "False nghĩa là sai", "icon": "cross", "c": "err", "l": ["Sai"]}], "board.verdict": "Viết hoa chữ đầu, không nháy", "board.verdict_at": "không có dấu nháy"}
- beats: "True nghĩa là đúng" → True; "False nghĩa là sai" → False

## Scene 12 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cả thế giới chỉ có đúng hoặc sai!"
- slots: {"react.pose": "surprised", "react.caption": "Chỉ *đúng* hoặc *sai*!"}

## Scene 13 — Hỏi máy kiểu gì

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không chắc một giá trị thuộc kiểu nào thì hỏi máy. Lệnh type nhận giá trị trong ngoặc và trả lời kiểu của nó. Đưa vào hai mươi, máy đáp class int. Chữ class ở đó hiểu là loại. Đây là công cụ bạn nên dùng mỗi khi thấy nghi."
- slots: {"board.layout": "flow", "board.title": "Hỏi máy kiểu gì", "board.kicker": "CÔNG CỤ", "board.items": [{"t": "type(20)", "s": "đưa giá trị vào", "at": "Lệnh type", "icon": "search"}, {"t": "Máy xét kiểu", "at": "trả lời kiểu", "icon": "gear"}, {"t": "class 'int'", "s": "đây là số nguyên", "at": "máy đáp class int", "icon": "check", "c": "ok"}]}
- beats: "Lệnh type" → type(20); "trả lời kiểu" → Máy xét kiểu; "máy đáp class int" → class 'int'

## Scene 14 — Đoán kiểu

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn. Ba giá trị mới thuộc kiểu nào? Một là âm không chấm hai lăm. Hai là chữ True nhưng bọc trong nháy. Ba là số không viết trần. Bấm dừng và gọi tên từng kiểu."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán kiểu", "board.kicker": "THỬ NGAY", "board.items": [{"t": "-0.25", "at": "Một là", "icon": "question", "c": 1}, {"t": "\"True\"", "at": "Hai là", "icon": "question", "c": 1}, {"t": "0", "at": "Ba là", "icon": "question", "c": 1}]}
- beats: "Một là" → -0.25; "Hai là" → "True"; "Ba là" → 0

## Scene 15 — Đáp án kiểu

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án: cái đầu là float vì có dấu chấm. Cái thứ hai là str, vì đã nằm trong nháy thì máy coi là chữ, không còn là đúng sai nữa. Cái thứ ba là int, số không vẫn là số nguyên. Ai chọn bool cho cái thứ hai là bị dấu nháy lừa."
- slots: {"board.layout": "rows", "board.title": "Đáp án kiểu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "-0.25: float", "at": "cái đầu là float", "icon": "check", "c": "ok"}, {"t": "\"True\": str", "at": "Cái thứ hai là str", "icon": "check", "c": "ok"}, {"t": "0: int", "at": "Cái thứ ba là int", "icon": "check", "c": "ok"}]}
- beats: "cái đầu là float" → -0.25: float; "Cái thứ hai là str" → "True": str; "Cái thứ ba là int" → 0: int
- sound: sfx__ui__ding-success__v1 @ "Cái thứ ba là int"

## Scene 16 — Biến giữ kiểu nào

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Biến học ở bài trước giữ được cả bốn kiểu. Age bằng hai mươi là int. Price bằng mười chín chấm năm là float. Name giữ chuỗi. Còn is student bằng True là bool. Dấu nháy và dấu chấm quyết định."
- slots: {"board.layout": "flow", "board.title": "Biến giữ kiểu nào", "board.kicker": "NHÌN CHUNG", "board.items": [{"t": "age: int", "at": "Age bằng hai mươi", "icon": "pencil", "c": 6}, {"t": "price: float", "at": "Price bằng", "icon": "pencil", "c": 6}, {"t": "name: str", "at": "Name giữ chuỗi", "icon": "pencil", "c": 6}, {"t": "is_student: bool", "at": "còn is student", "icon": "pencil", "c": 6}]}
- beats: "Age bằng hai mươi" → age: int; "Price bằng" → price: float; "Name giữ chuỗi" → name: str; "còn is student" → is_student: bool

## Scene 17 — Cộng hay nối

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới chỗ kiểu làm ra khác biệt. Dấu cộng gặp hai con số thì cộng. Gặp hai chuỗi thì nối, như chữ Hà nối với chữ Nội thành Hà Nội. Vậy nếu một bên là chữ, một bên là số thì sao?"
- slots: {"board.layout": "flow", "board.title": "Cộng hay nối", "board.kicker": "CÙNG MỘT DẤU", "board.items": [{"t": "Số + số: cộng", "at": "gặp hai con số", "icon": "data", "c": 1}, {"t": "Chuỗi + chuỗi: nối", "at": "Gặp hai chuỗi", "icon": "chat", "c": 3}, {"t": "Chữ + số: ?", "at": "một bên là chữ", "icon": "question", "c": 6}]}
- beats: "gặp hai con số" → Số + số: cộng; "Gặp hai chuỗi" → Chuỗi + chuỗi: nối; "một bên là chữ" → Chữ + số: ?

## Scene 18 — Đoán chuỗi cộng số

- type: board
- duration: 15s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đoán trước đi. Lệnh in chữ Tuổi cộng với số hai mươi, không đổi gì cả. Máy sẽ in Tuổi hai mươi, tự đoán ý bạn, hay dừng lại báo lỗi? Bấm dừng rồi chọn một. Nghĩ theo đúng kiểu của từng bên."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán chuỗi cộng số", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "\"Tuổi: \" + 20", "at": "Lệnh in chữ Tuổi", "icon": "search", "c": 6}, {"t": "In Tuổi: 20?", "at": "Máy sẽ in", "icon": "question", "c": 1}, {"t": "Hay báo lỗi?", "at": "dừng lại báo lỗi", "icon": "question", "c": 2}]}
- beats: "Lệnh in chữ Tuổi" → "Tuổi: " + 20; "Máy sẽ in" → In Tuổi: 20?; "dừng lại báo lỗi" → Hay báo lỗi?

## Scene 19 — Đáp án: Type Error

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đáp án là báo lỗi. Máy hiện Type Error, nghĩa là sai kiểu dữ liệu. Nó không biết bạn muốn cộng hay muốn nối, nên không đoán. Dòng lỗi nói rõ: chỉ nối được chuỗi với chuỗi. Lỗi hiện ngay ở dòng đó."
- slots: {"board.layout": "chat", "board.title": "Đáp án: Type Error", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "\"Tuổi: \" + 20", "at": "Đáp án là báo lỗi", "who": "you", "mark": "err"}, {"t": "TypeError: can only concatenate str (not \"int\") to str", "at": "Máy hiện Type Error", "who": "ai", "mark": "err"}]}
- beats: "Đáp án là báo lỗi" → "Tuổi: " + 20; "Máy hiện Type Error" → TypeError: can only concatenate str (not "int") to str
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 20 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy thà dừng chứ không đoán!"
- slots: {"react.pose": "shrug", "react.caption": "Thà *dừng*, không đoán!"}

## Scene 21 — Hai cách in được

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hai cách sửa. Cách một: dùng dấu phẩy, máy in từng thứ cạnh nhau, khỏi quan tâm kiểu. Cách hai: đổi số thành chuỗi bằng lệnh str, rồi nối như hai chuỗi bình thường. Cách nào cũng cho ra cùng nội dung trên màn hình."
- slots: {"board.layout": "versus", "board.title": "Hai cách in được", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "Dấu phẩy", "at": "Cách một", "icon": "check", "c": "ok", "l": ["In từng thứ cạnh nhau"]}, {"t": "str()", "at": "Cách hai", "icon": "repeat", "c": "ok", "l": ["Đổi số thành chuỗi", "rồi mới nối"]}]}
- beats: "Cách một" → Dấu phẩy; "Cách hai" → str()

## Scene 22 — Trừ chuỗi cũng lỗi

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phép trừ còn khắt khe hơn. Viết chuỗi mười trừ số ba, máy cũng báo Type Error, vì trừ chỉ làm với số. Muốn ra bảy thì đổi chuỗi mười thành số trước đã. Máy không tự đổi chữ thành số giùm bạn đâu."
- slots: {"board.layout": "chat", "board.title": "Trừ chuỗi cũng lỗi", "board.kicker": "THÊM MỘT LỖI", "board.items": [{"t": "\"10\" - 3", "at": "chuỗi mười trừ số ba", "who": "you", "mark": "err"}, {"t": "TypeError", "at": "máy cũng báo Type Error", "who": "ai", "mark": "err"}, {"t": "Đổi \"10\" thành số, ra 7", "at": "Muốn ra bảy", "who": "you", "mark": "ok"}]}
- beats: "chuỗi mười trừ số ba" → "10" - 3; "máy cũng báo Type Error" → TypeError; "Muốn ra bảy" → Đổi "10" thành số, ra 7
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 23 — Ba lệnh đổi kiểu

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi kiểu có ba lệnh chính, tên trùng luôn với tên kiểu. Int đổi sang số nguyên. Float đổi sang số thập phân. Str đổi sang chuỗi. Bạn đưa giá trị vào trong ngoặc, máy trả ra giá trị mới. Giá trị cũ vẫn giữ nguyên kiểu của nó."
- slots: {"board.layout": "cards", "board.title": "Ba lệnh đổi kiểu", "board.kicker": "ĐỔI KIỂU", "board.items": [{"t": "int()", "s": "ra số nguyên", "at": "Int đổi sang", "icon": "data", "c": 1}, {"t": "float()", "s": "ra số thập phân", "at": "Float đổi sang", "icon": "data", "c": 2}, {"t": "str()", "s": "ra chuỗi", "at": "Str đổi sang", "icon": "chat", "c": 3}]}
- beats: "Int đổi sang" → int(); "Float đổi sang" → float(); "Str đổi sang" → str()

## Scene 24 — int làm gì

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Int nhận chuỗi bốn mươi hai thì trả ra số bốn mươi hai. Nhận số mười hai chấm chín thì cắt bỏ phần lẻ, còn mười hai. Nhớ là cắt, không phải làm tròn, nên không lên mười ba. Số bị cắt đi là mất luôn, không tự quay lại."
- slots: {"board.layout": "flow", "board.title": "int làm gì", "board.kicker": "LỆNH 1", "board.items": [{"t": "int(\"42\") → 42", "at": "Int nhận chuỗi", "icon": "check", "c": 1}, {"t": "12.9 → 12", "at": "Nhận số mười hai", "icon": "data", "c": 1}, {"t": "Không làm tròn", "at": "Nhớ là cắt", "icon": "warning", "c": "warn"}]}
- beats: "Int nhận chuỗi" → int("42") → 42; "Nhận số mười hai" → 12.9 → 12; "Nhớ là cắt" → Không làm tròn

## Scene 25 — float và str

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Float đổi chuỗi ba chấm mười bốn thành số thật, và đổi mười thành mười chấm không. Str thì ngược lại: đưa hai mươi chín vào, nhận về chuỗi hai mươi chín, nối được với chữ khác. Lệnh str hay dùng khi muốn nối số vào câu chữ."
- slots: {"board.layout": "versus", "board.title": "float và str", "board.kicker": "LỆNH 2 VÀ 3", "board.items": [{"t": "float()", "at": "Float đổi chuỗi", "icon": "data", "c": 2, "l": ["\"3.14\" → 3.14", "10 → 10.0"]}, {"t": "str()", "at": "Str thì ngược lại", "icon": "chat", "c": 3, "l": ["29 → \"29\"", "nối được với chữ"]}]}
- beats: "Float đổi chuỗi" → float(); "Str thì ngược lại" → str()

## Scene 26 — Đoán int

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu hỏi khó hơn. Đưa vào int một chuỗi có dấu chấm, là mười hai chấm năm trong dấu nháy. Máy trả ra mười hai, trả ra mười ba, hay không chịu làm? Bấm dừng, chọn và nói vì sao."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán int", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "int(\"12.5\")", "at": "Đưa vào int", "icon": "search", "c": 6}, {"t": "Ra 12? Ra 13?", "at": "trả ra mười hai", "icon": "question", "c": 1}, {"t": "Hay lỗi?", "at": "không chịu làm", "icon": "question", "c": 2}]}
- beats: "Đưa vào int" → int("12.5"); "trả ra mười hai" → Ra 12? Ra 13?; "không chịu làm" → Hay lỗi?

## Scene 27 — Đáp án: Value Error

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy không chịu, và báo Value Error, nghĩa là giá trị không hợp lệ. Kiểu đưa vào đúng là chuỗi, nhưng nội dung có dấu chấm nên không đọc ra số nguyên được. Lỗi này chỉ lộ khi chạy. Chương trình dừng ngay tại dòng đó."
- slots: {"board.layout": "chat", "board.title": "Đáp án: Value Error", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "int(\"12.5\")", "at": "Máy không chịu", "who": "you", "mark": "err"}, {"t": "ValueError: invalid literal for int() with base 10: '12.5'", "at": "báo Value Error", "who": "ai", "mark": "err"}]}
- beats: "Máy không chịu" → int("12.5"); "báo Value Error" → ValueError: invalid literal for int() with base 10: '12.5'
- sound: sfx__ui__error-buzz__v1 @ "Value Error"

## Scene 28 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu chấm làm hỏng tất cả!"
- slots: {"react.pose": "oops", "react.caption": "Một dấu *chấm* là hỏng!"}

## Scene 29 — Sửa hai kiểu

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sửa thế nào thì tuỳ bạn cần gì. Muốn giữ phần thập phân, dùng float là ra mười hai chấm năm. Muốn số nguyên, đổi qua float trước rồi mới int, ra mười hai, phần lẻ bị cắt. Chọn cách nào là do bạn muốn giữ hay bỏ phần lẻ."
- slots: {"board.layout": "versus", "board.title": "Sửa hai kiểu", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "Giữ phần lẻ", "at": "Muốn giữ phần", "icon": "data", "c": "ok", "l": ["float(\"12.5\")", "ra 12.5"]}, {"t": "Cắt phần lẻ", "at": "Muốn số nguyên", "icon": "data", "c": 2, "l": ["float rồi int", "ra 12"]}]}
- beats: "Muốn giữ phần" → Giữ phần lẻ; "Muốn số nguyên" → Cắt phần lẻ

## Scene 30 — Lỗi khác tên

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến đây có hai tên lỗi dễ lẫn. Type Error là dùng sai loại, như nối chữ với số. Value Error là đúng loại nhưng nội dung không dùng được, như đưa chữ có dấu chấm cho int. Đọc đúng tên lỗi là biết phải sửa cái gì."
- slots: {"board.layout": "versus", "board.title": "Lỗi khác tên", "board.kicker": "PHÂN BIỆT", "board.items": [{"t": "TypeError", "at": "Type Error là", "icon": "warning", "c": 5, "l": ["Sai loại dữ liệu", "chữ + số"]}, {"t": "ValueError", "at": "Value Error là", "icon": "warning", "c": 3, "l": ["Nội dung không hợp", "int(\"12.5\")"]}]}
- beats: "Type Error là" → TypeError; "Value Error là" → ValueError

## Scene 31 — Gọi tên lỗi

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử gọi tên lỗi. Bạn đưa vào int cả cụm chữ bốn mươi hai viết bằng tiếng Việt, đặt trong nháy. Máy báo Type Error hay Value Error? Nghĩ xem loại có đúng không đã, rồi bấm dừng trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Gọi tên lỗi", "board.kicker": "THỬ NGAY", "board.items": [{"t": "int(\"bốn mươi hai\")", "at": "Bạn đưa vào int", "icon": "search", "c": 6}, {"t": "TypeError hay ValueError?", "at": "Máy báo Type Error", "icon": "question", "c": 1}]}
- beats: "Bạn đưa vào int" → int("bốn mươi hai"); "Máy báo Type Error" → TypeError hay ValueError?

## Scene 32 — Đáp án cụm chữ

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là Value Error. Int vẫn nhận chuỗi, nên loại không sai. Cái sai là nội dung: chuỗi phải viết một số nguyên bằng chữ số thì int mới đổi được. Máy không hiểu tiếng Việt hay tiếng Anh ở chỗ này."
- slots: {"board.layout": "flow", "board.title": "Đáp án cụm chữ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "ValueError", "at": "Là Value Error", "icon": "warning", "c": "err"}, {"t": "Loại: chuỗi, ổn", "at": "loại không sai", "icon": "check", "c": "ok"}, {"t": "Nội dung: sai", "at": "Cái sai là", "icon": "cross", "c": "err"}]}
- beats: "Là Value Error" → ValueError; "loại không sai" → Loại: chuỗi, ổn; "Cái sai là" → Nội dung: sai
- sound: sfx__ui__ding-success__v1 @ "mới đổi được"

## Scene 33 — Đoán bool

- type: board
- duration: 17.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu bẫy nhé. Có một lệnh tên bool, đổi một giá trị thành đúng hoặc sai. Đưa vào đó một chuỗi chỉ có đúng một chữ số không, tức là số không nằm trong dấu nháy. Kết quả là True hay False? Đoán trước, rồi mới nghe quy tắc. Bấm dừng và chọn."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán bool", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "bool(\"0\")", "at": "tên bool", "icon": "search", "c": 6}, {"t": "True?", "at": "là True hay", "icon": "question", "c": 1}, {"t": "False?", "at": "False", "icon": "question", "c": 2}]}
- beats: "tên bool" → bool("0"); "là True hay" → True?; "False" → False?

## Scene 34 — Đáp án bool

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là True. Máy không đọc con số bên trong chuỗi. Nó chỉ hỏi chuỗi có rỗng không. Chuỗi này có một ký tự, không rỗng, nên đúng. Còn số không viết trần mới là False. Đây là câu rất nhiều người trả lời nhầm."
- slots: {"board.layout": "big", "board.title": "Đáp án bool", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "True", "s": "chuỗi không rỗng là True", "at": "Là True", "c": "ok"}]}
- beats: "Là True" → True
- sound: sfx__ui__ding-success__v1 @ "Là True"

## Scene 35 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số không mà lại ra đúng!"
- slots: {"react.pose": "surprised", "react.caption": "Số 0 trong nháy là *True*!"}

## Scene 36 — bool từ số và chữ

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Quy tắc chung của lệnh bool dễ nhớ: số không và chuỗi rỗng là False. Số khác không là True. Chuỗi có bất kỳ ký tự nào cũng là True. Rỗng thì sai, có gì đó thì đúng. Đây là chỗ nên tự gõ thử một lần."
- slots: {"board.layout": "rows", "board.title": "bool từ số và chữ", "board.kicker": "ĐÚNG SAI", "board.items": [{"t": "0 và \"\": False", "at": "số không và", "icon": "cross", "c": "err"}, {"t": "Số khác 0: True", "at": "Số khác không", "icon": "check", "c": "ok"}, {"t": "Chuỗi có ký tự: True", "at": "Chuỗi có bất kỳ", "icon": "check", "c": "ok"}]}
- beats: "số không và" → 0 và "": False; "Số khác không" → Số khác 0: True; "Chuỗi có bất kỳ" → Chuỗi có ký tự: True

## Scene 37 — Viết true thường

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một lỗi dễ dính: viết true toàn chữ thường. Máy báo Name Error, vì nó tưởng đó là tên một biến chưa gán. Nó còn gợi ý: ý bạn là True phải không? Viết hoa chữ T là xong. Python phân biệt chữ hoa chữ thường ở mọi chỗ."
- slots: {"board.layout": "chat", "board.title": "Viết true thường", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "flag = true", "at": "viết true toàn", "who": "you", "mark": "err"}, {"t": "NameError: name 'true' is not defined. Did you mean: 'True'?", "at": "báo Name Error", "who": "ai", "mark": "err"}, {"t": "flag = True", "at": "Viết hoa chữ T", "who": "you", "mark": "ok"}]}
- beats: "viết true toàn" → flag = true; "báo Name Error" → NameError: name 'true' is not defined. Did you mean: 'True'?; "Viết hoa chữ T" → flag = True
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 38 — Đổi kiểu để tính

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm một bài. Tuổi đang lưu dạng chuỗi mười hai, mà bạn cần biết sang năm bao nhiêu. Đổi chuỗi bằng int trước, rồi cộng một. Máy ra mười ba. Bỏ bước đổi là máy báo lỗi ngay ở phép cộng."
- slots: {"board.layout": "flow", "board.title": "Đổi kiểu để tính", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "age_text: \"12\"", "at": "chuỗi mười hai", "icon": "chat", "c": 1}, {"t": "int() đổi ra 12", "at": "Đổi chuỗi bằng int", "icon": "repeat", "c": 2}, {"t": "Cộng 1: 13", "at": "rồi cộng một", "icon": "check", "c": "ok"}]}
- beats: "chuỗi mười hai" → age_text: "12"; "Đổi chuỗi bằng int" → int() đổi ra 12; "rồi cộng một" → Cộng 1: 13

## Scene 39 — Điểm số dạng chữ

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn làm. Điểm đang là chuỗi chín chấm năm, cần cộng thêm không chấm năm. Bạn đổi bằng lệnh nào, int hay float, và máy in ra số mấy? Bấm dừng, trả lời cả hai."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Điểm số dạng chữ", "board.kicker": "THỬ NGAY", "board.items": [{"t": "score_text: \"9.5\"", "at": "chuỗi chín chấm năm", "icon": "chat", "c": 1}, {"t": "int hay float?", "at": "int hay float", "icon": "question", "c": 6}, {"t": "In ra mấy?", "at": "in ra số mấy", "icon": "question", "c": 6}]}
- beats: "chuỗi chín chấm năm" → score_text: "9.5"; "int hay float" → int hay float?; "in ra số mấy" → In ra mấy?

## Scene 40 — Đáp án điểm

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng float, vì chuỗi có dấu chấm và int sẽ báo lỗi. Cộng thêm không chấm năm, máy in mười chấm không. Có đuôi chấm không vì kết quả vẫn là số thập phân. Đây là cách xử lý một con số đang nằm dạng chữ."
- slots: {"board.layout": "flow", "board.title": "Đáp án điểm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "float(\"9.5\")", "at": "Dùng float", "icon": "repeat", "c": 2}, {"t": "+ 0.5", "at": "Cộng thêm", "icon": "data", "c": 1}, {"t": "10.0", "at": "máy in mười", "icon": "check", "c": "ok"}]}
- beats: "Dùng float" → float("9.5"); "Cộng thêm" → + 0.5; "máy in mười" → 10.0
- sound: sfx__ui__ding-success__v1 @ "mười chấm không"

## Scene 41 — Gắn dấu chấm than

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm chiều ngược lại. Bạn muốn ghép số tuổi mười hai với dấu chấm than. Số và chữ không nối được, nên đổi tuổi thành chuỗi bằng str, rồi nối. Kết quả là mười hai kèm dấu chấm than. Thiếu bước đổi này là gặp lại Type Error."
- slots: {"board.layout": "flow", "board.title": "Gắn dấu chấm than", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "age là số 12", "at": "số tuổi mười hai", "icon": "data", "c": 1}, {"t": "str(age)", "at": "bằng str", "icon": "repeat", "c": 3}, {"t": "\"12!\"", "at": "Kết quả là", "icon": "check", "c": "ok"}]}
- beats: "số tuổi mười hai" → age là số 12; "bằng str" → str(age); "Kết quả là" → "12!"

## Scene 42 — Hoá đơn ba dòng

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một hoá đơn nhỏ. Số lượng là ba, đơn giá là mười hai chấm năm, tổng bằng số lượng nhân đơn giá. Tổng sẽ là int hay float, và bằng bao nhiêu? Bấm dừng rồi đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Hoá đơn ba dòng", "board.kicker": "THỬ NGAY", "board.items": [{"t": "quantity = 3", "at": "Số lượng là ba", "icon": "data", "c": 1}, {"t": "price = 12.5", "at": "đơn giá là", "icon": "money", "c": 1}, {"t": "Kiểu gì, bằng mấy?", "at": "int hay float", "icon": "question", "c": 6}]}
- beats: "Số lượng là ba" → quantity = 3; "đơn giá là" → price = 12.5; "int hay float" → Kiểu gì, bằng mấy?

## Scene 43 — Đáp án hoá đơn

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tổng là ba mươi bảy chấm năm, kiểu float. Chỉ cần một bên là số thập phân thì kết quả ra thập phân. Ai nói ba trăm bảy lăm là quên mất dấu chấm trong đơn giá. In type của tổng ra là thấy class float."
- slots: {"board.layout": "big", "board.title": "Đáp án hoá đơn", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "37.5", "s": "int nhân float ra float", "at": "ba mươi bảy chấm năm", "c": "ok"}]}
- beats: "ba mươi bảy chấm năm" → 37.5
- sound: sfx__ui__ding-success__v1 @ "kiểu float"

## Scene 44 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu chấm, lệch cả hoá đơn!"
- slots: {"react.pose": "point", "react.caption": "Nhìn kỹ dấu *chấm*!"}

## Scene 45 — In số kèm chữ

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tìm lỗi lần cuối. Bạn đặt quantity bằng bốn, rồi in chữ Số lượng cộng với quantity. Chạy không được. Hãy nói tên lỗi, và đưa ra hai cách sửa khác nhau. Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "In số kèm chữ", "board.kicker": "TÌM LỖI", "board.items": [{"t": "\"Số lượng: \" + quantity", "at": "in chữ Số lượng", "icon": "search", "c": 6}, {"t": "Lỗi gì?", "at": "tên lỗi", "icon": "question", "c": 1}, {"t": "Hai cách sửa?", "at": "hai cách sửa", "icon": "pencil", "c": 2}]}
- beats: "in chữ Số lượng" → "Số lượng: " + quantity; "tên lỗi" → Lỗi gì?; "hai cách sửa" → Hai cách sửa?

## Scene 46 — Đáp án số lượng

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi là Type Error. Cách một: thay dấu cộng bằng dấu phẩy, máy in Số lượng rồi số bốn. Cách hai: bọc quantity trong str để thành chuỗi, lúc đó nối được. Dấu phẩy thì tiện hơn, khỏi phải nhớ đổi kiểu."
- slots: {"board.layout": "rows", "board.title": "Đáp án số lượng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "TypeError", "at": "Lỗi là Type Error", "icon": "warning", "c": "err"}, {"t": "Thay + bằng dấu phẩy", "at": "Cách một", "icon": "check", "c": "ok"}, {"t": "Bọc quantity bằng str()", "at": "Cách hai", "icon": "check", "c": "ok"}]}
- beats: "Lỗi là Type Error" → TypeError; "Cách một" → Thay + bằng dấu phẩy; "Cách hai" → Bọc quantity bằng str()
- sound: sfx__ui__ding-success__v1 @ "nối được"

## Scene 47 — Đọc lỗi kiểu

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gặp lỗi về kiểu, bạn làm ba bước. Đọc tên lỗi xem sai loại hay sai nội dung. Xem số dòng. Rồi dùng type để hỏi giá trị ở dòng đó đang là kiểu gì, đừng đoán bằng mắt. Ba bước này dùng được cho mọi bài sau."
- slots: {"board.layout": "flow", "board.title": "Đọc lỗi kiểu", "board.kicker": "KỸ NĂNG", "board.items": [{"t": "Đọc tên lỗi", "at": "Đọc tên lỗi", "icon": "search"}, {"t": "Xem số dòng", "at": "Xem số dòng", "icon": "target"}, {"t": "Hỏi bằng type()", "at": "dùng type", "icon": "question", "c": "ok"}]}
- beats: "Đọc tên lỗi" → Đọc tên lỗi; "Xem số dòng" → Xem số dòng; "dùng type" → Hỏi bằng type()

## Scene 48 — Ôn nhanh

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Bốn kiểu cơ bản tên gì? Int cắt phần lẻ hay làm tròn? Và chuỗi rỗng đổi sang bool ra gì? Trả lời thành tiếng, rồi nghe phần tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Bốn kiểu tên gì?", "at": "Bốn kiểu cơ bản", "icon": "question", "c": 1}, {"t": "Cắt hay làm tròn?", "at": "Int cắt phần lẻ", "icon": "question", "c": 2}, {"t": "bool của chuỗi rỗng?", "at": "chuỗi rỗng", "icon": "question", "c": 3}]}
- beats: "Bốn kiểu cơ bản" → Bốn kiểu tên gì?; "Int cắt phần lẻ" → Cắt hay làm tròn?; "chuỗi rỗng" → bool của chuỗi rỗng?

## Scene 49 — Tóm lại

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Có bốn kiểu: int, float, str và bool. Có nháy là chuỗi. Đổi kiểu bằng int, float, str. Sai loại thì Type Error, sai nội dung thì Value Error. Không chắc thì hỏi type. Mỗi ý đều có ví dụ để bạn gõ lại."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "int, float, str, bool", "at": "bốn kiểu", "icon": "data"}, {"t": "Có nháy là chuỗi", "at": "Có nháy là", "icon": "chat"}, {"t": "int(), float(), str()", "at": "Đổi kiểu bằng", "icon": "repeat"}, {"t": "Sai kiểu: đọc tên lỗi", "at": "Sai loại thì", "icon": "warning"}]}
- beats: "bốn kiểu" → int, float, str, bool; "Có nháy là" → Có nháy là chuỗi; "Đổi kiểu bằng" → int(), float(), str(); "Sai loại thì" → Sai kiểu: đọc tên lỗi

## Scene 50 — Bài tiếp

- type: cta
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã biết mỗi giá trị thuộc kiểu nào. Bài tiếp theo, mình bắt chúng làm việc bằng toán tử: chia kẹo, so sánh, và ghép điều kiện. Nhớ gõ thử lệnh type trước nhé. Gõ sai cũng không sao, máy sẽ chỉ chỗ. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Toán tử"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 15 | sfx__ui__ding-success__v1 | "Cái thứ ba là int" |
| 19 | sfx__ui__error-buzz__v1 | "Type Error" |
| 22 | sfx__ui__error-buzz__v1 | "Type Error" |
| 27 | sfx__ui__error-buzz__v1 | "Value Error" |
| 32 | sfx__ui__ding-success__v1 | "mới đổi được" |
| 34 | sfx__ui__ding-success__v1 | "Là True" |
| 37 | sfx__ui__error-buzz__v1 | "Name Error" |
| 40 | sfx__ui__ding-success__v1 | "mười chấm không" |
| 43 | sfx__ui__ding-success__v1 | "kiểu float" |
| 46 | sfx__ui__ding-success__v1 | "nối được" |
