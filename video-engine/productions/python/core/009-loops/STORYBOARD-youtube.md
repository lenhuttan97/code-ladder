---
format: youtube
lesson: tracks/python/core/L0-beginner/009-loops/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn máy in một trăm dòng, chẳng lẽ bạn chép lệnh in một trăm lần? Chắc chắn phải có cách để máy tự làm đi làm lại."
- slots: {"hook.text": "Chép 100 lần ư?"}

## Scene 2 — Hứa

- type: title
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được hai loại vòng lặp, đếm xuôi đếm ngược, cộng dồn một dãy số, dừng sớm khi cần, và tự gỡ được vòng lặp bị kẹt. Bạn chỉ cần nhớ câu lệnh if và phép so sánh ở các bài trước."
- slots: {"title.kicker": "PYTHON #009", "title.title": "Cho máy làm lại", "title.sub": "lặp theo điều kiện → theo dãy số → dừng sớm"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Vòng lặp đầu tiên

- type: board
- duration: 21s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem ví dụ trước. Đặt count bằng ba. Viết while count lớn hơn không, rồi bên trong in count và trừ count đi một. Chạy lên, màn hình hiện ba, hai, một, rồi chương trình tự dừng lại. Vòng lặp cho phép chạy lại cùng một khối lệnh nhiều lần mà chỉ viết một lần. Mỗi lần khối lệnh chạy gọi là một lần lặp. Code ngắn hơn, và ít chỗ để gõ sai hơn. Muốn đổi việc làm thì chỉ phải sửa một chỗ duy nhất."
- slots: {"board.layout": "flow", "board.title": "Vòng lặp đầu tiên", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "count = 3", "at": "Đặt count bằng ba", "icon": "pencil", "c": 6}, {"t": "In: 3 2 1", "at": "hiện ba, hai, một", "icon": "check", "c": "ok"}, {"t": "Lặp một khối lệnh", "at": "Vòng lặp cho phép", "icon": "repeat"}, {"t": "Mỗi lượt: lần lặp", "at": "một lần lặp", "icon": "clock"}]}
- beats: "Đặt count bằng ba" → count = 3; "hiện ba, hai, một" → In: 3 2 1; "Vòng lặp cho phép" → Lặp một khối lệnh; "một lần lặp" → Mỗi lượt: lần lặp

## Scene 5 — while chạy thế nào

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "while nghĩa là trong khi. Trước mỗi lần lặp, máy kiểm điều kiện. Đúng thì chạy khối lệnh thụt vào, rồi quay lên kiểm lại. Sai thì bỏ qua khối và đi tiếp xuống dưới chương trình. Điều kiện sai ngay từ đầu thì khối không chạy lần nào."
- slots: {"board.layout": "flow", "board.title": "while chạy thế nào", "board.kicker": "VÒNG WHILE", "board.items": [{"t": "Kiểm điều kiện", "at": "máy kiểm điều kiện", "icon": "question"}, {"t": "Đúng: chạy khối", "at": "chạy khối lệnh", "icon": "check", "c": "ok"}, {"t": "Quay lên kiểm lại", "at": "quay lên kiểm", "icon": "repeat"}, {"t": "Sai: đi tiếp", "at": "Sai thì bỏ qua", "icon": "cross", "c": "warn"}]}
- beats: "máy kiểm điều kiện" → Kiểm điều kiện; "chạy khối lệnh" → Đúng: chạy khối; "quay lên kiểm" → Quay lên kiểm lại; "Sai thì bỏ qua" → Sai: đi tiếp

## Scene 6 — Chạy quanh sân

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hãy hình dung chạy quanh sân và đếm vòng. Bạn chạy xong một vòng, cộng vào số đếm, rồi tự hỏi đủ chưa. Số đếm không đổi thì câu trả lời mãi là chưa, và bạn chạy tới kiệt sức. Vì vậy trong vòng while phải có dòng làm số đếm thay đổi."
- slots: {"board.layout": "versus", "board.title": "Chạy quanh sân", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Có đếm", "at": "cộng vào số đếm", "icon": "check", "c": "ok", "l": ["Mỗi vòng cộng một", "sẽ đủ và dừng"]}, {"t": "Không đếm", "at": "Số đếm không đổi", "icon": "cross", "c": "err", "l": ["Câu trả lời mãi là chưa", "chạy hoài"]}]}
- beats: "cộng vào số đếm" → Có đếm; "Số đếm không đổi" → Không đếm

## Scene 7 — Đoán số lần

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử đoán. count bắt đầu là hai, điều kiện là count lớn hơn không, mỗi lần in count rồi trừ một. Khối lệnh sẽ chạy mấy lần, và in ra những số nào? Bấm dừng và lần theo từng bước."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số lần", "board.kicker": "THỬ NGAY", "board.items": [{"t": "count = 2", "at": "bắt đầu là hai", "icon": "pencil", "c": 6}, {"t": "Chạy mấy lần?", "at": "chạy mấy lần", "icon": "question", "c": 6}, {"t": "In số nào?", "at": "in ra những số nào", "icon": "question", "c": 1}]}
- beats: "bắt đầu là hai" → count = 2; "chạy mấy lần" → Chạy mấy lần?; "in ra những số nào" → In số nào?

