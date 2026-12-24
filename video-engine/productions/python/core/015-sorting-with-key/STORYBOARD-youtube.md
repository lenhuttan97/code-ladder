---
format: youtube
lesson: tracks/python/core/L1-junior/015-sorting-with-key/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có danh sách sinh viên gồm tên, điểm và năm sinh, và cần xếp theo điểm. Python làm sao biết phải nhìn vào cột nào?"
- slots: {"hook.text": "Xếp theo cột nào?"}

## Scene 2 — Hứa

- type: title
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn chọn được sorted hay sort, viết được hàm key, xếp theo nhiều tiêu chí, và gỡ được bốn lỗi hay gặp. Bạn cần nhớ lambda ở bài trước. Ví dụ chính là bảng điểm của bốn sinh viên."
- slots: {"title.kicker": "PYTHON #015", "title.title": "Xếp theo ý mình", "title.sub": "sorted / sort → key → nhiều tiêu chí → lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Dữ liệu nhiều cột

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ở bài list, sort đã xếp số tăng dần. Dữ liệu thật thường là nhiều dòng, mỗi dòng nhiều cột, ví dụ tên, điểm, năm sinh. Ta cần nói với Python so theo cột nào, và đó là việc đưa một hàm vào hàm khác."
- slots: {"board.layout": "flow", "board.title": "Dữ liệu nhiều cột", "board.kicker": "BÀI TOÁN", "board.items": [{"t": "số: tăng dần", "at": "xếp số tăng dần", "icon": "check"}, {"t": "dòng nhiều cột", "at": "nhiều cột", "icon": "data", "c": 1}, {"t": "đưa hàm vào", "at": "đưa một hàm", "icon": "gear", "c": 6}]}
- beats: "xếp số tăng dần" → số: tăng dần; "nhiều cột" → dòng nhiều cột; "đưa một hàm" → đưa hàm vào

## Scene 5 — Đoán sort trả về

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "numbers đang là ba, một, hai. Bạn viết result bằng numbers chấm sort, rồi in numbers, sau đó in result. Dòng thứ hai hiện ba số đã xếp, hay hiện thứ khác? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sort trả về", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "numbers = [3, 1, 2]", "at": "numbers đang là", "icon": "data", "c": 1}, {"t": "result = numbers.sort()", "at": "result bằng numbers chấm sort", "icon": "pencil", "c": 6}, {"t": "In result ra gì?", "at": "Dòng thứ hai", "icon": "question", "c": 6}]}
- beats: "numbers đang là" → numbers = [3, 1, 2]; "result bằng numbers chấm sort" → result = numbers.sort(); "Dòng thứ hai" → In result ra gì?

## Scene 6 — Đáp án sort

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hiện None. sort xếp ngay trong numbers, nên dòng đầu in ra một, hai, ba. Còn bản thân nó không trả về list nào, nên result chỉ nhận None, nghĩa là không có gì. Ai đoán ra danh sách là đang nhầm sort với sorted."
- slots: {"board.layout": "big", "board.title": "Đáp án sort", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "None", "s": "sort sửa tại chỗ", "at": "Hiện None", "c": "ok"}]}
- beats: "Hiện None" → None
- sound: sfx__ui__ding-success__v1 @ "Hiện None"

## Scene 7 — sorted và sort

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "sorted nhận list, tuple, set hay dict và trả về một list mới, dữ liệu gốc giữ nguyên. sort chỉ có ở list, đổi thứ tự ngay trong list đó. Khi chưa chắc, dùng sorted để còn bản gốc. Đổi lại, nó tốn thêm chỗ cho list mới."
- slots: {"board.layout": "versus", "board.title": "sorted và sort", "board.kicker": "SO SÁNH", "board.items": [{"t": "sorted(x)", "at": "sorted nhận", "icon": "check", "c": "ok", "l": ["list mới", "gốc còn nguyên"]}, {"t": "x.sort()", "at": "sort chỉ có ở list", "icon": "pencil", "c": 2, "l": ["sửa tại chỗ", "trả về None"]}], "board.verdict": "Chưa chắc thì dùng sorted", "board.verdict_at": "còn bản gốc"}
- beats: "sorted nhận" → sorted(x); "sort chỉ có ở list" → x.sort()

## Scene 8 — Gán kết quả sort

