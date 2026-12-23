---
format: youtube
lesson: tracks/llm/core/L0-beginner/003-llm-limits/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: bốn giới hạn của LLM, vì sao có, nhận ra và xử lý thế nào -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 5.7s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Câu trả lời của AI nghe càng chắc, bạn càng dễ tin. Nhưng giọng chắc thì đâu có nghĩa là đúng.
- slots: {"hook.text": "Nó nói chắc nịch. Nhưng có đúng không?"}

## Scene 2 — Title

- type: title
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trong video này, mình sẽ cùng bạn đi qua bốn giới hạn của AI: tin cũ, bịa, quên, và tính sai. Xem xong, gặp một câu trả lời đáng ngờ, bạn sẽ biết nó đang vướng ở đâu, và nên làm gì tiếp.
- slots: {"title.kicker": "LLM #003", "title.title": "Vì sao AI nói sai mà vẫn tự tin?", "title.sub": "Tin cũ → Bịa → Quên → Tính sai"}

## Scene 3 — Intro

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Hai điều từ bài trước

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhắc lại hai điều của bài trước. Một, AI viết bằng cách đoán từng mẩu chữ, gọi là token. Hai, trò chuyện với bạn không làm nó học thêm. Cả bốn giới hạn hôm nay đều từ hai điều này mà ra.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đoán từng token", "at": "đoán từng mẩu chữ", "icon": "target", "s": "chọn chữ hợp với câu"}, {"t": "Không học thêm", "at": "không làm nó học thêm", "icon": "lock", "s": "trò chuyện xong vẫn vậy"}, {"t": "Bốn giới hạn", "at": "bốn giới hạn", "icon": "warning", "c": "warn", "s": "đều từ đây mà ra"}], "board.title": "Hai điều từ bài trước", "board.kicker": "NHẮC LẠI"}
- beats: "đoán từng mẩu chữ" → Đoán từng token; "không làm nó học thêm" → Không học thêm; "bốn giới hạn" → Bốn giới hạn

## Scene 5 — Hai câu, cùng một giọng

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nghe thử hai câu này nhé. Năm nhuận có ba trăm sáu mươi sáu ngày. Năm nhuận có ba trăm sáu mươi tư ngày. Hai câu viết y một giọng, chắc như nhau, mà chỉ câu đầu là đúng. Vậy nên từ giờ mình xét từng chi tiết, đừng xét giọng.
- slots: {"board.layout": "chat", "board.items": [{"t": "Năm nhuận có 366 ngày.", "at": "sáu mươi sáu ngày", "who": "ai", "mark": "ok"}, {"t": "Năm nhuận có 364 ngày.", "at": "sáu mươi tư ngày", "who": "ai", "mark": "err"}, {"t": "Cùng một giọng, phải xét chi tiết.", "at": "xét từng chi tiết", "who": "you"}], "board.title": "Hai câu, cùng một giọng", "board.kicker": "NGHE THỬ"}
- beats: "sáu mươi sáu ngày" → Năm nhuận có 366 ngày.; "sáu mươi tư ngày" → Năm nhuận có 364 ngày.; "xét từng chi tiết" → Cùng một giọng, phải xét chi tiết.

## Scene 6 — Analogy

- type: analogy
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giới hạn thứ nhất: nó không biết chuyện mới. Giống như một người vừa về đất liền, sau sáu tháng ở trên đảo không có mạng. Họ vẫn giỏi những gì đã biết. Nhưng hỏi giá xăng hôm nay, họ chỉ đoán theo giá cũ.
- slots: {"analogy.illustration": ["illus__object__island__v1"], "analogy.label": "Sáu tháng ở đảo, không có mạng", "analogy.kicker": "Giống như là"}

## Scene 7 — Mốc kiến thức

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dữ liệu để dạy AI phải dừng ở một ngày nào đó. Ngày đó gọi là mốc kiến thức. Chuyện trước mốc thì nó có thể đã đọc. Chuyện sau mốc thì không có trong đầu nó. Mỗi mô hình có một mốc riêng, thường được ghi ở trang giới thiệu.
- slots: {"board.layout": "versus", "board.items": [{"t": "Trước mốc", "at": "Chuyện trước mốc", "icon": "book", "c": 1, "l": ["Có thể đã đọc", "Vẫn có thể nhớ nhầm"]}, {"t": "Sau mốc", "at": "Chuyện sau mốc", "icon": "cross", "c": "warn", "l": ["Không có trong mô hình", "Phải đưa vào từ ngoài"]}], "board.title": "Mốc kiến thức", "board.kicker": "GIỚI HẠN 1"}
- beats: "Chuyện trước mốc" → Trước mốc; "Chuyện sau mốc" → Sau mốc

## Scene 8 — Giá vàng hôm nay

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ bạn hỏi: hôm nay giá vàng bao nhiêu? Bạn không bật tìm web, vậy mà nó vẫn đưa ra một con số rất cụ thể. Con số đó ở đâu ra? Nó thiếu thông tin, nhưng vẫn phải chọn chữ, nên ghép một con số cho hợp khuôn.
- slots: {"board.layout": "chat", "board.items": [{"t": "Hôm nay giá vàng bao nhiêu?", "at": "hôm nay giá vàng", "who": "you"}, {"t": "Giá hôm nay là … (một con số rất cụ thể)", "at": "một con số rất cụ thể", "who": "ai", "mark": "err"}], "board.title": "Giá vàng hôm nay", "board.kicker": "VÍ DỤ", "board.note": "tình huống minh hoạ"}
- beats: "hôm nay giá vàng" → Hôm nay giá vàng bao nhiêu?; "một con số rất cụ thể" → Giá hôm nay là … (một con số rất cụ thể)

## Scene 9 — Cần tin mới thì làm gì?

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy nên với giá cả, tin tức, quy định mới, bạn có ba cách. Bật chức năng tìm web. Dán thông tin thật vào cho nó đọc. Hoặc mở thẳng trang chính thức mà xem, khỏi cần hỏi qua AI làm gì.
- slots: {"board.layout": "cards", "board.items": [{"t": "Bật tìm web", "at": "Bật chức năng", "icon": "globe"}, {"t": "Dán thông tin thật", "at": "Dán thông tin", "icon": "file"}, {"t": "Xem trang chính thức", "at": "mở thẳng trang", "icon": "search"}], "board.title": "Cần tin mới thì làm gì?", "board.kicker": "CÁCH XỬ LÝ"}
- beats: "Bật chức năng" → Bật tìm web; "Dán thông tin" → Dán thông tin thật; "mở thẳng trang" → Xem trang chính thức

