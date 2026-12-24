---
format: youtube
lesson: tracks/python/core/L0-beginner/007-conditionals/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.1s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cho tới giờ, chương trình của bạn chạy mọi dòng, không chừa dòng nào. Làm sao để nó chỉ làm một việc khi đúng là cần làm?"
- slots: {"hook.text": "Dạy máy biết chọn?"}

## Scene 2 — Hứa

- type: title
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được chương trình biết chọn đường theo điều kiện, xếp thứ tự các nhánh cho đúng, và đọc được ba lỗi mà người mới hay mắc. Bạn cần nhớ phép so sánh và cách ép kiểu ở hai bài trước."
- slots: {"title.kicker": "PYTHON #007", "title.title": "Máy biết lựa chọn", "title.sub": "điều kiện → các nhánh → thứ tự"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Câu lệnh if đầu tiên

- type: board
- duration: 21s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem ví dụ đầu tiên. Đặt score bằng chín. Sau đó viết if score lớn hơn hoặc bằng tám, hai chấm, và bên dưới thụt vào một lệnh in chữ Giỏi. Chạy lên, màn hình hiện đúng chữ Giỏi. Câu lệnh if nghĩa là nếu. Nó gồm chữ if, rồi một điều kiện, rồi dấu hai chấm ở cuối dòng. Bên dưới là các dòng thụt vào, gọi chung là khối lệnh, tức nhóm lệnh chạy cùng nhau. Thiếu dấu hai chấm là máy không chịu chạy."
- slots: {"board.layout": "flow", "board.title": "Câu lệnh if đầu tiên", "board.kicker": "NHÌN TRƯỚC", "board.items": [{"t": "score = 9", "at": "Đặt score bằng chín", "icon": "pencil", "c": 6}, {"t": "In: Giỏi", "at": "hiện đúng chữ Giỏi", "icon": "check", "c": "ok"}, {"t": "if + điều kiện + :", "at": "gồm chữ if", "icon": "key"}, {"t": "Khối lệnh thụt vào", "at": "khối lệnh", "icon": "file"}]}
- beats: "Đặt score bằng chín" → score = 9; "hiện đúng chữ Giỏi" → In: Giỏi; "gồm chữ if" → if + điều kiện + :; "khối lệnh" → Khối lệnh thụt vào

## Scene 5 — Điều kiện là gì

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Điều kiện là câu hỏi đúng hoặc sai. Đúng thì khối lệnh chạy, sai thì máy nhảy qua. Bài toán tử đã dạy: score lớn hơn hoặc bằng tám ra True hay False. Bạn có thể in thử phép so sánh để xem nó ra gì."
- slots: {"board.layout": "versus", "board.title": "Điều kiện là gì", "board.kicker": "ÔN NỐI", "board.items": [{"t": "True", "at": "Đúng thì", "icon": "check", "c": "ok", "l": ["Khối lệnh chạy"]}, {"t": "False", "at": "sai thì", "icon": "cross", "c": "warn", "l": ["Máy nhảy qua khối"]}]}
- beats: "Đúng thì" → True; "sai thì" → False

## Scene 6 — Đoán khi sai

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thử đoán. Đổi score thành bốn. Chương trình vẫn hỏi score có từ tám trở lên không, rồi in Giỏi nếu đúng. Phía dưới không có gì khác nữa. Màn hình sẽ hiện gì? Bấm dừng rồi trả lời."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán khi sai", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "score = 4", "at": "Đổi score thành bốn", "icon": "pencil", "c": 1}, {"t": "if score >= 8: in Giỏi", "at": "vẫn hỏi score", "icon": "question"}, {"t": "Màn hình hiện gì?", "at": "Màn hình sẽ hiện", "icon": "question", "c": 6}]}
- beats: "Đổi score thành bốn" → score = 4; "vẫn hỏi score" → if score >= 8: in Giỏi; "Màn hình sẽ hiện" → Màn hình hiện gì?