- type: mistake
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là lỗi hay gặp nhất. ordered nhận kết quả của sort, tức là None, rồi lấy phần tử đầu của nó thì báo Type Error, vì None không lấy chỉ số được. Đổi sang sorted là ordered có list thật."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/015-sorting-with-key/code/broken_sort_result.py", "mistake.error": "TypeError: 'NoneType' object is not subscriptable", "mistake.code_fix": "video-engine/productions/python/core/015-sorting-with-key/snippets/fixed_sort_result.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 9 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xếp xong mà trả tay không!"
- slots: {"react.pose": "shrug", "react.caption": "Xếp xong, trả *tay không*!"}

## Scene 10 — Xếp ngược

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn giảm dần thì thêm reverse bằng True vào sorted. File này cho numbers là năm, hai, chín. Dòng đầu in bản đã xếp giảm, dòng sau in lại numbers để thấy bản gốc vẫn nguyên thứ tự ban đầu."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/you_do_1_descending.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "[9, 5, 2]\n[5, 2, 9]"}

## Scene 11 — key là gì

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới câu hỏi chính. key nhận một hàm. Python gọi hàm đó một lần cho mỗi phần tử, rồi xếp theo kết quả nhận được. Phần tử thì không bị đổi, hàm chỉ quyết định nhìn vào đâu để so."
- slots: {"board.layout": "flow", "board.title": "key là gì", "board.kicker": "THAM SỐ KEY", "board.items": [{"t": "key = một hàm", "at": "key nhận một hàm", "icon": "key"}, {"t": "gọi mỗi phần tử", "at": "cho mỗi phần tử", "icon": "repeat"}, {"t": "so theo kết quả", "at": "theo kết quả", "icon": "scale"}, {"t": "phần tử không đổi", "at": "không bị đổi", "icon": "shield", "c": "ok"}]}
- beats: "key nhận một hàm" → key = một hàm; "cho mỗi phần tử" → gọi mỗi phần tử; "theo kết quả" → so theo kết quả; "không bị đổi" → phần tử không đổi

## Scene 12 — Đoán xếp độ dài

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "words gồm chuối, ổi và cam. Bạn viết sorted words với key bằng len. Chữ nào đứng đầu, chữ nào đứng cuối? Nhớ đếm số ký tự của từng chữ rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán xếp độ dài", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[\"chuối\", \"ổi\", \"cam\"]", "at": "words gồm", "icon": "data", "c": 1}, {"t": "key=len", "at": "key bằng len", "icon": "key", "c": 6}, {"t": "Thứ tự ra sao?", "at": "Chữ nào đứng đầu", "icon": "question", "c": 6}]}
- beats: "words gồm" → ["chuối", "ổi", "cam"]; "key bằng len" → key=len; "Chữ nào đứng đầu" → Thứ tự ra sao?

## Scene 13 — Đáp án độ dài

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ổi đứng đầu, rồi cam, chuối đứng cuối. Độ dài lần lượt là hai, ba và năm. Python so ba con số đó, còn kết quả vẫn là ba chữ nguyên vẹn, không phải ba con số. Dấu thanh của chữ ổi không làm chữ dài hơn."
- slots: {"board.layout": "flow", "board.title": "Đáp án độ dài", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "ổi: 2", "at": "Ổi đứng đầu", "icon": "check", "c": "ok"}, {"t": "cam: 3", "at": "rồi cam", "icon": "check", "c": 1}, {"t": "chuối: 5", "at": "chuối đứng cuối", "icon": "check", "c": 2}]}
- beats: "Ổi đứng đầu" → ổi: 2; "rồi cam" → cam: 3; "chuối đứng cuối" → chuối: 5
- sound: sfx__ui__ding-success__v1 @ "Ổi đứng đầu"

## Scene 14 — Đoán gọi len

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết key bằng len mở ngoặc words đóng ngoặc, nghĩ là xếp theo độ dài. Chương trình xếp đúng, hay dừng vì lỗi? Bấm dừng rồi chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gọi len", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "key=len(words)", "at": "key bằng len mở ngoặc", "icon": "pencil", "c": 6}, {"t": "Xếp đúng hay lỗi?", "at": "xếp đúng, hay", "icon": "question", "c": 6}]}
- beats: "key bằng len mở ngoặc" → key=len(words); "xếp đúng, hay" → Xếp đúng hay lỗi?

