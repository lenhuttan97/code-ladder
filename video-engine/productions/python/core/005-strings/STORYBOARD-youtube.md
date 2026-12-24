---
format: youtube
lesson: tracks/python/core/L0-beginner/005-strings/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có một mã thẻ, gồm chữ, năm, và số thứ tự dính liền nhau. Làm sao bảo máy lấy riêng ra phần năm mà không phải gõ lại bằng tay?"
- slots: {"hook.text": "Cắt chuỗi kiểu gì?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn đếm được độ dài một chuỗi, lấy ra từng chữ hay một đoạn, nối và so sánh chuỗi, chèn giá trị vào câu, và sửa được lỗi hay gặp. Bạn chỉ cần nhớ chuỗi là chữ đặt trong nháy."
- slots: {"title.kicker": "PYTHON #005", "title.title": "Cắt, nối, chèn chữ", "title.sub": "lấy chữ → ghép chữ → chèn giá trị"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Đoàn tàu đánh số

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hình dung một đoàn tàu đánh số. Một chuỗi là các ký tự xếp liên tiếp, mỗi ký tự ngồi một toa. Bạn gọi đúng số toa thì lấy được đúng ký tự đó. Toa đầu tiên mang số không, không phải số một."
- slots: {"board.layout": "flow", "board.title": "Đoàn tàu đánh số", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Chuỗi: đoàn tàu", "at": "một đoàn tàu", "icon": "data"}, {"t": "Mỗi ký tự một toa", "at": "mỗi ký tự ngồi", "icon": "file", "c": 1}, {"t": "Toa đầu: số 0", "at": "mang số không", "icon": "target", "c": "warn"}]}
- beats: "một đoàn tàu" → Chuỗi: đoàn tàu; "mỗi ký tự ngồi" → Mỗi ký tự một toa; "mang số không" → Toa đầu: số 0

## Scene 5 — Một dòng lấy chữ

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem một dòng thật. Biến word đang giữ chuỗi Python. Bạn in word, rồi mở ngoặc vuông, số không, đóng ngoặc. Máy đi tới toa số không và trả ra chữ P. Con số trong ngoặc vuông gọi là chỉ số. Nhớ là dùng ngoặc vuông, không phải ngoặc tròn."
- slots: {"board.layout": "chat", "board.title": "Một dòng lấy chữ", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "print(word[0])", "at": "Bạn in word", "who": "you"}, {"t": "P", "at": "trả ra chữ P", "who": "ai", "mark": "ok"}, {"t": "Số trong [ ] là chỉ số", "at": "gọi là chỉ số", "who": "ai"}]}
- beats: "Bạn in word" → print(word[0]); "trả ra chữ P" → P; "gọi là chỉ số" → Số trong [ ] là chỉ số

## Scene 6 — Chuỗi Python từng toa

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xếp cả từ Python lên tàu. P ở số không. y ở số một. t ở số hai. h ở số ba. o ở số bốn. Và n ở số năm. Sáu chữ, nhưng số cuối cùng chỉ là năm, vì đếm từ không."
- slots: {"board.layout": "rows", "board.title": "Chuỗi Python từng toa", "board.kicker": "BẢN ĐỒ", "board.items": [{"t": "P: 0, y: 1", "at": "P ở số không", "icon": "data", "c": 1}, {"t": "t: 2, h: 3", "at": "t ở số hai", "icon": "data", "c": 1}, {"t": "o: 4, n: 5", "at": "o ở số bốn", "icon": "data", "c": 1}, {"t": "Sáu chữ, số cuối là 5", "at": "Sáu chữ", "icon": "warning", "c": "warn"}]}
- beats: "P ở số không" → P: 0, y: 1; "t ở số hai" → t: 2, h: 3; "o ở số bốn" → o: 4, n: 5; "Sáu chữ" → Sáu chữ, số cuối là 5

## Scene 7 — Độ dài bằng len

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn biết chuỗi dài bao nhiêu, gọi lệnh len, đặt chuỗi vào trong ngoặc tròn. Với Python, máy đáp sáu. Nhớ giữ hai con số này tách nhau: độ dài là sáu, còn toa cuối mang số năm. Dấu cách nằm trong chuỗi cũng được tính là một ký tự."
- slots: {"board.layout": "flow", "board.title": "Độ dài bằng len", "board.kicker": "CÔNG CỤ", "board.items": [{"t": "len(word)", "at": "gọi lệnh len", "icon": "search"}, {"t": "Độ dài: 6", "at": "máy đáp sáu", "icon": "data", "c": 1}, {"t": "Toa cuối: 5", "at": "toa cuối mang", "icon": "target", "c": "warn"}]}
- beats: "gọi lệnh len" → len(word); "máy đáp sáu" → Độ dài: 6; "toa cuối mang" → Toa cuối: 5

## Scene 8 — Đoán chữ ở số hai

- type: board
- duration: 15s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử ngay với một từ khác: Code. Bạn yêu cầu chữ ở chỉ số hai. Nhiều người trả lời chữ o, vì đếm từ một. Còn máy đếm từ không thì ra chữ gì? Lẩm nhẩm từng toa, bấm dừng và chốt đáp án."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán chữ ở số hai", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "word = \"Code\"", "at": "một từ khác", "icon": "search", "c": 6}, {"t": "Đếm từ 1: o?", "at": "đếm từ một", "icon": "question", "c": 5}, {"t": "Đếm từ 0: chữ gì?", "at": "máy đếm từ không", "icon": "question", "c": 2}]}
- beats: "một từ khác" → word = "Code"; "đếm từ một" → Đếm từ 1: o?; "máy đếm từ không" → Đếm từ 0: chữ gì?

