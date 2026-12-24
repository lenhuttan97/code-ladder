---
format: youtube
lesson: tracks/python/core/L1-junior/026-debugging/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình chạy sai. Bạn đổi thử một dòng, chạy, đổi dòng khác, chạy tiếp. Một lúc sau nó đúng, mà bạn chẳng biết vì sao. Quen không?"
- slots: {"hook.text": "Sửa mò tới khi hết lỗi?"}

## Scene 2 — Hứa

- type: title
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn đọc được traceback, thu nhỏ một lỗi còn vài dòng, dừng chương trình để xem biến, và sửa đúng nguyên nhân rồi kiểm tra lại. Làm theo từng bước thì nhanh hơn đoán mò. Ví dụ chính là một tờ hóa đơn."
- slots: {"title.kicker": "PYTHON #026", "title.title": "Debug có hệ thống", "title.sub": "traceback → print → breakpoint → assert"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Lỗi nào đang nói

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài xử lý ngoại lệ lo những lỗi đoán trước được, như người dùng gõ sai. Bài này nói về bug, tức lỗi nằm trong chính code của bạn. Đổi thử lung tung có khi làm lỗi biến mất, rồi nó quay lại."
- slots: {"board.layout": "versus", "board.title": "Lỗi nào đang nói", "board.kicker": "PHẠM VI", "board.items": [{"t": "đoán trước được", "at": "đoán trước được", "icon": "check", "c": "ok", "l": ["người dùng gõ sai"]}, {"t": "bug", "at": "nói về bug", "icon": "warning", "c": "err", "l": ["lỗi trong code mình"]}]}
- beats: "đoán trước được" → đoán trước được; "nói về bug" → bug

## Scene 5 — Đoán bước đầu

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có người báo chương trình của bạn thỉnh thoảng tính sai. Bạn chưa mở code. Việc đầu tiên cần làm được là gì, trước khi sửa bất cứ dòng nào? Đừng vội đoán nguyên nhân."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bước đầu", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "\"thỉnh thoảng sai\"", "at": "thỉnh thoảng tính sai", "icon": "chat", "c": 1}, {"t": "Việc đầu tiên?", "at": "Việc đầu tiên", "icon": "question", "c": 6}]}
- beats: "thỉnh thoảng tính sai" → "thỉnh thoảng sai"; "Việc đầu tiên" → Việc đầu tiên?

## Scene 6 — Năm bước

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lặp lại được lỗi: tìm đầu vào làm nó xảy ra mỗi lần. Rồi thu nhỏ. Rồi đoán và kiểm tra bằng giá trị thật. Rồi sửa nguyên nhân. Cuối cùng chạy lại đúng đầu vào ban đầu. Thiếu bước đầu thì không biết đã sửa được chưa."
- slots: {"board.layout": "rows", "board.title": "Năm bước", "board.kicker": "QUY TRÌNH", "board.items": [{"t": "1. lặp lại được", "at": "Lặp lại được", "icon": "repeat", "c": 1}, {"t": "2. thu nhỏ", "at": "Rồi thu nhỏ", "icon": "search", "c": 2}, {"t": "3. đoán và kiểm tra", "at": "đoán và kiểm tra", "icon": "question", "c": 3}, {"t": "4. sửa nguyên nhân", "at": "sửa nguyên nhân", "icon": "gear", "c": 4}, {"t": "5. chạy lại", "at": "chạy lại đúng", "icon": "check", "c": "ok"}]}
- beats: "Lặp lại được" → 1. lặp lại được; "Rồi thu nhỏ" → 2. thu nhỏ; "đoán và kiểm tra" → 3. đoán và kiểm tra; "sửa nguyên nhân" → 4. sửa nguyên nhân; "chạy lại đúng" → 5. chạy lại

## Scene 7 — Đoán đọc traceback

- type: board
- duration: 16.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Traceback là một khối chữ dài hiện ra khi chương trình chết, liệt kê các lời gọi hàm dẫn tới lỗi. Bạn nên bắt đầu đọc nó từ dòng nào để đỡ mất công nhất? Dòng trên cùng hay dòng dưới cùng, hay một dòng ở giữa?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đọc traceback", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "Traceback: nhiều dòng", "at": "khối chữ dài", "icon": "file", "c": 1}, {"t": "Bắt đầu từ đâu?", "at": "bắt đầu đọc nó", "icon": "question", "c": 6}]}
- beats: "khối chữ dài" → Traceback: nhiều dòng; "bắt đầu đọc nó" → Bắt đầu từ đâu?

