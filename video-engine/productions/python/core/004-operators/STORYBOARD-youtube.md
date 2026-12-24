---
format: youtube
lesson: tracks/python/core/L0-beginner/004-operators/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.5s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bảy chia hai, bạn nhẩm ra ba chấm năm. Nhưng nếu đó là bảy chiếc bánh chia cho hai người thì sao? Python trả lời được cả hai kiểu."
- slots: {"hook.text": "7 / 2 hay 7 // 2?"}

## Scene 2 — Hứa

- type: title
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn tính được với bảy dấu toán, biết dấu nào làm trước, so sánh được hai giá trị, và ghép được nhiều điều kiện lại với nhau. Chỉ cần nhớ số và chuỗi ở bài trước."
- slots: {"title.kicker": "PYTHON #004", "title.title": "Máy tính toán thế nào", "title.sub": "tính → so sánh → ghép điều kiện"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Chia bánh cho hai người

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bắt đầu với chiếc bánh. Có bảy chiếc, chia cho hai người. Mỗi người được ba chiếc nguyên vẹn, và còn dư lại một chiếc. Bạn vừa làm hai phép tính mà Python có dấu riêng: chia lấy phần nguyên và lấy phần dư."
- slots: {"board.layout": "flow", "board.title": "Chia bánh cho hai người", "board.kicker": "VÍ DỤ", "board.items": [{"t": "7 bánh, 2 người", "at": "Có bảy chiếc", "icon": "data", "c": 1}, {"t": "Mỗi người 3", "at": "Mỗi người được ba", "icon": "people", "c": 1}, {"t": "Dư 1 chiếc", "at": "dư lại một chiếc", "icon": "warning", "c": "warn"}]}
- beats: "Có bảy chiếc" → 7 bánh, 2 người; "Mỗi người được ba" → Mỗi người 3; "dư lại một chiếc" → Dư 1 chiếc

## Scene 5 — Một dòng tính thử

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem một dòng thật. Đặt a bằng bảy, b bằng hai từ trước, rồi in a cộng b. Máy tìm giá trị của hai nhãn, cộng lại, và hiện số chín. Ký hiệu cộng ở giữa gọi là toán tử. Hai bên toán tử là hai thứ được đem ra tính."
- slots: {"board.layout": "chat", "board.title": "Một dòng tính thử", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "print(a + b)", "at": "in a cộng b", "who": "you"}, {"t": "9", "at": "hiện số chín", "who": "ai", "mark": "ok"}, {"t": "Dấu cộng là toán tử", "at": "gọi là toán tử", "who": "ai"}]}
- beats: "in a cộng b" → print(a + b); "hiện số chín" → 9; "gọi là toán tử" → Dấu cộng là toán tử

## Scene 6 — Ba phép quen

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba phép đầu bạn đã quen từ trường. Cộng là dấu cộng. Trừ là dấu trừ. Nhân thì Python viết bằng dấu sao, không dùng chữ x. Với bảy và hai, ta được chín, năm, và mười bốn. Kết quả đúng như bạn nhẩm trên giấy."
- slots: {"board.layout": "rows", "board.title": "Ba phép quen", "board.kicker": "PHÉP TÍNH", "board.items": [{"t": "+ cộng: 9", "at": "Cộng là", "icon": "check", "c": 1}, {"t": "- trừ: 5", "at": "Trừ là", "icon": "check", "c": 2}, {"t": "* nhân: 14", "at": "dấu sao", "icon": "check", "c": 3}]}
- beats: "Cộng là" → + cộng: 9; "Trừ là" → - trừ: 5; "dấu sao" → * nhân: 14

## Scene 7 — Đoán phép chia

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán trước khi nghe giải thích. Python có hai dấu chia. Bảy, một gạch chéo, hai ra số mấy? Bảy, hai gạch chéo liền nhau, hai ra số mấy? Hai đáp án khác nhau. Bấm dừng rồi ghi ra."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán phép chia", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "7 / 2 = ?", "at": "một gạch chéo", "icon": "question", "c": 2}, {"t": "7 // 2 = ?", "at": "hai gạch chéo", "icon": "question", "c": 3}]}
- beats: "một gạch chéo" → 7 / 2 = ?; "hai gạch chéo" → 7 // 2 = ?

## Scene 8 — Đáp án hai dấu chia

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một gạch chéo là chia lấy kết quả thật, ra ba chấm năm. Hai gạch chéo là chia lấy phần nguyên, ra ba, phần lẻ bỏ đi. Chiếc bánh nguyên của mỗi người chính là kết quả thứ hai này. Chọn dấu nào là tuỳ bạn cần con số kiểu gì."
- slots: {"board.layout": "versus", "board.title": "Đáp án hai dấu chia", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "/", "at": "Một gạch chéo", "icon": "pencil", "c": 2, "l": ["Kết quả thật", "7 / 2 = 3.5"]}, {"t": "//", "at": "Hai gạch chéo", "icon": "pencil", "c": 3, "l": ["Phần nguyên", "7 // 2 = 3"]}]}
- beats: "Một gạch chéo" → /; "Hai gạch chéo" → //
- sound: sfx__ui__ding-success__v1 @ "phần lẻ bỏ đi"