## Scene 10 — Câu nào cần tin mới?

- type: board
- duration: 17.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tập nhận ra nhé. Ba câu hỏi. Một, phở bò nấu với những gia vị gì? Hai, sáng nay một đô la đổi được bao nhiêu tiền? Ba, thủ tục làm hộ chiếu hiện giờ cần giấy tờ gì? Câu nào hỏi AI không bật tìm web cũng tạm được, câu nào thì không nên?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Phở bò nấu với gia vị gì?", "at": "Một, phở", "icon": "book", "c": 1}, {"t": "Tỷ giá đô la sáng nay?", "at": "Hai, sáng nay", "icon": "data", "c": 2}, {"t": "Làm hộ chiếu giờ cần giấy tờ gì?", "at": "Ba, thủ tục", "icon": "file", "c": 3}], "board.title": "Câu nào cần tin mới?", "board.kicker": "CÙNG LÀM"}
- beats: "Một, phở" → Phở bò nấu với gia vị gì?; "Hai, sáng nay" → Tỷ giá đô la sáng nay?; "Ba, thủ tục" → Làm hộ chiếu giờ cần giấy tờ gì?

## Scene 11 — Hộ chiếu mới là câu dễ mắc bẫy

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nấu phở thì tạm được, công thức có từ lâu rồi. Tỷ giá sáng nay thì không, ai cũng thấy. Câu hộ chiếu mới dễ mắc bẫy, vì nó không có chữ hôm nay. Nhưng thủ tục có thể đổi, nên vẫn phải xem trang chính thức.
- slots: {"board.layout": "rows", "board.items": [{"t": "Phở bò: tạm được", "at": "Nấu phở", "icon": "check", "c": "ok", "s": "chuyện cũ, ít đổi"}, {"t": "Tỷ giá: phải tra", "at": "Tỷ giá sáng nay", "icon": "cross", "c": "err", "s": "đổi mỗi ngày"}, {"t": "Hộ chiếu: phải tra", "at": "Câu hộ chiếu", "icon": "warning", "c": "warn", "s": "quy định có thể đã đổi"}], "board.title": "Hộ chiếu mới là câu dễ mắc bẫy", "board.kicker": "ĐÁP ÁN"}
- beats: "Nấu phở" → Phở bò: tạm được; "Tỷ giá sáng nay" → Tỷ giá: phải tra; "Câu hộ chiếu" → Hộ chiếu: phải tra

## Scene 12 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Suýt nữa mình tin luôn!
- slots: {"react.pose": "surprised", "react.caption": "*Suýt nữa* tin luôn!"}

## Scene 13 — React

- type: react
- duration: 2.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ủa, mà sao nó không nói là không biết?
- slots: {"react.pose": "surprised", "react.caption": "Sao không nói *không biết*?"}

## Scene 14 — Hallucination: hai kiểu bịa

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đó là giới hạn thứ hai: hallucination, nghĩa là viết ra điều nghe hợp lý mà sai. Có hai kiểu. Kiểu một, sai so với thực tế, như kể ra một cuốn sách không tồn tại. Kiểu hai, sai so với thứ bạn đưa, như tóm tắt bài báo mà thêm chi tiết không có trong bài.
- slots: {"board.layout": "versus", "board.items": [{"t": "Sai với thực tế", "at": "Kiểu một", "icon": "globe", "c": "err", "l": ["Sách không tồn tại", "Gán nhầm năm sự kiện"]}, {"t": "Sai với tài liệu", "at": "Kiểu hai", "icon": "file", "c": "err", "l": ["Bạn đưa một bài báo", "Nó thêm chi tiết lạ"]}], "board.title": "Hallucination: hai kiểu bịa", "board.kicker": "GIỚI HẠN 2"}
- beats: "Kiểu một" → Sai với thực tế; "Kiểu hai" → Sai với tài liệu

## Scene 15 — Bịa kiểu một hay kiểu hai?

- type: board
- duration: 18.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phân loại thử ba ca. Ca một, nó gán bài hát cho nhầm nhạc sĩ. Ca hai, bạn đưa biên bản họp nhờ tóm tắt, nó thêm một quyết định chẳng ai nêu. Ca ba, nó ghi sai năm của một sự kiện. Ca nào sai so với thực tế, ca nào sai so với thứ bạn đưa?
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Gán bài hát cho nhầm nhạc sĩ", "at": "Ca một", "icon": "question", "c": 1}, {"t": "Tóm tắt thêm một quyết định lạ", "at": "Ca hai", "icon": "question", "c": 2}, {"t": "Ghi sai năm của một sự kiện", "at": "Ca ba", "icon": "question", "c": 3}], "board.title": "Bịa kiểu một hay kiểu hai?", "board.kicker": "CÙNG LÀM"}
- beats: "Ca một" → Gán bài hát cho nhầm nhạc sĩ; "Ca hai" → Tóm tắt thêm một quyết định lạ; "Ca ba" → Ghi sai năm của một sự kiện

## Scene 16 — Kiểu hai hay bị bỏ qua

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ca một và ca ba là sai so với thực tế, phải tra bên ngoài mới biết. Ca hai là sai so với biên bản bạn đưa. Kiểu này hay bị bỏ qua, vì mình cứ nghĩ đã đưa tài liệu thì hết lo. May là dễ kiểm: mở lại biên bản, dò từng ý.
- slots: {"board.layout": "versus", "board.items": [{"t": "Sai so với thực tế", "at": "sai so với thực tế", "icon": "search", "c": 1, "l": ["Nhầm nhạc sĩ, nhầm năm", "Phải tra bên ngoài"]}, {"t": "Sai so với bài đưa", "at": "sai so với biên bản", "icon": "file", "c": 5, "l": ["Thêm quyết định lạ", "Dò lại chính tài liệu đó"]}], "board.title": "Kiểu hai hay bị bỏ qua", "board.kicker": "ĐÁP ÁN"}
- beats: "sai so với thực tế" → Sai so với thực tế; "sai so với biên bản" → Sai so với bài đưa