## Scene 8 — Đọc từ dưới lên

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Từ dưới lên. Dòng cuối cho biết loại lỗi và lý do. Ngay phía trên là đúng dòng code đã làm chương trình dừng lại. Đi lên nữa là nơi đã gọi dòng đó, từng bậc một cho tới đầu chuỗi gọi."
- slots: {"board.layout": "flow", "board.title": "Đọc từ dưới lên", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "dòng cuối: loại lỗi", "at": "Dòng cuối cho biết", "icon": "warning", "c": "err"}, {"t": "trên đó: dòng code", "at": "Ngay phía trên", "icon": "file", "c": 2}, {"t": "trên nữa: nơi gọi", "at": "Đi lên nữa", "icon": "search", "c": 3}]}
- beats: "Dòng cuối cho biết" → dòng cuối: loại lỗi; "Ngay phía trên" → trên đó: dòng code; "Đi lên nữa" → trên nữa: nơi gọi

## Scene 9 — Đoán lỗi trong thư viện

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dòng code ở dưới cùng của traceback lại nằm trong thư viện json, không phải file của bạn. Có nên kết luận là thư viện hỏng không, và xem dòng nào tiếp theo?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lỗi trong thư viện", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "dưới cùng: thư viện json", "at": "nằm trong thư viện json", "icon": "file", "c": 1}, {"t": "Thư viện hỏng?", "at": "kết luận là thư viện", "icon": "question", "c": 6}, {"t": "Xem dòng nào?", "at": "xem dòng nào", "icon": "question", "c": 6}]}
- beats: "nằm trong thư viện json" → dưới cùng: thư viện json; "kết luận là thư viện" → Thư viện hỏng?; "xem dòng nào" → Xem dòng nào?

## Scene 10 — Đáp án thư viện

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thường là không, thư viện dùng chung đã qua rất nhiều người chạy. Đi ngược lên tới dòng đầu tiên thuộc file của bạn. Ở đó thường thấy chính bạn đã đưa một giá trị sai vào thư viện, và thư viện chỉ là nơi nó nổ."
- slots: {"board.layout": "big", "board.title": "Đáp án thư viện", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Đi lên", "s": "tới file của bạn", "at": "Thường là không", "c": "ok"}]}
- beats: "Thường là không" → Đi lên
- sound: sfx__ui__ding-success__v1 @ "Thường là không"

## Scene 11 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thư viện bị đổ oan suốt đấy!"
- slots: {"react.pose": "shrug", "react.caption": "Thư viện *bị đổ oan*!"}

## Scene 12 — Đoán lỗi hóa đơn

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ví dụ mẫu: chương trình tính hóa đơn có hai món, bút số lượng là số hai, vở số lượng là chữ ba trong dấu nháy. Hàm cộng dồn từng món. Nó sẽ báo lỗi gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lỗi hóa đơn", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "bút: qty 2", "at": "bút số lượng", "icon": "data", "c": 1}, {"t": "vở: qty \"3\"", "at": "vở số lượng", "icon": "data", "c": 2}, {"t": "Lỗi gì?", "at": "sẽ báo lỗi gì", "icon": "question", "c": 6}]}
- beats: "bút số lượng" → bút: qty 2; "vở số lượng" → vở: qty "3"; "sẽ báo lỗi gì" → Lỗi gì?

## Scene 13 — Báo lỗi ở đâu

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Type Error: không cộng được số với chuỗi. Dòng báo lỗi nằm trong invoice total, chỗ cộng total với kết quả của line total. Nghĩa là line total đã trả về một chuỗi, giá trị sai đến từ chỗ khác."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/broken_invoice.py", "code.highlight": "1-2,8", "code.lang": "python", "code.output": "TypeError: unsupported operand type(s) for +: 'int' and 'str'"}

## Scene 14 — Đoán cách thu nhỏ

