---
format: youtube
lesson: tracks/python/core/L0-beginner/010-lists/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.6s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Điểm của mười môn học, chẳng lẽ bạn đặt mười cái tên biến khác nhau? Phải có một chỗ nào đó chứa được tất cả."
- slots: {"hook.text": "10 môn, 10 biến?"}

## Scene 2 — Hứa

- type: title
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn tạo được một danh sách, lấy, thêm, xoá, sửa phần tử, đi qua từng phần tử, và hiểu vì sao sửa một tên mà tên kia cũng đổi. Bạn chỉ cần nhớ vòng lặp và chuỗi ở các bài trước."
- slots: {"title.kicker": "PYTHON #010", "title.title": "Cất nhiều giá trị", "title.sub": "tạo list → sửa list → duyệt và chép"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — List là gì

- type: board
- duration: 18.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem ví dụ trước. Bạn viết scores bằng ngoặc vuông chín, bảy, tám. Rồi in scores ra. Màn hình hiện lại cả ba số trong ngoặc vuông. Chỉ một cái tên mà giữ được cả ba giá trị. List nghĩa là danh sách: một dãy giá trị có thứ tự, viết trong ngoặc vuông, cách nhau bằng dấu phẩy. Mỗi giá trị trong đó gọi là một phần tử. Khác chuỗi, list sửa được sau khi tạo."
- slots: {"board.layout": "flow", "board.title": "List là gì", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "scores = [9, 7, 8]", "at": "viết scores bằng", "icon": "pencil", "c": 6}, {"t": "In ra cả ba", "at": "hiện lại cả ba số", "icon": "check", "c": "ok"}, {"t": "Dãy có thứ tự", "at": "dãy giá trị có thứ tự", "icon": "data"}, {"t": "Sửa được", "at": "list sửa được", "icon": "repeat", "c": 2}]}
- beats: "viết scores bằng" → scores = [9, 7, 8]; "hiện lại cả ba số" → In ra cả ba; "dãy giá trị có thứ tự" → Dãy có thứ tự; "list sửa được" → Sửa được

## Scene 5 — Đọc như chuỗi

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách lấy phần tử giống hệt chuỗi. Vị trí đếm từ không. Số âm đếm từ cuối. Lệnh len cho biết có mấy phần tử. Cắt một đoạn thì ra một list mới, và không lấy vị trí dừng. Khác một điểm: ở list, bạn còn gán được vào từng vị trí."
- slots: {"board.layout": "rows", "board.title": "Đọc như chuỗi", "board.kicker": "ÔN NỐI", "board.items": [{"t": "Đếm từ 0", "at": "Vị trí đếm từ không", "icon": "target"}, {"t": "Số âm: từ cuối", "at": "Số âm đếm", "icon": "repeat"}, {"t": "len: số phần tử", "at": "Lệnh len", "icon": "data"}, {"t": "Cắt: ra list mới", "at": "Cắt một đoạn", "icon": "file"}]}
- beats: "Vị trí đếm từ không" → Đếm từ 0; "Số âm đếm" → Số âm: từ cuối; "Lệnh len" → len: số phần tử; "Cắt một đoạn" → Cắt: ra list mới

## Scene 6 — Đoán lấy phần tử

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh sách fruits có bốn món theo thứ tự: táo, cam, chuối, xoài. Vị trí số một là món nào, và vị trí âm một là món nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lấy phần tử", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "táo, cam, chuối, xoài", "at": "có bốn món", "icon": "data", "c": 1}, {"t": "fruits[1] là gì?", "at": "Vị trí số một", "icon": "question", "c": 6}, {"t": "fruits[-1] là gì?", "at": "vị trí âm một", "icon": "question", "c": 1}]}
- beats: "có bốn món" → táo, cam, chuối, xoài; "Vị trí số một" → fruits[1] là gì?; "vị trí âm một" → fruits[-1] là gì?

## Scene 7 — Đáp án vị trí

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vị trí một là cam, không phải táo, vì táo ở vị trí không. Vị trí âm một là món cuối cùng, là xoài. Cách đếm này y như đoàn tàu ở bài chuỗi. Số âm giúp lấy món cuối mà không cần biết list dài bao nhiêu."
- slots: {"board.layout": "versus", "board.title": "Đáp án vị trí", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "fruits[1]", "at": "Vị trí một là cam", "icon": "check", "c": "ok", "l": ["cam", "táo ở vị trí 0"]}, {"t": "fruits[-1]", "at": "Vị trí âm một là", "icon": "check", "c": "ok", "l": ["xoài", "món cuối"]}]}
- beats: "Vị trí một là cam" → fruits[1]; "Vị trí âm một là" → fruits[-1]
- sound: sfx__ui__ding-success__v1 @ "là xoài"

