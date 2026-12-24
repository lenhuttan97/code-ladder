---
format: youtube
lesson: tracks/python/core/L1-junior/028-inheritance/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 10.6s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bãi giữ xe có xe máy và ô tô. Cả hai đều có biển số và giờ vào, chỉ khác cách tính phí. Viết hai lớp riêng thì một nửa code bị chép y nguyên. Có cách nào viết một lần không?"
- slots: {"hook.text": "Hai lớp, chép đôi một nửa?"}

## Scene 2 — Hứa

- type: title
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn viết được lớp con dùng lại lớp cha, ghi đè phương thức, gọi super, dùng đa hình thay chuỗi if, và biết lúc nào không nên kế thừa. Ví dụ xuyên suốt là bãi giữ xe, có chạy code thật."
- slots: {"title.kicker": "PYTHON #028", "title.title": "Kế thừa và đa hình", "title.sub": "lớp cha → lớp con → super → đa hình"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Lớp cha, lớp con

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kế thừa cho lớp mới nhận sẵn mọi thứ của lớp cũ, chỉ viết phần khác. Viết class Car, trong ngoặc là Vehicle, nghĩa là ô tô là một loại phương tiện. Vehicle gọi là lớp cha, Car gọi là lớp con."
- slots: {"board.layout": "flow", "board.title": "Lớp cha, lớp con", "board.kicker": "KẾ THỪA", "board.items": [{"t": "chỉ viết phần khác", "at": "chỉ viết phần khác", "icon": "check", "c": "ok"}, {"t": "class Car(Vehicle)", "at": "Viết class Car", "icon": "pencil", "c": 2}, {"t": "Vehicle: lớp cha", "at": "Vehicle gọi là", "icon": "file", "c": 1}]}
- beats: "chỉ viết phần khác" → chỉ viết phần khác; "Viết class Car" → class Car(Vehicle); "Vehicle gọi là" → Vehicle: lớp cha

## Scene 5 — Bạn đã kế thừa rồi

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lúc học xử lý lỗi, bạn từng viết class Not Enough Money Error, trong ngoặc là Exception. Đó chính là kế thừa: lớp lỗi của bạn nhận sẵn khả năng được raise và được except bắt từ lớp Exception. Bạn không phải viết lại hai việc đó."
- slots: {"board.layout": "rows", "board.title": "Bạn đã kế thừa rồi", "board.kicker": "QUEN MÀ LẠ", "board.items": [{"t": "NotEnoughMoneyError(Exception)", "at": "Not Enough Money Error", "icon": "warning", "c": 1}, {"t": "raise được", "at": "được raise", "icon": "check", "c": 2}, {"t": "except bắt được", "at": "except bắt", "icon": "check", "c": 3}]}
- beats: "Not Enough Money Error" → NotEnoughMoneyError(Exception); "được raise" → raise được; "except bắt" → except bắt được

## Scene 6 — Đoán nơi tìm

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn gọi car chấm label, nhưng trong lớp Car không hề viết hàm label nào. Hàm đó chỉ có ở Vehicle. Python sẽ báo lỗi, hay đi tìm ở đâu, theo thứ tự nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán nơi tìm", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "car.label()", "at": "gọi car chấm label", "icon": "question", "c": 1}, {"t": "Car không viết label", "at": "không hề viết hàm label", "icon": "file", "c": 2}, {"t": "tìm ở đâu?", "at": "đi tìm ở đâu", "icon": "question", "c": 6}]}
- beats: "gọi car chấm label" → car.label(); "không hề viết hàm label" → Car không viết label; "đi tìm ở đâu" → tìm ở đâu?

## Scene 7 — Thứ tự tìm

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không lỗi. Python tìm label trong lớp Car trước. Không có thì đi lên lớp cha là Vehicle và dùng bản ở đó. Chỉ khi lên hết các lớp mà vẫn không thấy thì mới báo Attribute Error. Lớp con luôn được ưu tiên."
- slots: {"board.layout": "flow", "board.title": "Thứ tự tìm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "tìm trong Car", "at": "trong lớp Car trước", "icon": "search", "c": 1}, {"t": "lên Vehicle", "at": "đi lên lớp cha", "icon": "search", "c": 2}, {"t": "không thấy: lỗi", "at": "mới báo", "icon": "warning", "c": "err"}]}
- beats: "trong lớp Car trước" → tìm trong Car; "đi lên lớp cha" → lên Vehicle; "mới báo" → không thấy: lỗi

## Scene 8 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Con không có thì hỏi cha!"
- slots: {"react.pose": "point", "react.caption": "Con không có thì *hỏi cha*!"}

## Scene 9 — Lớp Vehicle

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là lớp cha. Giá mỗi giờ là thuộc tính lớp, năm nghìn, vì dùng chung cho mọi xe loại này. Init cất biển số. fee lấy giá nhân số giờ. label ghép chữ Xe với biển số. Xe nào cũng sẽ cần đúng những thứ này."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/parking.py", "code.highlight": "1-11", "code.lang": "python"}

## Scene 10 — Đoán lớp rỗng

- type: board
- duration: 15.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "class Motorbike kế thừa Vehicle, còn thân lớp chỉ có đúng một chữ pass. Tạo một xe máy với biển số, rồi hỏi phí ba giờ. Lớp rỗng như vậy thì làm được những gì? pass là câu lệnh không làm gì cả."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán lớp rỗng", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "class Motorbike(Vehicle): pass", "at": "kế thừa Vehicle", "icon": "file", "c": 1}, {"t": "fee(3) = ?", "at": "phí ba giờ", "icon": "money", "c": 2}, {"t": "làm được gì?", "at": "làm được những gì", "icon": "question", "c": 6}]}
- beats: "kế thừa Vehicle" → class Motorbike(Vehicle): pass; "phí ba giờ" → fee(3) = ?; "làm được những gì" → làm được gì?

## Scene 11 — Đáp án lớp rỗng

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Làm được mọi thứ của cha: có biển số, có label, và phí ba giờ là mười lăm nghìn. pass chỉ nói rằng xe máy không có gì khác so với một phương tiện thường. Giờ xe máy không cần thêm dòng nào."
- slots: {"board.layout": "big", "board.title": "Đáp án lớp rỗng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "15000", "s": "nhận đủ từ lớp cha", "at": "Làm được", "c": "ok"}]}
- beats: "Làm được" → 15000
- sound: sfx__ui__ding-success__v1 @ "Làm được"

## Scene 12 — Đoán giá ô tô

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lớp Car đặt lại hourly rate bằng hai mươi nghìn. Hàm fee thì vẫn nằm ở Vehicle và đọc self chấm hourly rate. Gọi trên một chiếc ô tô, nó lấy năm nghìn hay hai mươi nghìn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán giá ô tô", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "Car: 20000", "at": "bằng hai mươi nghìn", "icon": "money", "c": 2}, {"t": "fee đọc self.hourly_rate", "at": "đọc self chấm", "icon": "gear", "c": 1}, {"t": "lấy số nào?", "at": "nó lấy năm nghìn", "icon": "question", "c": 6}]}
- beats: "bằng hai mươi nghìn" → Car: 20000; "đọc self chấm" → fee đọc self.hourly_rate; "nó lấy năm nghìn" → lấy số nào?

## Scene 13 — Ghi đè

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai mươi nghìn. self là chiếc ô tô, nên Python tìm ở lớp Car trước. Lớp con viết trùng tên với lớp cha thì bản của con được dùng, gọi là ghi đè. Công thức vẫn chỉ nằm một chỗ. Xe máy không ghi đè nên vẫn năm nghìn."
- slots: {"board.layout": "versus", "board.title": "Ghi đè", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Vehicle", "at": "self là chiếc ô tô", "icon": "money", "c": 1, "l": ["hourly_rate = 5000"]}, {"t": "Car ghi đè", "at": "Lớp con viết trùng tên", "icon": "check", "c": "ok", "l": ["hourly_rate = 20000"]}]}
- beats: "self là chiếc ô tô" → Vehicle; "Lớp con viết trùng tên" → Car ghi đè

## Scene 14 — Đoán phí xe mười sáu chỗ

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "fee của Car gọi super chấm fee trước, rồi nếu xe trên bảy chỗ thì cộng thêm mười nghìn. Một ô tô mười sáu chỗ gửi ba giờ. super chấm fee trả về bao nhiêu, và tổng là bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán phí xe mười sáu chỗ", "board.kicker": "TỰ TÍNH", "board.items": [{"t": "super().fee(3)", "at": "gọi super chấm fee", "icon": "gear", "c": 1}, {"t": "seats > 7: +10000", "at": "trên bảy chỗ", "icon": "money", "c": 2}, {"t": "phí = ?", "at": "tổng là bao nhiêu", "icon": "question", "c": 6}]}
- beats: "gọi super chấm fee" → super().fee(3); "trên bảy chỗ" → seats > 7: +10000; "tổng là bao nhiêu" → phí = ?

## Scene 15 — fee của Car

- type: code
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "super chấm fee chạy bản của lớp cha với giá của ô tô: hai mươi nghìn nhân ba là sáu mươi nghìn. Xe mười sáu chỗ cộng thêm mười nghìn, thành bảy mươi nghìn. Xe năm chỗ giữ sáu mươi nghìn. Công thức giá nhân giờ không phải chép lại."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/parking.py", "code.highlight": "18-29", "code.lang": "python"}

## Scene 16 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cha tính trước, con cộng thêm!"
- slots: {"react.pose": "point", "react.caption": "Cha tính, *con cộng thêm*!"}

## Scene 17 — Chạy parking

- type: terminal
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vòng lặp đi qua ba xe, mỗi xe gửi ba giờ. Mười lăm nghìn cho xe máy, sáu mươi nghìn cho ô tô năm chỗ, bảy mươi nghìn cho xe mười sáu chỗ. Tổng là một trăm bốn mươi lăm nghìn. Cả ba dòng đều in bằng cùng một hàm label."
- slots: {"terminal.command": "python3 parking.py", "terminal.stdout": "Xe 59A-111 15000\nXe 51G-222 60000\nXe 50B-333 70000\nTổng: 145000"}

## Scene 18 — Đoán thêm xe buýt

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tuần sau bãi nhận thêm xe buýt với giá riêng. Đoạn vòng lặp tính tổng đang chạy tốt. Để tính được cả xe buýt, bạn phải viết thêm gì, và phải sửa vòng lặp ở dòng nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thêm xe buýt", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "thêm xe buýt", "at": "nhận thêm xe buýt", "icon": "target", "c": 1}, {"t": "viết thêm gì?", "at": "viết thêm gì", "icon": "question", "c": 6}, {"t": "sửa dòng nào?", "at": "ở dòng nào", "icon": "question", "c": 6}]}
- beats: "nhận thêm xe buýt" → thêm xe buýt; "viết thêm gì" → viết thêm gì?; "ở dòng nào" → sửa dòng nào?

## Scene 19 — Đáp án xe buýt

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết thêm một lớp Bus kế thừa Vehicle với giá của nó, rồi bỏ một chiếc vào danh sách. Vòng lặp không sửa dòng nào, vì nó chỉ cần biết xe nào cũng có fee và label. Thêm loại mới chỉ là thêm code, không phải sửa code đang chạy."
- slots: {"board.layout": "big", "board.title": "Đáp án xe buýt", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "0 dòng", "s": "chỉ thêm lớp Bus", "at": "Viết thêm", "c": "ok"}]}
- beats: "Viết thêm" → 0 dòng
- sound: sfx__ui__ding-success__v1 @ "Viết thêm"