## Scene 7 — Đáp án: không hiện gì

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không hiện gì cả. Điều kiện sai nên máy bỏ qua nguyên khối thụt vào, mà ngoài khối thì không còn lệnh nào. Chương trình chạy xong trong im lặng, không lỗi nào hết. Muốn biết máy đã đi đâu thì phải có lệnh in ở ngoài khối."
- slots: {"board.layout": "big", "board.title": "Đáp án: không hiện gì", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Trống", "s": "khối bị bỏ qua", "at": "Không hiện gì", "c": "warn"}]}
- beats: "Không hiện gì" → Trống
- sound: sfx__ui__ding-success__v1 @ "không lỗi nào"

## Scene 8 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Im lặng cũng là một câu trả lời!"
- slots: {"react.pose": "surprised", "react.caption": "Máy *im lặng* luôn!"}

## Scene 9 — Nhánh còn lại: else

- type: board
- duration: 21s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn máy nói gì đó khi sai, thêm else, nghĩa là còn không thì. Chữ else đứng thẳng hàng với if, có dấu hai chấm, và không kèm điều kiện nào. Khối dưới nó chạy khi if sai. Một câu if chỉ có nhiều nhất một nhánh else. Ví dụ: hỏi score từ năm trở lên không, đúng thì in Đạt, còn không thì in Chưa đạt. Với bốn điểm, máy chạy nhánh else. Với sáu điểm, máy chạy nhánh if. Chỉ một trong hai được chạy."
- slots: {"board.layout": "flow", "board.title": "Nhánh còn lại: else", "board.kicker": "ELSE", "board.items": [{"t": "else: còn không", "at": "thêm else", "icon": "key"}, {"t": "Không có điều kiện", "at": "không kèm điều kiện", "icon": "cross", "c": "warn"}, {"t": "4 điểm: Chưa đạt", "at": "Với bốn điểm", "icon": "data", "c": 1}, {"t": "6 điểm: Đạt", "at": "Với sáu điểm", "icon": "check", "c": "ok"}]}
- beats: "thêm else" → else: còn không; "không kèm điều kiện" → Không có điều kiện; "Với bốn điểm" → 4 điểm: Chưa đạt; "Với sáu điểm" → 6 điểm: Đạt

## Scene 10 — Thụt lề là cú pháp

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong Python, khoảng trắng đầu dòng không phải để cho đẹp. Máy dựa vào đó để biết dòng nào thuộc khối nào. Quy ước là bốn dấu cách. Các dòng cùng một khối phải thụt bằng nhau. Trộn thụt nhiều thụt ít trong một khối là bị báo lỗi."
- slots: {"board.layout": "rows", "board.title": "Thụt lề là cú pháp", "board.kicker": "QUAN TRỌNG", "board.items": [{"t": "Không phải cho đẹp", "at": "không phải để cho đẹp", "icon": "warning", "c": "warn"}, {"t": "Máy dựa vào đó", "at": "Máy dựa vào đó", "icon": "search"}, {"t": "Quy ước 4 dấu cách", "at": "bốn dấu cách", "icon": "key"}, {"t": "Cùng khối, thụt bằng nhau", "at": "thụt bằng nhau", "icon": "file"}]}
- beats: "không phải để cho đẹp" → Không phải cho đẹp; "Máy dựa vào đó" → Máy dựa vào đó; "bốn dấu cách" → Quy ước 4 dấu cách; "thụt bằng nhau" → Cùng khối, thụt bằng nhau

## Scene 11 — Đoán dòng ngoài khối

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Câu này hay nhầm. Sau khối if, có một dòng in chữ Xong, viết thẳng hàng với if, không thụt. Đặt score bằng bốn, điều kiện từ tám trở lên sai. Chữ Xong có hiện ra không? Bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Đoán dòng ngoài khối", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Dòng in Xong: không thụt", "at": "dòng in chữ Xong", "icon": "file"}, {"t": "score = 4", "at": "score bằng bốn", "icon": "pencil", "c": 1}, {"t": "Xong có hiện không?", "at": "Chữ Xong có hiện", "icon": "question", "c": 6}]}
- beats: "dòng in chữ Xong" → Dòng in Xong: không thụt; "score bằng bốn" → score = 4; "Chữ Xong có hiện" → Xong có hiện không?