## Scene 15 — Truyền kết quả thay vì hàm

- type: mistake
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: số nguyên không gọi được. len words chạy trước và cho số ba, nên key thành một con số. Cách sửa là đưa chính hàm len, không ngoặc, để Python gọi nó cho từng chữ. Lỗi này bạn đã gặp ở bài trước."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/015-sorting-with-key/code/broken_key_called.py", "mistake.error": "TypeError: 'int' object is not callable", "mistake.code_fix": "video-engine/productions/python/core/015-sorting-with-key/snippets/fixed_key_called.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 16 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đưa số ba chứ đâu đưa hàm!"
- slots: {"react.pose": "oops", "react.caption": "Đưa *số*, đâu đưa hàm!"}

## Scene 17 — Đoán trùng khoá

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "words giờ là bb, a, cc, d, xếp theo độ dài. a và d dài bằng nhau, bb và cc cũng vậy. Trong mỗi cặp bằng nhau, chữ nào sẽ đứng trước? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trùng khoá", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[\"bb\", \"a\", \"cc\", \"d\"]", "at": "words giờ là", "icon": "data", "c": 1}, {"t": "key=len", "at": "xếp theo độ dài", "icon": "key", "c": 6}, {"t": "Cặp bằng nhau: ai trước?", "at": "chữ nào sẽ đứng trước", "icon": "question", "c": 6}]}
- beats: "words giờ là" → ["bb", "a", "cc", "d"]; "xếp theo độ dài" → key=len; "chữ nào sẽ đứng trước" → Cặp bằng nhau: ai trước?

## Scene 18 — Sắp xếp ổn định

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra a, d, bb, cc. Hai phần tử có key bằng nhau giữ nguyên thứ tự ban đầu. Tính chất này gọi là sắp xếp ổn định, và Python bảo đảm điều đó chứ không phải may rủi theo từng lần chạy."
- slots: {"board.layout": "flow", "board.title": "Sắp xếp ổn định", "board.kicker": "ỔN ĐỊNH", "board.items": [{"t": "a, d, bb, cc", "at": "Ra a, d", "icon": "check", "c": "ok"}, {"t": "bằng thì giữ chỗ", "at": "giữ nguyên thứ tự", "icon": "lock"}, {"t": "ổn định (stable)", "at": "sắp xếp ổn định", "icon": "shield"}, {"t": "Python bảo đảm", "at": "bảo đảm điều đó", "icon": "check"}]}
- beats: "Ra a, d" → a, d, bb, cc; "giữ nguyên thứ tự" → bằng thì giữ chỗ; "sắp xếp ổn định" → ổn định (stable); "bảo đảm điều đó" → Python bảo đảm
- sound: sfx__ui__ding-success__v1 @ "Ra a, d"

## Scene 19 — Đoán theo năm

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "students có Minh sinh hai nghìn lẻ năm, An hai nghìn lẻ sáu, Hoa hai nghìn lẻ tư, Bình hai nghìn lẻ năm. Xếp theo năm tăng dần. Ai đứng đầu, và Minh hay Bình đứng trước?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán theo năm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Minh 2005, An 2006", "at": "có Minh sinh", "icon": "person", "c": 1}, {"t": "Hoa 2004, Bình 2005", "at": "Hoa hai nghìn lẻ tư", "icon": "person", "c": 1}, {"t": "Minh hay Bình trước?", "at": "Minh hay Bình", "icon": "question", "c": 6}]}
- beats: "có Minh sinh" → Minh 2005, An 2006; "Hoa hai nghìn lẻ tư" → Hoa 2004, Bình 2005; "Minh hay Bình" → Minh hay Bình trước?

## Scene 20 — Theo năm sinh

- type: code
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hoa đứng đầu vì sinh sớm nhất. Minh và Bình cùng năm, Minh đứng trước vì vốn nằm trước trong danh sách gốc. Lambda ở đây nhận một sinh viên và đưa ra cột thứ ba, là năm sinh. Cột tên và điểm không được xét tới trong lần này."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/rank_students.py", "code.highlight": "8-13,15,19", "code.lang": "python", "code.output": "Theo năm sinh: ['Hoa', 'Minh', 'Bình', 'An']"}