## Scene 8 — Đáp án số lần

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy hai lần, in hai rồi một. Lần đầu in hai, count còn một. Lần sau in một, count còn không. Kiểm lại thấy không lớn hơn không là sai, nên vòng lặp dừng. Ai đoán ba lần là tính cả lượt count bằng không, lượt đó không hề chạy."
- slots: {"board.layout": "flow", "board.title": "Đáp án số lần", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Lần 1: in 2", "at": "Lần đầu in hai", "icon": "data", "c": 1}, {"t": "Lần 2: in 1", "at": "Lần sau in một", "icon": "data", "c": 1}, {"t": "0 > 0 sai: dừng", "at": "là sai", "icon": "check", "c": "ok"}]}
- beats: "Lần đầu in hai" → Lần 1: in 2; "Lần sau in một" → Lần 2: in 1; "là sai" → 0 > 0 sai: dừng
- sound: sfx__ui__ding-success__v1 @ "vòng lặp dừng"

## Scene 9 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến số không là máy chịu dừng!"
- slots: {"react.pose": "cheer", "react.caption": "Tới *0* là dừng!"}

## Scene 10 — Đoán quên trừ

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu nguy hiểm hơn. Vẫn vòng lặp đó, nhưng bạn xoá mất dòng trừ một trong khối. Khi chạy lên, chuyện gì xảy ra với màn hình, và chương trình có tự kết thúc không? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán quên trừ", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Xoá dòng trừ 1", "at": "xoá mất dòng trừ", "icon": "trash", "c": 5}, {"t": "Màn hình ra sao?", "at": "xảy ra với màn hình", "icon": "question", "c": 6}, {"t": "Có tự kết thúc?", "at": "có tự kết thúc", "icon": "question", "c": 1}]}
- beats: "xoá mất dòng trừ" → Xoá dòng trừ 1; "xảy ra với màn hình" → Màn hình ra sao?; "có tự kết thúc" → Có tự kết thúc?

## Scene 11 — Đáp án vòng kẹt

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in số hai mãi, không bao giờ tự dừng, vì count đứng yên nên điều kiện luôn đúng. Đây gọi là vòng lặp vô hạn. Trong terminal, nhấn Control C để cắt chương trình. Con số trên màn hình không đổi chính là dấu hiệu biến điều kiện không được cập nhật."
- slots: {"board.layout": "chat", "board.title": "Đáp án vòng kẹt", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "Không có dòng làm count giảm", "at": "count đứng yên", "who": "you", "mark": "err"}, {"t": "2 2 2 2 2 …", "at": "vòng lặp vô hạn", "who": "ai", "mark": "err"}, {"t": "Nhấn Ctrl-C", "at": "nhấn Control C", "who": "you", "mark": "ok"}]}
- beats: "count đứng yên" → Không có dòng làm count giảm; "vòng lặp vô hạn" → 2 2 2 2 2 …; "nhấn Control C" → Nhấn Ctrl-C
- sound: sfx__ui__error-buzz__v1 @ "vòng lặp vô hạn"

## Scene 12 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dòng thiếu mà in không ngừng!"
- slots: {"react.pose": "oops", "react.caption": "Thiếu một dòng, in *mãi*!"}

## Scene 13 — for và range