- type: board
- duration: 16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ thu nhỏ. Danh sách có hai món, và lỗi xảy ra mỗi lần chạy. Không đọc thêm code, bạn làm thao tác gì trên dữ liệu để biết món nào gây lỗi? Mục tiêu là còn ít dữ liệu nhất mà vẫn lỗi."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cách thu nhỏ", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "items: bút, vở", "at": "hai món", "icon": "data", "c": 1}, {"t": "Thao tác gì?", "at": "làm thao tác gì", "icon": "question", "c": 6}]}
- beats: "hai món" → items: bút, vở; "làm thao tác gì" → Thao tác gì?

## Scene 15 — Thu nhỏ dữ liệu

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bớt từng món rồi chạy lại. Bỏ món bút thì vẫn lỗi, bỏ món vở thì hết lỗi. Vậy vấn đề nằm trong dữ liệu của món vở. Với file mười nghìn dòng, hãy chia đôi và giữ nửa còn lỗi."
- slots: {"board.layout": "versus", "board.title": "Thu nhỏ dữ liệu", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "bỏ bút", "at": "Bỏ món bút", "icon": "cross", "c": "err", "l": ["vẫn lỗi"]}, {"t": "bỏ vở", "at": "bỏ món vở", "icon": "check", "c": "ok", "l": ["hết lỗi"]}]}
- beats: "Bỏ món bút" → bỏ bút; "bỏ món vở" → bỏ vở

## Scene 16 — Đoán rồi kiểm tra

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nói rõ điều mình nghĩ: qty của món vở là chuỗi. Lạ là mười hai nghìn nhân chữ ba lại không báo lỗi, vì số nhân chuỗi nghĩa là lặp chữ ba mười hai nghìn lần. Lỗi chỉ nổ ở phép cộng phía sau."
- slots: {"board.layout": "rows", "board.title": "Đoán rồi kiểm tra", "board.kicker": "BƯỚC BA", "board.items": [{"t": "đoán: qty là chuỗi", "at": "Nói rõ điều mình nghĩ", "icon": "question", "c": 1}, {"t": "12000 * \"3\": lặp chữ", "at": "số nhân chuỗi", "icon": "repeat", "c": "warn"}, {"t": "nổ ở phép cộng", "at": "Lỗi chỉ nổ", "icon": "warning", "c": "err"}]}
- beats: "Nói rõ điều mình nghĩ" → đoán: qty là chuỗi; "số nhân chuỗi" → 12000 * "3": lặp chữ; "Lỗi chỉ nổ" → nổ ở phép cộng

## Scene 17 — Đoán xem giá trị

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Muốn thấy qty là số hai hay chuỗi hai, bạn chèn một lệnh print ngắn vào code. Viết thế nào để nó in cả tên biến lẫn dấu nháy? Hai thứ đó in trần trông y hệt nhau."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán xem giá trị", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "qty = 2 hay \"2\"?", "at": "số hai hay chuỗi hai", "icon": "question", "c": 1}, {"t": "in tên và dấu nháy", "at": "in cả tên biến", "icon": "pencil", "c": 6}]}
- beats: "số hai hay chuỗi hai" → qty = 2 hay "2"?; "in cả tên biến" → in tên và dấu nháy

## Scene 18 — print với dấu bằng

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng f-string và thêm dấu bằng sau tên biến: print f qty bằng. Kết quả hiện qty bằng chuỗi hai, có dấu nháy, nên nhìn là biết kiểu. Cách này hợp với lỗi đơn giản, xong nhớ xoá. Lỗi rắc rối hơn thì cần công cụ khác."
- slots: {"board.layout": "big", "board.title": "print với dấu bằng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "print(f\"{qty=}\")", "s": "qty='2'", "at": "Dùng f-string", "icon": "pencil", "c": "ok"}]}
- beats: "Dùng f-string" → print(f"{qty=}")

## Scene 19 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu bằng, lộ nguyên hình!"
- slots: {"react.pose": "point", "react.caption": "Dấu bằng *lộ hết*!"}