## Scene 20 — Đa hình

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vòng lặp gọi vehicle chấm fee mà không cần biết đó là xe gì. Mỗi đối tượng tự dùng bản fee của lớp mình. Cách này gọi là đa hình, và nhờ nó trong vòng lặp không có câu if nào hỏi loại xe."
- slots: {"board.layout": "rows", "board.title": "Đa hình", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "vehicle.fee(3)", "at": "gọi vehicle chấm fee", "icon": "gear", "c": 1}, {"t": "mỗi loại một cách", "at": "Mỗi đối tượng tự dùng", "icon": "repeat", "c": 2}, {"t": "không if hỏi loại", "at": "không có câu if", "icon": "check", "c": "ok"}]}
- beats: "gọi vehicle chấm fee" → vehicle.fee(3); "Mỗi đối tượng tự dùng" → mỗi loại một cách; "không có câu if" → không if hỏi loại

## Scene 21 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thêm xe mới, vòng lặp đứng yên!"
- slots: {"react.pose": "point", "react.caption": "Vòng lặp *đứng yên*!"}

## Scene 22 — Đoán quên super

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi hay gặp. Car viết init riêng, chỉ có self chấm seats bằng seats, không gọi gì lên lớp cha. Tạo một ô tô rồi in chấm plate. Màn hình hiện biển số, hay hiện thứ gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán quên super", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "Car.__init__: chỉ seats", "at": "chỉ có self chấm seats", "icon": "pencil", "c": 1}, {"t": "print(car.plate)", "at": "in chấm plate", "icon": "file", "c": 2}, {"t": "hiện gì?", "at": "hiện thứ gì", "icon": "question", "c": 6}]}
- beats: "chỉ có self chấm seats" → Car.__init__: chỉ seats; "in chấm plate" → print(car.plate); "hiện thứ gì" → hiện gì?