- type: board
- duration: 18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi biết trước sẽ lặp qua những giá trị nào, dùng for cho gọn. for lấy từng giá trị trong một dãy, gán vào một biến, rồi chạy khối lệnh. Hết dãy thì dừng, không sợ kẹt như while. Dãy số thường lấy từ range. range năm cho không, một, hai, ba, bốn. Đúng năm số nhưng không có số năm. range một phẩy sáu thì bắt đầu ở một và dừng trước sáu."
- slots: {"board.layout": "flow", "board.title": "for và range", "board.kicker": "VÒNG FOR", "board.items": [{"t": "for biến in dãy:", "at": "dùng for", "icon": "pencil"}, {"t": "Hết dãy thì dừng", "at": "Hết dãy", "icon": "check", "c": "ok"}, {"t": "range(5): 0 đến 4", "at": "range năm cho", "icon": "data", "c": 1}, {"t": "range(1, 6): 1..5", "at": "range một phẩy sáu", "icon": "data", "c": 2}]}
- beats: "dùng for" → for biến in dãy:; "Hết dãy" → Hết dãy thì dừng; "range năm cho" → range(5): 0 đến 4; "range một phẩy sáu" → range(1, 6): 1..5

## Scene 14 — Đoán range

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tới lượt bạn. range hai phẩy năm cho ra những số nào, và có bao nhiêu số tất cả? Nhớ xem số bắt đầu có được lấy không, số dừng có được lấy không. Bấm dừng và viết ra."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán range", "board.kicker": "THỬ NGAY", "board.items": [{"t": "range(2, 5)", "at": "range hai phẩy năm", "icon": "data", "c": 1}, {"t": "Những số nào?", "at": "những số nào", "icon": "question", "c": 1}, {"t": "Mấy số?", "at": "bao nhiêu số", "icon": "question", "c": 2}]}
- beats: "range hai phẩy năm" → range(2, 5); "những số nào" → Những số nào?; "bao nhiêu số" → Mấy số?

## Scene 15 — Đáp án range

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra hai, ba, bốn, tổng cộng ba số. Số bắt đầu được lấy, số dừng thì không. Mẹo nhẩm nhanh: lấy số dừng trừ số bắt đầu, năm trừ hai là ba số. Ai kể cả năm là đã lấy luôn điểm dừng."
- slots: {"board.layout": "big", "board.title": "Đáp án range", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "2, 3, 4", "s": "ba số, không có 5", "at": "Ra hai, ba, bốn", "c": "ok"}]}
- beats: "Ra hai, ba, bốn" → 2, 3, 4
- sound: sfx__ui__ding-success__v1 @ "ba số"

## Scene 16 — Bước nhảy

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "range còn nhận số thứ ba làm bước nhảy, tức mỗi lần cộng thêm bao nhiêu. range mười, không, âm ba nghĩa là bắt đầu ở mười và mỗi lần giảm ba, chừng nào còn lớn hơn không. Không ghi số thứ ba thì mỗi lần máy tự tăng lên một."
- slots: {"board.layout": "flow", "board.title": "Bước nhảy", "board.kicker": "RANGE BA SỐ", "board.items": [{"t": "Số ba: bước nhảy", "at": "bước nhảy", "icon": "key"}, {"t": "range(10, 0, -3)", "at": "range mười, không, âm ba", "icon": "data"}, {"t": "Giảm ba mỗi lần", "at": "mỗi lần giảm ba", "icon": "repeat", "c": 1}]}
- beats: "bước nhảy" → Số ba: bước nhảy; "range mười, không, âm ba" → range(10, 0, -3); "mỗi lần giảm ba" → Giảm ba mỗi lần

## Scene 17 — Đoán đếm lùi

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đoán dãy của range mười, không, âm ba. Bắt đầu ở mười, mỗi lần trừ ba, và phải dừng trước khi tới không. Bạn liệt kê được những số nào? Chú ý số cuối. Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đếm lùi", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Bắt đầu: 10", "at": "Bắt đầu ở mười", "icon": "pencil", "c": 1}, {"t": "Mỗi lần trừ 3", "at": "mỗi lần trừ ba", "icon": "repeat"}, {"t": "Dãy gồm số nào?", "at": "những số nào", "icon": "question", "c": 6}]}
- beats: "Bắt đầu ở mười" → Bắt đầu: 10; "mỗi lần trừ ba" → Mỗi lần trừ 3; "những số nào" → Dãy gồm số nào?