## Scene 12 — Đáp án chữ Xong

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hiện. Dòng in Xong không thụt nên nằm ngoài khối if, máy chạy nó dù điều kiện đúng hay sai. Chỉ những dòng thụt vào mới chịu sự quyết định của if. Muốn chữ Xong chỉ hiện khi đúng thì phải thụt nó vào."
- slots: {"board.layout": "big", "board.title": "Đáp án chữ Xong", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Xong", "s": "ngoài khối if nên vẫn chạy", "at": "Có hiện", "c": "ok"}]}
- beats: "Có hiện" → Xong
- sound: sfx__ui__ding-success__v1 @ "Có hiện"

## Scene 13 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lùi vào hay không là khác hẳn!"
- slots: {"react.pose": "point", "react.caption": "Thụt hay không, *khác* hẳn!"}

## Scene 14 — Nhiều mức: elif

- type: board
- duration: 21.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi có hơn hai trường hợp, dùng elif, viết gọn của else if, nghĩa là còn nếu. Bạn chen bao nhiêu elif cũng được, giữa if và else. Mỗi elif có điều kiện riêng và dấu hai chấm. Máy đọc chúng lần lượt theo đúng thứ tự bạn viết. Bài mẫu xếp loại điểm. Từ tám trở lên là Giỏi. Còn nếu từ sáu rưỡi trở lên là Khá. Còn nếu từ năm trở lên là Đạt. Cuối cùng là else, mọi điểm còn lại đều Chưa đạt."
- slots: {"board.layout": "rows", "board.title": "Nhiều mức: elif", "board.kicker": "ELIF", "board.items": [{"t": "elif: còn nếu", "at": "dùng elif", "icon": "key"}, {"t": ">= 8: Giỏi", "at": "Từ tám trở lên là Giỏi", "icon": "trophy", "c": "ok"}, {"t": ">= 6.5 Khá, >= 5 Đạt", "at": "từ sáu rưỡi", "icon": "data", "c": 1}, {"t": "else: Chưa đạt", "at": "Cuối cùng là else", "icon": "file"}]}
- beats: "dùng elif" → elif: còn nếu; "Từ tám trở lên là Giỏi" → >= 8: Giỏi; "từ sáu rưỡi" → >= 6.5 Khá, >= 5 Đạt; "Cuối cùng là else" → else: Chưa đạt

## Scene 15 — Bảo vệ soát vé

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hình dung một dãy cửa có bảo vệ soát vé. Người đến đi từ cửa đầu. Cửa nào cho qua trước thì vào luôn đó, các cửa sau không hỏi nữa. Cửa cuối nhận hết những ai còn lại. Vì thế thứ tự các cửa quyết định ai vào đâu."
- slots: {"board.layout": "flow", "board.title": "Bảo vệ soát vé", "board.kicker": "VÍ DỤ", "board.items": [{"t": "Đi từ cửa đầu", "at": "đi từ cửa đầu", "icon": "search"}, {"t": "Qua cửa nào vào đó", "at": "cho qua trước", "icon": "key"}, {"t": "Cửa sau không hỏi", "at": "không hỏi nữa", "icon": "cross", "c": "warn"}, {"t": "Cửa cuối: còn lại", "at": "Cửa cuối", "icon": "shield"}]}
- beats: "đi từ cửa đầu" → Đi từ cửa đầu; "cho qua trước" → Qua cửa nào vào đó; "không hỏi nữa" → Cửa sau không hỏi; "Cửa cuối" → Cửa cuối: còn lại

## Scene 16 — Đoán điểm bảy

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Với bốn mức vừa rồi, bạn nhập điểm bảy. Để ý bảy vừa từ sáu rưỡi trở lên, vừa từ năm trở lên. Máy in Khá, in Đạt, hay in cả hai dòng? Đi qua từng cửa một rồi bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán điểm bảy", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "score = 7", "at": "nhập điểm bảy", "icon": "pencil", "c": 1}, {"t": "Khá? Đạt?", "at": "Máy in Khá", "icon": "question", "c": 1}, {"t": "Hay cả hai?", "at": "hay in cả hai", "icon": "question", "c": 2}]}
- beats: "nhập điểm bảy" → score = 7; "Máy in Khá" → Khá? Đạt?; "hay in cả hai" → Hay cả hai?

## Scene 17 — Đáp án điểm bảy

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ in Khá. Cửa Giỏi hỏi trước, bảy chưa đủ tám nên trượt. Cửa Khá đúng, máy in Khá rồi ra khỏi chuỗi luôn. Cửa Đạt không còn được hỏi nữa. Ai đoán in cả hai là đang coi đây như hai câu if rời nhau, còn elif chỉ cho đi một lối."
- slots: {"board.layout": "flow", "board.title": "Đáp án điểm bảy", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "8? Không", "at": "Cửa Giỏi", "icon": "cross", "c": "err"}, {"t": "6.5? Có: in Khá", "at": "Cửa Khá", "icon": "check", "c": "ok"}, {"t": "5? Không hỏi nữa", "at": "Cửa Đạt", "icon": "shield"}]}
- beats: "Cửa Giỏi" → 8? Không; "Cửa Khá" → 6.5? Có: in Khá; "Cửa Đạt" → 5? Không hỏi nữa
- sound: sfx__ui__ding-success__v1 @ "in Khá rồi"

## Scene 18 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai cửa đúng mà chỉ vào một!"
- slots: {"react.pose": "surprised", "react.caption": "Hai cửa đúng, vào *một*!"}