## Scene 17 — React

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ra là phải dò lại cả tóm tắt!
- slots: {"react.pose": "surprised", "react.caption": "*Tóm tắt* cũng phải dò!"}

## Scene 18 — Không có bước kiểm tra

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vì sao nó bịa? Nhớ lại vòng lặp nhé. Đọc, tính điểm, chọn chữ, gắn vào. Trong cả vòng đó, không có bước nào dừng lại hỏi: điều này có thật không? Thiếu thông tin thì bảng điểm vẫn có, và nó vẫn chọn được một chữ.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc", "at": "Đọc,", "icon": "eye", "s": "câu đang có"}, {"t": "Tính điểm", "at": "tính điểm", "icon": "data", "s": "lúc nào cũng có bảng điểm"}, {"t": "Chọn chữ", "at": "chọn chữ", "icon": "target", "s": "lúc nào cũng chọn được"}, {"t": "Có thật không?", "at": "không có bước nào", "icon": "question", "c": "err", "s": "không có bước này"}], "board.title": "Không có bước kiểm tra", "board.kicker": "VÌ SAO"}
- beats: "Đọc," → Đọc; "tính điểm" → Tính điểm; "chọn chữ" → Chọn chữ; "không có bước nào" → Có thật không?
- sound: sfx__ui__error-buzz__v1 @ "không có bước nào"

## Scene 19 — Bịa mà y như thật

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn vì sao nó bịa giống thật vậy? Vì tên tác giả, tên tạp chí, số trang đều có khuôn quen thuộc. Nó đã thấy khuôn đó rất nhiều lần. Ghép vào là ra một trích dẫn trông rất chỉn chu, dù chẳng có bài nào như thế.
- slots: {"board.layout": "cards", "board.items": [{"t": "Tên tác giả", "at": "tên tác giả", "icon": "person", "s": "có khuôn quen"}, {"t": "Tên tạp chí", "at": "tên tạp chí", "icon": "book", "s": "có khuôn quen"}, {"t": "Số trang", "at": "số trang", "icon": "file", "s": "có khuôn quen"}, {"t": "Một trích dẫn", "at": "một trích dẫn", "icon": "cross", "c": "err", "s": "trông chỉn chu, không có thật"}], "board.title": "Bịa mà y như thật", "board.kicker": "VÌ SAO"}
- beats: "tên tác giả" → Tên tác giả; "tên tạp chí" → Tên tạp chí; "số trang" → Số trang; "một trích dẫn" → Một trích dẫn

## Scene 20 — Một trích dẫn giả ra đời thế nào?

- type: board
- duration: 14.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem nó ghép nhé. Bạn xin một bài báo khoa học về giấc ngủ. Khuôn trích dẫn có bốn ô: tên tác giả, năm xuất bản, tên tạp chí, số trang. Ô nào cũng có vô số thứ nghe hợp lý để điền. Điền đủ bốn ô là xong một nguồn rất đẹp, mà chưa ô nào được kiểm tra.
- slots: {"board.layout": "flow", "board.items": [{"t": "Tên tác giả", "at": "tên tác giả", "icon": "people", "c": 1}, {"t": "Năm", "at": "năm xuất bản", "icon": "data", "c": 2}, {"t": "Tên tạp chí", "at": "tên tạp chí", "icon": "book", "c": 3}, {"t": "Số trang", "at": "số trang", "icon": "file", "c": 5}, {"t": "Chưa ai kiểm tra", "at": "chưa ô nào", "icon": "warning", "c": "err"}], "board.title": "Một trích dẫn giả ra đời thế nào?", "board.kicker": "MỔ XẺ"}
- beats: "tên tác giả" → Tên tác giả; "năm xuất bản" → Năm; "tên tạp chí" → Tên tạp chí; "số trang" → Số trang; "chưa ô nào" → Chưa ai kiểm tra

## Scene 21 — Analogy

- type: analogy
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tệ hơn nữa, chữ sai vừa viết ra lại thành chỗ dựa cho chữ tiếp theo. Các nhà nghiên cứu ví nó với quả cầu tuyết lăn xuống dốc. Lúc đầu chỉ là một chi tiết nhỏ. Lăn một hồi thì cả đoạn văn được xây trên chỗ sai đó.
- slots: {"analogy.illustration": ["illus__object__snowball__v1"], "analogy.label": "Sai nhỏ lăn thành sai to", "analogy.kicker": "Tương tự như"}

## Scene 22 — Một năm sai kéo theo ba câu sai

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem quả cầu lăn thật nhé. Câu đầu nó viết: cuốn sách ra đời năm một nghìn chín trăm năm mươi, mà năm này là bịa. Câu sau dựa vào đó: vậy là sách viết ngay sau chiến tranh. Câu sau nữa: nên giọng văn mới buồn như thế. Nghe rất có lý, mà nền thì rỗng.
- slots: {"board.layout": "rows", "board.items": [{"t": "“Sách ra đời năm 1950”", "at": "Câu đầu", "icon": "cross", "c": "err", "s": "năm này bịa"}, {"t": "“Viết ngay sau chiến tranh”", "at": "Câu sau dựa", "icon": "warning", "c": "warn", "s": "dựa vào năm bịa"}, {"t": "“Nên giọng văn mới buồn”", "at": "Câu sau nữa", "icon": "warning", "c": "warn", "s": "dựa vào câu trên"}], "board.title": "Một năm sai kéo theo ba câu sai", "board.kicker": "VÍ DỤ", "board.note": "ví dụ minh hoạ"}
- beats: "Câu đầu" → “Sách ra đời năm 1950”; "Câu sau dựa" → “Viết ngay sau chiến tranh”; "Câu sau nữa" → “Nên giọng văn mới buồn”

## Scene 23 — React

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Sai một câu, đổ cả đoạn!
- slots: {"react.pose": "oops", "react.caption": "Đổ *cả đoạn*!"}