## Scene 8 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đếm y như đoàn tàu hôm trước!"
- slots: {"react.pose": "cheer", "react.caption": "Y như đoàn *tàu* hôm trước!"}

## Scene 9 — Đoán cắt list

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn bốn món đó. Cắt từ một tới ba, bạn được mấy món, gồm những món nào? Xoài có nằm trong đó không? Nhớ quy tắc dừng trước, viết đáp án ra rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cắt list", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "fruits[1:3]", "at": "Cắt từ một tới ba", "icon": "search", "c": 6}, {"t": "Được mấy món?", "at": "được mấy món", "icon": "question", "c": 1}, {"t": "Có xoài không?", "at": "Xoài có nằm", "icon": "question", "c": 2}]}
- beats: "Cắt từ một tới ba" → fruits[1:3]; "được mấy món" → Được mấy món?; "Xoài có nằm" → Có xoài không?

## Scene 10 — Đáp án cắt

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Được hai món: cam và chuối. Vị trí một và hai được lấy, tới vị trí ba thì dừng nên xoài không có. Lấy số dừng trừ số bắt đầu ra đúng số món. Phần cắt ra là một list mới, list gốc vẫn đủ bốn món."
- slots: {"board.layout": "big", "board.title": "Đáp án cắt", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "2 món", "s": "cam và chuối, không có xoài", "at": "Được hai món", "c": "ok"}]}
- beats: "Được hai món" → 2 món
- sound: sfx__ui__ding-success__v1 @ "cam và chuối"

## Scene 11 — Thêm bằng append

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn thêm một phần tử vào cuối, gọi append, nghĩa là nối thêm. Viết tên list, dấu chấm, append, rồi giá trị trong ngoặc. List cũ dài thêm một, bạn không cần gán lại. Gọi nhiều lần thì các phần tử xếp nối đuôi theo đúng lúc thêm."
- slots: {"board.layout": "flow", "board.title": "Thêm bằng append", "board.kicker": "THÊM", "board.items": [{"t": "Thêm vào cuối", "at": "vào cuối", "icon": "target"}, {"t": ".append(10)", "at": "gọi append", "icon": "pencil"}, {"t": "Không cần gán lại", "at": "không cần gán lại", "icon": "check", "c": "ok"}]}
- beats: "vào cuối" → Thêm vào cuối; "gọi append" → .append(10); "không cần gán lại" → Không cần gán lại

## Scene 12 — Xoá bằng hai cách

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xoá có hai cách. remove thì xoá theo giá trị, gặp cái đầu tiên bằng giá trị đó là xoá. del thì xoá theo vị trí, bạn chỉ ra số vị trí trong ngoặc vuông. Nhớ một câu: remove hỏi cái gì, del hỏi ở đâu."
- slots: {"board.layout": "versus", "board.title": "Xoá bằng hai cách", "board.kicker": "XOÁ", "board.items": [{"t": "remove(7)", "at": "remove thì xoá", "icon": "trash", "c": 1, "l": ["Theo giá trị", "cái đầu tiên bằng 7"]}, {"t": "del scores[1]", "at": "del thì xoá", "icon": "trash", "c": 2, "l": ["Theo vị trí", "vị trí số 1"]}]}
- beats: "remove thì xoá" → remove(7); "del thì xoá" → del scores[1]

## Scene 13 — Đoán remove

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "scores đang là chín, bảy, tám. Gọi remove số bảy, rồi append số mười. List còn lại gồm những số nào, theo thứ tự nào? Làm từng bước một, rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán remove", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[9, 7, 8]", "at": "đang là chín, bảy, tám", "icon": "data", "c": 1}, {"t": "remove(7), append(10)", "at": "Gọi remove", "icon": "pencil"}, {"t": "Còn những số nào?", "at": "gồm những số nào", "icon": "question", "c": 6}]}
- beats: "đang là chín, bảy, tám" → [9, 7, 8]; "Gọi remove" → remove(7), append(10); "gồm những số nào" → Còn những số nào?