## Scene 19 — Đảo thứ tự

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ đảo lại. Đưa điều kiện từ năm điểm trở lên lên làm cửa đầu, các cửa khác giữ nguyên phía sau. Một bạn được chín điểm đi vào. Máy in chữ gì? Bấm dừng, xét từ trên xuống."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đảo thứ tự", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Cửa đầu: >= 5", "at": "từ năm điểm trở lên", "icon": "shield", "c": 5}, {"t": "Bạn được 9 điểm", "at": "được chín điểm", "icon": "person", "c": 1}, {"t": "Máy in gì?", "at": "Máy in chữ gì", "icon": "question", "c": 6}]}
- beats: "từ năm điểm trở lên" → Cửa đầu: >= 5; "được chín điểm" → Bạn được 9 điểm; "Máy in chữ gì" → Máy in gì?

## Scene 20 — Đáp án đảo thứ tự

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in Đạt. Chín đúng là từ năm trở lên, nên cửa đầu nhận luôn. Cửa Giỏi nằm dưới không bao giờ được hỏi. Vì thế hãy viết điều kiện hẹp trước, điều kiện rộng sau. Chương trình vẫn chạy, không báo gì, chỉ xếp loại sai."
- slots: {"board.layout": "big", "board.title": "Đáp án đảo thứ tự", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Đạt", "s": "cửa rộng che mất cửa hẹp", "at": "Máy in Đạt", "c": "err"}]}
- beats: "Máy in Đạt" → Đạt
- sound: sfx__ui__error-buzz__v1 @ "Máy in Đạt"

## Scene 21 — Hẹp trước, rộng sau

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hẹp nghĩa là ít người lọt, rộng nghĩa là nhiều người lọt. Từ tám trở lên hẹp hơn từ năm trở lên. Xếp đúng là hẹp đứng trước, khỏi phải viết thêm cận dưới vì nhánh trên đã lọc rồi. Xếp sai là để năm đứng đầu, nó che mất cửa Giỏi."
- slots: {"board.layout": "versus", "board.title": "Hẹp trước, rộng sau", "board.kicker": "QUY TẮC", "board.items": [{"t": "Đúng", "at": "Xếp đúng là", "icon": "check", "c": "ok", "l": ["8 rồi 6.5 rồi 5", "ai cũng vào đúng cửa"]}, {"t": "Sai", "at": "Xếp sai là", "icon": "cross", "c": "err", "l": ["5 đứng đầu", "che mất Giỏi"]}]}
- beats: "Xếp đúng là" → Đúng; "Xếp sai là" → Sai

## Scene 22 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi chỗ một dòng là đổi kết quả!"
- slots: {"react.pose": "oops", "react.caption": "Đổi chỗ là *đổi* loại!"}

## Scene 23 — Một dấu bằng

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn quen viết toán, nên gõ if age rồi một dấu bằng rồi mười tám. Máy chạy được và coi là so sánh, hay dừng lại? Nghĩ tới hai loại dấu bằng ở bài toán tử, rồi bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Một dấu bằng", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "if age = 18:", "at": "gõ if age", "icon": "search", "c": 6}, {"t": "Chạy được?", "at": "Máy chạy được", "icon": "question", "c": 1}, {"t": "Hay dừng lại?", "at": "hay dừng lại", "icon": "question", "c": 2}]}
- beats: "gõ if age" → if age = 18:; "Máy chạy được" → Chạy được?; "hay dừng lại" → Hay dừng lại?

## Scene 24 — Đáp án một dấu bằng

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy dừng và báo Syntax Error, tức là viết sai cú pháp. Nó còn hỏi: ý bạn là hai dấu bằng phải không? Một dấu là gán, hai dấu là so sánh. Trong điều kiện thì dùng hai. Lỗi này bị bắt trước khi chạy bất cứ dòng nào."
- slots: {"board.layout": "chat", "board.title": "Đáp án một dấu bằng", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "if age = 18:", "at": "Máy dừng", "who": "you", "mark": "err"}, {"t": "SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?", "at": "báo Syntax Error", "who": "ai", "mark": "err"}, {"t": "if age == 18:", "at": "Trong điều kiện", "who": "you", "mark": "ok"}]}
- beats: "Máy dừng" → if age = 18:; "báo Syntax Error" → SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?; "Trong điều kiện" → if age == 18:
- sound: sfx__ui__error-buzz__v1 @ "Syntax Error"