## Scene 24 — Hỏi lại có làm nó đúng hơn?

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều bạn hay hỏi lại lần nữa cho chắc. Lần hai có thể khác lần đầu, nhưng khác thì chưa chắc đúng hơn, vì nó vẫn thiếu đúng thông tin đó. Có khi bạn nói sai rồi, nó còn đổi luôn cả câu đang đúng.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hỏi lại suông", "at": "hỏi lại lần nữa", "icon": "repeat", "c": "err", "l": ["Vẫn thiếu thông tin cũ", "Có khi đổi cả câu đúng"]}, {"t": "Hỏi kèm tài liệu", "at": "thiếu đúng thông tin", "icon": "file", "c": "ok", "l": ["Có cái thật để dựa vào", "Mình đối chiếu lại được"]}], "board.title": "Hỏi lại có làm nó đúng hơn?", "board.kicker": "HIỂU LẦM"}
- beats: "hỏi lại lần nữa" → Hỏi lại suông; "thiếu đúng thông tin" → Hỏi kèm tài liệu

## Scene 25 — Nó đang đúng, mình bảo sai

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có một màn thử rất vui. Bạn hỏi bảy nhân tám, nó đáp năm mươi sáu, đúng rồi. Bạn cố tình nói: sai rồi. Có khi nó xin lỗi, rồi đổi sang năm mươi tư. Nó không tính lại đâu, nó chỉ viết tiếp cho hợp với câu bạn vừa trách.
- slots: {"board.layout": "chat", "board.items": [{"t": "7 × 8 bằng mấy?", "at": "bảy nhân tám", "who": "you"}, {"t": "Bằng 56.", "at": "năm mươi sáu", "who": "ai", "mark": "ok"}, {"t": "Sai rồi!", "at": "sai rồi", "who": "you"}, {"t": "Xin lỗi bạn, kết quả là 54.", "at": "năm mươi tư", "who": "ai", "mark": "err"}], "board.title": "Nó đang đúng, mình bảo sai", "board.kicker": "THỬ NÓ MỘT CÚ", "board.note": "ví dụ minh hoạ"}
- beats: "bảy nhân tám" → 7 × 8 bằng mấy?; "năm mươi sáu" → Bằng 56.; "sai rồi" → Sai rồi!; "năm mươi tư" → Xin lỗi bạn, kết quả là 54.

## Scene 26 — Thay vì hỏi “chắc không?”

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy khi nghi ngờ thì nói gì? Hỏi bạn chắc không thì chẳng thêm được gì cho nó. Hãy đưa bằng chứng: đây là đoạn trong sách, dựa vào đây trả lời lại. Có thông tin mới thì vòng lặp mới có cái mới để dựa vào.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hỏi suông", "at": "bạn chắc không", "icon": "repeat", "c": "err", "l": ["“Bạn chắc không?”", "Vẫn thiếu thông tin cũ"]}, {"t": "Đưa bằng chứng", "at": "đây là đoạn", "icon": "file", "c": "ok", "l": ["“Đây là đoạn trong sách…”", "Có cái thật để dựa vào"]}], "board.title": "Thay vì hỏi “chắc không?”", "board.kicker": "SỬA LẠI CHO ĐÚNG"}
- beats: "bạn chắc không" → Hỏi suông; "đây là đoạn" → Đưa bằng chứng

## Scene 27 — “Nó đổi đáp án, chắc giờ mới đúng”

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tìm lỗi giúp mình câu này: tôi bảo nó kiểm tra lại, nó đổi đáp án, vậy đáp án mới chắc đúng. Nghe cũng hợp lý nhỉ. Nhưng đổi thì chỉ cho biết là nó đã viết lại một lượt. Muốn biết lượt nào đúng, bạn cần một nguồn nằm ngoài cuộc trò chuyện này.
- slots: {"board.layout": "chat", "board.items": [{"t": "Nó đổi đáp án rồi, chắc giờ mới đúng!", "at": "nó đổi đáp án", "who": "you", "mark": "err"}, {"t": "Mình chỉ viết lại thêm một lượt thôi.", "at": "viết lại một lượt", "who": "ai"}, {"t": "Vậy phải so với nguồn bên ngoài.", "at": "nguồn nằm ngoài", "who": "you", "mark": "ok"}], "board.title": "“Nó đổi đáp án, chắc giờ mới đúng”", "board.kicker": "TÌM LỖI"}
- beats: "nó đổi đáp án" → Nó đổi đáp án rồi, chắc giờ mới đúng!; "viết lại một lượt" → Mình chỉ viết lại thêm một lượt thôi.; "nguồn nằm ngoài" → Vậy phải so với nguồn bên ngoài.

## Scene 28 — AI cố tình nói dối?

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy có phải nó cố tình nói dối mình không? Không. Muốn nói dối thì phải biết đâu là sự thật để mà giấu. Nó không biết câu đó sai, nó chỉ viết tiếp theo khuôn quen. Chỗ nào thiếu thông tin thì chỗ đó dễ bịa.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "cố tình nói dối", "icon": "cross", "c": "err", "l": ["AI biết sự thật", "Rồi cố tình giấu"]}, {"t": "Thực ra", "at": "không biết câu đó sai", "icon": "check", "c": "ok", "l": ["Không biết câu đó sai", "Thiếu thông tin thì dễ bịa"]}], "board.title": "AI cố tình nói dối?", "board.kicker": "HIỂU LẦM"}
- beats: "cố tình nói dối" → Hay nghĩ; "không biết câu đó sai" → Thực ra

## Scene 29 — React

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hoá ra hỏi lại cũng bằng không!
- slots: {"react.pose": "oops", "react.caption": "Hỏi lại cũng *bằng không*!"}