## Scene 21 — Đoán điểm giảm

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cũng danh sách đó: Minh tám, An chín rưỡi, Hoa tám, Bình chín rưỡi. Xếp theo điểm với reverse bằng True. Minh và Hoa cùng tám điểm, ai đứng trước? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán điểm giảm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Minh 8.0, Hoa 8.0", "at": "Minh tám", "icon": "person", "c": 1}, {"t": "An 9.5, Bình 9.5", "at": "Bình chín rưỡi", "icon": "trophy", "c": 1}, {"t": "Minh hay Hoa trước?", "at": "ai đứng trước", "icon": "question", "c": 6}]}
- beats: "Minh tám" → Minh 8.0, Hoa 8.0; "Bình chín rưỡi" → An 9.5, Bình 9.5; "ai đứng trước" → Minh hay Hoa trước?

## Scene 22 — Điểm cao trước

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Minh đứng trước Hoa. reverse đảo chiều theo điểm, nhưng vẫn ổn định, hai người cùng điểm giữ thứ tự gốc. An cũng đứng trước Bình vì lý do đó. Nhìn dòng in điểm cao trước ta thấy đúng vậy."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/rank_students.py", "code.highlight": "16,20", "code.lang": "python", "code.output": "Điểm cao trước: ['An', 'Bình', 'Minh', 'Hoa']"}

## Scene 23 — Nhiều tiêu chí

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn trùng điểm thì xếp theo tên, cho key trả về một tuple. Python so hai tuple từ trái sang phải. Phần tử đầu khác nhau là xong, bằng nhau mới xét tới phần tử thứ hai. Cần ba tiêu chí thì tuple có ba phần tử."
- slots: {"board.layout": "flow", "board.title": "Nhiều tiêu chí", "board.kicker": "KEY LÀ TUPLE", "board.items": [{"t": "key trả về tuple", "at": "trả về một tuple", "icon": "key"}, {"t": "so trái sang phải", "at": "từ trái sang phải", "icon": "scale"}, {"t": "bằng mới xét tiếp", "at": "bằng nhau mới xét", "icon": "check", "c": "ok"}]}
- beats: "trả về một tuple" → key trả về tuple; "từ trái sang phải" → so trái sang phải; "bằng nhau mới xét" → bằng mới xét tiếp

## Scene 24 — Đoán đảo cả hai

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn điểm cao trước, trùng điểm thì tên từ A. Một bạn viết key là tuple điểm, tên rồi thêm reverse bằng True. Cách đó có ra đúng ý không? Bấm dừng rồi giải thích."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đảo cả hai", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "key=(điểm, tên)", "at": "key là tuple", "icon": "key", "c": 6}, {"t": "reverse=True", "at": "thêm reverse", "icon": "repeat", "c": 2}, {"t": "Đúng ý không?", "at": "ra đúng ý không", "icon": "question", "c": 6}]}
- beats: "key là tuple" → key=(điểm, tên); "thêm reverse" → reverse=True; "ra đúng ý không" → Đúng ý không?

## Scene 25 — Đổi dấu số

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không đúng ý, vì reverse đảo cả hai tiêu chí, tên cũng bị xếp ngược. Thay vào đó, đặt dấu trừ trước điểm: chín rưỡi thành âm chín rưỡi, nhỏ hơn âm tám nên đứng trước, còn tên vẫn từ A."
- slots: {"board.layout": "versus", "board.title": "Đổi dấu số", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "reverse=True", "at": "reverse đảo cả hai", "icon": "cross", "c": "warn", "l": ["đảo cả điểm", "lẫn tên"]}, {"t": "(-điểm, tên)", "at": "đặt dấu trừ", "icon": "check", "c": "ok", "l": ["điểm giảm", "tên tăng"]}]}
- beats: "reverse đảo cả hai" → reverse=True; "đặt dấu trừ" → (-điểm, tên)
- sound: sfx__ui__ding-success__v1 @ "đặt dấu trừ"

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đảo một mà dính cả hai cột!"
- slots: {"react.pose": "oops", "react.caption": "Đảo một, *dính cả hai*!"}

## Scene 27 — Xếp hạng

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng ranking dùng đúng cách đó: key là tuple gồm âm điểm rồi tên. An và Bình cùng chín rưỡi nên xếp theo tên, An trước. Hoa và Minh cùng tám thì Hoa trước, vì H đứng trước M. Đổi thứ tự trong tuple là đổi tiêu chí chính."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/rank_students.py", "code.highlight": "17,21", "code.lang": "python", "code.output": "Điểm cao trước, trùng thì theo tên: ['An', 'Bình', 'Hoa', 'Minh']"}