## Scene 25 — Quên thụt lề

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi nữa để bạn đoán. Viết dòng if có hai chấm, rồi dòng in ngay bên dưới nhưng không thụt vào chút nào. Máy sẽ hiểu dòng in thuộc khối if, hay báo lỗi gì? Bấm dừng rồi chọn."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Quên thụt lề", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "Dòng if có dấu :", "at": "Viết dòng if", "icon": "file"}, {"t": "Dòng in không thụt", "at": "không thụt vào", "icon": "warning", "c": 5}, {"t": "Máy phản ứng ra sao?", "at": "Máy sẽ hiểu", "icon": "question", "c": 6}]}
- beats: "Viết dòng if" → Dòng if có dấu :; "không thụt vào" → Dòng in không thụt; "Máy sẽ hiểu" → Máy phản ứng ra sao?

## Scene 26 — Đáp án thụt lề

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy báo Indentation Error, nghĩa là lỗi thụt lề. Nó nói sau câu if ở dòng hai, nó đang chờ một khối lệnh thụt vào. Thêm bốn dấu cách trước lệnh in là hết lỗi. Số dòng trong thông báo giúp bạn tìm đúng chỗ."
- slots: {"board.layout": "chat", "board.title": "Đáp án thụt lề", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "print đặt sát lề", "at": "Máy báo", "who": "you", "mark": "err"}, {"t": "IndentationError: expected an indented block after 'if' statement on line 2", "at": "Indentation Error", "who": "ai", "mark": "err"}, {"t": "Thêm 4 dấu cách", "at": "Thêm bốn dấu cách", "who": "you", "mark": "ok"}]}
- beats: "Máy báo" → print đặt sát lề; "Indentation Error" → IndentationError: expected an indented block after 'if' statement on line 2; "Thêm bốn dấu cách" → Thêm 4 dấu cách
- sound: sfx__ui__error-buzz__v1 @ "Indentation Error"

## Scene 27 — So chữ với số

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi thứ ba liên quan bài trước. Bạn lấy tuổi bằng input mà không đổi kiểu, rồi hỏi age có lớn hơn hoặc bằng mười tám không. Người dùng gõ hai mươi. Chuyện gì xảy ra? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "So chữ với số", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "age = input(\"Tuổi: \")", "at": "lấy tuổi bằng input", "icon": "chat", "c": 1}, {"t": "if age >= 18:", "at": "hỏi age có lớn hơn", "icon": "question"}, {"t": "Gõ 20 thì sao?", "at": "Người dùng gõ", "icon": "question", "c": 6}]}
- beats: "lấy tuổi bằng input" → age = input("Tuổi: "); "hỏi age có lớn hơn" → if age >= 18:; "Người dùng gõ" → Gõ 20 thì sao?

## Scene 28 — Đáp án so chữ

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "age đang giữ chuỗi, còn mười tám là số, nên dòng if đó không so lớn nhỏ được. Máy báo Type Error. Đổi ngay lúc nhập bằng int thì điều kiện chạy bình thường. Trong thông báo có hai chữ str và int, đó là hai kiểu đang bị đem so."
- slots: {"board.layout": "chat", "board.title": "Đáp án so chữ", "board.kicker": "LỖI HAY GẶP", "board.items": [{"t": "if age >= 18:  # \"20\"", "at": "age đang giữ chuỗi", "who": "you", "mark": "err"}, {"t": "TypeError: '>=' not supported between instances of 'str' and 'int'", "at": "Máy báo Type Error", "who": "ai", "mark": "err"}, {"t": "age = int(input(\"Tuổi: \"))", "at": "Đổi ngay lúc nhập", "who": "you", "mark": "ok"}]}
- beats: "age đang giữ chuỗi" → if age >= 18:  # "20"; "Máy báo Type Error" → TypeError: '>=' not supported between instances of 'str' and 'int'; "Đổi ngay lúc nhập" → age = int(input("Tuổi: "))
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 29 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba lỗi, máy đều báo rất rõ!"
- slots: {"react.pose": "cheer", "react.caption": "Đọc lỗi là *biết* sửa!"}

## Scene 30 — Loại vé vào cửa

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm một bài bán vé. Dưới năm tuổi thì vào cửa miễn phí. Dưới mười tám tuổi thì vé thiếu nhi. Còn lại là vé người lớn. Ba trường hợp, vậy ta cần if, một elif, và else. Nhớ đổi tuổi ra số trước khi hỏi."
- slots: {"board.layout": "rows", "board.title": "Loại vé vào cửa", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "Dưới 5: miễn phí", "at": "Dưới năm tuổi", "icon": "person", "c": 1}, {"t": "Dưới 18: thiếu nhi", "at": "Dưới mười tám tuổi", "icon": "person", "c": 2}, {"t": "Còn lại: người lớn", "at": "Còn lại", "icon": "person", "c": 3}, {"t": "if, elif, else", "at": "Ba trường hợp", "icon": "key"}]}
- beats: "Dưới năm tuổi" → Dưới 5: miễn phí; "Dưới mười tám tuổi" → Dưới 18: thiếu nhi; "Còn lại" → Còn lại: người lớn; "Ba trường hợp" → if, elif, else