## Scene 18 — Đáp án đếm lùi

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dãy là mười, bảy, bốn, một. Số tiếp theo sẽ là âm hai, đã vượt qua không nên không lấy. Đếm lùi thì bước nhảy phải là số âm. Ai viết thêm số không là quên rằng một trừ ba đã nhảy qua mốc dừng."
- slots: {"board.layout": "big", "board.title": "Đáp án đếm lùi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "10,7,4,1", "s": "dừng trước khi qua 0", "at": "Dãy là mười", "c": "ok"}]}
- beats: "Dãy là mười" → 10,7,4,1
- sound: sfx__ui__ding-success__v1 @ "mười, bảy, bốn, một"

## Scene 19 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lùi ba bước mà không trượt!"
- slots: {"react.pose": "point", "react.caption": "Lùi *ba* bước một!"}

## Scene 20 — Đoán quên bước âm

- type: board
- duration: 11.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn đếm lùi nên viết for number in range năm phẩy không, rồi in number. Không có số thứ ba. Màn hình hiện năm tới một, báo lỗi, hay không hiện gì? Bấm dừng."
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Đoán quên bước âm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "range(5, 0)", "at": "range năm phẩy không", "icon": "data", "c": 1}, {"t": "Không có bước", "at": "Không có số thứ ba", "icon": "warning", "c": "warn"}, {"t": "Màn hình ra gì?", "at": "Màn hình hiện", "icon": "question", "c": 6}]}
- beats: "range năm phẩy không" → range(5, 0); "Không có số thứ ba" → Không có bước; "Màn hình hiện" → Màn hình ra gì?

## Scene 21 — Đáp án bước âm

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không hiện gì, cũng không báo lỗi. Bước mặc định là tăng một, mà từ năm thì không thể tăng tới không, nên dãy rỗng. Muốn thấy năm tới một, hãy thêm số thứ ba là âm một. Vòng for gặp dãy rỗng thì bỏ qua luôn."
- slots: {"board.layout": "big", "board.title": "Đáp án bước âm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "dãy rỗng", "s": "muốn lùi: range(5, 0, -1)", "at": "Không hiện gì", "c": "warn"}]}
- beats: "Không hiện gì" → dãy rỗng

## Scene 22 — Cộng dồn

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mẫu hay dùng nhất là cộng dồn. Trước vòng lặp, đặt total bằng không. Mỗi lần lặp, total bằng total cộng số đang xét. Hết vòng, total chính là tổng. Giống bỏ từng đồng vào heo đất. Cách này dùng được cho điểm số, tiền hàng, hay số bước chân."
- slots: {"board.layout": "flow", "board.title": "Cộng dồn", "board.kicker": "MẪU HAY DÙNG", "board.items": [{"t": "total = 0", "at": "đặt total bằng không", "icon": "money", "c": 6}, {"t": "total + số mới", "at": "total cộng số", "icon": "repeat", "c": 1}, {"t": "Hết vòng: ra tổng", "at": "Hết vòng", "icon": "check", "c": "ok"}]}
- beats: "đặt total bằng không" → total = 0; "total cộng số" → total + số mới; "Hết vòng" → Hết vòng: ra tổng

## Scene 23 — Đoán tổng

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cộng dồn các số của range một phẩy sáu. total bắt đầu là không. Hãy đi từng lần lặp, ghi total sau mỗi lần. Cuối cùng total bằng mấy? Có cộng số sáu không? Bấm dừng và tính."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tổng", "board.kicker": "THỬ NGAY", "board.items": [{"t": "range(1, 6)", "at": "range một phẩy sáu", "icon": "data"}, {"t": "total = 0", "at": "total bắt đầu", "icon": "money", "c": 6}, {"t": "Tổng bằng mấy?", "at": "total bằng mấy", "icon": "question", "c": 6}]}
- beats: "range một phẩy sáu" → range(1, 6); "total bắt đầu" → total = 0; "total bằng mấy" → Tổng bằng mấy?

## Scene 24 — Đáp án tổng

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tổng là mười lăm. total lần lượt là một, ba, sáu, mười, rồi mười lăm. Số sáu không được cộng vì là điểm dừng. Ai ra hai mươi mốt là đã đếm cả số sáu. Muốn cộng cả sáu thì phải viết range một phẩy bảy."
- slots: {"board.layout": "flow", "board.title": "Đáp án tổng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Tổng = 15", "at": "Tổng là mười lăm", "icon": "check", "c": "ok"}, {"t": "1, 3, 6, 10, 15", "at": "total lần lượt", "icon": "data", "c": 1}, {"t": "Không cộng 6", "at": "Số sáu không được cộng", "icon": "cross", "c": "warn"}]}
- beats: "Tổng là mười lăm" → Tổng = 15; "total lần lượt" → 1, 3, 6, 10, 15; "Số sáu không được cộng" → Không cộng 6
- sound: sfx__ui__ding-success__v1 @ "Tổng là mười lăm"