## Scene 28 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu trừ lật được cả cột!"
- slots: {"react.pose": "cheer", "react.caption": "Một dấu trừ, *lật* cột điểm!"}

## Scene 29 — Chạy cả file

- type: terminal
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy rank students trong terminal. Ba cách xếp và dòng cuối in danh sách gốc, vẫn nguyên Minh, An, Hoa, Bình. Vì dùng sorted nên cả ba lần xếp đều làm trên cùng một dữ liệu gốc. Đọc bốn dòng cạnh nhau là so được ba cách xếp."
- slots: {"terminal.command": "python3 rank_students.py", "terminal.stdout": "Theo năm sinh: ['Hoa', 'Minh', 'Bình', 'An']\nĐiểm cao trước: ['An', 'Bình', 'Minh', 'Hoa']\nĐiểm cao trước, trùng thì theo tên: ['An', 'Bình', 'Hoa', 'Minh']\nDanh sách gốc: ['Minh', 'An', 'Hoa', 'Bình']"}

## Scene 30 — Đoán hai lượt

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn xếp theo lớp, trong mỗi lớp theo tên, bằng hai lượt sắp xếp. Lượt đầu nên xếp theo lớp hay theo tên? Nghĩ tới tính ổn định rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hai lượt", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "hai lượt sắp xếp", "at": "bằng hai lượt", "icon": "repeat"}, {"t": "lớp trước hay tên trước?", "at": "theo lớp hay theo tên", "icon": "question", "c": 6}]}
- beats: "bằng hai lượt" → hai lượt sắp xếp; "theo lớp hay theo tên" → lớp trước hay tên trước?

## Scene 31 — Phụ trước, chính sau

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xếp theo tên trước, theo lớp sau. Lượt sau giữ nguyên thứ tự tên trong mỗi lớp nhờ ổn định. Làm ngược lại thì lượt cuối xếp theo tên, còn lớp chỉ được giữ giữa những người trùng tên. Lượt làm sau cùng là tiêu chí mạnh nhất."
- slots: {"board.layout": "flow", "board.title": "Phụ trước, chính sau", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "lượt 1: theo tên", "at": "Xếp theo tên trước", "icon": "person", "c": 1}, {"t": "lượt 2: theo lớp", "at": "theo lớp sau", "icon": "data", "c": 2}, {"t": "tên vẫn đúng", "at": "giữ nguyên thứ tự tên", "icon": "check", "c": "ok"}]}
- beats: "Xếp theo tên trước" → lượt 1: theo tên; "theo lớp sau" → lượt 2: theo lớp; "giữ nguyên thứ tự tên" → tên vẫn đúng
- sound: sfx__ui__ding-success__v1 @ "theo lớp sau"

## Scene 32 — Hai lượt trong code

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong file này, thành phố cần giảm dần còn tên tăng dần. Thành phố là chuỗi nên không đặt dấu trừ được. Vì vậy xếp tên trước, rồi xếp thành phố với reverse bằng True. Kết quả Vinh đứng trước Hà Nội."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/you_do_4_two_passes.py", "code.highlight": "1-5", "code.lang": "python", "code.output": "Vinh - Bình\nVinh - Lan\nHà Nội - An\nHà Nội - Minh"}

## Scene 33 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chuỗi thì đâu gắn dấu trừ!"
- slots: {"react.pose": "point", "react.caption": "Chuỗi *không* gắn dấu trừ!"}

## Scene 34 — Đoán bảng giá

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bảng giá: sữa ba mươi hai nghìn, trà và bánh cùng mười lăm nghìn, cà phê bốn mươi lăm. Xếp rẻ trước, cùng giá theo tên. Trong tuple key, giá hay tên đứng trước?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bảng giá", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "sữa 32, trà 15, bánh 15", "at": "sữa ba mươi hai", "icon": "money", "c": 1}, {"t": "cà phê 45", "at": "cà phê bốn mươi lăm", "icon": "money", "c": 1}, {"t": "Tuple: cái gì trước?", "at": "giá hay tên", "icon": "question", "c": 6}]}
- beats: "sữa ba mươi hai" → sữa 32, trà 15, bánh 15; "cà phê bốn mươi lăm" → cà phê 45; "giá hay tên" → Tuple: cái gì trước?

