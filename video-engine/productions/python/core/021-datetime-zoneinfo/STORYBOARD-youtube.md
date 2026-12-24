---
format: youtube
lesson: tracks/python/core/L1-junior/021-datetime-zoneinfo/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hạn nộp là bảy ngày sau ngày hai mươi tám tháng hai. Là ngày mấy tháng ba? Tự đếm thì còn phải nhớ tháng hai năm đó có bao nhiêu ngày."
- slots: {"hook.text": "28/02 cộng 7 ngày là?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn cộng trừ được ngày giờ, đọc và ghi chuỗi ngày theo mẫu, phân biệt giờ có và không có múi giờ, và đổi giờ giữa các nước cho đúng. Ví dụ chính là một buổi họp giữa hai nước."
- slots: {"title.kicker": "PYTHON #021", "title.title": "Tính ngày giờ không sai", "title.sub": "timedelta → chuỗi → múi giờ → lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Ba kiểu cần biết

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Module datetime có ba kiểu hay dùng. date là một ngày. datetime là ngày kèm giờ phút. timedelta là một khoảng thời gian, như ba ngày hai giờ. Mốc cộng khoảng ra mốc mới, mốc trừ mốc ra khoảng. Tháng có ba mươi hay ba mươi mốt ngày, năm có nhuận hay không, module này lo hết."
- slots: {"board.layout": "flow", "board.title": "Ba kiểu cần biết", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "date: một ngày", "at": "date là một ngày", "icon": "data", "c": 1}, {"t": "datetime: ngày giờ", "at": "datetime là ngày kèm", "icon": "file", "c": 2}, {"t": "timedelta: khoảng", "at": "timedelta là một khoảng", "icon": "repeat", "c": "ok"}]}
- beats: "date là một ngày" → date: một ngày; "datetime là ngày kèm" → datetime: ngày giờ; "timedelta là một khoảng" → timedelta: khoảng

## Scene 5 — Đoán qua năm

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lấy ngày ba mươi tháng mười hai năm hai nghìn hai mươi sáu, cộng timedelta ba ngày. Kết quả in ra là ngày nào, và nó có lớn hơn ngày ba mươi mốt tháng mười hai không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán qua năm", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "date(2026, 12, 30)", "at": "ngày ba mươi tháng", "icon": "data", "c": 1}, {"t": "+ timedelta(days=3)", "at": "cộng timedelta", "icon": "gear", "c": 6}, {"t": "Ra ngày nào?", "at": "Kết quả in ra", "icon": "question", "c": 6}]}
- beats: "ngày ba mươi tháng" → date(2026, 12, 30); "cộng timedelta" → + timedelta(days=3); "Kết quả in ra" → Ra ngày nào?

## Scene 6 — Đáp án qua năm

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra ngày hai tháng một năm hai nghìn hai mươi bảy, và phép so trả về True. timedelta tự qua tháng, qua năm. Hai mốc so được bằng dấu lớn bé, mốc muộn hơn là lớn hơn. Không phải tự xử lý năm mới."
- slots: {"board.layout": "big", "board.title": "Đáp án qua năm", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "02/01/2027", "s": "tự qua năm mới", "at": "Ra ngày hai", "c": "ok"}]}
- beats: "Ra ngày hai" → 02/01/2027
- sound: sfx__ui__ding-success__v1 @ "Ra ngày hai"

## Scene 7 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lịch để máy lo cho nhàn!"
- slots: {"react.pose": "cheer", "react.caption": "*Lịch* để máy lo!"}

## Scene 8 — Đọc và ghi chuỗi

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Người dùng gõ ngày dưới dạng chữ. strptime đọc chuỗi theo một mẫu thành datetime, chữ p là parse. strftime làm ngược lại, ghi datetime ra chuỗi theo mẫu, chữ f là format. Hai hàm dùng chung một kiểu mẫu."
- slots: {"board.layout": "versus", "board.title": "Đọc và ghi chuỗi", "board.kicker": "HAI HÀM", "board.items": [{"t": "strptime", "at": "strptime đọc chuỗi", "icon": "search", "c": 1, "l": ["chuỗi → datetime", "p = parse"]}, {"t": "strftime", "at": "strftime làm ngược", "icon": "pencil", "c": 2, "l": ["datetime → chuỗi", "f = format"]}]}
- beats: "strptime đọc chuỗi" → strptime; "strftime làm ngược" → strftime