## Scene 9 — Đáp án chữ d

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là chữ d. Đếm lại: không là C, một là o, hai là d. Ai trả lời o là đã đếm từ một, thói quen ngoài đời. Trong chuỗi, toa đầu luôn là số không. Đếm chậm trên đầu ngón tay, bắt đầu bằng số không."
- slots: {"board.layout": "big", "board.title": "Đáp án chữ d", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "d", "s": "0 C, 1 o, 2 d", "at": "Là chữ d", "c": "ok"}]}
- beats: "Là chữ d" → d
- sound: sfx__ui__ding-success__v1 @ "Là chữ d"

## Scene 10 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lệch một toa là sai chữ!"
- slots: {"react.pose": "oops", "react.caption": "Lệch một *toa* là sai!"}

## Scene 11 — Đếm ngược

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn lấy chữ cuối mà chuỗi dài, đếm xuôi rất mệt. Python cho đếm ngược bằng số âm. Âm một là ký tự cuối cùng. Âm hai là ký tự kế cuối. Với Python, âm một cho chữ n. Không có âm không, vì đếm ngược bắt đầu ở âm một."
- slots: {"board.layout": "rows", "board.title": "Đếm ngược", "board.kicker": "CHỈ SỐ ÂM", "board.items": [{"t": "Số âm: đếm từ cuối", "at": "đếm ngược bằng số âm", "icon": "repeat"}, {"t": "-1: chữ cuối", "at": "Âm một là", "icon": "target", "c": 1}, {"t": "-2: kế cuối", "at": "Âm hai là", "icon": "target", "c": 1}, {"t": "word[-1] → n", "at": "cho chữ n", "icon": "check", "c": "ok"}]}
- beats: "đếm ngược bằng số âm" → Số âm: đếm từ cuối; "Âm một là" → -1: chữ cuối; "Âm hai là" → -2: kế cuối; "cho chữ n" → word[-1] → n

## Scene 12 — Đoán âm sáu

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán tiếp. Chuỗi Python có sáu chữ. Nếu bạn hỏi chữ ở vị trí âm sáu thì máy trả chữ nào, hay báo lỗi? Đếm ngược từ cuối, từng bước một, rồi bấm dừng và nói đáp án."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán âm sáu", "board.kicker": "THỬ NGAY", "board.items": [{"t": "word[-6]", "at": "vị trí âm sáu", "icon": "search", "c": 6}, {"t": "Chữ nào?", "at": "trả chữ nào", "icon": "question", "c": 1}, {"t": "Hay lỗi?", "at": "hay báo lỗi", "icon": "question", "c": 2}]}
- beats: "vị trí âm sáu" → word[-6]; "trả chữ nào" → Chữ nào?; "hay báo lỗi" → Hay lỗi?

## Scene 13 — Đáp án âm sáu

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là chữ P, chữ đầu tiên. Âm một là n, rồi lùi dần qua o, h, t, y, tới P là âm sáu. Vậy chữ đầu có hai tên gọi: số không nếu đếm xuôi, âm sáu nếu đếm ngược. Chọn cách nào là tuỳ cách nào đỡ phải đếm."
- slots: {"board.layout": "flow", "board.title": "Đáp án âm sáu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Âm 1: n", "at": "Âm một là n", "icon": "data", "c": 1}, {"t": "Lùi dần", "at": "lùi dần", "icon": "repeat"}, {"t": "Âm 6: P", "at": "tới P là", "icon": "check", "c": "ok"}]}
- beats: "Âm một là n" → Âm 1: n; "lùi dần" → Lùi dần; "tới P là" → Âm 6: P
- sound: sfx__ui__ding-success__v1 @ "chữ đầu có hai tên"

## Scene 14 — Vượt quá thì sao

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn nếu gọi toa không tồn tại? Chuỗi Python dài sáu, bạn đòi chữ ở số mười. Máy báo Index Error, nghĩa là chỉ số nằm ngoài chuỗi. Dùng số trong phạm vi, hoặc âm một để lấy chữ cuối. Chương trình dừng ngay ở dòng đó."
- slots: {"board.layout": "chat", "board.title": "Vượt quá thì sao", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "word[10]", "at": "đòi chữ ở số mười", "who": "you", "mark": "err"}, {"t": "IndexError: string index out of range", "at": "Máy báo Index Error", "who": "ai", "mark": "err"}, {"t": "Dùng word[-1]", "at": "hoặc âm một", "who": "you", "mark": "ok"}]}
- beats: "đòi chữ ở số mười" → word[10]; "Máy báo Index Error" → IndexError: string index out of range; "hoặc âm một" → Dùng word[-1]
- sound: sfx__ui__error-buzz__v1 @ "Index Error"