## Scene 14 — Đáp án remove

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn chín, tám, mười. Bảy bị lấy đi, các số sau dồn lên, rồi mười được nối vào cuối. Thứ tự không tự sắp xếp lại đâu. Nếu có hai số bảy thì chỉ số bảy đứng trước bị lấy đi."
- slots: {"board.layout": "big", "board.title": "Đáp án remove", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "[9,8,10]", "s": "chưa được sắp xếp", "at": "Còn chín, tám, mười", "c": "ok"}]}
- beats: "Còn chín, tám, mười" → [9,8,10]
- sound: sfx__ui__ding-success__v1 @ "nối vào cuối"

## Scene 15 — Sửa theo vị trí

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn đổi một phần tử thì gán theo vị trí. scores ngoặc vuông không, bằng sáu, là thay phần tử đầu thành sáu. Việc mà chuỗi không cho phép, list làm được ngay. Gán vào vị trí chưa có thì máy báo Index Error, muốn dài thêm phải dùng append."
- slots: {"board.layout": "flow", "board.title": "Sửa theo vị trí", "board.kicker": "SỬA", "board.items": [{"t": "scores[0] = 6", "at": "bằng sáu", "icon": "pencil"}, {"t": "Phần tử đầu đổi", "at": "thay phần tử đầu", "icon": "repeat", "c": 1}, {"t": "Chuỗi thì không", "at": "chuỗi không cho phép", "icon": "warning", "c": "warn"}]}
- beats: "bằng sáu" → scores[0] = 6; "thay phần tử đầu" → Phần tử đầu đổi; "chuỗi không cho phép" → Chuỗi thì không

## Scene 16 — Đoán del

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "scores đang là chín, bảy, tám. Bạn viết del scores ngoặc vuông một, rồi in scores ra. Số nào biến mất, và còn lại những gì? Bấm dừng."
- hold: 3s
- slots: {"board.layout": "rows", "board.title": "Đoán del", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[9, 7, 8]", "at": "đang là chín, bảy, tám", "icon": "data", "c": 1}, {"t": "del scores[1]", "at": "viết del scores", "icon": "trash"}, {"t": "Còn lại gì?", "at": "còn lại những gì", "icon": "question", "c": 6}]}
- beats: "đang là chín, bảy, tám" → [9, 7, 8]; "viết del scores" → del scores[1]; "còn lại những gì" → Còn lại gì?

## Scene 17 — Đáp án del

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn chín và tám. del bỏ phần tử ở vị trí một, tức số bảy, vì vị trí đếm từ không. Ai đoán mất số chín là đang đếm vị trí từ một. Còn remove số một thì sẽ báo lỗi, vì list không có số một."
- slots: {"board.layout": "big", "board.title": "Đáp án del", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "[9, 8]", "s": "vị trí 1 là số 7", "at": "Còn chín và tám", "c": "ok"}]}
- beats: "Còn chín và tám" → [9, 8]

## Scene 18 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xoá theo chỗ, không theo số!"
- slots: {"react.pose": "point", "react.caption": "Xoá theo *chỗ* đó!"}

## Scene 19 — Sắp xếp tại chỗ

- type: board
- duration: 13.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gọi sort thì list tự xếp từ nhỏ đến lớn. Nó sửa ngay chính list đó chứ không tạo bản mới. Với chuỗi, chữ hoa được xếp trước chữ thường. Đừng gán kết quả của sort vào tên mới, vì sort không trả về list nào, tên đó chỉ nhận None, nghĩa là không có gì."
- slots: {"board.layout": "flow", "board.title": "Sắp xếp tại chỗ", "board.kicker": "SORT", "board.items": [{"t": ".sort()", "at": "Gọi sort", "icon": "key"}, {"t": "Sửa chính list đó", "at": "sửa ngay chính list", "icon": "warning", "c": "warn"}, {"t": "Chữ hoa đứng trước", "at": "chữ hoa được xếp trước", "icon": "data"}]}
- beats: "Gọi sort" → .sort(); "sửa ngay chính list" → Sửa chính list đó; "chữ hoa được xếp trước" → Chữ hoa đứng trước

## Scene 20 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một lệnh là cả dãy ngay ngắn!"
- slots: {"react.pose": "happy", "react.caption": "Một lệnh, *ngay ngắn* cả!"}