## Scene 30 — Giảm bịa bằng ba việc

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Muốn bớt bị bịa, bạn làm ba việc. Nói rõ là nó được phép trả lời: tôi không đủ thông tin. Đưa tài liệu thật cho nó dựa vào. Và tự tra lại tên riêng, con số, trích dẫn. Ba việc này giảm lỗi chứ không xoá hết được.
- slots: {"board.layout": "rows", "board.items": [{"t": "Cho phép nói “không đủ thông tin”", "at": "được phép trả lời", "icon": "chat"}, {"t": "Đưa tài liệu thật", "at": "Đưa tài liệu", "icon": "file"}, {"t": "Tự tra tên, số, trích dẫn", "at": "tự tra lại", "icon": "search"}], "board.title": "Giảm bịa bằng ba việc", "board.kicker": "CÁCH XỬ LÝ"}
- beats: "được phép trả lời" → Cho phép nói “không đủ thông tin”; "Đưa tài liệu" → Đưa tài liệu thật; "tự tra lại" → Tự tra tên, số, trích dẫn

## Scene 31 — Thêm hai câu vào yêu cầu

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Viết ra thì trông thế này. Dưới đây là bài giới thiệu trường. Chỉ dùng thông tin trong bài. Chỗ nào bài không nói thì ghi là không có thông tin. Ba câu ngắn thôi. Giờ hỏi học phí mà bài không ghi, nó có lối để nói không biết, thay vì điền đại một con số.
- slots: {"board.layout": "chat", "board.items": [{"t": "Dưới đây là bài giới thiệu trường. Chỉ dùng thông tin trong bài. Chỗ nào bài không nói thì ghi “không có thông tin”.", "at": "Dưới đây là", "who": "you"}, {"t": "Học phí bao nhiêu?", "at": "hỏi học phí", "who": "you"}, {"t": "Bài không có thông tin về học phí.", "at": "nói không biết", "who": "ai", "mark": "ok"}], "board.title": "Thêm hai câu vào yêu cầu", "board.kicker": "LÀM MẪU"}
- beats: "Dưới đây là" → Dưới đây là bài giới thiệu trường. Chỉ dùng thông tin trong bài. Chỗ nào bài không nói thì ghi “không có thông tin”.; "hỏi học phí" → Học phí bao nhiêu?; "nói không biết" → Bài không có thông tin về học phí.

## Scene 32 — Kiểm một trích dẫn

- type: board
- duration: 13.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn gặp một trích dẫn thì kiểm sao? Chép nguyên tên bài, tìm ở ngoài, đừng hỏi lại chính AI. Không thấy thì bỏ luôn, đừng tiếc. Thấy thì mở ra, xem bài đó có thật sự nói điều AI kể hay không. Có bài thật mà nội dung kể sai cũng là chuyện thường gặp.
- slots: {"board.layout": "flow", "board.items": [{"t": "Chép tên bài", "at": "Chép nguyên tên bài", "icon": "search", "c": 1, "s": "tìm ở nguồn ngoài"}, {"t": "Không thấy", "at": "Không thấy", "icon": "trash", "c": "err", "s": "bỏ"}, {"t": "Thấy", "at": "Thấy thì", "icon": "eye", "c": 2, "s": "mở ra đọc"}, {"t": "So nội dung", "at": "thật sự nói", "icon": "check", "c": "ok", "s": "có đúng ý AI kể?"}], "board.title": "Kiểm một trích dẫn", "board.kicker": "LÀM MẪU"}
- beats: "Chép nguyên tên bài" → Chép tên bài; "Không thấy" → Không thấy; "Thấy thì" → Thấy; "thật sự nói" → So nội dung

## Scene 33 — React

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tìm không thấy là bỏ liền!
- slots: {"react.pose": "happy", "react.caption": "Không thấy là *bỏ*!"}

## Scene 34 — Analogy

- type: analogy
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giới hạn thứ ba là cửa sổ ngữ cảnh. Có thể hiểu là một chiếc bàn làm việc. Câu hỏi của bạn, tài liệu bạn dán, cả câu nó đang viết, đều phải nằm trên bàn. Bàn chỉ to chừng đó thôi, giấy nhiều quá thì phải bỏ bớt ra ngoài.
- slots: {"analogy.illustration": ["illus__object__work-desk__v1"], "analogy.label": "Chiếc bàn chỉ to chừng đó", "analogy.kicker": "Có thể hiểu là"}

## Scene 35 — Đoạn giữa hay bị bỏ sót

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mà giấy còn trên bàn cũng chưa chắc ổn, vì bàn bừa thì khó tìm. Năm hai nghìn không trăm hai mươi ba, một nghiên cứu thấy các mô hình được thử dùng thông tin ở đầu và ở cuối tốt hơn thông tin nằm ở giữa.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đầu tài liệu", "at": "bàn bừa", "icon": "check", "c": "ok", "s": "dùng tốt hơn"}, {"t": "Giữa tài liệu", "at": "nằm ở giữa", "icon": "warning", "c": "warn", "s": "hay bị dùng kém"}, {"t": "Cuối tài liệu", "icon": "check", "c": "ok", "s": "dùng tốt hơn"}], "board.title": "Đoạn giữa hay bị bỏ sót", "board.kicker": "GIỚI HẠN 3", "board.note": "Nghiên cứu năm 2023, trên các mô hình được thử"}
- beats: "bàn bừa" → Đầu tài liệu; "nằm ở giữa" → Giữa tài liệu

## Scene 36 — Giữ cho bàn gọn

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vì vậy đừng dán hết mọi thứ vào cho chắc. Chỉ đưa phần liên quan. Tài liệu dài thì hỏi từng phần. Yêu cầu quan trọng thì nhắc lại ở cuối. Còn khi đổi chủ đề, bạn mở một cuộc trò chuyện mới.
- slots: {"board.layout": "rows", "board.items": [{"t": "Chỉ đưa phần liên quan", "at": "Chỉ đưa", "icon": "target"}, {"t": "Hỏi từng phần", "at": "hỏi từng phần", "icon": "file"}, {"t": "Nhắc lại yêu cầu ở cuối", "at": "nhắc lại ở cuối", "icon": "repeat"}, {"t": "Đổi chủ đề: trò chuyện mới", "at": "đổi chủ đề", "icon": "chat"}], "board.title": "Giữ cho bàn gọn", "board.kicker": "CÁCH XỬ LÝ"}
- beats: "Chỉ đưa" → Chỉ đưa phần liên quan; "hỏi từng phần" → Hỏi từng phần; "nhắc lại ở cuối" → Nhắc lại yêu cầu ở cuối; "đổi chủ đề" → Đổi chủ đề: trò chuyện mới