## Scene 20 — breakpoint

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi khó hơn thì đặt breakpoint vào dòng muốn xem. Chạy tới đó chương trình dừng và mở pdb, trình gỡ lỗi có sẵn của Python. Gõ p kèm tên để in giá trị, c để chạy tiếp, q để thoát."
- slots: {"board.layout": "cards", "board.title": "breakpoint", "board.kicker": "DỪNG LẠI XEM", "board.items": [{"t": "p tên", "s": "in giá trị", "at": "Gõ p kèm tên", "icon": "eye"}, {"t": "c", "s": "chạy tiếp", "at": "c để chạy tiếp", "icon": "repeat"}, {"t": "q", "s": "thoát", "at": "q để thoát", "icon": "cross"}]}
- beats: "Gõ p kèm tên" → p tên; "c để chạy tiếp" → c; "q để thoát" → q

## Scene 21 — Đoán đi từng bước

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đang dừng ở một dòng có gọi hàm. Một lệnh chạy hết dòng đó rồi sang dòng kế, một lệnh khác đi vào bên trong hàm. Trong hai chữ n và s, chữ nào làm việc nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đi từng bước", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "dòng có gọi hàm", "at": "có gọi hàm", "icon": "file", "c": 1}, {"t": "n hay s?", "at": "hai chữ n và s", "icon": "question", "c": 6}]}
- beats: "có gọi hàm" → dòng có gọi hàm; "hai chữ n và s" → n hay s?

## Scene 22 — n, s, w

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "n là next, chạy hết dòng hiện tại rồi sang dòng kế. s là step, đi vào trong hàm được gọi. Còn w là where, cho xem mình đang ở đâu trong chuỗi gọi hàm, giống một traceback khi chưa có lỗi. Hàm đã tin được thì gõ n cho qua."
- slots: {"board.layout": "rows", "board.title": "n, s, w", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "n: sang dòng kế", "at": "n là next", "icon": "repeat", "c": 1}, {"t": "s: vào trong hàm", "at": "s là step", "icon": "search", "c": 2}, {"t": "w: đang ở đâu", "at": "w là where", "icon": "eye", "c": 3}]}
- beats: "n là next" → n: sang dòng kế; "s là step" → s: vào trong hàm; "w là where" → w: đang ở đâu

## Scene 23 — Đoán dòng mũi tên

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi pdb dừng, nó hiện một dòng code có mũi tên ở đầu. Dòng đó vừa chạy xong, hay sắp chạy? Đoán nhầm chỗ này thì bạn sẽ đọc sai giá trị biến. Ví dụ dòng đó đang gán một biến mới."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dòng mũi tên", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "-> total = total + 10", "at": "có mũi tên", "icon": "file", "c": 1}, {"t": "Đã chạy hay sắp chạy?", "at": "vừa chạy xong", "icon": "question", "c": 6}]}
- beats: "có mũi tên" → -> total = total + 10; "vừa chạy xong" → Đã chạy hay sắp chạy?

## Scene 24 — Đáp án mũi tên

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sắp chạy, chưa chạy. Vì vậy biến mà dòng đó gán vẫn chưa đổi. Muốn thấy giá trị mới thì gõ n cho dòng đó chạy xong rồi mới in ra xem. Đọc đúng mũi tên mới đọc đúng biến."
- slots: {"board.layout": "big", "board.title": "Đáp án mũi tên", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Sắp chạy", "s": "chưa chạy đâu", "at": "Sắp chạy", "c": "ok"}]}
- beats: "Sắp chạy" → Sắp chạy
- sound: sfx__ui__ding-success__v1 @ "Sắp chạy"

## Scene 25 — Sai mà không báo

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Loại khó hơn: không có lỗi đỏ nào mà kết quả sai. Hàm average price tính giá trung bình của một món hàng. Bút năm nghìn mua hai, vở mười hai nghìn mua ba. Ta đặt breakpoint ngay trước dòng return."
- slots: {"board.layout": "rows", "board.title": "Sai mà không báo", "board.kicker": "VÍ DỤ HAI", "board.items": [{"t": "bút: 5000 × 2", "at": "Bút năm nghìn", "icon": "money", "c": 1}, {"t": "vở: 12000 × 3", "at": "vở mười hai nghìn", "icon": "money", "c": 2}, {"t": "breakpoint() trước return", "at": "Ta đặt breakpoint", "icon": "warning", "c": "warn"}]}
- beats: "Bút năm nghìn" → bút: 5000 × 2; "vở mười hai nghìn" → vở: 12000 × 3; "Ta đặt breakpoint" → breakpoint() trước return

## Scene 26 — Đoán số mong đợi

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trước khi nhìn chương trình, hãy tự tính: tổng tiền chia cho số lượng món đã mua, với hai cây bút và ba quyển vở ở trên. Giá trung bình một món phải là bao nhiêu? Bấm dừng và tính thử."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số mong đợi", "board.kicker": "TỰ TÍNH", "board.items": [{"t": "5000×2 + 12000×3", "at": "tổng tiền chia", "icon": "money", "c": 1}, {"t": "chia cho số món mua", "at": "số lượng món đã mua", "icon": "data", "c": 2}, {"t": "Bao nhiêu?", "at": "phải là bao nhiêu", "icon": "question", "c": 6}]}
- beats: "tổng tiền chia" → 5000×2 + 12000×3; "số lượng món đã mua" → chia cho số món mua; "phải là bao nhiêu" → Bao nhiêu?