## Scene 9 — Phần dư

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chiếc bánh dư thì có dấu phần trăm. Nó trả lời câu hỏi chia xong còn thừa bao nhiêu. Bảy phần trăm hai ra một, vì bảy bằng hai nhân ba cộng thêm một. Nó không tính phần trăm giảm giá đâu. Chia vừa hết thì phần dư bằng không."
- slots: {"board.layout": "flow", "board.title": "Phần dư", "board.kicker": "PHÉP TÍNH", "board.items": [{"t": "Dấu %", "at": "có dấu phần trăm", "icon": "search"}, {"t": "Còn thừa bao nhiêu", "at": "còn thừa bao nhiêu", "icon": "question"}, {"t": "7 = 2 * 3 + 1", "at": "vì bảy bằng", "icon": "check", "c": "ok"}]}
- beats: "có dấu phần trăm" → Dấu %; "còn thừa bao nhiêu" → Còn thừa bao nhiêu; "vì bảy bằng" → 7 = 2 * 3 + 1

## Scene 10 — Lũy thừa

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phép cuối là lũy thừa, viết bằng hai dấu sao liền nhau. Bảy hai sao hai nghĩa là bảy nhân với chính nó, ra bốn mươi chín. Đủ bảy phép: cộng, trừ, nhân, hai loại chia, dư, và lũy thừa. Đừng nhầm với một dấu sao, vì đó là phép nhân."
- slots: {"board.layout": "flow", "board.title": "Lũy thừa", "board.kicker": "PHÉP TÍNH", "board.items": [{"t": "Hai dấu sao", "at": "hai dấu sao", "icon": "pencil"}, {"t": "7 ** 2", "at": "Bảy hai sao hai", "icon": "data", "c": 1}, {"t": "49", "at": "ra bốn mươi chín", "icon": "check", "c": "ok"}]}
- beats: "hai dấu sao" → Hai dấu sao; "Bảy hai sao hai" → 7 ** 2; "ra bốn mươi chín" → 49

## Scene 11 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu sao với hai dấu sao!"
- slots: {"react.pose": "point", "react.caption": "Thêm một *sao*, khác hẳn!"}

## Scene 12 — Chia hết vẫn lẻ

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có một chỗ hay làm người mới ngạc nhiên. Dấu chia một gạch lúc nào cũng trả ra số thập phân, kể cả khi chia hết. Bốn chia hai ra hai chấm không. Muốn số nguyên thì dùng hai gạch. Kiểu float này bạn đã gặp ở bài trước."
- slots: {"board.layout": "rows", "board.title": "Chia hết vẫn lẻ", "board.kicker": "CÁI BẪY", "board.items": [{"t": "/ luôn ra float", "at": "lúc nào cũng trả", "icon": "warning", "c": "warn"}, {"t": "4 / 2 = 2.0", "at": "Bốn chia hai ra", "icon": "data", "c": 1}, {"t": "4 // 2 = 2", "at": "dùng hai gạch", "icon": "check", "c": "ok"}]}
- beats: "lúc nào cũng trả" → / luôn ra float; "Bốn chia hai ra" → 4 / 2 = 2.0; "dùng hai gạch" → 4 // 2 = 2

## Scene 13 — Tiền cũng vậy

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ví dụ có tiền: chia bảy mươi nghìn đồng cho hai người bằng một gạch chéo. Máy hiện ba mươi lăm nghìn chấm không. Cái đuôi chấm không không phải lỗi, chỉ là dấu hiệu đây là số thập phân. Giá trị vẫn đúng, chỉ cách viết khác đi."
- slots: {"board.layout": "flow", "board.title": "Tiền cũng vậy", "board.kicker": "TRONG ĐỜI", "board.items": [{"t": "70000 / 2", "at": "chia bảy mươi nghìn", "icon": "money", "c": 1}, {"t": "35000.0", "at": "ba mươi lăm nghìn chấm không", "icon": "check", "c": "ok"}, {"t": "Đuôi .0 là float", "at": "Cái đuôi", "icon": "eye"}]}
- beats: "chia bảy mươi nghìn" → 70000 / 2; "ba mươi lăm nghìn chấm không" → 35000.0; "Cái đuôi" → Đuôi .0 là float