## Scene 35 — Đáp án bảng giá

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giá là tiêu chí chính nên đứng trước, tên xét sau. prices chấm items cho các cặp tên và giá, lambda trả về item một rồi item không. Bánh đứng trước trà vì cùng giá mà b trước t. Đảo hai phần tử thì thành xếp theo tên."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/we_do_price_list.py", "code.highlight": "1,3-5", "code.lang": "python", "code.output": "bánh: 15000\ntrà: 15000\nsữa: 32000\ncà phê: 45000"}

## Scene 36 — Đoán duyệt dict

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nếu bạn chỉ viết sorted của một dict có khoá b giá trị một và khoá a giá trị hai, không thêm gì, thì nhận được gì: các cặp, các giá trị, hay các khoá?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán duyệt dict", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "sorted({\"b\": 1, \"a\": 2})", "at": "sorted của một dict", "icon": "search", "c": 6}, {"t": "Cặp, giá trị hay khoá?", "at": "nhận được gì", "icon": "question", "c": 6}]}
- beats: "sorted của một dict" → sorted({"b": 1, "a": 2}); "nhận được gì" → Cặp, giá trị hay khoá?

## Scene 37 — Đáp án duyệt dict

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nhận các khoá đã xếp, là a rồi b, vì duyệt dict cho ra khoá. Muốn xếp theo giá trị thì đưa items vào sorted, key là lambda lấy phần tử số một của mỗi cặp. Giá trị một và hai không hề được xét."
- slots: {"board.layout": "big", "board.title": "Đáp án duyệt dict", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "['a', 'b']", "s": "duyệt dict ra khoá", "at": "các khoá đã xếp", "c": "ok"}]}
- beats: "các khoá đã xếp" → ['a', 'b']
- sound: sfx__ui__ding-success__v1 @ "các khoá đã xếp"

## Scene 38 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Duyệt dict thì chỉ thấy khoá!"
- slots: {"react.pose": "point", "react.caption": "Dict đưa ra *khoá* thôi!"}

## Scene 39 — Lấy món đắt nhất

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vì menu đã xếp rẻ tới đắt, món đắt nhất nằm ở cuối, chỉ số âm một. Đó là một cặp tên và giá, lấy phần tử không là tên. Không cần viết thêm vòng lặp nào để tìm giá lớn nhất."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/we_do_price_list.py", "code.highlight": "7-8", "code.lang": "python", "code.output": "Đắt nhất: cà phê"}

## Scene 40 — Đoán hoa thường

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xếp banana, Cherry viết hoa và apple bằng sorted không thêm key. Theo từ điển thì Cherry đứng cuối. Python có để nó đứng cuối như vậy, hay đứng chỗ khác?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hoa thường", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "banana, Cherry, apple", "at": "Xếp banana", "icon": "data", "c": 1}, {"t": "Cherry đứng đâu?", "at": "đứng chỗ khác", "icon": "question", "c": 6}]}
- beats: "Xếp banana" → banana, Cherry, apple; "đứng chỗ khác" → Cherry đứng đâu?

## Scene 41 — Bỏ qua hoa thường

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không thêm key thì Cherry đứng đầu, vì chữ hoa có mã ký tự nhỏ hơn chữ thường. Đưa key bằng str chấm lower, Python so bản viết thường, còn phần tử giữ nguyên. Kết quả apple, banana, rồi Cherry."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/you_do_2_ignore_case.py", "code.highlight": "1", "code.lang": "python", "code.output": "['apple', 'banana', 'Cherry']"}

## Scene 42 — Đoán lower có ngoặc

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết key bằng str chấm lower, nhưng thêm cặp ngoặc tròn phía sau, giống lúc gọi hàm trên một chuỗi. sorted có nhận dòng này và xếp bình thường không, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lower có ngoặc", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "key=str.lower()", "at": "key bằng str chấm lower", "icon": "pencil", "c": 6}, {"t": "thêm ( )", "at": "thêm cặp ngoặc tròn", "icon": "warning"}, {"t": "Xếp được hay lỗi?", "at": "có nhận dòng này", "icon": "question", "c": 6}]}
- beats: "key bằng str chấm lower" → key=str.lower(); "thêm cặp ngoặc tròn" → thêm ( ); "có nhận dòng này" → Xếp được hay lỗi?