## Scene 25 — Đặt total ở đâu

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng total bằng không phải nằm trước vòng lặp, không thụt vào. Nếu bạn đặt nó trong khối, mỗi lần lặp tổng lại bị xoá về không, và cuối cùng chỉ còn số cuối cùng. Máy không báo gì, chỉ có con số tổng là sai."
- slots: {"board.layout": "versus", "board.title": "Đặt total ở đâu", "board.kicker": "DỄ SAI", "board.items": [{"t": "Trước vòng lặp", "at": "phải nằm trước", "icon": "check", "c": "ok", "l": ["Đặt một lần", "tổng được giữ"]}, {"t": "Trong khối", "at": "đặt nó trong khối", "icon": "cross", "c": "err", "l": ["Mỗi lần xoá về 0", "chỉ còn số cuối"]}]}
- beats: "phải nằm trước" → Trước vòng lặp; "đặt nó trong khối" → Trong khối

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đặt sai chỗ là mất cả tổng!"
- slots: {"react.pose": "surprised", "react.caption": "Sai chỗ là *mất* tổng!"}

## Scene 27 — break: thoát luôn

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đôi khi muốn dừng giữa chừng. Lệnh break nghĩa là phá vỡ: gặp nó, máy thoát khỏi vòng lặp ngay, bỏ hết các lần còn lại, và chạy tiếp những dòng bên dưới vòng. Lệnh này chỉ dùng được ở bên trong một vòng lặp."
- slots: {"board.layout": "flow", "board.title": "break: thoát luôn", "board.kicker": "THOÁT SỚM", "board.items": [{"t": "break", "at": "Lệnh break", "icon": "cross", "c": 5}, {"t": "Thoát vòng ngay", "at": "thoát khỏi vòng lặp", "icon": "key"}, {"t": "Chạy dòng dưới", "at": "chạy tiếp những dòng", "icon": "check", "c": "ok"}]}
- beats: "Lệnh break" → break; "thoát khỏi vòng lặp" → Thoát vòng ngay; "chạy tiếp những dòng" → Chạy dòng dưới

## Scene 28 — continue: bỏ một lượt

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lệnh continue nghĩa là tiếp tục. Gặp nó, máy bỏ phần còn lại của lần lặp này thôi, rồi sang lần kế tiếp. Vòng lặp vẫn chạy, chỉ có một lượt bị bỏ qua. Với while thì máy quay lên kiểm điều kiện ngay."
- slots: {"board.layout": "flow", "board.title": "continue: bỏ một lượt", "board.kicker": "BỎ QUA", "board.items": [{"t": "continue", "at": "Lệnh continue", "icon": "repeat", "c": 2}, {"t": "Bỏ phần còn lại", "at": "bỏ phần còn lại", "icon": "cross", "c": "warn"}, {"t": "Sang lần kế", "at": "sang lần kế tiếp", "icon": "check", "c": "ok"}]}
- beats: "Lệnh continue" → continue; "bỏ phần còn lại" → Bỏ phần còn lại; "sang lần kế tiếp" → Sang lần kế

## Scene 29 — Đoán gặp số năm

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cộng dồn range một phẩy tám, nhưng khi số bằng năm thì gặp break. Lệnh if đứng trước dòng cộng. Tổng cuối cùng bằng mấy? Đi từng số một, xem số nào được cộng rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gặp số năm", "board.kicker": "THỬ NGAY", "board.items": [{"t": "range(1, 8)", "at": "range một phẩy tám", "icon": "data", "c": 1}, {"t": "Số = 5 thì break", "at": "số bằng năm", "icon": "key", "c": 5}, {"t": "Tổng bằng mấy?", "at": "Tổng cuối cùng", "icon": "question", "c": 6}]}
- beats: "range một phẩy tám" → range(1, 8); "số bằng năm" → Số = 5 thì break; "Tổng cuối cùng" → Tổng bằng mấy?