## Scene 14 — Ai làm trước

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi một dòng có nhiều dấu, máy làm theo thứ tự ưu tiên. Lũy thừa trước. Rồi tới nhân, chia, chia nguyên, phần dư. Cuối cùng mới cộng và trừ. Cùng hạng thì làm từ trái sang phải. Muốn đổi thứ tự thì dùng cặp ngoặc tròn."
- slots: {"board.layout": "rows", "board.title": "Ai làm trước", "board.kicker": "THỨ TỰ", "board.items": [{"t": "** trước", "at": "Lũy thừa trước", "icon": "key", "c": 1}, {"t": "rồi * / // %", "at": "tới nhân", "icon": "key", "c": 2}, {"t": "sau cùng + -", "at": "Cuối cùng mới", "icon": "key", "c": 3}, {"t": "Cùng hạng: trái sang phải", "at": "Cùng hạng", "icon": "repeat"}]}
- beats: "Lũy thừa trước" → ** trước; "tới nhân" → rồi * / // %; "Cuối cùng mới" → sau cùng + -; "Cùng hạng" → Cùng hạng: trái sang phải

## Scene 15 — Đoán thứ tự

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử nhé. Dòng thứ nhất: hai cộng ba nhân bốn. Dòng thứ hai: mở ngoặc hai cộng ba đóng ngoặc, rồi nhân bốn. Cùng ba con số mà kết quả khác nhau. Mỗi dòng ra bao nhiêu? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thứ tự", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "2 + 3 * 4", "at": "Dòng thứ nhất", "icon": "question", "c": 1}, {"t": "(2 + 3) * 4", "at": "Dòng thứ hai", "icon": "question", "c": 2}]}
- beats: "Dòng thứ nhất" → 2 + 3 * 4; "Dòng thứ hai" → (2 + 3) * 4