## Scene 21 — Đoán hai phần tử cuối

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "scores sau khi sắp xếp là tám, chín, mười. Bạn cắt bằng âm hai, dấu hai chấm. Được những số nào? Và chín có nằm trong scores không, máy trả gì? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai phần tử cuối", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[8, 9, 10]", "at": "là tám, chín, mười", "icon": "data", "c": 1}, {"t": "scores[-2:] ra gì?", "at": "Được những số nào", "icon": "question", "c": 6}, {"t": "9 in scores?", "at": "chín có nằm trong", "icon": "question", "c": 1}]}
- beats: "là tám, chín, mười" → [8, 9, 10]; "Được những số nào" → scores[-2:] ra gì?; "chín có nằm trong" → 9 in scores?

## Scene 22 — Đáp án hai cuối

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cắt âm hai ra chín và mười, tức hai phần tử cuối. Còn chín có trong scores nên máy trả True. Từ in hỏi giá trị, không hỏi vị trí. Kết quả của phép cắt vẫn là một list. Ai đoán chỉ ra chín là nhầm cắt đoạn với lấy một phần tử."
- slots: {"board.layout": "versus", "board.title": "Đáp án hai cuối", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "scores[-2:]", "at": "Cắt âm hai", "icon": "check", "c": "ok", "l": ["[9, 10]", "hai phần tử cuối"]}, {"t": "9 in scores", "at": "chín có trong scores", "icon": "check", "c": "ok", "l": ["True", "hỏi giá trị"]}]}
- beats: "Cắt âm hai" → scores[-2:]; "chín có trong scores" → 9 in scores
- sound: sfx__ui__ding-success__v1 @ "trả True"

## Scene 23 — Đi qua từng phần tử

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn làm việc với từng phần tử, dùng vòng for đã học. for score in scores lấy lần lượt từng số từ đầu tới cuối, mỗi lần gán vào score, rồi chạy khối lệnh. Bạn không cần biết trước list dài bao nhiêu."
- slots: {"board.layout": "flow", "board.title": "Đi qua từng phần tử", "board.kicker": "DUYỆT", "board.items": [{"t": "for ... in scores", "at": "for score in scores", "icon": "repeat"}, {"t": "Từ đầu tới cuối", "at": "lần lượt từng số", "icon": "data", "c": 1}, {"t": "Chạy khối mỗi lần", "at": "chạy khối lệnh", "icon": "check", "c": "ok"}]}
- beats: "for score in scores" → for ... in scores; "lần lượt từng số" → Từ đầu tới cuối; "chạy khối lệnh" → Chạy khối mỗi lần

## Scene 24 — Tổng và trung bình

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghép với mẫu cộng dồn. total bắt đầu bằng không, mỗi lần cộng thêm một điểm. Hết vòng, chia total cho len của scores thì được trung bình. Với sáu, tám, bảy, tổng là hai mươi mốt. Đổi số điểm trong list thì không phải sửa dòng tính."
- slots: {"board.layout": "flow", "board.title": "Tổng và trung bình", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "total = 0", "at": "total bắt đầu", "icon": "money", "c": 6}, {"t": "Cộng từng điểm", "at": "cộng thêm một điểm", "icon": "repeat", "c": 1}, {"t": "total / len(...)", "at": "chia total cho len", "icon": "data"}, {"t": "Tổng 21", "at": "hai mươi mốt", "icon": "check", "c": "ok"}]}
- beats: "total bắt đầu" → total = 0; "cộng thêm một điểm" → Cộng từng điểm; "chia total cho len" → total / len(...); "hai mươi mốt" → Tổng 21

## Scene 25 — Đoán trung bình

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tổng là hai mươi mốt, có ba điểm. Lệnh in trung bình dùng một dấu gạch chéo. Máy in ra bảy, hay bảy chấm không, hay số khác? Nhớ bài toán tử rồi bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán trung bình", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "21 / 3", "at": "có ba điểm", "icon": "data", "c": 1}, {"t": "In 7 hay 7.0?", "at": "in ra bảy", "icon": "question", "c": 6}]}
- beats: "có ba điểm" → 21 / 3; "in ra bảy" → In 7 hay 7.0?