## Scene 31 — Đoán vé mười hai

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Người mua mười hai tuổi. Cửa đầu hỏi dưới năm, cửa giữa hỏi dưới mười tám. Vé nào được in ra? Và ở cửa giữa, có cần hỏi thêm là từ năm tuổi trở lên không? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vé mười hai", "board.kicker": "THỬ NGAY", "board.items": [{"t": "age = 12", "at": "mười hai tuổi", "icon": "person", "c": 1}, {"t": "In vé nào?", "at": "Vé nào được in", "icon": "question", "c": 1}, {"t": "Cần hỏi thêm >= 5?", "at": "có cần hỏi thêm", "icon": "question", "c": 2}]}
- beats: "mười hai tuổi" → age = 12; "Vé nào được in" → In vé nào?; "có cần hỏi thêm" → Cần hỏi thêm >= 5?

## Scene 32 — Đáp án vé

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In Vé thiếu nhi. Không cần hỏi thêm từ năm tuổi, vì tới được cửa giữa nghĩa là cửa đầu đã sai, tức tuổi chắc chắn không dưới năm. Nhánh trên đã lọc giúp bạn. Viết thêm điều kiện đó không sai, nhưng là thừa."
- slots: {"board.layout": "flow", "board.title": "Đáp án vé", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Vé thiếu nhi", "at": "In Vé thiếu nhi", "icon": "check", "c": "ok"}, {"t": "Cửa đầu đã sai", "at": "cửa đầu đã sai", "icon": "cross"}, {"t": "Khỏi viết thêm", "at": "lọc giúp bạn", "icon": "bulb", "c": "ok"}]}
- beats: "In Vé thiếu nhi" → Vé thiếu nhi; "cửa đầu đã sai" → Cửa đầu đã sai; "lọc giúp bạn" → Khỏi viết thêm
- sound: sfx__ui__ding-success__v1 @ "lọc giúp bạn"

## Scene 33 — Chẵn hay lẻ

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn viết từ đầu. Hỏi một số nguyên, in chữ Chẵn nếu chia hết cho hai, ngược lại in Lẻ. Bạn dùng dấu nào để biết chia hết, và so với số mấy? Viết thử rồi bấm xem."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Chẵn hay lẻ", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Hỏi một số nguyên", "at": "Hỏi một số nguyên", "icon": "chat", "c": 1}, {"t": "In Chẵn hoặc Lẻ", "at": "in chữ Chẵn", "icon": "file", "c": 2}, {"t": "Dấu nào, so với mấy?", "at": "dùng dấu nào", "icon": "question", "c": 6}]}
- beats: "Hỏi một số nguyên" → Hỏi một số nguyên; "in chữ Chẵn" → In Chẵn hoặc Lẻ; "dùng dấu nào" → Dấu nào, so với mấy?

## Scene 34 — Đáp án chẵn lẻ

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng dấu phần trăm lấy phần dư khi chia cho hai, rồi so hai dấu bằng với không. Dư không thì in Chẵn, còn lại in Lẻ. Gõ tám ra Chẵn, gõ bảy ra Lẻ. Số không chia hai cũng dư không, nên được xếp vào Chẵn."
- slots: {"board.layout": "flow", "board.title": "Đáp án chẵn lẻ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Lấy dư: % 2", "at": "lấy phần dư", "icon": "data"}, {"t": "So == 0", "at": "với không", "icon": "question"}, {"t": "8 Chẵn, 7 Lẻ", "at": "Gõ tám ra Chẵn", "icon": "check", "c": "ok"}]}
- beats: "lấy phần dư" → Lấy dư: % 2; "với không" → So == 0; "Gõ tám ra Chẵn" → 8 Chẵn, 7 Lẻ
- sound: sfx__ui__ding-success__v1 @ "bảy ra Lẻ"