## Scene 16 — Đáp án thứ tự

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng đầu ra mười bốn, vì nhân làm trước, ba nhân bốn là mười hai rồi cộng hai. Dòng sau ra hai mươi, vì ngoặc được làm trước. Khi phân vân, cứ thêm ngoặc cho rõ ý. Người đọc code cũng đỡ phải đoán."
- slots: {"board.layout": "versus", "board.title": "Đáp án thứ tự", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không ngoặc", "at": "Dòng đầu", "icon": "pencil", "c": 5, "l": ["nhân trước", "ra 14"]}, {"t": "Có ngoặc", "at": "Dòng sau", "icon": "check", "c": "ok", "l": ["ngoặc trước", "ra 20"]}], "board.verdict": "Phân vân thì thêm ngoặc", "board.verdict_at": "thêm ngoặc"}
- beats: "Dòng đầu" → Không ngoặc; "Dòng sau" → Có ngoặc

## Scene 17 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng ba số mà lệch sáu!"
- slots: {"react.pose": "surprised", "react.caption": "Cùng số, *khác* kết quả!"}

## Scene 18 — Máy trả lời đúng sai

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới phép so sánh. Bạn đưa hai giá trị, máy trả lời True hoặc False, tức là đúng hoặc sai, kiểu bool ở bài trước. Hỏi mười có lớn hơn ba không, máy đáp True. Phép so sánh không đổi gì hai giá trị ban đầu."
- slots: {"board.layout": "flow", "board.title": "Máy trả lời đúng sai", "board.kicker": "SO SÁNH", "board.items": [{"t": "Hai giá trị", "at": "đưa hai giá trị", "icon": "data", "c": 1}, {"t": "10 > 3 ?", "at": "mười có lớn hơn ba", "icon": "question"}, {"t": "True", "at": "máy đáp True", "icon": "check", "c": "ok"}]}
- beats: "đưa hai giá trị" → Hai giá trị; "mười có lớn hơn ba" → 10 > 3 ?; "máy đáp True" → True

## Scene 19 — Các dấu so sánh

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có sáu dấu so sánh. Hai dấu bằng là bằng. Chấm than bằng là khác. Rồi nhỏ hơn, lớn hơn, nhỏ hơn hoặc bằng, và lớn hơn hoặc bằng. Hai dấu cuối viết dấu nhọn trước, dấu bằng sau. Cả sáu đều chỉ trả về đúng hoặc sai."
- slots: {"board.layout": "cards", "board.title": "Các dấu so sánh", "board.kicker": "BẢNG DẤU", "board.items": [{"t": "==", "s": "bằng", "at": "Hai dấu bằng là", "icon": "check", "c": 1}, {"t": "!=", "s": "khác", "at": "Chấm than bằng", "icon": "cross", "c": 2}, {"t": "<  >", "s": "nhỏ hơn, lớn hơn", "at": "Rồi nhỏ hơn", "icon": "scale", "c": 3}, {"t": "<=  >=", "s": "hoặc bằng", "at": "nhỏ hơn hoặc bằng", "icon": "scale", "c": 4}]}
- beats: "Hai dấu bằng là" → ==; "Chấm than bằng" → !=; "Rồi nhỏ hơn" → <  >; "nhỏ hơn hoặc bằng" → <=  >=

## Scene 20 — Gán hay hỏi

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cặp hay bị lẫn nhất là một dấu bằng và hai dấu bằng. Age bằng mười tám là đặt số mười tám vào tên age. Age bằng bằng mười tám là câu hỏi: age có bằng mười tám không? Nhìn số gạch là biết dòng đó làm gì."
- slots: {"board.layout": "versus", "board.title": "Gán hay hỏi", "board.kicker": "DỄ NHẦM", "board.items": [{"t": "age = 18", "at": "Age bằng mười tám", "icon": "pencil", "c": 6, "l": ["Đặt vào tên", "không trả đúng sai"]}, {"t": "age == 18", "at": "Age bằng bằng", "icon": "question", "c": 2, "l": ["Câu hỏi", "trả True hoặc False"]}]}
- beats: "Age bằng mười tám" → age = 18; "Age bằng bằng" → age == 18

## Scene 21 — Chọn một hay hai

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chọn giúp mình. Việc một: cất số điểm vào biến score. Việc hai: hỏi xem score có đúng bằng mười không. Việc nào dùng một dấu bằng, việc nào dùng hai? Bấm dừng rồi chọn. Đọc to thành câu sẽ thấy ngay."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Chọn một hay hai", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Cất điểm vào score", "at": "Việc một", "icon": "pencil", "c": 6}, {"t": "Score có bằng 10?", "at": "Việc hai", "icon": "question", "c": 2}, {"t": "= hay == ?", "at": "một dấu bằng", "icon": "question", "c": 6}]}
- beats: "Việc một" → Cất điểm vào score; "Việc hai" → Score có bằng 10?; "một dấu bằng" → = hay == ?

## Scene 22 — Đáp án gán hỏi

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cất vào biến thì một dấu bằng. Hỏi thì hai dấu bằng. Một mẹo nhớ: cần máy làm thì một dấu, cần máy trả lời thì hai dấu. Ở bài sau về câu lệnh if, bạn sẽ dùng dấu hỏi này suốt. Đây là chỗ người mới rất hay viết nhầm."
- slots: {"board.layout": "flow", "board.title": "Đáp án gán hỏi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "score = 10: cất", "at": "Cất vào biến", "icon": "pencil", "c": 6}, {"t": "score == 10: hỏi", "at": "Hỏi thì", "icon": "question", "c": 2}, {"t": "Làm: 1, trả lời: 2", "at": "mẹo nhớ", "icon": "bulb", "c": "ok"}]}
- beats: "Cất vào biến" → score = 10: cất; "Hỏi thì" → score == 10: hỏi; "mẹo nhớ" → Làm: 1, trả lời: 2
- sound: sfx__ui__ding-success__v1 @ "mẹo nhớ"

## Scene 23 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thiếu một gạch là đổi cả nghĩa!"
- slots: {"react.pose": "shrug", "react.caption": "Một gạch, *đổi nghĩa*!"}

## Scene 24 — Ghép điều kiện: and

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi cần nhiều điều kiện cùng lúc, Python có ba từ. Từ đầu là and, nghĩa là và. Kết quả chỉ đúng khi cả hai bên đều đúng. Một bên sai là cả câu sai, không có ngoại lệ. Giống như cửa cần đủ cả hai chìa mới mở."
- slots: {"board.layout": "flow", "board.title": "Ghép điều kiện: and", "board.kicker": "GHÉP", "board.items": [{"t": "and nghĩa là và", "at": "là and", "icon": "plug", "c": 1}, {"t": "Cả hai đúng: True", "at": "cả hai bên đều đúng", "icon": "check", "c": "ok"}, {"t": "Một bên sai: False", "at": "Một bên sai", "icon": "cross", "c": "err"}]}
- beats: "là and" → and nghĩa là và; "cả hai bên đều đúng" → Cả hai đúng: True; "Một bên sai" → Một bên sai: False

## Scene 25 — or và not

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Từ thứ hai là or, nghĩa là hoặc, chỉ cần một bên đúng là đủ. Từ thứ ba là not, nghĩa là không, nó lật ngược giá trị: đúng thành sai, sai thành đúng. Với or, chỉ khi cả hai đều sai thì mới sai."
- slots: {"board.layout": "versus", "board.title": "or và not", "board.kicker": "GHÉP", "board.items": [{"t": "or", "at": "là or", "icon": "plug", "c": 2, "l": ["Một bên đúng là đủ"]}, {"t": "not", "at": "là not", "icon": "repeat", "c": 3, "l": ["Lật ngược", "True thành False"]}]}
- beats: "là or" → or; "là not" → not

## Scene 26 — Đoán vé vào cửa

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn mười sáu tuổi, có vé trong tay. Điều kiện vào cửa là tuổi từ mười lăm trở lên, và có vé. Máy trả True hay False? Rồi giả sử bạn ấy quên vé thì sao? Bấm dừng. Xét từng điều kiện một rồi mới ghép."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vé vào cửa", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "age = 16, có vé", "at": "mười sáu tuổi", "icon": "person", "c": 1}, {"t": "age >= 15 and has_ticket", "at": "Điều kiện vào cửa", "icon": "key"}, {"t": "Quên vé thì sao?", "at": "quên vé", "icon": "question", "c": 6}]}
- beats: "mười sáu tuổi" → age = 16, có vé; "Điều kiện vào cửa" → age >= 15 and has_ticket; "quên vé" → Quên vé thì sao?