## Scene 15 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Toa số mười làm gì có thật!"
- slots: {"react.pose": "shrug", "react.caption": "Làm gì có *toa 10*!"}

## Scene 16 — Cắt một đoạn

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lấy được từng chữ rồi, giờ lấy cả đoạn. Trong ngoặc vuông, viết số bắt đầu, dấu hai chấm, rồi số dừng. Máy lấy từ toa bắt đầu tới trước toa dừng. Toa dừng thì không được lấy. Kết quả cắt ra cũng là một chuỗi."
- slots: {"board.layout": "flow", "board.title": "Cắt một đoạn", "board.kicker": "CẮT CHUỖI", "board.items": [{"t": "word[a:b]", "at": "viết số bắt đầu", "icon": "pencil"}, {"t": "Lấy từ toa a", "at": "từ toa bắt đầu", "icon": "check", "c": "ok"}, {"t": "Dừng trước toa b", "at": "tới trước toa dừng", "icon": "warning", "c": "warn"}]}
- beats: "viết số bắt đầu" → word[a:b]; "từ toa bắt đầu" → Lấy từ toa a; "tới trước toa dừng" → Dừng trước toa b

## Scene 17 — Đoán đoạn đầu

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán thử trước khi nghe. Chuỗi Python, cắt từ không tới hai. Bạn nghĩ máy trả ra hai chữ hay ba chữ? Cụ thể là Py, hay Pyt? Nhớ câu dừng trước số dừng, bấm dừng rồi chọn."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán đoạn đầu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "word[0:2]", "at": "cắt từ không tới hai", "icon": "search", "c": 6}, {"t": "Py?", "at": "là Py", "icon": "question", "c": 1}, {"t": "Hay Pyt?", "at": "hay Pyt", "icon": "question", "c": 2}]}
- beats: "cắt từ không tới hai" → word[0:2]; "là Py" → Py?; "hay Pyt" → Hay Pyt?

## Scene 18 — Đáp án đoạn đầu

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là Py, hai chữ. Máy lấy toa không và toa một, tới số hai thì dừng và không lấy toa đó. Một cách nhẩm nhanh: lấy số dừng trừ số bắt đầu là ra số chữ. Muốn lấy cả toa hai thì số dừng phải là ba."
- slots: {"board.layout": "big", "board.title": "Đáp án đoạn đầu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Py", "s": "toa 0 và 1, không có toa 2", "at": "Là Py", "c": "ok"}]}
- beats: "Là Py" → Py
- sound: sfx__ui__ding-success__v1 @ "Là Py"

## Scene 19 — Bỏ trống một đầu

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có thể bỏ trống một đầu. Để trống số bắt đầu, máy lấy từ đầu chuỗi. Để trống số dừng, máy lấy tới hết. Ví dụ dấu hai chấm rồi số ba cho ra Pyt, ba chữ đầu. Viết kiểu này đỡ phải đếm cả chuỗi."
- slots: {"board.layout": "rows", "board.title": "Bỏ trống một đầu", "board.kicker": "VIẾT TẮT", "board.items": [{"t": "[:3] từ đầu", "at": "Để trống số bắt đầu", "icon": "check", "c": "ok"}, {"t": "[1:] tới hết", "at": "Để trống số dừng", "icon": "check", "c": "ok"}, {"t": "word[:3] → Pyt", "at": "cho ra Pyt", "icon": "data", "c": 1}]}
- beats: "Để trống số bắt đầu" → [:3] từ đầu; "Để trống số dừng" → [1:] tới hết; "cho ra Pyt" → word[:3] → Pyt

## Scene 20 — Cắt quá đuôi

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có một chỗ lạ. Lấy một chữ ở số mười thì lỗi, nhưng cắt một đoạn tới số mười thì không sao. Máy chỉ lấy tới hết chuỗi rồi thôi. Một bên đòi đúng một toa, một bên chỉ xin một khúc. Nhớ khác biệt này khi đọc lỗi."
- slots: {"board.layout": "versus", "board.title": "Cắt quá đuôi", "board.kicker": "CÁI BẪY", "board.items": [{"t": "Lấy một chữ", "at": "Lấy một chữ", "icon": "cross", "c": "err", "l": ["word[10]", "IndexError"]}, {"t": "Cắt một đoạn", "at": "cắt một đoạn", "icon": "check", "c": "ok", "l": ["word[:10]", "ra cả chuỗi"]}]}
- beats: "Lấy một chữ" → Lấy một chữ; "cắt một đoạn" → Cắt một đoạn

## Scene 21 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cắt lố mà máy vẫn chiều!"
- slots: {"react.pose": "surprised", "react.caption": "Cắt lố vẫn *được*!"}