## Scene 23 — Quên super

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Attribute Error: đối tượng Car không có thuộc tính plate. Car đã ghi đè init nên bản của Vehicle không chạy, biển số chưa bao giờ được cất. Thêm super chấm init, truyền plate, ở dòng đầu. Lớp cha tự lo phần của nó."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/broken_no_super.py", "code.highlight": "1-3,7-8,11", "code.lang": "python", "code.output": "AttributeError: 'Car' object has no attribute 'plate'"}

## Scene 24 — Đoán thêm tham số

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Truck ghi đè fee nhưng đòi thêm cân nặng, thành fee nhận hours và weight. Vòng lặp chạy qua một Vehicle và một Truck, gọi fee chỉ với số giờ. Chuyện gì xảy ra ở chiếc nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thêm tham số", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "Truck.fee(hours, weight)", "at": "đòi thêm cân nặng", "icon": "pencil", "c": 6}, {"t": "Vehicle.fee(hours)", "at": "một Vehicle", "icon": "file", "c": 1}, {"t": "chuyện gì?", "at": "Chuyện gì xảy ra", "icon": "question", "c": 6}]}
- beats: "đòi thêm cân nặng" → Truck.fee(hours, weight); "một Vehicle" → Vehicle.fee(hours); "Chuyện gì xảy ra" → chuyện gì?