## Scene 9 — Ký hiệu trong mẫu

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong mẫu, phần trăm d là ngày, phần trăm Y là năm bốn chữ số, phần trăm H là giờ. Tháng và phút dùng cùng một chữ cái, chỉ khác viết hoa hay viết thường, nên gõ phải đúng từng chữ. Dấu gạch và dấu cách được giữ nguyên."
- slots: {"board.layout": "flow", "board.title": "Ký hiệu trong mẫu", "board.kicker": "KÝ HIỆU", "board.items": [{"t": "%d: ngày", "at": "phần trăm d", "icon": "data", "c": 1}, {"t": "%Y: năm", "at": "phần trăm Y", "icon": "file", "c": 2}, {"t": "%H: giờ", "at": "phần trăm H", "icon": "data", "c": 3}]}
- beats: "phần trăm d" → %d: ngày; "phần trăm Y" → %Y: năm; "phần trăm H" → %H: giờ

## Scene 10 — Đoán giờ phút

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lúc chín giờ bốn mươi lăm, ngày hai tháng ba, một bạn in strftime với mẫu H hoa, hai chấm, m thường, vì nghĩ m là phút. Màn hình hiện gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán giờ phút", "board.kicker": "TÌM LỖI", "board.items": [{"t": "9:45 ngày 2/3", "at": "ngày hai tháng ba", "icon": "data", "c": 1}, {"t": "\"%H:%m\"", "at": "mẫu H hoa", "icon": "pencil", "c": 6}, {"t": "Hiện gì?", "at": "Màn hình hiện gì", "icon": "question", "c": 6}]}
- beats: "ngày hai tháng ba" → 9:45 ngày 2/3; "mẫu H hoa" → "%H:%m"; "Màn hình hiện gì" → Hiện gì?

## Scene 11 — Đáp án giờ phút

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hiện chín giờ không ba. m thường là tháng, nên nó in số tháng vào chỗ của phút. Phút phải viết M hoa. Lỗi này không báo gì, chỉ cho ra giờ sai, rất dễ lọt qua. Nhìn qua vẫn giống một giờ hợp lệ."
- slots: {"board.layout": "big", "board.title": "Đáp án giờ phút", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "09:03", "s": "%m tháng, %M phút", "at": "Hiện chín", "c": "ok"}]}
- beats: "Hiện chín" → 09:03
- sound: sfx__ui__ding-success__v1 @ "Hiện chín"

## Scene 12 — Dạng ISO

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi lưu file hay gửi đi, dùng dạng chuẩn ISO: năm, tháng, ngày, ngăn bằng gạch ngang. Ghi bằng isoformat, đọc bằng fromisoformat. Dạng này không ai nhầm ngày với tháng được. Xếp theo chữ cũng ra đúng thứ tự ngày."
- slots: {"board.layout": "flow", "board.title": "Dạng ISO", "board.kicker": "KHI LƯU FILE", "board.items": [{"t": "2026-02-17", "at": "dạng chuẩn ISO", "icon": "data", "c": 1}, {"t": "isoformat()", "at": "Ghi bằng isoformat", "icon": "pencil"}, {"t": "fromisoformat()", "at": "đọc bằng fromisoformat", "icon": "search"}]}
- beats: "dạng chuẩn ISO" → 2026-02-17; "Ghi bằng isoformat" → isoformat(); "đọc bằng fromisoformat" → fromisoformat()
- sound: sfx__ui__ding-success__v1 @ "không ai nhầm"