## Scene 35 — Mật khẩu

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một câu về chuỗi. Chương trình hỏi mật khẩu, nếu đúng bằng chữ python viết thường thì in Đúng, ngược lại in Sai. Người dùng gõ Python có chữ P hoa. Máy in gì? Bấm dừng."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Mật khẩu", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Mật khẩu: python", "at": "chữ python viết thường", "icon": "key", "c": 1}, {"t": "Người dùng gõ: Python", "at": "gõ Python có chữ P hoa", "icon": "pencil", "c": 1}, {"t": "Máy in gì?", "at": "Máy in gì", "icon": "question", "c": 6}]}
- beats: "chữ python viết thường" → Mật khẩu: python; "gõ Python có chữ P hoa" → Người dùng gõ: Python; "Máy in gì" → Máy in gì?

## Scene 36 — Đáp án mật khẩu

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in Sai. So sánh chuỗi phân biệt chữ hoa chữ thường, như bạn đã thấy ở bài chuỗi. Chữ P hoa khác chữ p thường, nên điều kiện là False và nhánh else chạy. Muốn bỏ qua hoa thường thì đổi về chữ thường trước."
- slots: {"board.layout": "big", "board.title": "Đáp án mật khẩu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Sai", "s": "P hoa khác p thường", "at": "Máy in Sai", "c": "warn"}]}
- beats: "Máy in Sai" → Sai
- sound: sfx__ui__ding-success__v1 @ "Máy in Sai"

## Scene 37 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chữ hoa là mật khẩu sai!"
- slots: {"react.pose": "thinking", "react.caption": "Một chữ *hoa* là sai!"}

## Scene 38 — Nóng, mát hay lạnh

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bài nữa về nhiệt độ. Dưới hai mươi độ thì in Lạnh, dưới ba mươi thì in Mát, còn lại in Nóng. Hỏi thử đúng ba mươi độ, ngay trên ranh giới. Máy in chữ nào? Bấm dừng, đi qua từng cửa."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Nóng, mát hay lạnh", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Dưới 20: Lạnh", "at": "Dưới hai mươi độ", "icon": "globe", "c": 1}, {"t": "Dưới 30: Mát", "at": "dưới ba mươi", "icon": "globe", "c": 2}, {"t": "Đúng 30 độ?", "at": "Hỏi thử đúng ba mươi", "icon": "question", "c": 6}]}
- beats: "Dưới hai mươi độ" → Dưới 20: Lạnh; "dưới ba mươi" → Dưới 30: Mát; "Hỏi thử đúng ba mươi" → Đúng 30 độ?

## Scene 39 — Đáp án ba mươi độ

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy in Nóng. Ba mươi không phải dưới hai mươi, cũng không phải dưới ba mươi, vì dấu nhỏ hơn không tính chính số đó. Nên cả hai cửa đều trượt, chỉ còn else. Muốn ba mươi vẫn là Mát thì đổi thành dấu nhỏ hơn hoặc bằng."
- slots: {"board.layout": "flow", "board.title": "Đáp án ba mươi độ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "< 20: không", "at": "không phải dưới hai mươi", "icon": "cross", "c": "err"}, {"t": "< 30: không", "at": "cũng không phải dưới", "icon": "cross", "c": "err"}, {"t": "else: Nóng", "at": "chỉ còn else", "icon": "check", "c": "ok"}]}
- beats: "không phải dưới hai mươi" → < 20: không; "cũng không phải dưới" → < 30: không; "chỉ còn else" → else: Nóng
- sound: sfx__ui__ding-success__v1 @ "chỉ còn else"

## Scene 40 — Giảm giá từ mốc

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cửa hàng giảm mười phần trăm cho đơn từ một trăm nghìn trở lên, còn lại không giảm. Bạn dùng dấu lớn hơn hay dấu lớn hơn hoặc bằng? Đơn đúng một trăm nghìn thì sao? Bấm dừng và chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Giảm giá từ mốc", "board.kicker": "THỬ NGAY", "board.items": [{"t": "Từ 100000 trở lên", "at": "từ một trăm nghìn", "icon": "money", "c": 1}, {"t": "> hay >= ?", "at": "dấu lớn hơn hay", "icon": "question", "c": 6}, {"t": "Đúng 100000 thì sao?", "at": "Đơn đúng một trăm nghìn", "icon": "question", "c": 1}]}
- beats: "từ một trăm nghìn" → Từ 100000 trở lên; "dấu lớn hơn hay" → > hay >= ?; "Đơn đúng một trăm nghìn" → Đúng 100000 thì sao?

## Scene 41 — Đáp án mốc giảm

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng lớn hơn hoặc bằng. Đề nói từ một trăm nghìn trở lên, tức là chính mốc đó cũng được giảm. Viết thiếu dấu bằng thì người mua đúng một trăm nghìn bị mất phần giảm. Luôn thử giá trị ngay tại mốc để kiểm lại."
- slots: {"board.layout": "big", "board.title": "Đáp án mốc giảm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": ">=", "s": "từ mốc trở lên, tính cả mốc", "at": "lớn hơn hoặc bằng", "c": "ok"}]}
- beats: "lớn hơn hoặc bằng" → >=
- sound: sfx__ui__ding-success__v1 @ "cũng được giảm"