## Scene 30 — Đáp án break

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tổng bằng mười. Máy cộng một, hai, ba, bốn. Tới năm thì break, thoát luôn, nên năm, sáu, bảy đều không được cộng. Vì break đứng trước dòng cộng nên số năm không kịp được cộng. Dời lệnh if xuống sau dòng cộng thì số năm được cộng, tổng thành mười lăm."
- slots: {"board.layout": "flow", "board.title": "Đáp án break", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Tổng = 10", "at": "Tổng bằng mười", "icon": "check", "c": "ok"}, {"t": "Cộng 1, 2, 3, 4", "at": "Máy cộng một", "icon": "data", "c": 1}, {"t": "Gặp 5: thoát", "at": "Tới năm thì break", "icon": "cross", "c": "warn"}]}
- beats: "Tổng bằng mười" → Tổng = 10; "Máy cộng một" → Cộng 1, 2, 3, 4; "Tới năm thì break" → Gặp 5: thoát
- sound: sfx__ui__ding-success__v1 @ "Tổng bằng mười"

## Scene 31 — Đổi sang continue

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giữ nguyên mọi thứ, chỉ đổi break thành continue. Lần này gặp số năm máy làm gì, và tổng mới là bao nhiêu? Đừng quên hai số đứng sau số năm. Bấm dừng rồi tính lại."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đổi sang continue", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Đổi thành continue", "at": "đổi break thành continue", "icon": "repeat", "c": 2}, {"t": "Gặp 5 thì sao?", "at": "gặp số năm", "icon": "question", "c": 1}, {"t": "Tổng mới?", "at": "tổng mới", "icon": "question", "c": 6}]}
- beats: "đổi break thành continue" → Đổi thành continue; "gặp số năm" → Gặp 5 thì sao?; "tổng mới" → Tổng mới?

## Scene 32 — Đáp án continue

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tổng là hai mươi ba. Máy chỉ bỏ qua số năm, rồi vẫn cộng tiếp sáu và bảy. Một cộng hai, ba, bốn, sáu, bảy ra hai mươi ba. Ai ra hai mươi tám là quên bỏ số năm ra khỏi tổng."
- slots: {"board.layout": "big", "board.title": "Đáp án continue", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "23", "s": "chỉ bỏ qua số 5", "at": "hai mươi ba", "c": "ok"}]}
- beats: "hai mươi ba" → 23
- sound: sfx__ui__ding-success__v1 @ "hai mươi ba"

## Scene 33 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một từ khác, hơn kém mười ba!"
- slots: {"react.pose": "surprised", "react.caption": "Đổi một từ, *khác* hẳn!"}

## Scene 34 — while True và break

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi chưa biết trước phải lặp mấy lần, người ta viết while True, tức điều kiện luôn đúng, rồi đặt break bên trong. Ví dụ hỏi đi hỏi lại tới khi người dùng gõ đúng thì thoát. Thiếu break trong đó thì chương trình sẽ không bao giờ tự dừng."
- slots: {"board.layout": "flow", "board.title": "while True và break", "board.kicker": "KHI CHƯA BIẾT", "board.items": [{"t": "while True:", "at": "viết while True", "icon": "repeat"}, {"t": "Hỏi người dùng", "at": "hỏi đi hỏi lại", "icon": "chat"}, {"t": "Đúng thì break", "at": "gõ đúng thì thoát", "icon": "check", "c": "ok"}]}
- beats: "viết while True" → while True:; "hỏi đi hỏi lại" → Hỏi người dùng; "gõ đúng thì thoát" → Đúng thì break

## Scene 35 — Lặp qua một số

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn muốn in năm số, nên viết for number in số năm, không có range. Máy sẽ chạy năm lần, chạy một lần, hay báo lỗi? Nghĩ xem for cần lấy giá trị từ đâu rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Lặp qua một số", "board.kicker": "THỬ NGAY", "board.items": [{"t": "for number in 5:", "at": "for number in số năm", "icon": "search", "c": 6}, {"t": "Chạy mấy lần?", "at": "chạy năm lần", "icon": "question", "c": 1}, {"t": "Hay báo lỗi?", "at": "hay báo lỗi", "icon": "question", "c": 2}]}
- beats: "for number in số năm" → for number in 5:; "chạy năm lần" → Chạy mấy lần?; "hay báo lỗi" → Hay báo lỗi?

## Scene 36 — Đáp án for số

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Type Error, nói rằng số nguyên không duyệt được. for cần một dãy để lấy từng phần tử, còn số năm chỉ là một con số. Sửa bằng range năm. Muốn từ một tới năm thì viết range một phẩy sáu."
- slots: {"board.layout": "chat", "board.title": "Đáp án for số", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "for number in 5:", "at": "Máy báo", "who": "you", "mark": "err"}, {"t": "TypeError: 'int' object is not iterable", "at": "Type Error", "who": "ai", "mark": "err"}, {"t": "for number in range(5):", "at": "Sửa bằng range năm", "who": "you", "mark": "ok"}]}
- beats: "Máy báo" → for number in 5:; "Type Error" → TypeError: 'int' object is not iterable; "Sửa bằng range năm" → for number in range(5):
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 37 — Thiếu hai chấm, bước 0