## Scene 25 — Đổi tham số

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chiếc đầu tính bình thường, tới Truck thì Type Error: thiếu đối số weight. Chỗ gọi chỉ biết fee nhận số giờ. Đưa weight vào init của Truck và cất vào self, giữ fee y như lớp cha. Lớp con phải thay được chỗ của lớp cha."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/broken_changed_signature.py", "code.highlight": "6-8,11-12", "code.lang": "python", "code.output": "TypeError: Truck.fee() missing 1 required positional argument: 'weight'"}

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Con đòi thêm là hỏng hẹn ngay!"
- slots: {"react.pose": "oops", "react.caption": "Đòi thêm là *hỏng hẹn*!"}

## Scene 27 — Đoán isinstance

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một đoạn khác tính phí bằng hàm: nếu isinstance của vehicle là Car thì hai mươi nghìn, còn lại năm nghìn. Sau này có thêm lớp Bus. Gọi hàm với một xe buýt thì ra bao nhiêu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán isinstance", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "isinstance(v, Car): 20000", "at": "nếu isinstance", "icon": "search", "c": 1}, {"t": "còn lại: 5000", "at": "còn lại năm nghìn", "icon": "money", "c": 2}, {"t": "Bus() = ?", "at": "một xe buýt", "icon": "question", "c": 6}]}
- beats: "nếu isinstance" → isinstance(v, Car): 20000; "còn lại năm nghìn" → còn lại: 5000; "một xe buýt" → Bus() = ?