## Scene 13 — Đoán mẫu lệch

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có chuỗi năm gạch tháng gạch ngày, là hai nghìn hai mươi sáu, không hai, mười bảy. Bạn đọc bằng strptime với mẫu ngày gạch chéo tháng gạch chéo năm. Ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán mẫu lệch", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "\"2026-02-17\"", "at": "chuỗi năm gạch", "icon": "file", "c": 1}, {"t": "\"%d/%m/%Y\"", "at": "mẫu ngày gạch chéo", "icon": "pencil", "c": 6}, {"t": "Đọc được không?", "at": "Ra gì", "icon": "question", "c": 6}]}
- beats: "chuỗi năm gạch" → "2026-02-17"; "mẫu ngày gạch chéo" → "%d/%m/%Y"; "Ra gì" → Đọc được không?

## Scene 14 — Mẫu phải khớp

- type: mistake
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Value Error: chuỗi không khớp mẫu. Mẫu phải giống chuỗi tới từng dấu phân cách, và đúng thứ tự. Đổi mẫu thành năm, tháng, ngày với gạch ngang, hoặc dùng fromisoformat cho chuỗi dạng ISO. Thông báo in cả chuỗi lẫn mẫu để so."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/021-datetime-zoneinfo/snippets/broken_wrong_format.py", "mistake.error": "ValueError: time data '2026-02-17' does not match format '%d/%m/%Y'", "mistake.code_fix": "video-engine/productions/python/core/021-datetime-zoneinfo/snippets/fixed_wrong_format.py"}
- sound: sfx__ui__error-buzz__v1 @ "Value Error"

## Scene 15 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lệch một dấu gạch là trượt!"
- slots: {"react.pose": "oops", "react.caption": "Lệch *một dấu* là trượt!"}

## Scene 16 — Naive và aware

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "datetime không ghi múi giờ gọi là naive, Python không biết đó là giờ ở đâu. datetime có ghi múi giờ gọi là aware, nó chỉ đúng một thời điểm trên toàn thế giới. Chín giờ ở đâu là câu hỏi naive không trả lời được."
- slots: {"board.layout": "versus", "board.title": "Naive và aware", "board.kicker": "HAI LOẠI GIỜ", "board.items": [{"t": "naive", "at": "gọi là naive", "icon": "file", "c": "warn", "l": ["không có múi giờ", "giờ ở đâu?"]}, {"t": "aware", "at": "gọi là aware", "icon": "key", "c": "ok", "l": ["có múi giờ", "đúng một lúc"]}]}
- beats: "gọi là naive" → naive; "gọi là aware" → aware

## Scene 17 — Đoán so hai loại

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "opened là chín giờ, không ghi múi giờ. now là ba giờ, có ghi là UTC. Bạn print xem now có lớn hơn opened không. Python trả về True, False, hay chuyện khác?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán so hai loại", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "opened: naive", "at": "không ghi múi giờ", "icon": "file", "c": 6}, {"t": "now: aware UTC", "at": "có ghi là UTC", "icon": "key", "c": 1}, {"t": "now > opened?", "at": "Python trả về", "icon": "question", "c": 6}]}
- beats: "không ghi múi giờ" → opened: naive; "có ghi là UTC" → now: aware UTC; "Python trả về" → now > opened?

## Scene 18 — Không so được

- type: mistake
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Type Error: không so được giờ có múi giờ với giờ không có. Cách sửa là thêm tzinfo cho opened. Đừng gỡ múi giờ của now cho hết lỗi, khi đó phép so chạy được nhưng cho kết quả sai. Đây là lỗi tốt, vì nó chặn một phép so sai."
- slots: {"mistake.code_wrong": "video-engine/productions/python/core/021-datetime-zoneinfo/snippets/broken_naive_aware.py", "mistake.error": "TypeError: can't compare offset-naive and offset-aware datetimes", "mistake.code_fix": "video-engine/productions/python/core/021-datetime-zoneinfo/snippets/fixed_naive_aware.py"}
- sound: sfx__ui__error-buzz__v1 @ "Type Error"

## Scene 19 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Python thà dừng chứ không đoán bừa!"
- slots: {"react.pose": "shrug", "react.caption": "Thà dừng, *không đoán* bừa!"}