## Scene 27 — Đáp án số mong đợi

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bốn mươi sáu nghìn chia năm, được chín nghìn hai trăm. Có con số tính tay này trong đầu thì khi chương trình in ra số khác, bạn biết ngay là nó sai. Tính tay trước, rồi mới chạy. Giờ mới tới lượt chương trình."
- slots: {"board.layout": "big", "board.title": "Đáp án số mong đợi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "9200", "s": "46000 / 5", "at": "Bốn mươi sáu", "c": "ok"}]}
- beats: "Bốn mươi sáu" → 9200
- sound: sfx__ui__ding-success__v1 @ "Bốn mươi sáu"

## Scene 28 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Số tính tay là trọng tài!"
- slots: {"react.pose": "point", "react.caption": "Số tính tay là *trọng tài*!"}

## Scene 29 — Phiên pdb

- type: terminal
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong pdb, in total được bốn mươi sáu nghìn, đúng như tính tay. In độ dài items thì được hai. Gõ c cho chạy tiếp, chương trình in hai mươi ba nghìn, khác hẳn chín nghìn hai trăm. Vậy hàm đã chạy xong mà vẫn sai."
- slots: {"terminal.command": "python3 debug_average.py", "terminal.stdout": "(Pdb) p total\n46000\n(Pdb) p len(items)\n2\n(Pdb) c\n23000.0"}

## Scene 30 — Đoán sai ở đâu

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Total đúng, len items bằng hai, kết quả hai mươi ba nghìn. Phần nào của phép chia bị sai, và len items thật ra đang đếm cái gì? Hãy so với phép tính tay lúc nãy."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sai ở đâu", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "total = 46000", "at": "Total đúng", "icon": "check", "c": "ok"}, {"t": "len(items) = 2", "at": "len items bằng hai", "icon": "data", "c": 2}, {"t": "đang đếm gì?", "at": "đang đếm cái gì", "icon": "question", "c": 6}]}
- beats: "Total đúng" → total = 46000; "len items bằng hai" → len(items) = 2; "đang đếm cái gì" → đang đếm gì?

## Scene 31 — Đáp án mẫu số

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mẫu số sai. len items đếm số loại hàng, là hai, trong khi cần số món đã mua, là năm. Chỉ một lệnh p là loại được nửa đầu của hàm khỏi vòng nghi ngờ, chỉ còn dòng return để sửa."
- slots: {"board.layout": "big", "board.title": "Đáp án mẫu số", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Mẫu số", "s": "đếm loại, không đếm món", "at": "Mẫu số sai", "c": "ok"}]}
- beats: "Mẫu số sai" → Mẫu số
- sound: sfx__ui__ding-success__v1 @ "Mẫu số sai"

## Scene 32 — Đoán cách sửa

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm. Bạn thêm biến count bắt đầu bằng không, và tăng nó ngay trong vòng lặp đang cộng total. Mỗi lượt count phải cộng thêm bao nhiêu? Cuối hàm sẽ chia total cho count."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cách sửa", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "count = 0", "at": "bắt đầu bằng không", "icon": "data", "c": 1}, {"t": "trong vòng lặp", "at": "trong vòng lặp", "icon": "repeat", "c": 2}, {"t": "cộng thêm gì?", "at": "cộng thêm bao nhiêu", "icon": "question", "c": 6}]}
- beats: "bắt đầu bằng không" → count = 0; "trong vòng lặp" → trong vòng lặp; "cộng thêm bao nhiêu" → cộng thêm gì?