## Scene 28 — Kiểm tra loại bằng if

- type: code
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra năm nghìn, xe buýt bị tính giá xe máy mà không có lỗi nào. isinstance hỏi một đối tượng có thuộc lớp đó không. Thêm lớp mà quên sửa hàm là tính sai. Cách sửa: đưa fee vào từng lớp. Đa hình thì không quên được như vậy."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/wrong_type_check.py", "code.highlight": "13-16,19", "code.lang": "python", "code.output": "5000"}

## Scene 29 — Đoán isinstance với cha

- type: board
- duration: 12.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Car kế thừa Vehicle. Bạn tạo một chiếc Car rồi hỏi isinstance của nó với Vehicle, chứ không phải với Car. Kết quả là True hay False?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán isinstance với cha", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "class Car(Vehicle)", "at": "Car kế thừa Vehicle", "icon": "file", "c": 1}, {"t": "isinstance(car, Vehicle)", "at": "isinstance của nó", "icon": "search", "c": 2}, {"t": "True hay False?", "at": "Kết quả là", "icon": "question", "c": 6}]}
- beats: "Car kế thừa Vehicle" → class Car(Vehicle); "isinstance của nó" → isinstance(car, Vehicle); "Kết quả là" → True hay False?

## Scene 30 — Đáp án isinstance

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "True, vì ô tô là một phương tiện. Cũng vì vậy mà except bắt lớp lỗi cha thì bắt được cả lỗi của lớp con, như ở bài xử lý ngoại lệ. Một chiếc Motorbike hỏi như vậy cũng ra True."
- slots: {"board.layout": "big", "board.title": "Đáp án isinstance", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "True", "s": "ô tô là một phương tiện", "at": "True, vì", "c": "ok"}]}
- beats: "True, vì" → True
- sound: sfx__ui__ding-success__v1 @ "True, vì"

## Scene 31 — Đoán bãi xe là list

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn định viết class ParkingLot kế thừa list, để khỏi phải tạo thuộc tính chứa xe. Chạy được thật. Nhưng người dùng lớp đó sẽ làm được điều gì mà bạn không hề muốn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bãi xe là list", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "class ParkingLot(list)", "at": "kế thừa list", "icon": "file", "c": 1}, {"t": "chạy được", "at": "Chạy được thật", "icon": "check", "c": 2}, {"t": "lộ ra điều gì?", "at": "không hề muốn", "icon": "question", "c": 6}]}
- beats: "kế thừa list" → class ParkingLot(list); "Chạy được thật" → chạy được; "không hề muốn" → lộ ra điều gì?