## Scene 22 — Cắt mã thẻ

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Quay lại mã thẻ lúc đầu: AB, gạch, hai nghìn không trăm hai mươi sáu, gạch, không bảy. Đếm từ không, kể cả dấu gạch: A là không, B là một, gạch là hai, số hai đầu tiên của năm là ba. Dấu gạch cũng chiếm một toa như mọi ký tự khác."
- slots: {"board.layout": "flow", "board.title": "Cắt mã thẻ", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "AB-2026-07", "at": "mã thẻ", "icon": "file", "c": 1}, {"t": "Đếm cả dấu gạch", "at": "kể cả dấu gạch", "icon": "warning", "c": "warn"}, {"t": "Năm bắt đầu ở 3", "at": "là ba", "icon": "target", "c": 1}]}
- beats: "mã thẻ" → AB-2026-07; "kể cả dấu gạch" → Đếm cả dấu gạch; "là ba" → Năm bắt đầu ở 3

## Scene 23 — Đoán hai lát cắt

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn. Lát thứ nhất phải lấy đúng phần năm, bạn viết từ số mấy tới số mấy? Lát thứ hai lấy hai ký tự cuối, dùng số âm thế nào? Viết hai cặp ngoặc vuông ra giấy, rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai lát cắt", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Phần năm: từ đâu tới đâu?", "at": "Lát thứ nhất", "icon": "question", "c": 1}, {"t": "Hai ký tự cuối: viết sao?", "at": "Lát thứ hai", "icon": "question", "c": 2}]}
- beats: "Lát thứ nhất" → Phần năm: từ đâu tới đâu?; "Lát thứ hai" → Hai ký tự cuối: viết sao?

## Scene 24 — Đáp án mã thẻ

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phần năm là từ ba tới bảy, vì dừng trước toa bảy, máy lấy đúng bốn chữ số. Hai ký tự cuối là âm hai, dấu hai chấm, bỏ trống đầu sau, được không bảy. Không cần gõ lại năm bằng tay nữa."
- slots: {"board.layout": "rows", "board.title": "Đáp án mã thẻ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "code[3:7] → 2026", "at": "từ ba tới bảy", "icon": "check", "c": "ok"}, {"t": "code[-2:] → 07", "at": "Hai ký tự cuối là", "icon": "check", "c": "ok"}]}
- beats: "từ ba tới bảy" → code[3:7] → 2026; "Hai ký tự cuối là" → code[-2:] → 07
- sound: sfx__ui__ding-success__v1 @ "được không bảy"

## Scene 25 — Đếm cả mã thẻ

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn mã thẻ đó, thêm một câu nữa. Gọi lệnh len cho cả mã thì ra số mấy? Nhớ nghĩ xem hai dấu gạch có được đếm hay không. Đếm thử trong đầu, rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đếm cả mã thẻ", "board.kicker": "THỬ NGAY", "board.items": [{"t": "len(code) = ?", "at": "Gọi lệnh len", "icon": "question", "c": 1}, {"t": "Dấu gạch có đếm?", "at": "hai dấu gạch", "icon": "question", "c": 2}]}
- beats: "Gọi lệnh len" → len(code) = ?; "hai dấu gạch" → Dấu gạch có đếm?

## Scene 26 — Đáp án cả mã

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Len ra mười, vì hai chữ cái, bốn chữ số của năm, hai số cuối, và hai dấu gạch đều được đếm. Mỗi ký tự chiếm một toa, kể cả dấu. Gõ thử dòng len này trên máy để kiểm lại."
- slots: {"board.layout": "flow", "board.title": "Đáp án cả mã", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "len(code) = 10", "at": "Len ra mười", "icon": "data", "c": 1}, {"t": "Gạch cũng được đếm", "at": "hai dấu gạch", "icon": "warning", "c": "warn"}, {"t": "Mỗi ký tự một toa", "at": "Mỗi ký tự", "icon": "check", "c": "ok"}]}
- beats: "Len ra mười" → len(code) = 10; "hai dấu gạch" → Gạch cũng được đếm; "Mỗi ký tự" → Mỗi ký tự một toa
- sound: sfx__ui__ding-success__v1 @ "kể cả dấu"

## Scene 27 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dấu gạch cũng được đếm luôn!"
- slots: {"react.pose": "point", "react.caption": "Dấu gạch cũng *được đếm*!"}

## Scene 28 — Nối chuỗi

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cắt được thì cũng ghép được. Dấu cộng nối hai chuỗi: chữ Hà nối với một dấu cách và chữ Nội thành Hà Nội. Máy không tự thêm dấu cách, muốn có thì bạn đặt nó vào trong nháy. Thứ tự viết cũng là thứ tự hiện ra."
- slots: {"board.layout": "flow", "board.title": "Nối chuỗi", "board.kicker": "GHÉP CHỮ", "board.items": [{"t": "\"Hà\" + \" Nội\"", "at": "Dấu cộng nối", "icon": "plug"}, {"t": "Hà Nội", "at": "thành Hà Nội", "icon": "check", "c": "ok"}, {"t": "Dấu cách tự đặt", "at": "không tự thêm dấu cách", "icon": "warning", "c": "warn"}]}
- beats: "Dấu cộng nối" → "Hà" + " Nội"; "thành Hà Nội" → Hà Nội; "không tự thêm dấu cách" → Dấu cách tự đặt