## Scene 20 — utcnow

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có thể gặp code gọi datetime chấm utcnow. Nó trả về giờ không có múi giờ, dễ bị hiểu là giờ địa phương, và đã bị đánh dấu lỗi thời từ Python ba chấm mười hai. Hãy gọi now với UTC. Code cũ còn dùng nó khá nhiều."
- slots: {"board.layout": "chat", "board.title": "utcnow", "board.kicker": "BẪY CŨ", "board.items": [{"t": "datetime.utcnow()", "at": "gọi datetime chấm utcnow", "who": "you", "mark": "err"}, {"t": "trả về giờ naive", "at": "giờ không có múi giờ", "who": "ai"}, {"t": "datetime.now(UTC)", "at": "Hãy gọi now", "who": "you", "mark": "ok"}]}
- beats: "gọi datetime chấm utcnow" → datetime.utcnow(); "giờ không có múi giờ" → trả về giờ naive; "Hãy gọi now" → datetime.now(UTC)

## Scene 21 — zoneinfo

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "ZoneInfo tạo một múi giờ theo tên khu vực và thành phố, ví dụ Asia gạch chéo Ho Chi Minh. UTC là mốc chung của thế giới, Việt Nam nhanh hơn UTC bảy giờ, Tokyo nhanh hơn chín giờ. Tên múi giờ giúp khỏi phải nhớ số giờ lệch."
- slots: {"board.layout": "flow", "board.title": "zoneinfo", "board.kicker": "MÚI GIỜ", "board.items": [{"t": "ZoneInfo(...)", "at": "ZoneInfo tạo", "icon": "key", "c": 1}, {"t": "UTC: mốc chung", "at": "UTC là mốc chung", "icon": "target"}, {"t": "VN +7, Tokyo +9", "at": "Việt Nam nhanh hơn", "icon": "data", "c": 2}]}
- beats: "ZoneInfo tạo" → ZoneInfo(...); "UTC là mốc chung" → UTC: mốc chung; "Việt Nam nhanh hơn" → VN +7, Tokyo +9

## Scene 22 — Đoán giờ hai nơi

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một thời điểm là mười lăm giờ UTC, ngày một tháng sáu. Đổi sang giờ Việt Nam và giờ Tokyo thì mỗi nơi là mấy giờ, ngày nào? Hãy cẩn thận với ngày."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán giờ hai nơi", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "15:00 UTC ngày 1/6", "at": "mười lăm giờ UTC", "icon": "data", "c": 1}, {"t": "Việt Nam: ?", "at": "sang giờ Việt Nam", "icon": "question", "c": 1}, {"t": "Tokyo: ?", "at": "giờ Tokyo", "icon": "question", "c": 2}]}
- beats: "mười lăm giờ UTC" → 15:00 UTC ngày 1/6; "sang giờ Việt Nam" → Việt Nam: ?; "giờ Tokyo" → Tokyo: ?

## Scene 23 — Đáp án giờ hai nơi

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Việt Nam là hai mươi hai giờ ngày một tháng sáu. Tokyo đã là không giờ ngày hai. Hai nơi đã ở hai ngày khác nhau, nên đừng tự cộng giờ bằng tay. Ngày cũng là một phần của phép đổi."
- slots: {"board.layout": "big", "board.title": "Đáp án giờ hai nơi", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "22h, 0h", "s": "Tokyo đã sang ngày 2", "at": "Việt Nam là", "c": "ok"}]}
- beats: "Việt Nam là" → 22h, 0h
- sound: sfx__ui__ding-success__v1 @ "Việt Nam là"

## Scene 24 — Đoán bằng nhau

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "start là chín giờ Việt Nam. Bạn đổi nó sang Tokyo bằng astimezone, được mười một giờ. Rồi so start với giá trị mới bằng dấu bằng bằng. Kết quả True hay False?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bằng nhau", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "start: 9:00 VN", "at": "chín giờ Việt Nam", "icon": "data", "c": 1}, {"t": "sang Tokyo: 11:00", "at": "được mười một giờ", "icon": "data", "c": 2}, {"t": "start == ... ?", "at": "True hay False", "icon": "question", "c": 6}]}
- beats: "chín giờ Việt Nam" → start: 9:00 VN; "được mười một giờ" → sang Tokyo: 11:00; "True hay False" → start == ... ?