## Scene 33 — average_price đã sửa

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cộng thêm số lượng của món đó, không phải cộng một. Cuối hàm trả total chia count. Dòng assert so kết quả với chín nghìn hai trăm: đúng thì im lặng, sai thì báo Assertion Error. Chạy file thì in ra chín nghìn hai trăm."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/we_do_average_fixed.py", "code.highlight": "1-7,14-15", "code.lang": "python", "code.output": "9200.0"}

## Scene 34 — Đoán số trong assert

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có bạn lười tính tay: chạy chương trình, thấy in ra số nào thì chép số đó vào assert. Chương trình chạy êm. Cái assert như vậy kiểm tra được điều gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán số trong assert", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "chạy → chép số", "at": "chép số đó", "icon": "pencil", "c": 1}, {"t": "assert chạy êm", "at": "chạy êm", "icon": "check", "c": 2}, {"t": "Kiểm tra được gì?", "at": "kiểm tra được điều gì", "icon": "question", "c": 6}]}
- beats: "chép số đó" → chạy → chép số; "chạy êm" → assert chạy êm; "kiểm tra được điều gì" → Kiểm tra được gì?

## Scene 35 — Đáp án assert

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chẳng kiểm tra được gì. Chương trình sai thì số chép vào cũng sai theo, assert vẫn qua. Số mong đợi phải đến từ ngoài chương trình, như phép tính tay lúc nãy. Nó chỉ xác nhận chương trình giống chính nó."
- slots: {"board.layout": "big", "board.title": "Đáp án assert", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không gì", "s": "số phải tính tay", "at": "Chẳng kiểm tra", "c": "ok"}]}
- beats: "Chẳng kiểm tra" → Không gì
- sound: sfx__ui__ding-success__v1 @ "Chẳng kiểm tra"

## Scene 36 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tự chấm bài thì luôn được mười!"
- slots: {"react.pose": "oops", "react.caption": "Tự chấm *luôn đúng*!"}

## Scene 37 — Tự làm từ dài nhất

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Hàm longest tìm từ dài nhất trong ba, chuối, ổi, nhưng in ra ba. Trong vòng lặp có một nhánh else gán lại best bằng từ đầu tiên. Nó gây hại thế nào? Hãy dò từng lượt lặp."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm từ dài nhất", "board.kicker": "TỰ LÀM", "board.items": [{"t": "ba, chuối, ổi", "at": "ba, chuối, ổi", "icon": "data", "c": 1}, {"t": "else: best = words[0]", "at": "nhánh else", "icon": "warning", "c": 6}, {"t": "hại thế nào?", "at": "gây hại thế nào", "icon": "question", "c": 6}]}
- beats: "ba, chuối, ổi" → ba, chuối, ổi; "nhánh else" → else: best = words[0]; "gây hại thế nào" → hại thế nào?

## Scene 38 — Đáp án từ dài nhất

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau khi best đã là chuối, từ ổi ngắn hơn nên rơi vào else, và best bị ghi đè về ba. Bỏ hẳn nhánh else. Danh sách rỗng thì trả chuỗi rỗng, có assert giữ. Chạy lại thì in ra chuối."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/you_do_2_longest.py", "code.highlight": "1-6,9-10", "code.lang": "python", "code.output": "chuối"}

## Scene 39 — Tự làm giảm giá

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài hai. Đơn từ một trăm nghìn trở lên được giảm mười phần trăm, nhưng đơn đúng một trăm nghìn lại không được giảm. Lỗi nằm ở dấu so sánh nào? Đây là kiểu lỗi ở ranh giới."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm giảm giá", "board.kicker": "TỰ LÀM", "board.items": [{"t": "từ 100000 trở lên", "at": "Đơn từ một trăm nghìn", "icon": "money", "c": 1}, {"t": "100000: không giảm", "at": "đúng một trăm nghìn", "icon": "cross", "c": 6}, {"t": "dấu nào?", "at": "dấu so sánh nào", "icon": "question", "c": 6}]}
- beats: "Đơn từ một trăm nghìn" → từ 100000 trở lên; "đúng một trăm nghìn" → 100000: không giảm; "dấu so sánh nào" → dấu nào?