## Scene 27 — Đáp án vé

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có vé thì True, vì cả hai điều kiện đều đúng. Quên vé thì False, dù tuổi vẫn đủ, vì and đòi cả hai. Nếu điều kiện dùng or thay cho and, chỉ riêng tuổi đủ đã cho True. Đổi một từ ghép là đổi cả luật vào cửa."
- slots: {"board.layout": "versus", "board.title": "Đáp án vé", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Có vé", "at": "Có vé thì", "icon": "check", "c": "ok", "l": ["cả hai đúng", "True"]}, {"t": "Quên vé", "at": "Quên vé thì", "icon": "cross", "c": "err", "l": ["thiếu một bên", "False"]}]}
- beats: "Có vé thì" → Có vé; "Quên vé thì" → Quên vé

## Scene 28 — Thứ tự khi ghép

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghép nhiều thứ trong một dòng cũng có thứ tự. Tính số học trước, rồi so sánh, rồi mới tới not, sau đó and, cuối cùng là or. Bạn không cần thuộc lòng: thêm ngoặc là rõ. Ngoặc giúp cả máy lẫn người đọc cùng hiểu một ý."
- slots: {"board.layout": "flow", "board.title": "Thứ tự khi ghép", "board.kicker": "THỨ TỰ", "board.items": [{"t": "Số học", "at": "Tính số học", "icon": "data"}, {"t": "So sánh", "at": "rồi so sánh", "icon": "scale"}, {"t": "not, and, or", "at": "tới not", "icon": "plug"}, {"t": "Thêm ngoặc cho rõ", "at": "thêm ngoặc", "icon": "check", "c": "ok"}]}
- beats: "Tính số học" → Số học; "rồi so sánh" → So sánh; "tới not" → not, and, or; "thêm ngoặc" → Thêm ngoặc cho rõ

## Scene 29 — Khoảng tuổi

- type: board
- duration: 17.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử viết một điều kiện. Một người được tham gia khi tuổi từ mười lăm tới hai mươi lăm. Bạn viết dòng so sánh thế nào, và dùng từ nào để ghép hai phía? Bấm dừng và viết ra. Nhớ là cả số mười lăm và hai mươi lăm đều tính."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Khoảng tuổi", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Từ 15 tới 25", "at": "mười lăm tới hai mươi lăm", "icon": "calendar", "c": 1}, {"t": "Viết so sánh thế nào?", "at": "viết dòng so sánh", "icon": "question", "c": 1}, {"t": "and hay or?", "at": "dùng từ nào", "icon": "question", "c": 2}]}
- beats: "mười lăm tới hai mươi lăm" → Từ 15 tới 25; "viết dòng so sánh" → Viết so sánh thế nào?; "dùng từ nào" → and hay or?

## Scene 30 — Đáp án khoảng tuổi

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng and, vì phải thoả cả hai đầu: age lớn hơn hoặc bằng mười lăm, và age nhỏ hơn hoặc bằng hai mươi lăm. Python còn cho viết gộp kiểu toán học, mười lăm, age, hai mươi lăm trên một dòng. Chưa quen thì cứ viết kiểu có and cho rõ."
- slots: {"board.layout": "rows", "board.title": "Đáp án khoảng tuổi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "age >= 15", "at": "age lớn hơn hoặc bằng", "icon": "check", "c": "ok"}, {"t": "and age <= 25", "at": "age nhỏ hơn hoặc bằng", "icon": "check", "c": "ok"}, {"t": "15 <= age <= 25", "at": "viết gộp", "icon": "bulb", "c": 2}]}
- beats: "age lớn hơn hoặc bằng" → age >= 15; "age nhỏ hơn hoặc bằng" → and age <= 25; "viết gộp" → 15 <= age <= 25
- sound: sfx__ui__ding-success__v1 @ "viết gộp"

## Scene 31 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết như toán mà máy cũng hiểu!"
- slots: {"react.pose": "cheer", "react.caption": "Máy hiểu kiểu *toán*!"}

## Scene 32 — Đoán bốn dòng

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm một lượt đoán. Cho a bằng chín, b bằng bốn. In a hai gạch chéo b, rồi a phần trăm b, rồi a một gạch chéo b. Dòng cuối hỏi a lớn hơn b, và b khác không. Bốn dòng hiện gì? Bấm dừng và đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bốn dòng", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Dòng 1: chia nguyên", "at": "In a hai gạch", "icon": "question", "c": 1}, {"t": "Dòng 2: lấy phần dư", "at": "rồi a phần trăm", "icon": "question", "c": 2}, {"t": "Dòng 3: chia một gạch", "at": "a một gạch chéo", "icon": "question", "c": 3}, {"t": "Dòng 4: hai điều kiện", "at": "Dòng cuối hỏi", "icon": "question", "c": 6}]}
- beats: "In a hai gạch" → Dòng 1: chia nguyên; "rồi a phần trăm" → Dòng 2: lấy phần dư; "a một gạch chéo" → Dòng 3: chia một gạch; "Dòng cuối hỏi" → Dòng 4: hai điều kiện