## Scene 32 — Là một hay có một

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ai cũng gọi được parking chấm clear, xoá sạch bãi xe. Hãy thử nói câu A là một B. Ô tô là một phương tiện: đúng. Bãi xe là một danh sách xe: không ổn, bãi xe có danh sách xe, nên cất list vào thuộc tính. Thuộc tính thì bạn kiểm soát được cách thêm bớt."
- slots: {"board.layout": "versus", "board.title": "Là một hay có một", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "A là một B", "at": "Ô tô là một", "icon": "check", "c": "ok", "l": ["kế thừa"]}, {"t": "A có B", "at": "bãi xe có danh sách", "icon": "file", "c": 2, "l": ["thuộc tính"]}]}
- beats: "Ô tô là một" → A là một B; "bãi xe có danh sách" → A có B

## Scene 33 — Đoán tin nhắn

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm. Notification có hàm render ghép người nhận với nội dung. SmsNotification chỉ được gửi hai mươi ký tự nội dung. Trong render của nó, bạn đưa gì vào super chấm render?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tin nhắn", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "render: Tới ...: nội dung", "at": "ghép người nhận", "icon": "chat", "c": 1}, {"t": "SMS: 20 ký tự", "at": "hai mươi ký tự", "icon": "data", "c": 2}, {"t": "super().render(?)", "at": "đưa gì vào", "icon": "question", "c": 6}]}
- beats: "ghép người nhận" → render: Tới ...: nội dung; "hai mươi ký tự" → SMS: 20 ký tự; "đưa gì vào" → super().render(?)

## Scene 34 — Hai kênh thông báo

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đưa message cắt hai mươi ký tự đầu, rồi để lớp cha ghép. SMS không viết init nên dùng luôn bản của cha. Email thêm subject, gọi super trong init, và bọc tiêu đề quanh kết quả của cha. Mỗi lớp con chỉ viết phần khác biệt."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/we_do_notifications.py", "code.highlight": "9-20,23-25", "code.lang": "python", "code.output": "Tới 0901: Lớp Python bắt đầu l\n[Lịch học] Tới lan@example.com: Lớp Python bắt đầu lúc 19 giờ"}

## Scene 35 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cha lo phần chung, con lo phần riêng!"
- slots: {"react.pose": "shrug", "react.caption": "Cha lo *chung*, con lo *riêng*!"}

## Scene 36 — Tự làm lương

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Employee có monthly pay trả về lương. Salesperson thêm hoa hồng, và không được chép lại công thức của cha. Lương mười triệu, hoa hồng hai triệu: thân monthly pay viết thế nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm lương", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Employee: salary", "at": "trả về lương", "icon": "money", "c": 1}, {"t": "Salesperson: + commission", "at": "thêm hoa hồng", "icon": "money", "c": 2}, {"t": "viết thế nào?", "at": "viết thế nào", "icon": "question", "c": 6}]}
- beats: "trả về lương" → Employee: salary; "thêm hoa hồng" → Salesperson: + commission; "viết thế nào" → viết thế nào?

## Scene 37 — Đáp án lương

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Return super chấm monthly pay cộng commission. Ra mười hai triệu. Mai này công thức lương cơ bản đổi, chỉ sửa ở Employee là người bán hàng cũng được tính theo cách mới. Hoa hồng là phần riêng của lớp con."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/you_do_2_employee.py", "code.highlight": "10-16,19", "code.lang": "python", "code.output": "12000000"}

## Scene 38 — Tự làm thay if

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài hai. Một hàm price dùng if: adult trả năm mươi nghìn, child hai mươi lăm nghìn, còn lại bằng không. Thay bằng đa hình thì cần mấy lớp, và các lớp đó phải giống nhau ở điểm nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm thay if", "board.kicker": "TỰ LÀM", "board.items": [{"t": "adult: 50000", "at": "adult trả", "icon": "money", "c": 1}, {"t": "child: 25000", "at": "child hai mươi lăm", "icon": "money", "c": 2}, {"t": "còn lại: 0", "at": "còn lại bằng không", "icon": "money", "c": 3}, {"t": "mấy lớp?", "at": "cần mấy lớp", "icon": "question", "c": 6}]}
- beats: "adult trả" → adult: 50000; "child hai mươi lăm" → child: 25000; "còn lại bằng không" → còn lại: 0; "cần mấy lớp" → mấy lớp?