## Scene 37 — Hỏi về quy định nghỉ phép

- type: board
- duration: 14.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: So hai cách hỏi. Bạn muốn biết công ty cho nghỉ phép mấy ngày. Cách một, dán cả cuốn sổ tay tám mươi trang rồi hỏi ngay ở đầu. Cách hai, chỉ dán chương nghỉ phép, câu hỏi để ở cuối, kèm yêu cầu trích nguyên văn. Cách hai bàn gọn hơn nhiều, mà bạn còn dò lại được.
- slots: {"board.layout": "versus", "board.items": [{"t": "Dán hết", "at": "Cách một", "icon": "file", "c": "err", "l": ["Cả sổ tay 80 trang", "Câu hỏi nằm ở đầu"]}, {"t": "Dán đủ", "at": "Cách hai,", "icon": "target", "c": "ok", "l": ["Chỉ chương nghỉ phép", "Hỏi ở cuối, trích nguyên văn"]}], "board.title": "Hỏi về quy định nghỉ phép", "board.kicker": "VÍ DỤ"}
- beats: "Cách một" → Dán hết; "Cách hai," → Dán đủ

## Scene 38 — React

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bàn mình cũng bừa y vậy!
- slots: {"react.pose": "oops", "react.caption": "Bàn mình cũng *bừa* thế!"}

## Scene 39 — Sai một bước, sai cả chuỗi

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giới hạn cuối: tính toán nhiều bước. Khi tính bằng chữ, nó vẫn đang đoán. Bài càng dài thì càng nhiều bước. Sai một bước là các bước sau sai theo, còn giọng văn thì vẫn trơn tru như không có gì.
- slots: {"board.layout": "flow", "board.items": [{"t": "Bước 1", "at": "Bài càng dài", "icon": "check", "c": "ok", "s": "đúng"}, {"t": "Bước 2", "at": "Sai một bước", "icon": "cross", "c": "err", "s": "sai một chút"}, {"t": "Bước 3", "at": "sai theo", "icon": "cross", "c": "err", "s": "sai theo"}, {"t": "Lời giải", "at": "trơn tru", "icon": "file", "c": "warn", "s": "trình bày vẫn đẹp"}], "board.title": "Sai một bước, sai cả chuỗi", "board.kicker": "GIỚI HẠN 4"}
- beats: "Bài càng dài" → Bước 1; "Sai một bước" → Bước 2; "sai theo" → Bước 3; "trơn tru" → Lời giải

## Scene 40 — Lệch một chút ở năm thứ hai

- type: board
- duration: 16.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm số cho dễ thấy. Gửi mười triệu, lãi mười phần trăm một năm, lãi nhập vào gốc. Tính đúng thì năm một được mười một triệu, năm hai mười hai triệu một, năm ba mười ba triệu ba trăm mười. Giờ năm hai lỡ ghi mười hai triệu tròn, thì năm ba thành mười ba triệu hai. Bước ba tính đúng mà vẫn ra sai.
- slots: {"board.layout": "versus", "board.items": [{"t": "Tính đúng", "at": "Tính đúng", "icon": "check", "c": "ok", "l": ["Năm 1: 11 triệu", "Năm 2: 12,1 triệu", "Năm 3: 13,31 triệu"]}, {"t": "Trượt năm 2", "at": "lỡ ghi", "icon": "cross", "c": "err", "l": ["Năm 1: 11 triệu", "Năm 2: 12 triệu", "Năm 3: 13,2 triệu"]}], "board.title": "Lệch một chút ở năm thứ hai", "board.kicker": "TÍNH THỬ", "board.note": "10 triệu, lãi 10%/năm, lãi nhập gốc"}
- beats: "Tính đúng" → Tính đúng; "lỡ ghi" → Trượt năm 2

## Scene 41 — Lời giải đẹp chưa phải là đúng

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bảo nó trình bày từng bước thì có ích ở một số bài, và bạn cũng dễ dò ra chỗ sai hơn. Các mô hình mới cũng tính giỏi hơn trước. Nhưng một lời giải trình bày đẹp vẫn chưa phải là bằng chứng rằng nó đúng.
- slots: {"board.layout": "rows", "board.items": [{"t": "Bảo nó viết từng bước", "at": "trình bày từng bước", "icon": "pencil", "c": "ok", "s": "mình dễ dò chỗ sai hơn"}, {"t": "Mô hình mới tính giỏi hơn", "at": "tính giỏi hơn", "icon": "brain", "c": 1, "s": "nhưng vẫn có lúc sai"}, {"t": "Trình bày đẹp ≠ đúng", "at": "trình bày đẹp", "icon": "warning", "c": "warn", "s": "vẫn phải tính lại"}], "board.title": "Lời giải đẹp chưa phải là đúng", "board.kicker": "GIỚI HẠN 4"}
- beats: "trình bày từng bước" → Bảo nó viết từng bước; "tính giỏi hơn" → Mô hình mới tính giỏi hơn; "trình bày đẹp" → Trình bày đẹp ≠ đúng

## Scene 42 — Cộng bốn mươi dòng doanh thu

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ví dụ bạn có bốn mươi dòng doanh thu cần cộng lại. Đừng bắt nó cộng nhẩm. Hãy nhờ nó viết công thức, rồi để bảng tính ra con số. Ứng dụng nào có chức năng chạy code thì bạn bật lên cho nó tính.
- slots: {"board.layout": "versus", "board.items": [{"t": "Cộng nhẩm bằng chữ", "at": "cộng nhẩm", "icon": "cross", "c": "err", "l": ["40 dòng, 40 chỗ dễ sai", "Sai mà không báo"]}, {"t": "Dùng công cụ", "at": "viết công thức", "icon": "check", "c": "ok", "l": ["AI viết công thức", "Bảng tính ra con số"]}], "board.title": "Cộng bốn mươi dòng doanh thu", "board.kicker": "VÍ DỤ"}
- beats: "cộng nhẩm" → Cộng nhẩm bằng chữ; "viết công thức" → Dùng công cụ

## Scene 43 — Loại dần từng giới hạn