## Scene 33 — Đáp án bốn dòng

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bốn dòng lần lượt là: hai, một, hai chấm hai lăm, và cuối cùng là True. Chín chia nguyên bốn được hai, còn dư một. Chia một gạch thì ra số thập phân. Dòng cuối đúng cả hai vế nên and trả True."
- slots: {"board.layout": "rows", "board.title": "Đáp án bốn dòng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Dòng 1: 2", "at": "lần lượt là", "icon": "data", "c": 1}, {"t": "Dòng 2: 1", "at": "một", "icon": "data", "c": 2}, {"t": "Dòng 3: 2.25", "at": "hai chấm hai lăm", "icon": "data", "c": 3}, {"t": "Dòng 4: True", "at": "cuối cùng", "icon": "check", "c": "ok"}]}
- beats: "lần lượt là" → Dòng 1: 2; "một" → Dòng 2: 1; "hai chấm hai lăm" → Dòng 3: 2.25; "cuối cùng" → Dòng 4: True
- sound: sfx__ui__ding-success__v1 @ "trả True"

## Scene 34 — Đổi độ C sang F

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một công thức thật: đổi độ C sang độ F. Lấy độ C nhân chín, chia năm, rồi cộng ba mươi hai. Với ba mươi độ C, máy ra tám mươi sáu chấm không. Nhân chia làm trước nên không cần ngoặc."
- slots: {"board.layout": "flow", "board.title": "Đổi độ C sang F", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "C * 9 / 5 + 32", "at": "Lấy độ C", "icon": "pencil"}, {"t": "Ra 86.0 độ F", "at": "tám mươi sáu chấm không", "icon": "check", "c": "ok"}, {"t": "Nhân chia trước", "at": "Nhân chia làm trước", "icon": "key"}]}
- beats: "Lấy độ C" → C * 9 / 5 + 32; "tám mươi sáu chấm không" → Ra 86.0 độ F; "Nhân chia làm trước" → Nhân chia trước

## Scene 35 — Tính hoá đơn

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm một bài. Món hàng giá một trăm hai mươi, mua ba cái. Tổng tiền là giá nhân số lượng, được ba trăm sáu mươi. Giờ chia đều cho năm người, ra bao nhiêu và còn dư mấy? Ba dấu chia sẽ trả lời ba câu hỏi khác nhau."
- slots: {"board.layout": "flow", "board.title": "Tính hoá đơn", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "price = 120", "at": "giá một trăm hai mươi", "icon": "money", "c": 1}, {"t": "quantity = 3", "at": "mua ba cái", "icon": "data", "c": 1}, {"t": "total = 360", "at": "được ba trăm sáu mươi", "icon": "check", "c": "ok"}]}
- beats: "giá một trăm hai mươi" → price = 120; "mua ba cái" → quantity = 3; "được ba trăm sáu mươi" → total = 360

## Scene 36 — Đoán ba phép

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Với tổng ba trăm sáu mươi chia cho năm, hãy đoán ba kết quả. Một gạch chéo ra gì? Hai gạch chéo ra gì? Dấu phần trăm ra gì? Chú ý cái đuôi của kết quả đầu tiên. Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ba phép", "board.kicker": "THỬ NGAY", "board.items": [{"t": "total / 5", "at": "Một gạch chéo", "icon": "question", "c": 1}, {"t": "total // 5", "at": "Hai gạch chéo", "icon": "question", "c": 2}, {"t": "total % 5", "at": "Dấu phần trăm", "icon": "question", "c": 3}]}
- beats: "Một gạch chéo" → total / 5; "Hai gạch chéo" → total // 5; "Dấu phần trăm" → total % 5

## Scene 37 — Đáp án ba phép

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một gạch chéo ra bảy mươi hai chấm không. Hai gạch chéo ra bảy mươi hai. Phần dư ra không, vì chia vừa hết. Nếu tổng là ba trăm sáu mươi hai thì phần dư sẽ là hai. Ba kết quả đến từ cùng hai con số."
- slots: {"board.layout": "rows", "board.title": "Đáp án ba phép", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "72.0", "at": "bảy mươi hai chấm không", "icon": "check", "c": 1}, {"t": "72", "at": "ra bảy mươi hai", "icon": "check", "c": 2}, {"t": "dư 0", "at": "Phần dư ra không", "icon": "check", "c": 3}]}
- beats: "bảy mươi hai chấm không" → 72.0; "ra bảy mươi hai" → 72; "Phần dư ra không" → dư 0
- sound: sfx__ui__ding-success__v1 @ "chia vừa hết"