## Scene 26 — Đáp án trung bình

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in bảy chấm không. Một dấu gạch chéo luôn cho ra số thập phân, kể cả khi chia vừa hết. Kiểu của kết quả là float. Muốn phần nguyên thì dùng hai gạch chéo như đã học. Ai đoán bảy là quên rằng kiểu kết quả không phụ thuộc chia hết hay không."
- slots: {"board.layout": "big", "board.title": "Đáp án trung bình", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "7.0", "s": "phép / luôn ra float", "at": "bảy chấm không", "c": "ok"}]}
- beats: "bảy chấm không" → 7.0
- sound: sfx__ui__ding-success__v1 @ "bảy chấm không"

## Scene 27 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chia vừa hết mà vẫn có đuôi!"
- slots: {"react.pose": "point", "react.caption": "Chia hết vẫn có *đuôi*!"}

## Scene 28 — Hai tên một list

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới điều bất ngờ nhất. a là list một, hai. Bạn viết b bằng a, rồi append số ba vào b. Sau đó in a. Trước khi nghe tiếp, bạn hãy đoán a gồm những gì."
- hold: 4s
- slots: {"board.layout": "chat", "board.title": "a gồm những gì?", "board.kicker": "QUAN TRỌNG", "board.items": [{"t": "a = [1, 2]", "at": "a là list một", "who": "you"}, {"t": "b = a", "at": "viết b bằng a", "who": "you"}, {"t": "b.append(3)", "at": "append số ba vào b", "who": "you"}, {"t": "print(a) → ?", "at": "Sau đó in a", "who": "you"}]}
- beats: "a là list một" → a = [1, 2]; "viết b bằng a" → b = a; "append số ba vào b" → b.append(3); "Sau đó in a" → print(a) → ?

## Scene 29 — Đáp án hai tên

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "a thành một, hai, ba. Dù bạn không hề đụng tới tên a. Phép gán b bằng a không chép list, nó chỉ cho thêm một tên cùng trỏ tới đúng list đó. Đổi qua tên b cũng là đổi chính list mà a đang trỏ tới."
- slots: {"board.layout": "big", "board.title": "Đáp án hai tên", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "[1,2,3]", "s": "a và b cùng một list", "at": "một, hai, ba", "c": "warn"}]}
- beats: "một, hai, ba" → [1,2,3]
- sound: sfx__ui__error-buzz__v1 @ "một, hai, ba"

## Scene 30 — Một tủ hai nhãn

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hình dung một cái tủ dán hai nhãn. Mở bằng nhãn a hay nhãn b đều là cùng một tủ. Bỏ đồ qua nhãn này thì gọi nhãn kia cũng thấy. Với số và chữ thì bạn không gặp chuyện này. Vì list sửa được tại chỗ nên chuyện này mới lộ ra."
- slots: {"board.layout": "flow", "board.title": "Một tủ hai nhãn", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Một cái tủ", "at": "một cái tủ", "icon": "shield", "c": 1}, {"t": "Nhãn a, nhãn b", "at": "nhãn a hay nhãn b", "icon": "pencil", "c": 6}, {"t": "Cả hai đều thấy", "at": "Bỏ đồ qua nhãn này", "icon": "eye", "c": "warn"}]}
- beats: "một cái tủ" → Một cái tủ; "nhãn a hay nhãn b" → Nhãn a, nhãn b; "Bỏ đồ qua nhãn này" → Cả hai đều thấy

## Scene 31 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cứ tưởng chép, hoá ra dán nhãn!"
- slots: {"react.pose": "surprised", "react.caption": "Tưởng chép, hoá ra *dán nhãn*!"}

## Scene 32 — Sao chép thật

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn một bản riêng thì sao chép. Viết c bằng a ngoặc vuông hai chấm, hoặc a chấm copy. Cả hai tạo list mới, nên sửa c không đụng tới a. Viết c bằng a không có ngoặc vuông thì lại thành hai tên một list."
- slots: {"board.layout": "versus", "board.title": "Sao chép thật", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "c = a[:]", "at": "Viết c bằng a", "icon": "repeat", "c": 1, "l": ["Cắt cả list", "ra list mới"]}, {"t": "c = a.copy()", "at": "a chấm copy", "icon": "repeat", "c": 2, "l": ["Lệnh sao chép", "ra list mới"]}], "board.verdict": "Sửa c, a không đổi", "board.verdict_at": "không đụng tới a"}
- beats: "Viết c bằng a" → c = a[:]; "a chấm copy" → c = a.copy()