## Scene 42 — Ba bước viết nhánh

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trước khi gõ, làm ba bước. Liệt kê các trường hợp bằng lời. Xếp từ hẹp nhất tới rộng nhất. Rồi thử vài giá trị, nhất là đúng ngay ranh giới, như tám điểm hay năm tuổi. Với bài xếp loại, hãy thử bảy điểm chín, tám điểm và tám điểm một."
- slots: {"board.layout": "flow", "board.title": "Ba bước viết nhánh", "board.kicker": "KỸ NĂNG", "board.items": [{"t": "Liệt kê trường hợp", "at": "Liệt kê", "icon": "pencil"}, {"t": "Xếp hẹp tới rộng", "at": "Xếp từ hẹp", "icon": "key"}, {"t": "Thử ngay ranh giới", "at": "đúng ngay ranh giới", "icon": "target", "c": "warn"}]}
- beats: "Liệt kê" → Liệt kê trường hợp; "Xếp từ hẹp" → Xếp hẹp tới rộng; "đúng ngay ranh giới" → Thử ngay ranh giới

## Scene 43 — Ôn nhanh

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Else có điều kiện riêng không? Python biết dòng nào thuộc khối bằng cách nào? Và vì sao điều kiện rộng không nên đứng đầu? Trả lời thành tiếng rồi nghe tiếp."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "else có điều kiện?", "at": "Else có điều kiện", "icon": "question", "c": 1}, {"t": "Khối nhận ra bằng gì?", "at": "Python biết dòng nào", "icon": "question", "c": 2}, {"t": "Rộng đứng đầu thì sao?", "at": "điều kiện rộng", "icon": "question", "c": 3}]}
- beats: "Else có điều kiện" → else có điều kiện?; "Python biết dòng nào" → Khối nhận ra bằng gì?; "điều kiện rộng" → Rộng đứng đầu thì sao?

## Scene 44 — Tóm lại

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. if mở một nhánh, else đón phần còn lại, elif thêm mức ở giữa. Máy chạy nhánh đúng đầu tiên. Thụt lề quyết định khối. So sánh thì dùng hai dấu bằng. Nhiều nhánh thì xếp hẹp trước, rộng sau."
- slots: {"board.layout": "rows", "board.title": "Tóm lại", "board.kicker": "TÓM LẠI", "board.items": [{"t": "if, elif, else", "at": "if mở một nhánh", "icon": "key"}, {"t": "Đúng đầu tiên thì chạy", "at": "nhánh đúng đầu tiên", "icon": "check"}, {"t": "Thụt lề quyết định khối", "at": "Thụt lề", "icon": "file"}, {"t": "So sánh dùng ==", "at": "hai dấu bằng", "icon": "question"}]}
- beats: "if mở một nhánh" → if, elif, else; "nhánh đúng đầu tiên" → Đúng đầu tiên thì chạy; "Thụt lề" → Thụt lề quyết định khối; "hai dấu bằng" → So sánh dùng ==

## Scene 45 — Bài tiếp

- type: cta
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình của bạn đã biết chọn đường. Khi phải so một giá trị với rất nhiều lựa chọn, chuỗi elif dài ra khó đọc. Bài tiếp theo, mình xem cách viết gọn hơn. Nhớ viết thử bài chẵn lẻ trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "match-case"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__ding-success__v1 | "không lỗi nào" |
| 12 | sfx__ui__ding-success__v1 | "Có hiện" |
| 17 | sfx__ui__ding-success__v1 | "in Khá rồi" |
| 20 | sfx__ui__error-buzz__v1 | "Máy in Đạt" |
| 24 | sfx__ui__error-buzz__v1 | "Syntax Error" |
| 26 | sfx__ui__error-buzz__v1 | "Indentation Error" |
| 28 | sfx__ui__error-buzz__v1 | "Type Error" |
| 32 | sfx__ui__ding-success__v1 | "lọc giúp bạn" |
| 34 | sfx__ui__ding-success__v1 | "bảy ra Lẻ" |
| 36 | sfx__ui__ding-success__v1 | "Máy in Sai" |
| 39 | sfx__ui__ding-success__v1 | "chỉ còn else" |
| 41 | sfx__ui__ding-success__v1 | "cũng được giảm" |