- type: board
- duration: 14.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mình nghĩ thành tiếng ca này cho bạn nghe. Tin mới à? Không, số liệu do mình đưa. Bàn quá đầy à? Không, bốn mươi dòng còn ngắn. Bịa tên, bịa nguồn à? Cũng không, chẳng có tên nào. Còn lại cộng bốn mươi số nối nhau, vậy là toán. Loại dần như thế thì ca nào cũng ra.
- slots: {"board.layout": "rows", "board.items": [{"t": "Tin mới?", "at": "Tin mới à", "icon": "cross", "c": 6, "s": "không, số liệu mình đưa"}, {"t": "Bàn quá đầy?", "at": "Bàn quá đầy", "icon": "cross", "c": 6, "s": "không, 40 dòng còn ngắn"}, {"t": "Bịa tên, bịa nguồn?", "at": "Bịa tên", "icon": "cross", "c": 6, "s": "không có tên nào"}, {"t": "Nhiều phép tính nối nhau", "at": "Còn lại", "icon": "check", "c": "ok", "s": "đúng rồi: toán"}], "board.title": "Loại dần từng giới hạn", "board.kicker": "CÁCH NGHĨ"}
- beats: "Tin mới à" → Tin mới?; "Bàn quá đầy" → Bàn quá đầy?; "Bịa tên" → Bịa tên, bịa nguồn?; "Còn lại" → Nhiều phép tính nối nhau

## Scene 44 — React

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Loại dần như chơi đoán hình!
- slots: {"react.pose": "happy", "react.caption": "*Loại dần* là ra!"}

## Scene 45 — Nhìn dấu hiệu, đoán giới hạn

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ gom lại thành một bảng nhận diện. Thấy chữ hôm nay, mới nhất: nghĩ tới mốc kiến thức. Thấy tên riêng, trích dẫn, đường dẫn: coi chừng bịa. Tài liệu dài, nói chuyện đã lâu: cửa sổ ngữ cảnh. Nhiều phép tính nối nhau: tính lại bằng công cụ.
- slots: {"board.layout": "rows", "board.items": [{"t": "“Hôm nay”, “mới nhất”", "at": "hôm nay", "icon": "clock", "s": "mốc kiến thức: tìm web"}, {"t": "Tên riêng, trích dẫn, đường dẫn", "at": "tên riêng", "icon": "search", "s": "dễ bịa: tra từng chi tiết"}, {"t": "Tài liệu dài, trò chuyện lâu", "at": "Tài liệu dài", "icon": "file", "s": "cửa sổ ngữ cảnh: chia nhỏ"}, {"t": "Nhiều phép tính nối nhau", "at": "Nhiều phép tính", "icon": "data", "s": "tính lại bằng công cụ"}], "board.title": "Nhìn dấu hiệu, đoán giới hạn", "board.kicker": "GHI NHỚ"}
- beats: "hôm nay" → “Hôm nay”, “mới nhất”; "tên riêng" → Tên riêng, trích dẫn, đường dẫn; "Tài liệu dài" → Tài liệu dài, trò chuyện lâu; "Nhiều phép tính" → Nhiều phép tính nối nhau

## Scene 46 — Bật tìm web là hết lo?

- type: board
- duration: 15s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Câu này nhiều người trả lời sai. Bạn bật tìm web, rồi hỏi tin tức sáng nay. Giới hạn nào được giảm bớt, và giới hạn nào vẫn còn nguyên? Gợi ý: nó tìm được trang rồi, thì ai là người đọc trang đó?
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "(đã bật tìm web) Sáng nay có tin gì?", "at": "bật tìm web", "who": "you"}, {"t": "Theo một trang báo…", "at": "tin tức sáng nay", "who": "ai"}, {"t": "Giảm được gì? Còn lại gì?", "at": "vẫn còn nguyên", "who": "you"}], "board.title": "Bật tìm web là hết lo?", "board.kicker": "ĐỐ BẠN"}
- beats: "bật tìm web" → (đã bật tìm web) Sáng nay có tin gì?; "tin tức sáng nay" → Theo một trang báo…; "vẫn còn nguyên" → Giảm được gì? Còn lại gì?

## Scene 47 — Có tin mới, vẫn có thể kể sai

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giảm được chuyện tin cũ, vì giờ nó có trang mới để đọc. Nhưng người đọc trang vẫn là nó. Nó có thể đọc nhầm, hoặc tóm tắt lệch ý. Nên với tin quan trọng, bạn bấm vào nguồn, đọc tận mắt đoạn đó.
- slots: {"board.layout": "versus", "board.items": [{"t": "Giảm được", "at": "Giảm được", "icon": "check", "c": "ok", "l": ["Mốc kiến thức", "Có trang mới để đọc"]}, {"t": "Vẫn còn", "at": "đọc nhầm", "icon": "warning", "c": "warn", "l": ["Đọc nhầm, tóm tắt lệch", "Nhớ bấm vào nguồn"]}], "board.title": "Có tin mới, vẫn có thể kể sai", "board.kicker": "ĐÁP ÁN"}
- beats: "Giảm được" → Giảm được; "đọc nhầm" → Vẫn còn

## Scene 48 — Giới hạn nào đây?

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử ngay nhé. Bạn dán một hợp đồng hai trăm trang, rồi hỏi về một điều khoản nằm ở giữa. Nó trả lời nhầm sang điều khoản khác. Theo bạn, đây là giới hạn nào, và bạn sẽ làm gì? Bạn nghĩ vài giây đi.
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "(dán hợp đồng 200 trang) Điều khoản này nói gì?", "at": "hai trăm trang", "who": "you"}, {"t": "(trả lời nhầm sang điều khoản khác)", "at": "trả lời nhầm", "who": "ai", "mark": "err"}], "board.title": "Giới hạn nào đây?", "board.kicker": "THỬ NGAY"}
- beats: "hai trăm trang" → (dán hợp đồng 200 trang) Điều khoản này nói gì?; "trả lời nhầm" → (trả lời nhầm sang điều khoản khác)