## Scene 29 — Lặp chuỗi

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dấu sao thì lặp. Chuỗi ha nhân ba ra hahaha. Đây không phải phép nhân số, mà là chép chuỗi ba lần rồi dán sát nhau. Một bên là chuỗi, bên kia là số lần lặp. Dùng khi cần kẻ một đường gạch dài cho dễ nhìn."
- slots: {"board.layout": "flow", "board.title": "Lặp chuỗi", "board.kicker": "GHÉP CHỮ", "board.items": [{"t": "\"ha\" * 3", "at": "Chuỗi ha nhân ba", "icon": "repeat"}, {"t": "hahaha", "at": "ra hahaha", "icon": "check", "c": "ok"}, {"t": "Số là số lần lặp", "at": "số lần lặp", "icon": "data", "c": 1}]}
- beats: "Chuỗi ha nhân ba" → "ha" * 3; "ra hahaha" → hahaha; "số lần lặp" → Số là số lần lặp

## Scene 30 — Đoán cộng và nhân

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn nói: ha nhân ba ra hahaha, vậy ha cộng ba cũng ra hahaha. Bạn đồng ý không? Nếu không thì máy sẽ làm gì với dòng cộng? Nhớ lại bài kiểu dữ liệu, bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán cộng và nhân", "board.kicker": "THỬ NGAY", "board.items": [{"t": "\"ha\" * 3", "at": "ha nhân ba", "icon": "check", "c": "ok"}, {"t": "\"ha\" + 3", "at": "ha cộng ba", "icon": "question", "c": 6}, {"t": "Máy làm gì?", "at": "máy sẽ làm gì", "icon": "question", "c": 1}]}
- beats: "ha nhân ba" → "ha" * 3; "ha cộng ba" → "ha" + 3; "máy sẽ làm gì" → Máy làm gì?

## Scene 31 — Đáp án ha cộng ba

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sai. Dòng cộng báo Type Error, vì dấu cộng không nối chuỗi với số. Chỉ dấu sao mới nhận một con số làm số lần lặp. Muốn nối số ba vào sau chữ ha thì đổi nó thành chuỗi trước. Cùng là dấu toán, nhưng mỗi dấu đòi một kiểu riêng."
- slots: {"board.layout": "chat", "board.title": "Đáp án ha cộng ba", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "\"ha\" + 3", "at": "Dòng cộng", "who": "you", "mark": "err"}, {"t": "TypeError", "at": "báo Type Error", "who": "ai", "mark": "err"}, {"t": "Đổi 3 thành chuỗi trước", "at": "đổi nó thành chuỗi", "who": "you", "mark": "ok"}]}
- beats: "Dòng cộng" → "ha" + 3; "báo Type Error" → TypeError; "đổi nó thành chuỗi" → Đổi 3 thành chuỗi trước
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 32 — So sánh hai chuỗi

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "So hai chuỗi bằng hai dấu bằng, và máy phân biệt chữ hoa với chữ thường. Python viết hoa chữ đầu, so với python viết thường, máy trả False. Với máy, P hoa và p thường là hai ký tự khác nhau. Muốn hỏi khác nhau không thì dùng chấm than bằng."
- slots: {"board.layout": "versus", "board.title": "So sánh hai chuỗi", "board.kicker": "SO CHỮ", "board.items": [{"t": "Giống hệt", "at": "So hai chuỗi", "icon": "check", "c": "ok", "l": ["từng ký tự", "True"]}, {"t": "Khác hoa thường", "at": "Python viết hoa", "icon": "cross", "c": "err", "l": ["Python và python", "False"]}]}
- beats: "So hai chuỗi" → Giống hệt; "Python viết hoa" → Khác hoa thường

## Scene 33 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chữ hoa là thành người lạ!"
- slots: {"react.pose": "point", "react.caption": "Hoa thường là *khác*!"}

## Scene 34 — Đổi về chữ thường

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn so mà không kể hoa thường, đổi cả hai về chữ thường trước. Gọi lower sau chuỗi bằng dấu chấm. Python lower cho ra python viết thường. Nó trả về chuỗi mới, chuỗi cũ vẫn y nguyên. Dùng khi người gõ lúc hoa lúc thường."
- slots: {"board.layout": "flow", "board.title": "Đổi về chữ thường", "board.kicker": "MẸO", "board.items": [{"t": ".lower()", "at": "Gọi lower", "icon": "gear"}, {"t": "Python → python", "at": "Python lower cho ra", "icon": "check", "c": "ok"}, {"t": "Chuỗi cũ y nguyên", "at": "chuỗi cũ vẫn", "icon": "shield"}]}
- beats: "Gọi lower" → .lower(); "Python lower cho ra" → Python → python; "chuỗi cũ vẫn" → Chuỗi cũ y nguyên