## Scene 25 — Đáp án bằng nhau

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "True. Đổi múi giờ chỉ đổi cách đọc đồng hồ, không đổi thời điểm. Hai giá trị trông khác số nhưng chỉ cùng một khoảnh khắc, và Python so theo khoảnh khắc đó. Phép trừ hai giá trị này cũng ra không."
- slots: {"board.layout": "big", "board.title": "Đáp án bằng nhau", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "True", "s": "cùng một thời điểm", "at": "True", "c": "ok"}]}
- beats: "True" → True
- sound: sfx__ui__ding-success__v1 @ "True"

## Scene 26 — Lịch họp

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là meeting. Buổi họp chín giờ ngày hai tháng ba, ghi rõ tzinfo là Việt Nam, dài chín mươi phút. Cộng timedelta để ra giờ kết thúc, không tự cộng phút, vượt nửa đêm thì ngày tự tăng. Hai múi giờ được khai báo ở đầu file."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/meeting.py", "code.highlight": "1-11", "code.lang": "python", "code.output": "Việt Nam: 09:00 02/03/2026\nKết thúc: 10:30"}

## Scene 27 — Chạy lịch họp

- type: terminal
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy meeting. Đồng nghiệp ở Tokyo thấy mười một giờ. Bản lưu đổi sang UTC, là hai giờ sáng, có đuôi cộng không không nên ai đọc cũng biết. Dòng cuối xác nhận vẫn cùng một thời điểm. Chỉ giờ hiện ra là khác."
- slots: {"terminal.command": "python3 meeting.py", "terminal.stdout": "Việt Nam: 09:00 02/03/2026\nKết thúc: 10:30\nTokyo: 11:00\nLưu: 2026-03-02T02:00:00+00:00\nCùng thời điểm: True"}

## Scene 28 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một buổi họp, hai cái đồng hồ!"
- slots: {"react.pose": "point", "react.caption": "Một lúc, *hai* đồng hồ!"}

## Scene 29 — Đoán replace

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn start chín giờ Việt Nam. Có người không gọi astimezone mà gọi replace với tzinfo là Tokyo, rồi in giờ phút. Màn hình hiện mấy giờ, và đó có còn là buổi họp cũ không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán replace", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "start: 9:00 VN", "at": "start chín giờ", "icon": "data", "c": 1}, {"t": "replace(tzinfo=tokyo)", "at": "gọi replace", "icon": "pencil", "c": 6}, {"t": "Hiện mấy giờ?", "at": "Màn hình hiện mấy giờ", "icon": "question", "c": 6}]}
- beats: "start chín giờ" → start: 9:00 VN; "gọi replace" → replace(tzinfo=tokyo); "Màn hình hiện mấy giờ" → Hiện mấy giờ?

## Scene 30 — replace dán nhãn

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hiện chín giờ, và không còn là buổi họp cũ. replace chỉ dán nhãn Tokyo lên cùng con số, thành một thời điểm khác. Dòng astimezone ngay dưới mới ra mười một giờ. Không dòng nào báo lỗi. Vì vậy rất khó phát hiện."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/wrong_replace_zone.py", "code.highlight": "4-7", "code.lang": "python", "code.output": "09:00\n11:00"}

## Scene 31 — Lưu UTC

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Quy tắc dễ nhớ: lưu và tính bằng UTC, chỉ đổi sang giờ địa phương khi hiển thị cho người xem. Mọi máy ở mọi múi giờ hiểu cùng một thời điểm, và sắp xếp cũng dễ hơn hẳn. Người dùng nước nào thì thấy giờ nước đó."
- slots: {"board.layout": "flow", "board.title": "Lưu UTC", "board.kicker": "QUY TẮC", "board.items": [{"t": "lưu, tính: UTC", "at": "lưu và tính", "icon": "file", "c": 1}, {"t": "hiện: giờ nơi xem", "at": "giờ địa phương", "icon": "eye", "c": 2}, {"t": "sắp xếp dễ", "at": "sắp xếp cũng dễ", "icon": "check", "c": "ok"}]}
- beats: "lưu và tính" → lưu, tính: UTC; "giờ địa phương" → hiện: giờ nơi xem; "sắp xếp cũng dễ" → sắp xếp dễ