## Scene 40 — Đáp án giảm giá

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dấu lớn hơn phải là lớn hơn hoặc bằng. Lỗi ở ranh giới thì thử đúng giá trị ranh giới và giá trị sát nó: assert chín mươi chín nghìn chín trăm chín mươi chín không được giảm. Chạy lại được chín mươi nghìn."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/you_do_3_discount.py", "code.highlight": "1-4,7-8", "code.lang": "python", "code.output": "90000"}

## Scene 41 — Tự làm xóa số chẵn

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài ba. Hàm remove even duyệt danh sách một, hai, bốn, năm và xoá số chẵn ngay trên danh sách đó, kết quả còn sót số bốn. Vì sao vòng lặp bỏ lỡ nó?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm xóa số chẵn", "board.kicker": "TỰ LÀM", "board.items": [{"t": "[1, 2, 4, 5]", "at": "một, hai, bốn, năm", "icon": "data", "c": 1}, {"t": "remove khi đang duyệt", "at": "xoá số chẵn", "icon": "trash", "c": 6}, {"t": "sót số 4, vì sao?", "at": "bỏ lỡ nó", "icon": "question", "c": 6}]}
- beats: "một, hai, bốn, năm" → [1, 2, 4, 5]; "xoá số chẵn" → remove khi đang duyệt; "bỏ lỡ nó" → sót số 4, vì sao?

## Scene 42 — Đáp án xóa số chẵn

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xoá số hai thì số bốn dồn lên đúng vị trí vừa xét, vòng lặp đi tiếp nên nhảy qua nó. Cách sửa là không xoá, mà tạo danh sách kept mới chỉ chứa số lẻ. Kết quả là một và năm."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/you_do_4_remove.py", "code.highlight": "1-6,9-10", "code.lang": "python", "code.output": "[1, 5]"}

## Scene 43 — Đoán bọc int

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi hay gặp. Một món có price mười hai, còn qty là chuỗi ba. Không muốn thấy lỗi nữa, bạn bọc int quanh cả phép nhân rồi mới cộng dồn. Chương trình in ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bọc int", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "price: 12, qty: \"3\"", "at": "price mười hai", "icon": "data", "c": 1}, {"t": "int(price * qty)", "at": "bọc int quanh", "icon": "pencil", "c": 6}, {"t": "in ra gì?", "at": "in ra gì", "icon": "question", "c": 6}]}
- beats: "price mười hai" → price: 12, qty: "3"; "bọc int quanh" → int(price * qty); "in ra gì" → in ra gì?

## Scene 44 — Sửa chỗ báo lỗi

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra mười hai chữ số ba, trong khi đúng ra là ba mươi sáu. Phép nhân tạo ra một chuỗi lặp, int ngoan ngoãn đổi chuỗi đó thành số. Cách sửa là int item qty, đổi kiểu trước khi nhân."
- slots: {"code.file": "tracks/python/core/L1-junior/026-debugging/code/wrong_patch.py", "code.highlight": "1-5,8", "code.lang": "python", "code.output": "333333333333"}

## Scene 45 — Đoán breakpoint bỏ quên

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình đã đưa lên máy chủ bỗng đứng im, hoặc chết với lỗi BdbQuit. Trong code không có vòng lặp nào dài. Bạn nghi ngờ điều gì đầu tiên?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán breakpoint bỏ quên", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "đứng im", "at": "bỗng đứng im", "icon": "warning", "c": 1}, {"t": "bdb.BdbQuit", "at": "lỗi BdbQuit", "icon": "cross", "c": 6}, {"t": "nghi gì?", "at": "nghi ngờ điều gì", "icon": "question", "c": 6}]}
- beats: "bỗng đứng im" → đứng im; "lỗi BdbQuit" → bdb.BdbQuit; "nghi ngờ điều gì" → nghi gì?