## Scene 35 — Đoán mật khẩu

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mật khẩu đang là Python hai nghìn không trăm hai mươi sáu, chữ P viết hoa. So thẳng với bản viết thường thì ra gì? Gọi lower rồi mới so thì ra gì? Bấm dừng và trả lời cả hai."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán mật khẩu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Python2026", "at": "Mật khẩu đang là", "icon": "key", "c": 1}, {"t": "So thẳng: ?", "at": "So thẳng", "icon": "question", "c": 1}, {"t": "lower rồi so: ?", "at": "Gọi lower rồi", "icon": "question", "c": 2}]}
- beats: "Mật khẩu đang là" → Python2026; "So thẳng" → So thẳng: ?; "Gọi lower rồi" → lower rồi so: ?

## Scene 36 — Đáp án mật khẩu

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "So thẳng ra False, vì lệch đúng một chữ P hoa. Gọi lower trước thì cả hai đều là chữ thường, ra True. Lower chỉ đổi bản đem so, còn biến password vẫn giữ chữ P hoa. Mật khẩu thật thì thường phải giữ phân biệt hoa thường."
- slots: {"board.layout": "versus", "board.title": "Đáp án mật khẩu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "So thẳng", "at": "So thẳng ra", "icon": "cross", "c": "err", "l": ["lệch chữ P hoa", "False"]}, {"t": "lower rồi so", "at": "Gọi lower trước", "icon": "check", "c": "ok", "l": ["cùng chữ thường", "True"]}]}
- beats: "So thẳng ra" → So thẳng; "Gọi lower trước" → lower rồi so
- sound: sfx__ui__ding-success__v1 @ "ra True"

## Scene 37 — Tìm chuỗi con

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn muốn hỏi trong chuỗi có chứa đoạn nào không, dùng từ in, nghĩa là nằm trong. Hỏi hai nghìn không trăm hai mươi sáu có nằm trong mật khẩu không, máy trả True. Hỏi chữ Java thì False. Từ in cũng phân biệt chữ hoa với chữ thường."
- slots: {"board.layout": "flow", "board.title": "Tìm chuỗi con", "board.kicker": "TÌM CHỮ", "board.items": [{"t": "từ in: nằm trong", "at": "dùng từ in", "icon": "search"}, {"t": "\"2026\": True", "at": "máy trả True", "icon": "check", "c": "ok"}, {"t": "\"Java\": False", "at": "chữ Java", "icon": "cross", "c": "err"}]}
- beats: "dùng từ in" → từ in: nằm trong; "máy trả True" → "2026": True; "chữ Java" → "Java": False

## Scene 38 — Đoán in trong mã

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Quay lại mã thẻ một lần nữa. Hỏi chuỗi hai nghìn không trăm hai mươi sáu có nằm trong mã không, bằng từ in. Máy trả True hay False? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán in trong mã", "board.kicker": "THỬ NGAY", "board.items": [{"t": "\"2026\" in code", "at": "Hỏi chuỗi", "icon": "search", "c": 6}, {"t": "True hay False?", "at": "Máy trả True", "icon": "question", "c": 1}]}
- beats: "Hỏi chuỗi" → "2026" in code; "Máy trả True" → True hay False?

## Scene 39 — Đáp án in trong mã

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là True. Bốn chữ số của năm nằm liền một khúc trong mã thẻ, đúng thứ tự. Từ in chỉ cần tìm thấy nguyên khúc đó ở bất cứ chỗ nào. Các chữ số nằm tách rời từng nơi thì không tính."
- slots: {"board.layout": "big", "board.title": "Đáp án in trong mã", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "True", "s": "2026 nằm liền trong AB-2026-07", "at": "Là True", "c": "ok"}]}
- beats: "Là True" → True
- sound: sfx__ui__ding-success__v1 @ "Là True"

## Scene 40 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nằm liền một khúc là thấy!"
- slots: {"react.pose": "happy", "react.caption": "Liền *một khúc* là thấy!"}

## Scene 41 — Chèn bằng f-string

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghép câu bằng dấu cộng dễ rối. Có cách gọn hơn: đặt chữ f ngay trước dấu nháy, gọi là f-string. Trong câu, chỗ nào cần giá trị thì mở ngoặc nhọn và viết tên biến vào. Máy tính ra rồi chèn. Phần còn lại của câu được giữ y nguyên."
- slots: {"board.layout": "flow", "board.title": "Chèn bằng f-string", "board.kicker": "F-STRING", "board.items": [{"t": "Chữ f trước nháy", "at": "đặt chữ f", "icon": "pencil"}, {"t": "Ngoặc nhọn { }", "at": "mở ngoặc nhọn", "icon": "key"}, {"t": "Máy tính rồi chèn", "at": "Máy tính ra", "icon": "check", "c": "ok"}]}
- beats: "đặt chữ f" → Chữ f trước nháy; "mở ngoặc nhọn" → Ngoặc nhọn { }; "Máy tính ra" → Máy tính rồi chèn

## Scene 42 — Một câu chào

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ví dụ: name đang giữ Code Ladder. Bạn in f-string gồm chữ Chào, rồi name trong ngoặc nhọn. Máy hiện Chào Code Ladder. Đổi name thành tên khác, câu chào đổi theo mà không phải sửa dòng in. Một khuôn câu dùng được cho rất nhiều người."
- slots: {"board.layout": "chat", "board.title": "Một câu chào", "board.kicker": "LÀM THỬ", "board.items": [{"t": "print(f\"Chào {name}\")", "at": "Bạn in f-string", "who": "you"}, {"t": "Chào Code Ladder", "at": "Máy hiện Chào", "who": "ai", "mark": "ok"}]}
- beats: "Bạn in f-string" → print(f"Chào {name}"); "Máy hiện Chào" → Chào Code Ladder