## Scene 32 — Windows cần tzdata

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một lưu ý cho máy Windows: hệ điều hành này không có sẵn dữ liệu múi giờ cho Python, nên ZoneInfo cần cài thêm package tzdata. Cách cài package là nội dung của bài tiếp theo. Linux và macOS thường đã có sẵn dữ liệu."
- slots: {"board.layout": "flow", "board.title": "Windows cần tzdata", "board.kicker": "LƯU Ý", "board.items": [{"t": "Windows", "at": "máy Windows", "icon": "warning", "c": "warn"}, {"t": "thiếu dữ liệu giờ", "at": "không có sẵn dữ liệu", "icon": "data"}, {"t": "cài tzdata", "at": "cài thêm package", "icon": "plug", "c": "ok"}]}
- beats: "máy Windows" → Windows; "không có sẵn dữ liệu" → thiếu dữ liệu giờ; "cài thêm package" → cài tzdata

## Scene 33 — Đoán hạn nộp

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bài hạn nộp. Ngày giao viết là hai mươi tám, không hai, hai nghìn hai mươi sáu. Hạn là bảy ngày sau. Vậy hạn rơi vào ngày nào? Nhớ tháng hai năm nay."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán hạn nộp", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "giao: 28/02/2026", "at": "Ngày giao viết là", "icon": "data", "c": 1}, {"t": "+ 7 ngày", "at": "bảy ngày sau", "icon": "gear"}, {"t": "Hạn ngày nào?", "at": "rơi vào ngày nào", "icon": "question", "c": 6}]}
- beats: "Ngày giao viết là" → giao: 28/02/2026; "bảy ngày sau" → + 7 ngày; "rơi vào ngày nào" → Hạn ngày nào?

## Scene 34 — Đáp án hạn nộp

- type: code
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ngày bảy tháng ba, vì tháng hai năm đó có hai mươi tám ngày. Code đọc chuỗi bằng strptime, cộng timedelta bảy ngày, rồi ghi ra bằng strftime cùng một mẫu. Bạn không phải tự nhớ lịch. Ở đây không cần múi giờ, vì cả hai mốc cùng một nơi."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/we_do_deadline.py", "code.highlight": "1-9", "code.lang": "python", "code.output": "Hạn nộp: 07/03/2026"}

## Scene 35 — Đoán trễ mấy ngày

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài được nộp ngày tám tháng ba, còn hạn là ngày bảy. Muốn in số ngày trễ, bạn lấy submitted trừ deadline. Kết quả phép trừ là kiểu gì, và lấy số ngày ra sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trễ mấy ngày", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "submitted - deadline", "at": "submitted trừ deadline", "icon": "gear", "c": 1}, {"t": "Kiểu gì?", "at": "là kiểu gì", "icon": "question", "c": 1}, {"t": "Lấy số ngày?", "at": "lấy số ngày", "icon": "question", "c": 2}]}
- beats: "submitted trừ deadline" → submitted - deadline; "là kiểu gì" → Kiểu gì?; "lấy số ngày" → Lấy số ngày?

## Scene 36 — Đáp án trễ

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là một timedelta, và thuộc tính days cho ra số ngày, ở đây là một. Phép so submitted lớn hơn deadline chạy được vì cả hai mốc đều không có múi giờ. Ta chỉ quan tâm tới ngày. Trễ bao nhiêu giờ cũng tính được từ khoảng đó."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/we_do_deadline.py", "code.highlight": "7,10-11", "code.lang": "python", "code.output": "Trễ 1 ngày"}

## Scene 37 — Đoán vì sao truyền now

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn viết hàm is expired nhận hạn dùng và thời điểm hiện tại, trả về hạn đã qua chưa. Sao không gọi datetime now ngay bên trong hàm cho gọn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao truyền now", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "is_expired(expires_at, now)", "at": "hàm is expired", "icon": "gear", "c": 1}, {"t": "datetime.now() bên trong?", "at": "Sao không gọi", "icon": "question", "c": 6}]}
- beats: "hàm is expired" → is_expired(expires_at, now); "Sao không gọi" → datetime.now() bên trong?