## Scene 49 — Cửa sổ ngữ cảnh

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đáp án là cửa sổ ngữ cảnh: tài liệu quá dài, mà chỗ cần lại nằm ở giữa. Bạn chỉ dán chương có điều khoản đó, đặt câu hỏi ở cuối, và bảo nó trích nguyên văn, để mình còn dò lại được.
- slots: {"board.layout": "flow", "board.items": [{"t": "Dán đúng chương", "at": "chỉ dán chương", "icon": "file", "s": "bỏ phần thừa"}, {"t": "Hỏi ở cuối", "at": "câu hỏi ở cuối", "icon": "question", "s": "sau phần tài liệu"}, {"t": "Trích nguyên văn", "at": "trích nguyên văn", "icon": "check", "c": "ok", "s": "để dò lại được"}], "board.title": "Cửa sổ ngữ cảnh", "board.kicker": "ĐÁP ÁN"}
- beats: "chỉ dán chương" → Dán đúng chương; "câu hỏi ở cuối" → Hỏi ở cuối; "trích nguyên văn" → Trích nguyên văn

## Scene 50 — React

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thêm ba ca nữa cho quen tay nào!
- slots: {"react.pose": "cheer", "react.caption": "Thêm *ba ca* nữa nào!"}

## Scene 51 — Đoán giới hạn cho từng ca

- type: board
- duration: 15.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ca một: nó đưa đường dẫn tới một bài báo, bấm vào thì trang không tồn tại. Ca hai: hỏi quy định mới ban hành tháng trước, nó trả lời theo quy định cũ. Ca ba: nói chuyện hai tiếng rồi, nó quên mất yêu cầu viết cho trẻ em.
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Đường dẫn bấm vào không có trang", "at": "Ca một", "icon": "globe", "c": 1}, {"t": "Quy định mới, trả lời theo bản cũ", "at": "Ca hai", "icon": "clock", "c": 3}, {"t": "Sau hai tiếng, quên yêu cầu đầu", "at": "Ca ba", "icon": "chat", "c": 4}], "board.title": "Đoán giới hạn cho từng ca", "board.kicker": "CÙNG LÀM"}
- beats: "Ca một" → Đường dẫn bấm vào không có trang; "Ca hai" → Quy định mới, trả lời theo bản cũ; "Ca ba" → Sau hai tiếng, quên yêu cầu đầu

## Scene 52 — Đáp án ba ca

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ca một là bịa, bạn phải tự tìm bài báo ở nguồn ngoài. Ca hai là mốc kiến thức, bật tìm web hoặc dán quy định mới vào. Ca ba là cửa sổ ngữ cảnh, bạn nhắc lại yêu cầu, hoặc mở cuộc trò chuyện mới.
- slots: {"board.layout": "rows", "board.items": [{"t": "Bịa: tự tìm ở nguồn ngoài", "at": "là bịa", "icon": "search", "c": 1}, {"t": "Mốc kiến thức: đưa bản mới vào", "at": "mốc kiến thức", "icon": "globe", "c": 3}, {"t": "Cửa sổ ngữ cảnh: nhắc lại", "at": "cửa sổ ngữ cảnh", "icon": "repeat", "c": 4}], "board.title": "Đáp án ba ca", "board.kicker": "ĐÁP ÁN"}
- beats: "là bịa" → Bịa: tự tìm ở nguồn ngoài; "mốc kiến thức" → Mốc kiến thức: đưa bản mới vào; "cửa sổ ngữ cảnh" → Cửa sổ ngữ cảnh: nhắc lại

## Scene 53 — Bốn câu, nói thành tiếng

- type: board
- duration: 17.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trước khi tóm lại, bạn thử trả lời bốn câu. Vì sao nó không biết giá vàng hôm nay? Vì sao nó ghép được một bài báo không có thật? Vì sao dán nhiều lại dễ sót? Và phép tính dài thì giao cho ai? Bấm dừng nếu bạn cần thêm giờ.
- hold: 5s
- slots: {"board.layout": "cards", "board.items": [{"t": "Giá vàng hôm nay?", "at": "giá vàng hôm nay", "icon": "question", "c": 1}, {"t": "Bài báo không có thật?", "at": "ghép được", "icon": "question", "c": 2}, {"t": "Dán nhiều, dễ sót?", "at": "dán nhiều", "icon": "question", "c": 3}, {"t": "Phép tính dài?", "at": "phép tính dài", "icon": "question", "c": 5}], "board.title": "Bốn câu, nói thành tiếng", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "giá vàng hôm nay" → Giá vàng hôm nay?; "ghép được" → Bài báo không có thật?; "dán nhiều" → Dán nhiều, dễ sót?; "phép tính dài" → Phép tính dài?

## Scene 54 — Mang về bốn ý

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm lại nhé. Chuyện mới thì tìm web hoặc tự đưa vào. Thiếu thông tin, nó vẫn viết tiếp được, nên mới bịa. Dán nhiều hơn chưa chắc tốt hơn. Và phép tính dài thì để công cụ làm. Nhớ được bốn ý này là bạn đã tránh được rất nhiều cú vấp.
- slots: {"board.layout": "rows", "board.items": [{"t": "Chuyện mới: tìm web, tự đưa vào", "at": "Chuyện mới"}, {"t": "Thiếu thông tin nó vẫn viết tiếp", "at": "Thiếu thông tin"}, {"t": "Dán nhiều chưa chắc tốt", "at": "Dán nhiều"}, {"t": "Phép tính dài: để công cụ làm", "at": "phép tính dài"}], "board.title": "Mang về bốn ý", "board.kicker": "TÓM TẮT"}
- beats: "Chuyện mới" → Chuyện mới: tìm web, tự đưa vào; "Thiếu thông tin" → Thiếu thông tin nó vẫn viết tiếp; "Dán nhiều" → Dán nhiều chưa chắc tốt; "phép tính dài" → Phép tính dài: để công cụ làm

## Scene 55 — Cta

- type: cta
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Các ứng dụng AI bây giờ có thêm nút tìm web, nút suy nghĩ, nút tải file, để bù cho mấy giới hạn này. Bài sau mình chỉ bạn lúc nào nên bấm nút nào. Bài đọc và câu hỏi ôn tập có trong mô tả nhé.
- slots: {"cta.next_lesson": "Chọn công cụ AI thế nào?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