## Scene 43 — Đoán tính trong ngoặc

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ngoặc nhọn không chỉ nhận tên biến. Bạn có price bằng năm mươi nghìn, và viết price nhân hai ngay trong ngoặc, giữa câu mua hai món hết bao nhiêu đồng. Máy in chữ gì ở chỗ đó? Bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán tính trong ngoặc", "board.kicker": "THỬ NGAY", "board.items": [{"t": "price = 50000", "at": "price bằng năm mươi nghìn", "icon": "money", "c": 1}, {"t": "{price * 2}", "at": "price nhân hai", "icon": "key"}, {"t": "Máy in gì ở đó?", "at": "Máy in chữ gì", "icon": "question", "c": 6}]}
- beats: "price bằng năm mươi nghìn" → price = 50000; "price nhân hai" → {price * 2}; "Máy in chữ gì" → Máy in gì ở đó?

## Scene 44 — Đáp án trong ngoặc

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in một trăm nghìn. Trong ngoặc nhọn, Python tính xong biểu thức rồi mới chèn kết quả vào câu. Và bạn không cần đổi số thành chuỗi, f-string lo giùm việc đó. Đây là cách viết bạn sẽ dùng rất nhiều."
- slots: {"board.layout": "big", "board.title": "Đáp án trong ngoặc", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "100000", "s": "tính trước, chèn sau", "at": "một trăm nghìn", "c": "ok"}]}
- beats: "một trăm nghìn" → 100000
- sound: sfx__ui__ding-success__v1 @ "một trăm nghìn"

## Scene 45 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu chữ biết làm toán luôn!"
- slots: {"react.pose": "cheer", "react.caption": "Câu chữ biết *tính*!"}

## Scene 46 — Sửa một chữ

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới chỗ quan trọng. word đang giữ chữ Code. Bạn muốn đổi chữ C thành M bằng cách gán vào toa số không. Máy báo Type Error. Chuỗi là bất biến, tạo ra rồi thì không sửa tại chỗ được."
- slots: {"board.layout": "chat", "board.title": "Sửa một chữ", "board.kicker": "BẤT BIẾN", "board.items": [{"t": "word[0] = \"M\"", "at": "đổi chữ C thành M", "who": "you", "mark": "err"}, {"t": "TypeError: 'str' object does not support item assignment", "at": "Máy báo Type Error", "who": "ai", "mark": "err"}, {"t": "Chuỗi là bất biến", "at": "là bất biến", "who": "ai"}]}
- beats: "đổi chữ C thành M" → word[0] = "M"; "Máy báo Type Error" → TypeError: 'str' object does not support item assignment; "là bất biến" → Chuỗi là bất biến
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 47 — Đoán cách đổi

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vậy làm sao để word thành Mode? Bạn được dùng chữ M trong nháy, dấu cộng, và một lát cắt của chuỗi cũ. Lát cắt đó bắt đầu từ số mấy? Ghép xong thì đặt vào tên nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cách đổi", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Chữ M và dấu cộng", "at": "chữ M trong nháy", "icon": "plug", "c": 1}, {"t": "Lát cắt từ số mấy?", "at": "bắt đầu từ số mấy", "icon": "question", "c": 1}, {"t": "Đặt vào tên nào?", "at": "đặt vào tên nào", "icon": "question", "c": 2}]}
- beats: "chữ M trong nháy" → Chữ M và dấu cộng; "bắt đầu từ số mấy" → Lát cắt từ số mấy?; "đặt vào tên nào" → Đặt vào tên nào?

## Scene 48 — Đáp án đổi chữ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lấy M cộng với word cắt từ một tới hết, rồi gán lại cho word. Chữ C bị bỏ ở toa không, phần còn lại được chép sang chuỗi mới. Chuỗi cũ không hề bị sửa. Muốn đổi chữ khác cũng làm đúng hai bước đó."
- slots: {"board.layout": "flow", "board.title": "Đáp án đổi chữ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "word[1:]", "at": "cắt từ một", "icon": "data", "c": 1}, {"t": "Ghép M vào trước", "at": "gán lại cho word", "icon": "plug"}, {"t": "Chuỗi mới: Mode", "at": "chuỗi mới", "icon": "check", "c": "ok"}]}
- beats: "cắt từ một" → word[1:]; "gán lại cho word" → Ghép M vào trước; "chuỗi mới" → Chuỗi mới: Mode
- sound: sfx__ui__ding-success__v1 @ "chuỗi mới"

## Scene 49 — Thiếu ngoặc nhọn

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tìm lỗi nhé. Một dòng f-string mở ngoặc nhọn để chèn name, nhưng viết xong tên thì đóng nháy luôn. Máy báo tên lỗi gì, lúc đang chạy hay trước khi chạy, và thiếu ký tự nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Thiếu ngoặc nhọn", "board.kicker": "TÌM LỖI", "board.items": [{"t": "print(f\"Chào {name\")", "at": "Một dòng f-string", "icon": "search", "c": 6}, {"t": "Lỗi gì, lúc nào?", "at": "tên lỗi gì", "icon": "question", "c": 1}, {"t": "Thiếu ký tự nào?", "at": "thiếu ký tự nào", "icon": "pencil", "c": 2}]}
- beats: "Một dòng f-string" → print(f"Chào {name"); "tên lỗi gì" → Lỗi gì, lúc nào?; "thiếu ký tự nào" → Thiếu ký tự nào?