## Scene 38 — Đáp án truyền now

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Để kiểm thử được. Truyền now vào thì bạn chọn một giờ cố định, chạy lúc nào kết quả cũng như nhau. Gọi now bên trong thì hôm nay đúng, tháng sau cùng bài kiểm tra có thể sai. Kể cả đúng khoảnh khắc hết hạn cũng thử được."
- slots: {"board.layout": "big", "board.title": "Đáp án truyền now", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Test được", "s": "giờ cố định", "at": "Để kiểm thử", "c": "ok"}]}
- beats: "Để kiểm thử" → Test được
- sound: sfx__ui__ding-success__v1 @ "Để kiểm thử"

## Scene 39 — Tự làm đếm ngày

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. In số ngày từ mùng một tháng một tới ngày mười bảy tháng hai, năm hai nghìn hai mươi sáu. Viết code, rồi đoán con số trước khi bấm chạy."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm đếm ngày", "board.kicker": "TỰ LÀM", "board.items": [{"t": "1/1 → 17/2/2026", "at": "mùng một tháng một", "icon": "data", "c": 1}, {"t": "Mấy ngày?", "at": "đoán con số", "icon": "question", "c": 6}]}
- beats: "mùng một tháng một" → 1/1 → 17/2/2026; "đoán con số" → Mấy ngày?

## Scene 40 — Đáp án đếm ngày

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bốn mươi bảy. Trừ hai date được một timedelta, lấy thuộc tính days là xong. Tháng một có ba mươi mốt ngày, cộng mười sáu ngày nữa tính từ mùng một tháng hai tới ngày mười bảy. Không phải tự cộng số ngày của từng tháng."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/you_do_1_days_left.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "47"}

## Scene 41 — Tự làm đổi dạng

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài tiếp. Bạn có chuỗi mười bảy, gạch chéo không hai, gạch chéo hai nghìn hai mươi sáu, cần đổi thành dạng ISO chỉ có ngày. Cần những bước nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm đổi dạng", "board.kicker": "TỰ LÀM", "board.items": [{"t": "\"17/02/2026\"", "at": "chuỗi mười bảy", "icon": "file", "c": 1}, {"t": "→ ISO chỉ ngày", "at": "dạng ISO chỉ có ngày", "icon": "target"}, {"t": "Các bước?", "at": "Cần những bước nào", "icon": "question", "c": 6}]}
- beats: "chuỗi mười bảy" → "17/02/2026"; "dạng ISO chỉ có ngày" → → ISO chỉ ngày; "Cần những bước nào" → Các bước?

## Scene 42 — Đáp án đổi dạng

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba bước: strptime đọc theo mẫu ngày tháng năm, date bỏ phần giờ, rồi isoformat ghi ra. Kết quả là năm đứng trước, tháng, rồi ngày. Cả ba bước nối được trên một dòng. Chuỗi đầu vào sai mẫu thì strptime báo lỗi ngay."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/you_do_2_reformat.py", "code.highlight": "1,3", "code.lang": "python", "code.output": "2026-02-17"}

## Scene 43 — Tự làm chuyến bay

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài khó hơn. Máy bay rời Hà Nội hai mươi ba giờ ba mươi, ngày một tháng năm, bay năm tiếng tới Tokyo. Hạ cánh lúc mấy giờ, ngày nào, theo giờ Tokyo?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm chuyến bay", "board.kicker": "TỰ LÀM", "board.items": [{"t": "đi: 23:30 1/5, Hà Nội", "at": "rời Hà Nội", "icon": "data", "c": 1}, {"t": "bay 5 giờ", "at": "bay năm tiếng", "icon": "repeat"}, {"t": "Đến Tokyo: ?", "at": "Hạ cánh lúc", "icon": "question", "c": 6}]}
- beats: "rời Hà Nội" → đi: 23:30 1/5, Hà Nội; "bay năm tiếng" → bay 5 giờ; "Hạ cánh lúc" → Đến Tokyo: ?