- type: board
- duration: 20.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi thứ hai quen rồi: dòng while thiếu dấu hai chấm ở cuối. Máy báo Syntax Error và nói đang chờ dấu hai chấm, giống hệt khi viết if. Dòng mở khối nào trong Python cũng cần dấu này. Lỗi thứ ba: cho bước nhảy bằng không. Không tiến bước nào thì không bao giờ tới điểm dừng, nên range báo Value Error ngay. Đổi thành hai thì được các số lẻ. Muốn đếm ngược thì dùng bước âm, không dùng số không."
- slots: {"board.layout": "chat", "board.title": "Thiếu hai chấm, bước 0", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "while count > 0", "at": "dòng while thiếu", "who": "you", "mark": "err"}, {"t": "SyntaxError: expected ':'", "at": "Máy báo Syntax Error", "who": "ai", "mark": "err"}, {"t": "range(1, 5, 0)", "at": "bước nhảy bằng không", "who": "you", "mark": "err"}, {"t": "ValueError: range() arg 3 must not be zero", "at": "range báo Value Error", "who": "ai", "mark": "err"}]}
- beats: "dòng while thiếu" → while count > 0; "Máy báo Syntax Error" → SyntaxError: expected ':'; "bước nhảy bằng không" → range(1, 5, 0); "range báo Value Error" → ValueError: range() arg 3 must not be zero
- sound: sfx__ui__error-buzz__v1 @ "Syntax Error"

## Scene 38 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đứng yên một chỗ là báo lỗi!"
- slots: {"react.pose": "shrug", "react.caption": "Không bước thì *lỗi*!"}

## Scene 39 — Đoán bỏ và dừng

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bài ghép cả hai lệnh. Lặp range một phẩy mười một. Số nào chia hết cho ba thì continue. Số nào lớn hơn tám thì break. Còn lại thì in ra. Màn hình hiện những số nào? Bấm dừng, đi từng số."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bỏ và dừng", "board.kicker": "THỬ NGAY", "board.items": [{"t": "range(1, 11)", "at": "range một phẩy mười một", "icon": "data", "c": 1}, {"t": "Chia hết 3: continue", "at": "chia hết cho ba", "icon": "repeat", "c": 2}, {"t": "Lớn hơn 8: break", "at": "lớn hơn tám", "icon": "key", "c": 5}, {"t": "In ra số nào?", "at": "những số nào", "icon": "question", "c": 6}]}
- beats: "range một phẩy mười một" → range(1, 11); "chia hết cho ba" → Chia hết 3: continue; "lớn hơn tám" → Lớn hơn 8: break; "những số nào" → In ra số nào?

## Scene 40 — Đáp án bỏ và dừng

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Màn hình hiện một, hai, bốn, năm, bảy, tám. Ba và sáu bị bỏ qua vì chia hết cho ba. Chín cũng chia hết cho ba nên bị bỏ, tới mười thì lớn hơn tám và break. Ai ghi cả số chín là quên rằng continue đã bỏ nó trước khi tới lệnh in."
- slots: {"board.layout": "flow", "board.title": "Đáp án bỏ và dừng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "1, 2, 4, 5, 7, 8", "at": "Màn hình hiện một", "icon": "check", "c": "ok"}, {"t": "3, 6, 9 bị bỏ", "at": "Ba và sáu", "icon": "repeat", "c": "warn"}, {"t": "10: thoát vòng", "at": "tới mười", "icon": "key", "c": "warn"}]}
- beats: "Màn hình hiện một" → 1, 2, 4, 5, 7, 8; "Ba và sáu" → 3, 6, 9 bị bỏ; "tới mười" → 10: thoát vòng
- sound: sfx__ui__ding-success__v1 @ "một, hai, bốn"

## Scene 41 — while hay for

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Biết trước số lần, hoặc đang đi qua một dãy, thì chọn for. Chỉ biết điều kiện để dừng, như chờ người dùng gõ đúng, thì chọn while. Cả hai làm được nhiều việc giống nhau, chọn cái đọc dễ hơn."
- slots: {"board.layout": "versus", "board.title": "while hay for", "board.kicker": "CHỌN CÔNG CỤ", "board.items": [{"t": "for", "at": "thì chọn for", "icon": "data", "c": 1, "l": ["Biết trước số lần", "đi qua một dãy"]}, {"t": "while", "at": "thì chọn while", "icon": "question", "c": 2, "l": ["Chỉ biết khi nào dừng", "chờ gõ đúng"]}]}
- beats: "thì chọn for" → for; "thì chọn while" → while

## Scene 42 — Tự viết bảng nhân

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. In bảng nhân ba, từ ba nhân một tới ba nhân năm. Bạn chọn vòng nào, và range viết thế nào để có đủ tới năm? Viết thử, chạy, rồi mới bấm xem tiếp. Kết quả đúng phải có năm dòng trên màn hình."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự viết bảng nhân", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Bảng 3: nhân 1 đến 5", "at": "bảng nhân ba", "icon": "data", "c": 1}, {"t": "Chọn vòng nào?", "at": "chọn vòng nào", "icon": "question", "c": 1}, {"t": "range viết sao?", "at": "range viết thế nào", "icon": "question", "c": 2}]}
- beats: "bảng nhân ba" → Bảng 3: nhân 1 đến 5; "chọn vòng nào" → Chọn vòng nào?; "range viết thế nào" → range viết sao?

## Scene 43 — Đáp án bảng nhân

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng for với range một phẩy sáu, để biến chạy từ một tới năm. Bên trong in f-string: ba, dấu x, biến, dấu bằng, ba nhân biến. Viết range một phẩy năm là thiếu mất dòng cuối. Dùng while cũng được, nhưng phải tự tăng biến ở cuối khối."
- slots: {"board.layout": "flow", "board.title": "Đáp án bảng nhân", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "range(1, 6)", "at": "range một phẩy sáu", "icon": "data", "c": 1}, {"t": "In f-string", "at": "in f-string", "icon": "file"}, {"t": "(1, 5) là thiếu", "at": "thiếu mất dòng cuối", "icon": "warning", "c": "warn"}]}
- beats: "range một phẩy sáu" → range(1, 6); "in f-string" → In f-string; "thiếu mất dòng cuối" → (1, 5) là thiếu
- sound: sfx__ui__ding-success__v1 @ "một tới năm"