## Scene 38 — Đổi giờ ra ngày

- type: board
- duration: 17.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bài nữa dùng đúng hai dấu vừa học. Bạn có năm mươi giờ, muốn đổi ra mấy ngày và lẻ mấy giờ. Một ngày hai mươi bốn giờ. Dùng phép nào cho số ngày, phép nào cho số giờ lẻ? Bấm dừng. Nghĩ lại chuyện chia bánh là ra."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đổi giờ ra ngày", "board.kicker": "THỬ NGAY", "board.items": [{"t": "50 giờ", "at": "năm mươi giờ", "icon": "clock", "c": 1}, {"t": "Số ngày: phép nào?", "at": "phép nào cho số ngày", "icon": "question", "c": 1}, {"t": "Giờ lẻ: phép nào?", "at": "số giờ lẻ", "icon": "question", "c": 2}]}
- beats: "năm mươi giờ" → 50 giờ; "phép nào cho số ngày" → Số ngày: phép nào?; "số giờ lẻ" → Giờ lẻ: phép nào?

## Scene 39 — Đáp án giờ

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số ngày dùng hai gạch chéo: năm mươi chia nguyên hai mươi bốn được hai. Giờ lẻ dùng phần trăm: năm mươi chia hai mươi bốn còn dư hai. Vậy năm mươi giờ là hai ngày hai giờ. Đổi phút ra giờ cũng làm y cách này."
- slots: {"board.layout": "flow", "board.title": "Đáp án giờ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "50 // 24 = 2", "at": "Số ngày dùng", "icon": "data", "c": 1}, {"t": "50 % 24 = 2", "at": "Giờ lẻ dùng", "icon": "data", "c": 2}, {"t": "2 ngày 2 giờ", "at": "Vậy năm mươi giờ", "icon": "check", "c": "ok"}]}
- beats: "Số ngày dùng" → 50 // 24 = 2; "Giờ lẻ dùng" → 50 % 24 = 2; "Vậy năm mươi giờ" → 2 ngày 2 giờ
- sound: sfx__ui__ding-success__v1 @ "hai ngày hai giờ"

## Scene 40 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai dấu đủ đổi cả đồng hồ!"
- slots: {"react.pose": "happy", "react.caption": "Hai dấu, đổi được *giờ*!"}

## Scene 41 — Đoán or và not

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm một lượt với bạn mười sáu tuổi có vé. Câu một: tuổi từ mười tám trở lên, hoặc có vé. Câu hai: not, đặt trước chuyện có vé. Mỗi câu máy trả True hay False? Bấm dừng và trả lời cả hai."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán or và not", "board.kicker": "THỬ NGAY", "board.items": [{"t": "age >= 18 or has_ticket", "at": "Câu một", "icon": "question", "c": 1}, {"t": "not has_ticket", "at": "Câu hai", "icon": "question", "c": 2}]}
- beats: "Câu một" → age >= 18 or has_ticket; "Câu hai" → not has_ticket

## Scene 42 — Đáp án or và not

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu một ra True. Tuổi chưa đủ mười tám, nhưng có vé, mà or chỉ cần một bên đúng. Câu hai ra False, vì có vé đang là True, not lật nó ngược lại thành False. Đọc từng phần một là ra."
- slots: {"board.layout": "versus", "board.title": "Đáp án or và not", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "or", "at": "Câu một ra", "icon": "check", "c": "ok", "l": ["một bên đúng là đủ", "True"]}, {"t": "not", "at": "Câu hai ra", "icon": "repeat", "c": 3, "l": ["lật True", "False"]}]}
- beats: "Câu một ra" → or; "Câu hai ra" → not
- sound: sfx__ui__ding-success__v1 @ "một bên đúng"

## Scene 43 — Chia cho số không

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới lỗi. Viết mười chia cho không, máy báo Zero Division Error, nghĩa là chia cho số không. Không có số nào nhân với không ra mười cả. Trước khi chia, hãy kiểm tra số chia khác không. Chương trình dừng lại ngay ở dòng đó."
- slots: {"board.layout": "chat", "board.title": "Chia cho số không", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "print(10 / 0)", "at": "mười chia cho không", "who": "you", "mark": "err"}, {"t": "ZeroDivisionError: division by zero", "at": "Zero Division Error", "who": "ai", "mark": "err"}, {"t": "Kiểm tra số chia trước", "at": "kiểm tra số chia", "who": "you", "mark": "ok"}]}
- beats: "mười chia cho không" → print(10 / 0); "Zero Division Error" → ZeroDivisionError: division by zero; "kiểm tra số chia" → Kiểm tra số chia trước
- sound: sfx__ui__error-buzz__v1 @ "Zero Division Error"