## Scene 43 — Thiếu đối số

- type: mistake
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: str chấm lower cần một đối số. Có ngoặc là gọi nó ngay, mà chưa đưa chuỗi nào vào. Khác với len words lúc nãy, ở đó lời gọi chạy được và cho ra một con số. Bỏ ngoặc là xong."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/015-sorting-with-key/snippets/broken_lower.py", "mistake.error": "TypeError: unbound method str.lower() needs an argument", "mistake.code_fix": "video-engine/productions/python/core/015-sorting-with-key/snippets/fixed_lower.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 44 — Đoán số lẫn chữ

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "values gồm số ba, chuỗi mười và số hai. Bạn gọi sorted values. Python tự hiểu chuỗi mười là số, xếp đại theo một cách nào đó, hay báo lỗi? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số lẫn chữ", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "[3, \"10\", 2]", "at": "values gồm", "icon": "data", "c": 1}, {"t": "sorted(values)", "at": "gọi sorted values", "icon": "pencil", "c": 6}, {"t": "Hiểu, xếp đại, hay lỗi?", "at": "tự hiểu", "icon": "question", "c": 6}]}
- beats: "values gồm" → [3, "10", 2]; "gọi sorted values" → sorted(values); "tự hiểu" → Hiểu, xếp đại, hay lỗi?

## Scene 45 — Số lẫn chuỗi

- type: mistake
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: không so được chuỗi với số. Để xếp, Python phải so từng cặp, và nó không tự đổi kiểu giùm. Thêm key bằng int thì mọi phần tử được so theo số, ra hai, ba, rồi chuỗi mười."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/015-sorting-with-key/code/broken_mixed_types.py", "mistake.error": "TypeError: '<' not supported between instances of 'str' and 'int'", "mistake.code_fix": "video-engine/productions/python/core/015-sorting-with-key/snippets/fixed_mixed_types.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 46 — Đoán số dạng chữ

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "ages gồm chuỗi mười, chuỗi chín và chuỗi hai, gõ từ bàn phím. sorted ages ra thứ tự nào? Để ý đây không còn số nào, toàn chuỗi. Bấm dừng rồi đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số dạng chữ", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "[\"10\", \"9\", \"2\"]", "at": "ages gồm chuỗi mười", "icon": "data", "c": 1}, {"t": "Thứ tự nào?", "at": "ra thứ tự nào", "icon": "question", "c": 6}]}
- beats: "ages gồm chuỗi mười" → ["10", "9", "2"]; "ra thứ tự nào" → Thứ tự nào?

## Scene 47 — Chuỗi số

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra mười, hai, chín. Chuỗi được so từng ký tự, một đứng trước hai nên mười đứng đầu, không hề báo lỗi. Thêm key bằng int thì ra hai, chín, mười. Dữ liệu từ input hay file rất dễ rơi vào bẫy này."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/wrong_text_numbers.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "['10', '2', '9']\n['2', '9', '10']"}

## Scene 48 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không báo lỗi mới đáng ngại!"
- slots: {"react.pose": "surprised", "react.caption": "Sai mà *không báo* lỗi!"}

## Scene 49 — Đoán chữ Đ

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sắp xếp hai chữ cái Z và Đ. Theo bảng chữ cái tiếng Việt thì Đ đứng trước xa Z. Python cho thứ tự nào? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chữ Đ", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "sorted([\"Z\", \"Đ\"])", "at": "hai chữ cái Z và Đ", "icon": "search", "c": 6}, {"t": "Đ hay Z trước?", "at": "thứ tự nào", "icon": "question", "c": 6}]}
- beats: "hai chữ cái Z và Đ" → sorted(["Z", "Đ"]); "thứ tự nào" → Đ hay Z trước?

## Scene 50 — Đáp án chữ Đ

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Z đứng trước Đ. Python so theo mã ký tự, không theo bảng chữ cái tiếng Việt, mà mã của Đ lớn hơn mã của Z. Danh sách tên người Việt vì thế có thể ra thứ tự lạ. Chữ Đ nằm ngoài dải mã của các chữ không dấu."
- slots: {"board.layout": "big", "board.title": "Đáp án chữ Đ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Z, Đ", "s": "so theo mã ký tự", "at": "Z đứng trước Đ", "c": "ok"}]}
- beats: "Z đứng trước Đ" → Z, Đ
- sound: sfx__ui__ding-success__v1 @ "Z đứng trước Đ"