## Scene 44 — Đáp án chuyến bay

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sáu giờ ba mươi sáng ngày hai tháng năm. Cộng năm tiếng theo giờ Việt Nam ra bốn giờ ba mươi, đổi sang Tokyo thêm hai tiếng nữa. astimezone lo cả việc sang ngày mới. Bay đêm nên đến nơi đã là hôm sau."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/you_do_3_flight.py", "code.highlight": "4-6", "code.lang": "python", "code.output": "06:30 02/05/2026"}

## Scene 45 — Tự làm xếp mốc

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Hai chuỗi ISO: chín giờ cộng bảy, và một giờ ba mươi cộng không. Nếu xếp theo thời điểm thật, mốc nào sớm hơn? Đừng so con số giờ."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm xếp mốc", "board.kicker": "TỰ LÀM", "board.items": [{"t": "09:00+07:00", "at": "chín giờ cộng bảy", "icon": "data", "c": 1}, {"t": "01:30+00:00", "at": "một giờ ba mươi cộng không", "icon": "data", "c": 2}, {"t": "Mốc nào sớm?", "at": "mốc nào sớm hơn", "icon": "question", "c": 6}]}
- beats: "chín giờ cộng bảy" → 09:00+07:00; "một giờ ba mươi cộng không" → 01:30+00:00; "mốc nào sớm hơn" → Mốc nào sớm?

## Scene 46 — Đáp án xếp mốc

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mốc một giờ ba mươi UTC sớm hơn, vì chín giờ Việt Nam là hai giờ UTC. sorted với key là fromisoformat đổi từng chuỗi thành datetime có múi giờ rồi mới so, nên đúng theo thời điểm. In ra vẫn là chuỗi gốc, không bị đổi."
- slots: {"code.file": "tracks/python/core/L1-junior/021-datetime-zoneinfo/code/you_do_4_sort.py", "code.highlight": "1,3-5", "code.lang": "python", "code.output": "2026-03-02T01:30:00+00:00"}

## Scene 47 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Trong mẫu, ký hiệu nào là phút? Đổi múi giờ thì gọi hàm nào? Và khi lưu thời điểm thì nên lưu theo giờ nào? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Phút là ký hiệu nào?", "at": "ký hiệu nào là phút", "icon": "question", "c": 1}, {"t": "Đổi múi giờ: hàm?", "at": "gọi hàm nào", "icon": "question", "c": 2}, {"t": "Lưu theo giờ nào?", "at": "theo giờ nào", "icon": "question", "c": 3}]}
- beats: "ký hiệu nào là phút" → Phút là ký hiệu nào?; "gọi hàm nào" → Đổi múi giờ: hàm?; "theo giờ nào" → Lưu theo giờ nào?

## Scene 48 — Tóm lại

- type: summary
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Mốc cộng timedelta ra mốc mới. strptime đọc, strftime ghi, M hoa là phút. Giờ naive và aware không so lẫn được. Đổi múi giờ bằng astimezone, lưu theo UTC. Và nhớ ghi múi giờ. Thiếu nó thì không biết giờ ở đâu."
- slots: {"summary.points": ["Mốc ± timedelta", "%m tháng, %M phút", "naive ≠ aware", "astimezone, lưu UTC"]}

## Scene 49 — Bài tiếp

- type: cta
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã tính được ngày giờ cho nhiều nước. Nhưng muốn dùng thư viện người khác viết, như tzdata, thì cài thế nào cho không đụng dự án khác? Bài tiếp theo: môi trường ảo venv và cài package bằng pip. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Môi trường ảo venv và cài package bằng pip"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "Ra ngày hai" |
| 11 | sfx__ui__ding-success__v1 | "Hiện chín" |
| 12 | sfx__ui__ding-success__v1 | "không ai nhầm" |
| 14 | sfx__ui__error-buzz__v1 | "Value Error" |
| 18 | sfx__ui__error-buzz__v1 | "Type Error" |
| 23 | sfx__ui__ding-success__v1 | "Việt Nam là" |
| 25 | sfx__ui__ding-success__v1 | "True" |
| 38 | sfx__ui__ding-success__v1 | "Để kiểm thử" |