## Scene 39 — Đáp án thay if

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba lớp, giống nhau ở chỗ đều có phương thức price không tham số. Ở ví dụ này chúng không cần lớp cha chung: vòng lặp chỉ cần đối tượng nào cũng trả lời được price. Đa hình chỉ cần chung tên phương thức."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/you_do_3_replace_if.py", "code.highlight": "1-13,16-17", "code.lang": "python", "code.output": "50000\n25000\n0"}

## Scene 40 — Tự làm bãi xe

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. ParkingLot có sức chứa và một list biển số riêng, không kế thừa list. park báo ValueError khi đầy. Sức chứa một, gửi hai chiếc xe. Hai dòng in ra là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm bãi xe", "board.kicker": "TỰ LÀM", "board.items": [{"t": "capacity = 1", "at": "Sức chứa một", "icon": "data", "c": 1}, {"t": "park 2 xe", "at": "gửi hai chiếc", "icon": "repeat", "c": 2}, {"t": "in ra gì?", "at": "Hai dòng in ra", "icon": "question", "c": 6}]}
- beats: "Sức chứa một" → capacity = 1; "gửi hai chiếc" → park 2 xe; "Hai dòng in ra" → in ra gì?

## Scene 41 — Đáp án bãi xe

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đã gửi năm chín A một một một, rồi Lỗi: bãi đã đầy. park so độ dài của plates với capacity trước khi append. Bên ngoài chỉ gửi xe qua park, nên quy tắc sức chứa luôn được kiểm. Xe thứ hai không được thêm vào list."
- slots: {"code.file": "tracks/python/core/L1-junior/028-inheritance/code/you_do_4_has_a.py", "code.highlight": "1-9,12-19", "code.lang": "python", "code.output": "Đã gửi 59A-111\nLỗi: bãi đã đầy"}

## Scene 42 — Ôn nhanh

- type: board
- duration: 14.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Gọi một phương thức mà lớp con không viết thì Python tìm ở đâu? Lớp con có init riêng phải nhớ làm gì? Và bãi xe với danh sách xe là quan hệ nào? Trả lời thành tiếng nhé."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "tìm phương thức ở đâu?", "at": "Python tìm ở đâu", "icon": "question", "c": 1}, {"t": "init riêng: nhớ gì?", "at": "phải nhớ làm gì", "icon": "question", "c": 2}, {"t": "là một hay có một?", "at": "quan hệ nào", "icon": "question", "c": 3}]}
- beats: "Python tìm ở đâu" → tìm phương thức ở đâu?; "phải nhớ làm gì" → init riêng: nhớ gì?; "quan hệ nào" → là một hay có một?

## Scene 43 — Tóm lại

- type: summary
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Lớp con nhận sẵn của lớp cha, viết trùng tên là ghi đè, super gọi bản của cha. Đa hình: cùng một lời gọi, mỗi loại làm một cách. Chỉ kế thừa khi A là một B."
- slots: {"summary.points": ["class Con(Cha): nhận sẵn", "Trùng tên = ghi đè, super() gọi cha", "Đa hình thay chuỗi if", "A là một B thì kế thừa; A có B thì thuộc tính"]}

## Scene 44 — Bài tiếp

- type: cta
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lớp, kế thừa và ngoại lệ giờ đã đủ bộ. Ghép cả ba lại thì dựng được một hệ thống tài khoản biết từ chối giao dịch sai. Bài tiếp theo: dự án tài khoản ngân hàng. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Mini-project: tài khoản ngân hàng"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 11 | sfx__ui__ding-success__v1 | "Làm được" |
| 19 | sfx__ui__ding-success__v1 | "Viết thêm" |
| 30 | sfx__ui__ding-success__v1 | "True, vì" |