## Scene 33 — Đoán bản sao

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "a là list một, hai. c là bản sao a ngoặc vuông hai chấm. Bạn thêm số ba vào c, rồi đổi phần tử đầu của c thành chín. Lúc này a là gì, c là gì? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bản sao", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "c = a[:]", "at": "c là bản sao", "icon": "repeat"}, {"t": "c.append(3), c[0] = 9", "at": "Bạn thêm số ba", "icon": "pencil"}, {"t": "a là gì? c là gì?", "at": "a là gì", "icon": "question", "c": 6}]}
- beats: "c là bản sao" → c = a[:]; "Bạn thêm số ba" → c.append(3), c[0] = 9; "a là gì" → a là gì? c là gì?

## Scene 34 — Đáp án bản sao

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "a vẫn là một, hai, còn c là chín, hai, ba. Vì c là list mới nên mọi thay đổi chỉ nằm ở c. Hai cái tủ riêng, hai nội dung riêng. Gặp dữ liệu đổi lạ thì kiểm xem mình đã chép hay chỉ dán nhãn."
- slots: {"board.layout": "versus", "board.title": "Đáp án bản sao", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "a", "at": "a vẫn là", "icon": "check", "c": "ok", "l": ["[1, 2]", "không bị đụng"]}, {"t": "c", "at": "còn c là", "icon": "pencil", "c": 2, "l": ["[9, 2, 3]", "mọi thay đổi ở đây"]}]}
- beats: "a vẫn là" → a; "còn c là" → c
- sound: sfx__ui__ding-success__v1 @ "Hai cái tủ riêng"

## Scene 35 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thế là hai tủ riêng, yên chuyện!"
- slots: {"react.pose": "cheer", "react.caption": "Hai tủ *riêng*, yên tâm!"}

## Scene 36 — Hai lỗi khi tìm

- type: board
- duration: 17.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi đầu tiên: list có hai món mà bạn đòi vị trí số năm. Máy báo Index Error, chỉ số nằm ngoài list. Muốn lấy món cuối thì dùng âm một. Kiểm độ dài bằng len trước khi lấy cũng là một cách. Lỗi thứ hai: remove chuối trong khi list không có chuối. Máy báo Value Error. Cách an toàn là hỏi trước bằng từ in, có thì mới xoá."
- slots: {"board.layout": "chat", "board.title": "Hai lỗi khi tìm", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "fruits[5]", "at": "đòi vị trí số năm", "who": "you", "mark": "err"}, {"t": "IndexError: list index out of range", "at": "Máy báo Index Error", "who": "ai", "mark": "err"}, {"t": "fruits.remove(\"chuối\")", "at": "remove chuối", "who": "you", "mark": "err"}, {"t": "ValueError: list.remove(x): x not in list", "at": "Máy báo Value Error", "who": "ai", "mark": "err"}]}
- beats: "đòi vị trí số năm" → fruits[5]; "Máy báo Index Error" → IndexError: list index out of range; "remove chuối" → fruits.remove("chuối"); "Máy báo Value Error" → ValueError: list.remove(x): x not in list
- sound: sfx__ui__error-buzz__v1 @ "Index Error"

## Scene 37 — Đoán cộng số

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn thêm số ba vào list một, hai, nên viết list cộng ba. Máy sẽ cho ra list mới, cộng ba vào từng phần tử, hay báo lỗi? Nghĩ xem dấu cộng làm gì với list."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cộng số", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "numbers + 3", "at": "viết list cộng ba", "icon": "search", "c": 6}, {"t": "Ra list mới?", "at": "cho ra list mới", "icon": "question", "c": 1}, {"t": "Hay báo lỗi?", "at": "hay báo lỗi", "icon": "question", "c": 2}]}
- beats: "viết list cộng ba" → numbers + 3; "cho ra list mới" → Ra list mới?; "hay báo lỗi" → Hay báo lỗi?