## Scene 46 — Quên breakpoint

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn một breakpoint chưa xoá, nó đang chờ lệnh mà chẳng có ai gõ. Trước khi commit, hãy tìm chữ breakpoint trong toàn dự án. Lỡ quên thì chạy với PYTHONBREAKPOINT bằng không để Python bỏ qua. Biến môi trường đó chỉ là đường chữa cháy."
- slots: {"board.layout": "rows", "board.title": "Quên breakpoint", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "đang chờ lệnh pdb", "at": "đang chờ lệnh", "icon": "warning", "c": "warn"}, {"t": "tìm breakpoint( trước khi commit", "at": "Trước khi commit", "icon": "search", "c": 2}, {"t": "PYTHONBREAKPOINT=0", "at": "Lỡ quên thì", "icon": "gear", "c": "ok"}]}
- beats: "đang chờ lệnh" → đang chờ lệnh pdb; "Trước khi commit" → tìm breakpoint( trước khi commit; "Lỡ quên thì" → PYTHONBREAKPOINT=0

## Scene 47 — Đoán gõ n

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong code có một biến tên là n. Đang ở pdb, bạn gõ n rồi Enter để xem giá trị, nhưng chuyện khác lại xảy ra. Chuyện gì, và gõ thế nào mới đúng?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gõ n", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "n = 5", "at": "biến tên là n", "icon": "data", "c": 1}, {"t": "(Pdb) n", "at": "gõ n rồi Enter", "icon": "pencil", "c": 6}, {"t": "chuyện gì?", "at": "Chuyện gì", "icon": "question", "c": 6}]}
- beats: "biến tên là n" → n = 5; "gõ n rồi Enter" → (Pdb) n; "Chuyện gì" → chuyện gì?

## Scene 48 — Đáp án gõ n

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình chạy sang dòng kế, vì n là lệnh next. Muốn xem biến thì gõ p n. Các chữ c, s, q, w cũng là lệnh, nên đặt tên biến rõ nghĩa như total hay count là tránh được."
- slots: {"board.layout": "big", "board.title": "Đáp án gõ n", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "p n", "s": "n là lệnh next", "at": "Chương trình chạy sang", "c": "ok"}]}
- beats: "Chương trình chạy sang" → p n
- sound: sfx__ui__ding-success__v1 @ "Chương trình chạy sang"

## Scene 49 — Ôn nhanh

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Traceback đọc từ đâu? Dòng có mũi tên trong pdb đã chạy chưa? Và con số trong assert lấy từ đâu ra? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "traceback đọc từ đâu?", "at": "Traceback đọc từ đâu", "icon": "question", "c": 1}, {"t": "-> đã chạy chưa?", "at": "Dòng có mũi tên", "icon": "question", "c": 2}, {"t": "số trong assert từ đâu?", "at": "con số trong assert", "icon": "question", "c": 3}]}
- beats: "Traceback đọc từ đâu" → traceback đọc từ đâu?; "Dòng có mũi tên" → -> đã chạy chưa?; "con số trong assert" → số trong assert từ đâu?

## Scene 50 — Tóm lại

- type: summary
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Lặp lại được, thu nhỏ, đoán và kiểm tra, sửa nguyên nhân, rồi chạy lại đúng đầu vào ban đầu. Traceback đọc từ dưới lên. print với dấu bằng cho lỗi nhỏ, breakpoint khi cần đi từng bước. Thêm assert tính tay."
- slots: {"summary.points": ["Lặp lại → thu nhỏ → đoán → sửa → chạy lại", "Traceback: đọc từ dưới lên", "print(f\"{x=}\") và breakpoint()", "assert với số tính tay"]}

## Scene 51 — Bài tiếp

- type: cta
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dữ liệu một món hàng đang nằm rải trong dict, hàm tính tiền nằm chỗ khác. Gom chúng vào một chỗ được không? Hiện giờ sửa một bên dễ quên mất bên kia. Bài tiếp theo: lớp và đối tượng. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Lớp và đối tượng"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 10 | sfx__ui__ding-success__v1 | "Thường là không" |
| 24 | sfx__ui__ding-success__v1 | "Sắp chạy" |
| 27 | sfx__ui__ding-success__v1 | "Bốn mươi sáu" |
| 31 | sfx__ui__ding-success__v1 | "Mẫu số sai" |
| 35 | sfx__ui__ding-success__v1 | "Chẳng kiểm tra" |
| 48 | sfx__ui__ding-success__v1 | "Chương trình chạy sang" |