## Scene 51 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chữ Đ xếp sau cả chữ Z!"
- slots: {"react.pose": "surprised", "react.caption": "Đ xếp sau cả *Z*!"}

## Scene 52 — Tự làm việc cần làm

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Mỗi việc là tên, mức ưu tiên, số phút: báo cáo mức hai sáu mươi phút, email mức một mười phút, họp mức một bốn lăm phút. Ưu tiên tăng, cùng mức thì việc lâu hơn trước."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm việc cần làm", "board.kicker": "TỰ LÀM", "board.items": [{"t": "báo cáo: 2, 60", "at": "báo cáo mức hai", "icon": "file", "c": 1}, {"t": "email: 1, 10", "at": "email mức một", "icon": "file", "c": 1}, {"t": "họp: 1, 45", "at": "họp mức một", "icon": "file", "c": 1}, {"t": "Thứ tự in ra?", "at": "Ưu tiên tăng", "icon": "question", "c": 6}]}
- beats: "báo cáo mức hai" → báo cáo: 2, 60; "email mức một" → email: 1, 10; "họp mức một" → họp: 1, 45; "Ưu tiên tăng" → Thứ tự in ra?

## Scene 53 — Đáp án việc cần làm

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In họp, email, rồi báo cáo. key là tuple mức ưu tiên và âm số phút, nên mức một đứng trước, trong đó họp lâu hơn email nên lên trên. Một dấu trừ đổi chiều riêng cột số phút. Số phút không bị đổi, chỉ cách so bị đảo."
- slots: {"code.file": "tracks/python/core/L1-junior/015-sorting-with-key/code/you_do_3_tasks.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "họp\nemail\nbáo cáo"}

## Scene 54 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. sort trả về gì? Muốn điểm giảm mà tên tăng thì viết key thế nào? Và số đang ở dạng chuỗi thì cần thêm gì? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "sort trả về gì?", "at": "sort trả về", "icon": "question", "c": 1}, {"t": "Điểm giảm, tên tăng?", "at": "điểm giảm mà tên", "icon": "question", "c": 2}, {"t": "Chuỗi số: thêm gì?", "at": "cần thêm gì", "icon": "question", "c": 3}]}
- beats: "sort trả về" → sort trả về gì?; "điểm giảm mà tên" → Điểm giảm, tên tăng?; "cần thêm gì" → Chuỗi số: thêm gì?

## Scene 55 — Tóm lại

- type: summary
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. sorted trả list mới, sort sửa tại chỗ và trả None. key nhận một hàm. Nhiều tiêu chí thì trả tuple, muốn giảm riêng một cột số thì thêm dấu trừ. Sắp xếp của Python là ổn định."
- slots: {"summary.points": ["sorted: list mới, sort: None", "key nhận hàm, không nhận kết quả", "Nhiều tiêu chí: tuple, dấu trừ", "Ổn định: bằng thì giữ thứ tự"]}

## Scene 56 — Bài tiếp

- type: cta
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã xếp dữ liệu theo đúng ý mình. Nhưng khi người dùng gõ sai, chương trình dừng giữa chừng thì làm sao? Bài tiếp theo: xử lý lỗi. Nhớ tự viết bài việc cần làm trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Xử lý lỗi"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "Hiện None" |
| 8 | sfx__ui__error-buzz__v1 | "Type Error" |
| 13 | sfx__ui__ding-success__v1 | "Ổi đứng đầu" |
| 15 | sfx__ui__error-buzz__v1 | "Type Error" |
| 18 | sfx__ui__ding-success__v1 | "Ra a, d" |
| 25 | sfx__ui__ding-success__v1 | "đặt dấu trừ" |
| 31 | sfx__ui__ding-success__v1 | "theo lớp sau" |
| 37 | sfx__ui__ding-success__v1 | "các khoá đã xếp" |
| 43 | sfx__ui__error-buzz__v1 | "Type Error" |
| 45 | sfx__ui__error-buzz__v1 | "Type Error" |
| 50 | sfx__ui__ding-success__v1 | "Z đứng trước Đ" |