## Scene 38 — Đáp án cộng số

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Type Error, vì dấu cộng chỉ nối list với list. Muốn thêm một số thì gọi append, hoặc cộng với một list có một phần tử là số ba. Trong thông báo có chữ concatenate, nghĩa là nối, nên biết ngay dấu cộng đang đòi một list."
- slots: {"board.layout": "chat", "board.title": "Đáp án cộng số", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "numbers + 3", "at": "Máy báo", "who": "you", "mark": "err"}, {"t": "TypeError: can only concatenate list (not \"int\") to list", "at": "Type Error", "who": "ai", "mark": "err"}, {"t": "numbers.append(3)", "at": "gọi append", "who": "you", "mark": "ok"}]}
- beats: "Máy báo" → numbers + 3; "Type Error" → TypeError: can only concatenate list (not "int") to list; "gọi append" → numbers.append(3)
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 39 — Việc cần làm

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm danh sách việc. Ban đầu có học Python, làm bài tập, đi bộ. Thêm uống nước vào cuối, xoá đi bộ, rồi in ra số việc. Hai dòng đầu dùng append và remove. Gõ sai một chữ trong remove, ví dụ Đi bộ viết hoa, là máy báo Value Error."
- slots: {"board.layout": "rows", "board.title": "Việc cần làm", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "Ban đầu 3 việc", "at": "Ban đầu có", "icon": "file", "c": 1}, {"t": "Thêm: uống nước", "at": "Thêm uống nước", "icon": "pencil", "c": 1}, {"t": "Xoá: đi bộ", "at": "xoá đi bộ", "icon": "trash", "c": 2}, {"t": "In số việc", "at": "in ra số việc", "icon": "data"}]}
- beats: "Ban đầu có" → Ban đầu 3 việc; "Thêm uống nước" → Thêm: uống nước; "xoá đi bộ" → Xoá: đi bộ; "in ra số việc" → In số việc

## Scene 40 — Đoán số việc

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau khi thêm một việc và xoá một việc, len của danh sách bằng mấy? Và hỏi học Python có nằm trong danh sách không, máy trả True hay False? Bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán số việc", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "len(todo) = ?", "at": "len của danh sách", "icon": "question", "c": 1}, {"t": "\"học Python\" in todo?", "at": "học Python có nằm", "icon": "question", "c": 2}]}
- beats: "len của danh sách" → len(todo) = ?; "học Python có nằm" → "học Python" in todo?

## Scene 41 — Đáp án số việc

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "len bằng ba, vì thêm một rồi bớt một. Học Python vẫn còn đó nên máy trả True. Danh sách in ra giữ đúng thứ tự, uống nước đứng cuối. Ai đoán bốn là quên trừ việc vừa xoá. Nhớ đếm lại sau mỗi lệnh sửa."
- slots: {"board.layout": "flow", "board.title": "Đáp án số việc", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "len = 3", "at": "len bằng ba", "icon": "data", "c": 1}, {"t": "True", "at": "máy trả True", "icon": "check", "c": "ok"}, {"t": "uống nước ở cuối", "at": "uống nước đứng cuối", "icon": "target"}]}
- beats: "len bằng ba" → len = 3; "máy trả True" → True; "uống nước đứng cuối" → uống nước ở cuối
- sound: sfx__ui__ding-success__v1 @ "máy trả True"

## Scene 42 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh sách việc đã gọn hẳn rồi!"
- slots: {"react.pose": "happy", "react.caption": "Việc cần làm, *gọn* rồi!"}

## Scene 43 — Đoán duyệt và cộng

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm một bài vòng lặp. scores là sáu, tám, bảy. total bắt đầu bằng không, mỗi lần cộng thêm score. Sau lần lặp thứ hai, total đang bằng mấy, chưa phải lúc kết thúc? Đi từng lần rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán duyệt và cộng", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "scores = [6, 8, 7]", "at": "scores là sáu, tám, bảy", "icon": "data", "c": 1}, {"t": "total = 0, cộng dồn", "at": "total bắt đầu", "icon": "repeat"}, {"t": "Sau lần 2 bằng mấy?", "at": "Sau lần lặp thứ hai", "icon": "question", "c": 6}]}
- beats: "scores là sáu, tám, bảy" → scores = [6, 8, 7]; "total bắt đầu" → total = 0, cộng dồn; "Sau lần lặp thứ hai" → Sau lần 2 bằng mấy?