## Scene 50 — Đáp án thiếu ngoặc

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là Syntax Error, bị bắt trước khi chạy. Máy nói nó đang chờ một dấu đóng ngoặc nhọn. Thêm dấu đó ngay sau chữ name là câu chào hiện ra bình thường. Cứ mở ngoặc là gõ luôn dấu đóng rồi mới điền."
- slots: {"board.layout": "flow", "board.title": "Đáp án thiếu ngoặc", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "SyntaxError", "at": "Là Syntax Error", "icon": "warning", "c": "err"}, {"t": "Thiếu dấu }", "at": "đóng ngoặc nhọn", "icon": "search", "c": "warn"}, {"t": "Thêm sau name", "at": "Thêm dấu đó", "icon": "check", "c": "ok"}]}
- beats: "Là Syntax Error" → SyntaxError; "đóng ngoặc nhọn" → Thiếu dấu }; "Thêm dấu đó" → Thêm sau name
- sound: sfx__ui__ding-success__v1 @ "hiện ra bình thường"

## Scene 51 — Ôn nhanh

- type: board
- duration: 16.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Toa đầu tiên mang số mấy? Cắt từ a tới b thì có lấy toa b không? Và muốn đổi một chữ trong chuỗi, bạn làm thế nào? Trả lời thành tiếng, rồi nghe tóm lại. Câu nào chưa chắc thì gõ thử trên máy."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Toa đầu số mấy?", "at": "Toa đầu tiên", "icon": "question", "c": 1}, {"t": "Có lấy toa b?", "at": "có lấy toa b", "icon": "question", "c": 2}, {"t": "Đổi một chữ ra sao?", "at": "đổi một chữ", "icon": "question", "c": 3}]}
- beats: "Toa đầu tiên" → Toa đầu số mấy?; "có lấy toa b" → Có lấy toa b?; "đổi một chữ" → Đổi một chữ ra sao?

## Scene 52 — Tóm lại

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Đếm từ không, số âm đếm từ cuối. Cắt thì dừng trước số sau. Cộng để nối, sao để lặp, in để tìm. f-string chèn giá trị vào câu. Và chuỗi không sửa tại chỗ, muốn đổi thì tạo mới. Năm việc này đủ cho hầu hết câu chữ bạn gặp."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "Đếm từ 0, âm từ cuối", "at": "Đếm từ không", "icon": "target"}, {"t": "Cắt: dừng trước số sau", "at": "Cắt thì dừng", "icon": "file"}, {"t": "+ nối, * lặp, in tìm", "at": "Cộng để nối", "icon": "plug"}, {"t": "f-string chèn giá trị", "at": "f-string chèn", "icon": "key"}, {"t": "Không sửa, tạo mới", "at": "không sửa tại chỗ", "icon": "shield"}]}
- beats: "Đếm từ không" → Đếm từ 0, âm từ cuối; "Cắt thì dừng" → Cắt: dừng trước số sau; "Cộng để nối" → + nối, * lặp, in tìm; "f-string chèn" → f-string chèn giá trị; "không sửa tại chỗ" → Không sửa, tạo mới

## Scene 53 — Bài tiếp

- type: cta
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã xử lý được chữ. Bài tiếp theo, chương trình sẽ hỏi người dùng và nhận câu trả lời, rồi đổi chữ đó thành số để tính. Nhớ tự cắt thử mã thẻ trước nhé, đổi số trong ngoặc vuông mà xem. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Nhập dữ liệu và ép kiểu"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 9 | sfx__ui__ding-success__v1 | "Là chữ d" |
| 13 | sfx__ui__ding-success__v1 | "chữ đầu có hai tên" |
| 14 | sfx__ui__error-buzz__v1 | "Index Error" |
| 18 | sfx__ui__ding-success__v1 | "Là Py" |
| 24 | sfx__ui__ding-success__v1 | "được không bảy" |
| 26 | sfx__ui__ding-success__v1 | "kể cả dấu" |
| 31 | sfx__ui__error-buzz__v1 | "Type Error" |
| 36 | sfx__ui__ding-success__v1 | "ra True" |
| 39 | sfx__ui__ding-success__v1 | "Là True" |
| 44 | sfx__ui__ding-success__v1 | "một trăm nghìn" |
| 46 | sfx__ui__error-buzz__v1 | "Type Error" |
| 48 | sfx__ui__ding-success__v1 | "chuỗi mới" |
| 50 | sfx__ui__ding-success__v1 | "hiện ra bình thường" |