## Scene 44 — Ôn nhanh

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. range năm có số năm không? break khác continue chỗ nào? Và vòng while bị kẹt thì thường do thiếu gì? Trả lời thành tiếng rồi nghe phần tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "range(5) có số 5?", "at": "range năm có số năm", "icon": "question", "c": 1}, {"t": "break khác continue?", "at": "break khác continue", "icon": "question", "c": 2}, {"t": "Kẹt do thiếu gì?", "at": "thiếu gì", "icon": "question", "c": 3}]}
- beats: "range năm có số năm" → range(5) có số 5?; "break khác continue" → break khác continue?; "thiếu gì" → Kẹt do thiếu gì?

## Scene 45 — Tóm lại

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. while lặp khi điều kiện còn đúng, nên phải có chỗ làm nó đổi. for đi qua một dãy. range không lấy điểm dừng. Cộng dồn thì đặt tổng trước vòng. break thoát, continue bỏ lượt. Chương trình chạy mãi thì tìm ngay dòng làm điều kiện đổi."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "while: cần thay đổi", "at": "while lặp khi", "icon": "repeat"}, {"t": "range: bỏ điểm dừng", "at": "range không lấy", "icon": "data"}, {"t": "Tổng đặt trước vòng", "at": "Cộng dồn thì", "icon": "money"}, {"t": "break thoát, continue bỏ", "at": "break thoát", "icon": "key"}]}
- beats: "while lặp khi" → while: cần thay đổi; "range không lấy" → range: bỏ điểm dừng; "Cộng dồn thì" → Tổng đặt trước vòng; "break thoát" → break thoát, continue bỏ

## Scene 46 — Bài tiếp

- type: cta
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy đã làm lại được trăm lần. Nhưng điểm của mười môn thì cất ở đâu, chẳng lẽ đặt mười biến? Bài tiếp theo, mình gặp list. List cho một cái tên giữ cả mười điểm, rồi vòng for đi qua từng điểm. Nhớ viết thử bảng nhân trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "List"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 8 | sfx__ui__ding-success__v1 | "vòng lặp dừng" |
| 11 | sfx__ui__error-buzz__v1 | "vòng lặp vô hạn" |
| 15 | sfx__ui__ding-success__v1 | "ba số" |
| 18 | sfx__ui__ding-success__v1 | "mười, bảy, bốn, một" |
| 24 | sfx__ui__ding-success__v1 | "Tổng là mười lăm" |
| 30 | sfx__ui__ding-success__v1 | "Tổng bằng mười" |
| 32 | sfx__ui__ding-success__v1 | "hai mươi ba" |
| 36 | sfx__ui__error-buzz__v1 | "Type Error" |
| 37 | sfx__ui__error-buzz__v1 | "Syntax Error" |
| 40 | sfx__ui__ding-success__v1 | "một, hai, bốn" |
| 43 | sfx__ui__ding-success__v1 | "một tới năm" |