## Scene 44 — Đáp án sau lần hai

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau lần hai, total bằng mười bốn. Lần một cộng sáu được sáu. Lần hai cộng tám được mười bốn. Còn một lần nữa cộng bảy mới ra hai mươi mốt. Muốn tự kiểm thì in total ngay trong vòng lặp."
- slots: {"board.layout": "flow", "board.title": "Đáp án sau lần hai", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Sau lần 1: 6", "at": "Lần một", "icon": "data", "c": 1}, {"t": "Sau lần 2: 14", "at": "Lần hai", "icon": "check", "c": "ok"}, {"t": "Sau lần 3: 21", "at": "Còn một lần nữa", "icon": "data", "c": 1}]}
- beats: "Lần một" → Sau lần 1: 6; "Lần hai" → Sau lần 2: 14; "Còn một lần nữa" → Sau lần 3: 21
- sound: sfx__ui__ding-success__v1 @ "được mười bốn"

## Scene 45 — Đoán sort chữ

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Danh sách có hai chữ: cam viết thường và Táo viết hoa chữ đầu. Gọi sort xong, chữ nào đứng trước? Đừng xếp theo từ điển tiếng Việt, hãy nhớ quy tắc hoa thường của Python rồi bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán sort chữ", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[\"cam\", \"Táo\"]", "at": "có hai chữ", "icon": "file", "c": 1}, {"t": "Chữ nào đứng trước?", "at": "chữ nào đứng trước", "icon": "question", "c": 6}]}
- beats: "có hai chữ" → ["cam", "Táo"]; "chữ nào đứng trước" → Chữ nào đứng trước?

## Scene 46 — Đáp án sort chữ

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Táo đứng trước, vì chữ hoa được xếp trước chữ thường theo mã ký tự. Muốn xếp theo ý mình thì bài mười lăm sẽ dạy cách đặt tiêu chí riêng. Đổi cả hai về chữ thường thì cam mới đứng trước."
- slots: {"board.layout": "big", "board.title": "Đáp án sort chữ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Táo", "s": "chữ hoa xếp trước chữ thường", "at": "Táo đứng trước", "c": "ok"}]}
- beats: "Táo đứng trước" → Táo
- sound: sfx__ui__ding-success__v1 @ "Táo đứng trước"

## Scene 47 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Phần tử đầu ở vị trí số mấy? remove xoá theo giá trị hay theo vị trí? Và b bằng a thì có mấy list? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Phần tử đầu số mấy?", "at": "Phần tử đầu ở", "icon": "question", "c": 1}, {"t": "remove theo gì?", "at": "remove xoá theo", "icon": "question", "c": 2}, {"t": "b = a: mấy list?", "at": "có mấy list", "icon": "question", "c": 3}]}
- beats: "Phần tử đầu ở" → Phần tử đầu số mấy?; "remove xoá theo" → remove theo gì?; "có mấy list" → b = a: mấy list?

## Scene 48 — Tóm lại

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. List là dãy sửa được, đếm từ không. append thêm, remove và del xoá, sort xếp tại chỗ. for đi qua từng phần tử. b bằng a là cùng một list, muốn riêng thì sao chép. Thấy list tự đổi thì kiểm xem có hai tên đang trỏ cùng một chỗ không."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "List sửa được, đếm từ 0", "at": "dãy sửa được", "icon": "data"}, {"t": "append, remove, del, sort", "at": "append thêm", "icon": "pencil"}, {"t": "for duyệt từng phần tử", "at": "for đi qua", "icon": "repeat"}, {"t": "b = a: cùng một list", "at": "b bằng a là", "icon": "warning"}]}
- beats: "dãy sửa được" → List sửa được, đếm từ 0; "append thêm" → append, remove, del, sort; "for đi qua" → for duyệt từng phần tử; "b bằng a là" → b = a: cùng một list

## Scene 49 — Bài tiếp

- type: cta
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn đã có đủ mảnh ghép: hỏi, chọn, lặp, và cất vào list. Bài cuối, mình ghép tất cả thành một trò chơi đoán số. Ở đó list dùng để nhớ mọi lần bạn đã đoán. Nhớ tự chép list thử trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Trò chơi đoán số"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__ding-success__v1 | "là xoài" |
| 10 | sfx__ui__ding-success__v1 | "cam và chuối" |
| 14 | sfx__ui__ding-success__v1 | "nối vào cuối" |
| 22 | sfx__ui__ding-success__v1 | "trả True" |
| 26 | sfx__ui__ding-success__v1 | "bảy chấm không" |
| 29 | sfx__ui__error-buzz__v1 | "một, hai, ba" |
| 34 | sfx__ui__ding-success__v1 | "Hai cái tủ riêng" |
| 36 | sfx__ui__error-buzz__v1 | "Index Error" |
| 38 | sfx__ui__error-buzz__v1 | "Type Error" |
| 41 | sfx__ui__ding-success__v1 | "máy trả True" |
| 44 | sfx__ui__ding-success__v1 | "được mười bốn" |
| 46 | sfx__ui__ding-success__v1 | "Táo đứng trước" |