## Scene 44 — Tìm lỗi phép trừ

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tìm lỗi nhé. Một dòng lấy chuỗi mười trừ đi số ba. Máy không làm. Nó báo tên lỗi gì, và bạn sửa thế nào để ra bảy? Nghĩ tới kiểu dữ liệu của từng bên rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tìm lỗi phép trừ", "board.kicker": "TÌM LỖI", "board.items": [{"t": "print(\"10\" - 3)", "at": "Một dòng lấy chuỗi", "icon": "search", "c": 6}, {"t": "Lỗi gì?", "at": "tên lỗi gì", "icon": "question", "c": 1}, {"t": "Sửa để ra 7?", "at": "sửa thế nào", "icon": "pencil", "c": 2}]}
- beats: "Một dòng lấy chuỗi" → print("10" - 3); "tên lỗi gì" → Lỗi gì?; "sửa thế nào" → Sửa để ra 7?

## Scene 45 — Đáp án phép trừ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi là Type Error, vì chuỗi không trừ được với số. Sửa bằng cách đưa chuỗi mười vào lệnh int rồi mới trừ, ra bảy. So sánh chuỗi mười với số năm cũng lỗi y như vậy. Python không tự đổi chữ thành số giùm bạn."
- slots: {"board.layout": "flow", "board.title": "Đáp án phép trừ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "TypeError", "at": "Lỗi là Type Error", "icon": "warning", "c": "err"}, {"t": "int(\"10\") - 3 = 7", "at": "lệnh int", "icon": "check", "c": "ok"}, {"t": "\"10\" > 5 cũng lỗi", "at": "So sánh chuỗi", "icon": "cross", "c": "err"}]}
- beats: "Lỗi là Type Error" → TypeError; "lệnh int" → int("10") - 3 = 7; "So sánh chuỗi" → "10" > 5 cũng lỗi
- sound: sfx__ui__ding-success__v1 @ "ra bảy"

## Scene 46 — Ôn nhanh

- type: board
- duration: 16.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Dấu nào lấy phần dư? Một dấu bằng và hai dấu bằng khác nhau chỗ nào? Và and đúng khi nào? Trả lời thành tiếng, sai chỗ nào thì tua lại đúng chỗ đó. Câu nào còn ngập ngừng thì đó là chỗ nên gõ thử."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Dấu nào lấy dư?", "at": "lấy phần dư", "icon": "question", "c": 1}, {"t": "= khác == ra sao?", "at": "Một dấu bằng", "icon": "question", "c": 2}, {"t": "and đúng khi nào?", "at": "and đúng khi", "icon": "question", "c": 3}]}
- beats: "lấy phần dư" → Dấu nào lấy dư?; "Một dấu bằng" → = khác == ra sao?; "and đúng khi" → and đúng khi nào?

## Scene 47 — Tóm lại

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Một gạch chéo ra số thập phân, hai gạch lấy phần nguyên, phần trăm lấy dư. Nhân chia làm trước cộng trừ. Một dấu bằng để gán, hai để hỏi. Và and, or, not ghép điều kiện. Chỗ nào chưa chắc thì gõ thử, máy trả lời ngay."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "/  //  %", "at": "Một gạch chéo", "icon": "data"}, {"t": "Nhân chia trước", "at": "Nhân chia làm", "icon": "key"}, {"t": "= gán, == hỏi", "at": "để gán", "icon": "question"}, {"t": "and, or, not", "at": "ghép điều kiện", "icon": "plug"}]}
- beats: "Một gạch chéo" → /  //  %; "Nhân chia làm" → Nhân chia trước; "để gán" → = gán, == hỏi; "ghép điều kiện" → and, or, not

## Scene 48 — Bài tiếp

- type: cta
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã tính và so sánh được. Bài tiếp theo, mình đi sâu vào chuỗi: lấy từng chữ, cắt một đoạn, và chèn giá trị vào câu. Nhớ gõ thử hai dấu chia trước nhé, rồi đổi số mà xem. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Chuỗi"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__ding-success__v1 | "phần lẻ bỏ đi" |
| 22 | sfx__ui__ding-success__v1 | "mẹo nhớ" |
| 30 | sfx__ui__ding-success__v1 | "viết gộp" |
| 33 | sfx__ui__ding-success__v1 | "trả True" |
| 37 | sfx__ui__ding-success__v1 | "chia vừa hết" |
| 39 | sfx__ui__ding-success__v1 | "hai ngày hai giờ" |
| 42 | sfx__ui__ding-success__v1 | "một bên đúng" |
| 43 | sfx__ui__error-buzz__v1 | "Zero Division Error" |
| 45 | sfx__ui__ding-success__v1 | "ra bảy" |
