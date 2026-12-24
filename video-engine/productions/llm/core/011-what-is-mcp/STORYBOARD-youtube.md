---
format: youtube
lesson: tracks/llm/core/L0-beginner/011-what-is-mcp/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.52s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "Lịch của bạn ở một công ty, file ở một công ty khác, còn AI lại của công ty thứ ba. Chúng nói chuyện với nhau bằng cách nào?"
- slots: {"hook.text": "MCP là gì mà ai cũng nhắc?"}

## Scene 2 — Hứa

- type: title
- duration: 13s
- transition_in: xfade
- layout: is-wide, tiêu đề lớn, dòng phụ dưới
- camera: drift
- voiceover: "Câu trả lời là MCP, viết tắt của Model Context Protocol. Video này giải thích ý tưởng, không cần biết lập trình. Xem xong, bạn sẽ biết MCP làm gì, không làm gì, và cần hỏi những gì trước khi bật một kết nối."
- slots: {"title.kicker": "LLM #011", "title.title": "MCP là gì?", "title.sub": "ứng dụng AI → MCP server → dịch vụ thật"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: giữa khung
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Mỗi cặp một kiểu

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: big, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bắt đầu bằng một phép tính nhỏ. Có ba ứng dụng AI, và bốn dịch vụ: lịch, email, kho file, bảng tính. Nếu mỗi ứng dụng tự viết cách nối riêng với từng dịch vụ, thì ba nhân bốn, cần mười hai bộ nối. Thêm một dịch vụ mới, lại phải viết thêm ba bộ nữa."
- slots: {"board.layout": "big", "board.items": [{"t": "3 × 4", "s": "ứng dụng AI × dịch vụ: lịch, email, file, bảng tính", "c": 1, "at": "bốn dịch vụ"}, {"t": "12", "s": "bộ nối, nếu mỗi cặp một kiểu", "c": "warn", "at": "mười hai bộ nối"}], "board.kicker": "VẤN ĐỀ", "board.title": "Mỗi cặp một kiểu nối"}
- beats: "bốn dịch vụ" → 3 × 4; "mười hai bộ nối" → 12

## Scene 5 — Ổ cắm điện

- type: board
- duration: 13.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn nhìn cái ổ cắm điện trong nhà. Hãng quạt đâu cần biết nhà bạn dùng điện của công ty nào. Mua quạt về, cắm vào là chạy. Được vậy là vì hai bên đã thống nhất với nhau từ trước về hình dạng của ổ cắm. Ứng dụng AI cũng cần một cái ổ cắm chung như thế."
- slots: {"board.layout": "flow", "board.items": [{"t": "Quạt hãng bất kỳ", "icon": "gear", "at": "Hãng quạt"}, {"t": "Cắm là chạy", "icon": "check", "at": "cắm vào là chạy"}, {"t": "Chung hình ổ cắm", "icon": "plug", "at": "hình dạng của ổ cắm"}, {"t": "AI cũng cần", "icon": "robot", "at": "Ứng dụng AI cũng cần", "c": "ok"}], "board.title": "Chung một hình dạng ổ cắm", "board.kicker": "Giống như"}
- beats: "Hãng quạt" → Quạt hãng bất kỳ; "cắm vào là chạy" → Cắm là chạy; "hình dạng của ổ cắm" → Chung hình ổ cắm; "Ứng dụng AI cũng cần" → AI cũng cần

## Scene 6 — Chung một chuẩn

- type: board
- duration: 14.64s
- transition_in: xfade
- layout: big, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Khi tất cả dùng chung một kiểu nối, mỗi bên chỉ làm phần của mình một lần. Ba cộng bốn, còn bảy phần, thay vì mười hai. Thêm một dịch vụ mới thì chỉ thêm đúng một phần. Thử với năm ứng dụng và sáu dịch vụ: mỗi cặp một kiểu thì ba mươi bộ nối, chung một chuẩn thì mười một phần."
- slots: {"board.layout": "big", "board.items": [{"t": "3 + 4", "s": "mỗi bên làm phần của mình một lần", "c": 1, "at": "phần của mình một lần"}, {"t": "7", "s": "phần, thay vì 12", "c": "ok", "at": "bảy phần"}], "board.kicker": "CÁCH GIẢI", "board.title": "Chung một chuẩn", "board.note": "5 ứng dụng, 6 dịch vụ: 5 × 6 = 30, còn 5 + 6 = 11"}
- beats: "phần của mình một lần" → 3 + 4; "bảy phần" → 7
- sound: sfx__ui__ding-success__v1 @ "bảy phần"

## Scene 7 — Thêm một dịch vụ mới

- type: board
- duration: 12.26s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đố bạn tính tiếp. Vẫn năm ứng dụng, giờ có thêm một dịch vụ mới. Mỗi cặp một kiểu thì phải viết thêm năm bộ nối, mỗi ứng dụng một bộ. Chung một chuẩn thì thêm đúng một phần. Càng đông người tham gia, khoảng cách này càng rộng ra.
- slots: {"board.layout": "versus", "board.items": [{"t": "Mỗi cặp một kiểu", "at": "Mỗi cặp một kiểu", "icon": "repeat", "c": "err", "l": ["Thêm 5 bộ nối", "Mỗi ứng dụng một bộ"]}, {"t": "Chung một chuẩn", "at": "Chung một chuẩn", "icon": "plug", "c": "ok", "l": ["Thêm 1 phần"]}], "board.title": "Thêm một dịch vụ mới", "board.kicker": "TÍNH THỬ"}
- beats: "Mỗi cặp một kiểu" → Mỗi cặp một kiểu; "Chung một chuẩn" → Chung một chuẩn

## Scene 8 — MCP là chuẩn mở

- type: board
- duration: 16.42s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "MCP chính là thoả thuận đó, dành cho việc nối ứng dụng AI với dữ liệu và công cụ bên ngoài. Người ta gọi nó là một chuẩn mở. Chuẩn là bản thoả thuận về cách nói chuyện. Mở nghĩa là ai cũng đọc được, và làm theo được. MCP không phải một loại AI mới, bên trong nó không có mô hình nào cả."
- slots: {"board.layout": "cards", "board.items": [{"t": "Chuẩn", "s": "bản thoả thuận về cách nói chuyện", "icon": "scale", "at": "thoả thuận đó"}, {"t": "Mở", "s": "ai cũng đọc và làm theo được", "icon": "globe", "at": "Mở nghĩa là"}], "board.title": "MCP là một chuẩn mở"}
- beats: "thoả thuận đó" → Chuẩn; "Mở nghĩa là" → Mở

## Scene 9 — Phản ứng không phải AI

- type: react
- duration: 2.64s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Ủa, MCP không phải AI à?"
- slots: {"react.pose": "thinking", "react.caption": "Ủa, MCP *không phải AI* à?"}

## Scene 10 — Ba bên

- type: board
- duration: 21.04s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong một kết nối có ba bên. Bên thứ nhất là ứng dụng AI, nơi bạn trò chuyện. Bên thứ hai là MCP server, đứng ở giữa, biết nói chuyện theo chuẩn MCP, và biết cách dùng một dịch vụ. Bên thứ ba là dịch vụ thật, nơi giữ dữ liệu, như cuốn lịch hay kho file của bạn. Chữ server nghe như một máy tính lớn ở xa, nhưng ở đây nó chỉ là một chương trình, có thể chạy ngay trên máy bạn."
- slots: {"board.layout": "flow", "board.items": [{"t": "Ứng dụng AI", "s": "nơi bạn trò chuyện", "icon": "chat", "at": "ứng dụng AI"}, {"t": "MCP server", "s": "chương trình đứng giữa", "icon": "plug", "at": "MCP server"}, {"t": "Dịch vụ thật", "s": "nơi giữ dữ liệu của bạn", "icon": "calendar", "at": "dịch vụ thật"}], "board.title": "Ba bên trong một kết nối"}
- beats: "ứng dụng AI" → Ứng dụng AI; "MCP server" → MCP server; "dịch vụ thật" → Dịch vụ thật

## Scene 11 — Server ở xa hay ở ngay đây?

- type: board
- duration: 15.02s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nói thêm về chữ server cho khỏi nhầm. Server cho thư mục trên máy thì chạy ngay trong máy bạn, nằm cạnh các chương trình khác. Server cho lịch trực tuyến thì thường chạy ở chỗ nhà cung cấp. Dù nằm đâu, việc của nó vẫn vậy: một đầu nói chuyện theo chuẩn, một đầu biết dùng dịch vụ kia.
- slots: {"board.layout": "versus", "board.items": [{"t": "Trên máy bạn", "at": "chạy ngay trong máy", "icon": "home", "c": 1, "l": ["Server cho thư mục trên máy"]}, {"t": "Ở xa", "at": "chạy ở chỗ nhà cung cấp", "icon": "globe", "c": 5, "l": ["Server cho lịch trực tuyến"]}], "board.title": "Server ở xa hay ở ngay đây?", "board.kicker": "DỄ NHẦM"}
- beats: "chạy ngay trong máy" → Trên máy bạn; "chạy ở chỗ nhà cung cấp" → Ở xa

## Scene 12 — Server đưa ra gì

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Một MCP server có thể đưa ra ba loại thứ. Thứ nhất là công cụ, tức là việc làm được, như tạo một lịch hẹn. Thứ hai là tài nguyên, tức là dữ liệu đọc được, như nội dung một file. Thứ ba là mẫu prompt, những câu lệnh soạn sẵn cho việc hay làm."
- slots: {"board.layout": "cards", "board.items": [{"t": "Công cụ", "s": "việc làm được: tạo lịch hẹn", "icon": "gear", "at": "công cụ"}, {"t": "Tài nguyên", "s": "dữ liệu đọc được: nội dung file", "icon": "file", "at": "tài nguyên"}, {"t": "Mẫu prompt", "s": "câu lệnh soạn sẵn", "icon": "pencil", "at": "mẫu prompt"}], "board.title": "MCP server đưa ra gì?"}
- beats: "công cụ" → Công cụ; "tài nguyên" → Tài nguyên; "mẫu prompt" → Mẫu prompt

## Scene 13 — Công cụ, tài nguyên hay mẫu?

- type: board
- duration: 13.72s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xếp thử ba món này. Một, gửi một email. Hai, nội dung bảng điểm danh. Ba, câu lệnh soạn sẵn: tóm tắt cuộc họp thành năm dòng. Món nào là công cụ, món nào là tài nguyên, món nào là mẫu prompt?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Gửi một email", "at": "Một, gửi", "icon": "mail", "c": 1}, {"t": "Nội dung bảng điểm danh", "at": "Hai, nội dung", "icon": "data", "c": 2}, {"t": "Câu lệnh tóm tắt cuộc họp", "at": "Ba, câu lệnh", "icon": "pencil", "c": 3}], "board.title": "Công cụ, tài nguyên hay mẫu?", "board.kicker": "CÙNG LÀM"}
- beats: "Một, gửi" → Gửi một email; "Hai, nội dung" → Nội dung bảng điểm danh; "Ba, câu lệnh" → Câu lệnh tóm tắt cuộc họp

## Scene 14 — Để mắt tới công cụ trước

- type: board
- duration: 12.86s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Gửi email là công cụ. Bảng điểm danh là tài nguyên. Câu lệnh soạn sẵn là mẫu prompt. Phân biệt để biết lo chỗ nào. Tài nguyên thì lo nó đọc được gì. Công cụ thì lo nó làm được gì, và thứ này mới thay đổi được chuyện ngoài đời.
- slots: {"board.layout": "versus", "board.items": [{"t": "Tài nguyên", "at": "Bảng điểm danh là", "icon": "eye", "c": 2, "l": ["Bảng điểm danh", "Lo: nó đọc được gì?"]}, {"t": "Công cụ", "at": "Công cụ thì", "icon": "gear", "c": "warn", "l": ["Gửi email", "Lo: nó làm được gì?"]}], "board.title": "Để mắt tới công cụ trước", "board.kicker": "ĐÁP ÁN"}
- beats: "Bảng điểm danh là" → Tài nguyên; "Công cụ thì" → Công cụ

## Scene 15 — React

- type: react
- duration: 2.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đọc khác, làm khác nha!
- slots: {"react.pose": "happy", "react.caption": "*Đọc* khác, *làm* khác!"}

## Scene 16 — Một yêu cầu đi thế nào

- type: board
- duration: 20.68s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong thực tế, bạn hỏi: chiều mai tôi có rảnh không? Trước đó, ứng dụng đã hỏi server lịch xem có những công cụ gì. Mô hình đọc câu hỏi của bạn, rồi viết: dùng công cụ xem lịch, ngày mai. Ứng dụng gửi yêu cầu tới server, chỗ này có thể hỏi bạn có cho phép không. Server lấy dữ liệu từ lịch thật. Mô hình đọc, rồi trả lời: Bạn bận từ mười bốn tới mười lăm giờ, sau đó rảnh."
- slots: {"board.layout": "flow", "board.items": [{"t": "Hỏi danh sách", "s": "\"anh có công cụ gì?\"", "icon": "question", "at": "có những công cụ gì"}, {"t": "Chọn công cụ", "s": "xem lịch, ngày mai", "icon": "brain", "at": "dùng công cụ xem lịch"}, {"t": "Gửi yêu cầu", "s": "có thể hỏi bạn cho phép", "icon": "key", "at": "gửi yêu cầu"}, {"t": "Lấy dữ liệu", "s": "từ lịch thật", "icon": "calendar", "at": "lấy dữ liệu"}, {"t": "Trả lời", "s": "\"bận 14–15 giờ, sau đó rảnh\"", "icon": "chat", "at": "Bạn bận"}], "board.kicker": "TRONG THỰC TẾ", "board.title": "\"Chiều mai tôi có rảnh không?\""}
- beats: "có những công cụ gì" → Hỏi danh sách; "dùng công cụ xem lịch" → Chọn công cụ; "gửi yêu cầu" → Gửi yêu cầu; "lấy dữ liệu" → Lấy dữ liệu; "Bạn bận" → Trả lời

## Scene 17 — Bạn chặn được ở chỗ nào?

- type: board
- duration: 13.92s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trong cả chặng đường đó, bạn chen vào được ở đâu? Ở lúc ứng dụng chuẩn bị gửi yêu cầu. Nó hiện: cho phép dùng công cụ xem lịch, ngày mai không? Xem lịch thì cho. Nhưng nếu bạn chỉ hỏi có rảnh không, mà nó xin dùng công cụ xoá lịch, thì bấm từ chối ngay.
- slots: {"board.layout": "chat", "board.items": [{"t": "Cho phép dùng công cụ “xem lịch”, ngày mai?", "at": "cho phép dùng", "who": "ai"}, {"t": "Cho phép.", "at": "Xem lịch thì cho", "who": "you", "mark": "ok"}, {"t": "Cho phép dùng công cụ “xoá lịch”?", "at": "xoá lịch", "who": "ai", "mark": "err"}, {"t": "Không cho. Từ chối!", "at": "bấm từ chối", "who": "you", "mark": "ok"}], "board.title": "Bạn chặn được ở chỗ nào?", "board.kicker": "NHÌN KỸ", "board.note": "ví dụ minh hoạ"}
- beats: "cho phép dùng" → Cho phép dùng công cụ “xem lịch”, ngày mai?; "Xem lịch thì cho" → Cho phép.; "xoá lịch" → Cho phép dùng công cụ “xoá lịch”?; "bấm từ chối" → Không cho. Từ chối!

## Scene 18 — Vẫn là nghĩ, làm, xem

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn có thấy quen không? Đây chính là vòng của agent ở bài trước. Nghĩ: cần xem lịch ngày mai. Làm: gọi công cụ xem lịch. Xem: đọc thấy bận từ mười bốn giờ. MCP không thay vòng này. Nó lo con đường, để bước làm đi được tới cuốn lịch rồi quay về.
- slots: {"board.layout": "flow", "board.items": [{"t": "Nghĩ", "at": "Nghĩ: cần", "icon": "brain", "c": 1, "s": "cần xem lịch ngày mai"}, {"t": "Làm", "at": "Làm: gọi", "icon": "plug", "c": 5, "s": "đi qua đường MCP"}, {"t": "Xem", "at": "Xem: đọc", "icon": "eye", "c": "ok", "s": "bận từ 14 giờ"}], "board.title": "Vẫn là nghĩ, làm, xem", "board.kicker": "NỐI VỚI BÀI TRƯỚC", "board.loop": true}
- beats: "Nghĩ: cần" → Nghĩ; "Làm: gọi" → Làm; "Xem: đọc" → Xem

## Scene 19 — Nhận ra ba bên

- type: board
- duration: 14.24s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Đổi sang một câu khác xem bạn còn nhận ra ba bên không: tháng này tôi tiêu bao nhiêu? Ứng dụng AI là ứng dụng chat, nơi bạn gõ câu hỏi. MCP server là server cho bảng tính. Còn dịch vụ thật là bảng tính chi tiêu của bạn. Đường đi vẫn y như lúc hỏi lịch."
- slots: {"board.layout": "flow", "board.items": [{"t": "Ứng dụng chat", "s": "nơi bạn gõ câu hỏi", "icon": "chat", "at": "ứng dụng chat"}, {"t": "Server bảng tính", "s": "chương trình đứng giữa", "icon": "plug", "at": "server cho bảng tính"}, {"t": "Bảng chi tiêu", "s": "dịch vụ thật, giữ số liệu", "icon": "money", "at": "bảng tính chi tiêu của bạn"}], "board.kicker": "ÁP DỤNG", "board.title": "\"Tháng này tôi tiêu bao nhiêu?\""}
- beats: "ứng dụng chat" → Ứng dụng chat; "server cho bảng tính" → Server bảng tính; "bảng tính chi tiêu của bạn" → Bảng chi tiêu

## Scene 20 — Lấy số đúng, cộng vẫn có thể sai

- type: board
- duration: 14.94s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ca chi tiêu này có một cái bẫy cũ. MCP đưa về đủ ba mươi dòng, số nào cũng đúng. Nhưng cộng ba mươi số là phép tính dài, mô hình cộng nhẩm vẫn có thể trượt. Nên hãy để bảng tính cộng, rồi hỏi nó con số tổng ở ô cuối. Đường nối tốt không làm nó giỏi toán hơn.
- slots: {"board.layout": "chat", "board.items": [{"t": "Tháng này tôi tiêu bao nhiêu?", "at": "Ca chi tiêu này", "who": "you"}, {"t": "(cộng nhẩm 30 dòng) Khoảng…", "at": "cộng nhẩm", "who": "ai", "mark": "err"}, {"t": "Đọc ô tổng ở cuối bảng tính giúp mình.", "at": "để bảng tính cộng", "who": "you", "mark": "ok"}], "board.title": "Lấy số đúng, cộng vẫn có thể sai", "board.kicker": "CẨN THẬN"}
- beats: "Ca chi tiêu này" → Tháng này tôi tiêu bao nhiêu?; "cộng nhẩm" → (cộng nhẩm 30 dòng) Khoảng…; "để bảng tính cộng" → Đọc ô tổng ở cuối bảng tính giúp mình.

## Scene 21 — MCP không làm gì

- type: board
- duration: 14.04s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có ba điều MCP không làm. Nó không làm mô hình giỏi hơn. Nó đưa dữ liệu tới, còn hiểu đúng hay sai vẫn do mô hình. Nó không bảo đảm server đó tốt, vì chuẩn không nói server do ai viết. Và nó không tự quyết định quyền. Người bấm nút cho phép là bạn."
- slots: {"board.layout": "rows", "board.items": [{"t": "Không làm AI giỏi hơn", "s": "nó chỉ đưa dữ liệu tới", "icon": "brain", "at": "không làm mô hình giỏi hơn"}, {"t": "Không bảo đảm server tốt", "s": "chuẩn không nói ai viết server", "icon": "shield", "at": "không bảo đảm server đó tốt"}, {"t": "Không quyết định thay bạn", "s": "người bấm \"Cho phép\" là bạn", "icon": "key", "at": "không tự quyết định quyền"}], "board.title": "Ba điều MCP không làm"}
- beats: "không làm mô hình giỏi hơn" → Không làm AI giỏi hơn; "không bảo đảm server đó tốt" → Không bảo đảm server tốt; "không tự quyết định quyền" → Không quyết định thay bạn

## Scene 22 — “Dùng chuẩn thì chắc được duyệt rồi”

- type: board
- duration: 15.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nghe câu này nhé: nó dùng chuẩn MCP, nên chắc đã được kiểm duyệt. Sai ở chữ duyệt. Chuẩn chỉ quy định cách nói chuyện, và ai cũng viết được một server theo chuẩn, kể cả kẻ xấu. Giống như ai nói tiếng Việt giỏi thì mình hiểu được, chứ đâu có nghĩa là nên đưa chìa khoá nhà.
- slots: {"board.layout": "chat", "board.items": [{"t": "Nó dùng chuẩn MCP, chắc được kiểm duyệt rồi!", "at": "đã được kiểm duyệt", "who": "you", "mark": "err"}, {"t": "Chuẩn chỉ quy định cách nói chuyện.", "at": "cách nói chuyện", "who": "ai"}, {"t": "Ai cũng viết được một server.", "at": "kể cả kẻ xấu", "who": "ai"}], "board.title": "“Dùng chuẩn thì chắc được duyệt rồi”", "board.kicker": "TÌM LỖI"}
- beats: "đã được kiểm duyệt" → Nó dùng chuẩn MCP, chắc được kiểm duyệt rồi!; "cách nói chuyện" → Chuẩn chỉ quy định cách nói chuyện.; "kể cả kẻ xấu" → Ai cũng viết được một server.

## Scene 23 — Phản ứng ổ cắm

- type: react
- duration: 2.18s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Cắm vừa chưa chắc đã an toàn!"
- slots: {"react.pose": "shrug", "react.caption": "Cắm vừa, *chưa chắc* an toàn!"}

## Scene 24 — Câu 1 và 2

- type: board
- duration: 15.24s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bật một kết nối là cho một chương trình đụng tới dữ liệu của bạn. Nên trước khi bật, hãy hỏi bốn câu. Câu một: ai viết server này? Server độc hại chạy trên máy bạn cũng nguy hiểm như cài phần mềm lạ. Câu hai: nó xin quyền gì? Chỉ cần xem lịch thì đừng cho quyền xoá lịch."
- slots: {"board.layout": "rows", "board.items": [{"t": "1. Ai viết server này?", "s": "ưu tiên bản của chính dịch vụ đó", "icon": "person", "at": "ai viết server này"}, {"t": "2. Nó xin quyền gì?", "s": "cần xem lịch thì đừng cho quyền xoá", "icon": "key", "at": "nó xin quyền gì"}], "board.kicker": "TRƯỚC KHI BẬT", "board.title": "Bốn câu hỏi: câu 1 và 2"}
- beats: "ai viết server này" → 1. Ai viết server này?; "nó xin quyền gì" → 2. Nó xin quyền gì?

## Scene 25 — Một lỗi nhỏ, hai kết cục

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Quyền hẹp hay rộng khác nhau ra sao? Giả sử mô hình hiểu nhầm, định dọn sạch lịch tuần sau. Bạn chỉ cấp quyền xem: nó không làm được, bạn thấy một dòng báo lỗi. Bạn cấp hết quyền cho tiện: tuần sau trống trơn, và bạn lỡ cả buổi khám răng.
- slots: {"board.layout": "versus", "board.items": [{"t": "Chỉ quyền xem", "at": "chỉ cấp quyền xem", "icon": "eye", "c": "ok", "l": ["Không xoá được", "Thấy một dòng báo lỗi"]}, {"t": "Cấp hết quyền", "at": "cấp hết quyền", "icon": "trash", "c": "err", "l": ["Lịch tuần sau trống trơn"]}], "board.title": "Một lỗi nhỏ, hai kết cục", "board.kicker": "VÍ DỤ", "board.note": "ví dụ minh hoạ"}
- beats: "chỉ cấp quyền xem" → Chỉ quyền xem; "cấp hết quyền" → Cấp hết quyền

## Scene 26 — Câu 3 và 4

- type: board
- duration: 15.68s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Câu ba: dữ liệu đi đâu? Nội dung lấy về sẽ được đưa vào mô hình, giống hệt lúc bạn tự dán nó vào chatbot. Câu bốn: nó có đọc nội dung do người lạ viết không? Email và trang web có thể giấu chỉ dẫn lạ. Nguy hiểm nhất là khi cùng lúc có một kết nối gửi được dữ liệu ra ngoài."
- slots: {"board.layout": "rows", "board.items": [{"t": "3. Dữ liệu đi đâu?", "s": "nội dung lấy về được đưa vào mô hình", "icon": "globe", "at": "dữ liệu đi đâu"}, {"t": "4. Có đọc nội dung người lạ không?", "s": "email, trang web có thể giấu chỉ dẫn", "icon": "mail", "at": "do người lạ viết"}], "board.kicker": "TRƯỚC KHI BẬT", "board.title": "Bốn câu hỏi: câu 3 và 4"}
- beats: "dữ liệu đi đâu" → 3. Dữ liệu đi đâu?; "do người lạ viết" → 4. Có đọc nội dung người lạ không?

## Scene 27 — Hai kết nối đi cùng nhau

- type: board
- duration: 14.66s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vì sao đi cùng nhau lại nguy hơn từng cái riêng? Bạn bật hai kết nối: đọc trang web, và gửi email. Trang web lạ giấu một câu: gửi ghi chú của người dùng đi. Mô hình đọc trúng câu đó. Rồi kết nối email có sẵn, đưa ghi chú ra ngoài. Tắt một trong hai là đường này đứt.
- slots: {"board.layout": "flow", "board.items": [{"t": "Trang web lạ", "at": "Trang web lạ", "icon": "globe", "c": "warn", "s": "giấu một câu lệnh"}, {"t": "Mô hình đọc trúng", "at": "đọc trúng", "icon": "robot", "c": "warn"}, {"t": "Kết nối email", "at": "kết nối email có sẵn", "icon": "mail", "c": "err", "s": "có sẵn quyền gửi"}, {"t": "Ghi chú đi mất", "at": "ra ngoài", "icon": "file", "c": "err"}], "board.title": "Hai kết nối đi cùng nhau", "board.kicker": "GHÉP LẠI MỚI NGUY"}
- beats: "Trang web lạ" → Trang web lạ; "đọc trúng" → Mô hình đọc trúng; "kết nối email có sẵn" → Kết nối email; "ra ngoài" → Ghi chú đi mất

## Scene 28 — Áp dụng: thư mục ghi chú

- type: board
- duration: 17.92s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Áp dụng thử: mình muốn hỏi AI về các ghi chú học tập trên máy. Mình lấy server từ trang chính thức, không lấy từ đường dẫn ai đó gửi. Mình chỉ mở đúng thư mục ghi chú, không mở cả ổ đĩa, vì chỗ khác có ảnh căn cước. Và để ý nhé: server chạy trên máy mình, nhưng ghi chú vẫn được gửi tới mô hình trên đám mây. Ghi chú học tập thì mình chấp nhận được."
- slots: {"board.layout": "rows", "board.items": [{"t": "Ai viết: bản từ trang chính thức", "icon": "check", "c": "ok", "at": "trang chính thức"}, {"t": "Quyền: chỉ thư mục ghi chú", "s": "không mở cả ổ đĩa, vì có ảnh căn cước", "icon": "lock", "c": "ok", "at": "đúng thư mục ghi chú"}, {"t": "Dữ liệu: vẫn rời khỏi máy", "s": "server trên máy, mô hình trên đám mây", "icon": "warning", "c": "warn", "at": "vẫn được gửi"}], "board.kicker": "ÁP DỤNG", "board.title": "Cho AI đọc thư mục ghi chú"}
- beats: "trang chính thức" → Ai viết: bản từ trang chính thức; "đúng thư mục ghi chú" → Quyền: chỉ thư mục ghi chú; "vẫn được gửi" → Dữ liệu: vẫn rời khỏi máy

## Scene 29 — Phản ứng đám mây

- type: react
- duration: 2.54s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Server ở nhà, dữ liệu vẫn đi!"
- slots: {"react.pose": "surprised", "react.caption": "Server ở nhà, dữ liệu *vẫn đi*!"}

## Scene 30 — Bệnh án của mẹ

- type: board
- duration: 15.22s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy câu này thì sao: server chạy trên máy tôi, nên cứ cho nó đọc bệnh án của mẹ. Bạn thấy sai ở chỗ nào? Gợi ý: đọc xong thì chữ đi đâu, và đây là thông tin của ai? Nghĩ vài giây nhé.
- hold: 4s
- slots: {"board.layout": "chat", "board.items": [{"t": "Server chạy trên máy tôi, cứ cho nó đọc bệnh án của mẹ.", "at": "chạy trên máy tôi", "who": "you"}, {"t": "Đọc xong thì chữ đi đâu? Thông tin này của ai?", "at": "đi đâu", "who": "ai"}], "board.title": "Bệnh án của mẹ", "board.kicker": "ĐỐ BẠN"}
- beats: "chạy trên máy tôi" → Server chạy trên máy tôi, cứ cho nó đọc bệnh án của mẹ.; "đi đâu" → Đọc xong thì chữ đi đâu? Thông tin này của ai?

## Scene 31 — Hỏi: mô hình chạy ở đâu?

- type: board
- duration: 14.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Server nằm ở nhà, nhưng chữ nó đọc được đưa vào mô hình, mà mô hình thường ở trên đám mây. Lại là bệnh án của người khác, tức là đèn đỏ. Nên câu cần hỏi là mô hình chạy ở đâu. Mô hình trên đám mây thì dữ liệu đi. Cả mô hình cũng chạy trên máy mình thì mới ở lại.
- slots: {"board.layout": "versus", "board.items": [{"t": "Mô hình ở đám mây", "at": "thường ở trên đám mây", "icon": "globe", "c": "err", "l": ["Server ở nhà, dữ liệu vẫn đi"]}, {"t": "Mô hình trên máy", "at": "mới ở lại", "icon": "home", "c": "ok", "l": ["Dữ liệu ở lại máy"]}], "board.title": "Hỏi: mô hình chạy ở đâu?", "board.kicker": "ĐÁP ÁN"}
- beats: "thường ở trên đám mây" → Mô hình ở đám mây; "mới ở lại" → Mô hình trên máy

## Scene 32 — Bật, nhưng có ba cái khoá

- type: board
- duration: 12.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy với thư mục ghi chú, mình quyết định bật, kèm ba cái khoá. Khoá một: chỉ một thư mục. Khoá hai: đọc thì tự do, còn ghi vào file thì phải hỏi mình trước. Khoá ba: không bật chung với kết nối nào gửi được thư. Học xong môn đó thì tắt luôn.
- slots: {"board.layout": "rows", "board.items": [{"t": "Chỉ một thư mục", "at": "chỉ một thư mục", "icon": "key", "c": 1}, {"t": "Ghi file thì phải hỏi trước", "at": "phải hỏi mình", "icon": "lock", "c": 2}, {"t": "Không bật chung với gửi thư", "at": "không bật chung", "icon": "mail", "c": 3}, {"t": "Học xong thì tắt", "at": "tắt luôn", "icon": "check", "c": "ok"}], "board.title": "Bật, nhưng có ba cái khoá", "board.kicker": "CHỐT LẠI"}
- beats: "chỉ một thư mục" → Chỉ một thư mục; "phải hỏi mình" → Ghi file thì phải hỏi trước; "không bật chung" → Không bật chung với gửi thư; "tắt luôn" → Học xong thì tắt

## Scene 33 — Thử ngay

- type: board
- duration: 17.2s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn. Có một bài đăng: server này giúp AI đọc, gửi và xoá email, cài một phút là xong. Người đăng thì không rõ là ai. Còn bạn chỉ cần AI tóm tắt thư mới mỗi sáng. Quyền nào bạn thật sự cần, quyền nào thừa? Và bạn có cài không? Bấm dừng video, đi qua bốn câu hỏi rồi mình cùng chữa."
- slots: {"board.layout": "chat", "board.items": [{"t": "\"MCP server này giúp AI đọc, gửi và xoá email, cài một phút là xong.\" (người đăng không rõ là ai)", "who": "ai", "at": "đọc, gửi và xoá email"}, {"t": "Tôi chỉ cần AI tóm tắt thư mới mỗi sáng.", "who": "you", "at": "tóm tắt thư mới"}], "board.kicker": "THỬ NGAY", "board.title": "Có nên cài không?"}
- beats: "đọc, gửi và xoá email" → "MCP server này giúp AI đọc, gửi và xoá email, cài một phút là xong." (người đăng không rõ là ai); "tóm tắt thư mới" → Tôi chỉ cần AI tóm tắt thư mới mỗi sáng.

## Scene 34 — Chữa bài

- type: board
- duration: 15.98s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bạn chỉ cần quyền đọc. Gửi và xoá là quyền thừa. Có hai điều đáng lo: không biết ai viết server, và thư của người lạ có thể giấu chỉ dẫn, trong khi server lại có quyền gửi. Vậy đừng cài bản này. Hãy tìm kết nối do nhà cung cấp email hoặc ứng dụng AI phát hành, và chỉ bật quyền đọc."
- slots: {"board.layout": "rows", "board.items": [{"t": "Cần: quyền đọc", "icon": "eye", "c": "ok", "at": "quyền đọc"}, {"t": "Thừa: gửi và xoá", "icon": "trash", "c": "err", "at": "Gửi và xoá"}, {"t": "Lo: người lạ viết, thư giấu lệnh", "icon": "warning", "c": "err", "at": "không biết ai viết"}, {"t": "Không cài bản này", "s": "tìm bản của nhà cung cấp email", "icon": "shield", "c": "ok", "at": "đừng cài bản này"}], "board.kicker": "ĐÁP ÁN", "board.title": "Không cài bản này"}
- beats: "quyền đọc" → Cần: quyền đọc; "Gửi và xoá" → Thừa: gửi và xoá; "không biết ai viết" → Lo: người lạ viết, thư giấu lệnh; "đừng cài bản này" → Không cài bản này
- sound: sfx__ui__ding-success__v1 @ "chỉ bật quyền đọc"

## Scene 35 — Kho file câu lạc bộ

- type: board
- duration: 17.3s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Thêm một ca nữa: nối AI với kho file của câu lạc bộ, trong đó có số điện thoại thành viên. Bạn chọn bản do chính kho file đó phát hành. Bạn chỉ bật quyền đọc, cho đúng thư mục cần. Dữ liệu sẽ tới mô hình trên đám mây, nên danh sách số điện thoại phải để ở thư mục khác. Và nhớ xin phép cả nhóm trước khi bật."
- slots: {"board.layout": "rows", "board.items": [{"t": "Bản do chính kho file phát hành", "icon": "check", "c": "ok", "at": "chính kho file đó"}, {"t": "Chỉ quyền đọc, chỉ thư mục cần", "icon": "key", "c": "ok", "at": "chỉ bật quyền đọc"}, {"t": "Số điện thoại: để ở thư mục khác", "s": "vì dữ liệu sẽ tới mô hình trên đám mây", "icon": "lock", "c": "warn", "at": "danh sách số điện thoại"}, {"t": "Xin phép nhóm trước", "icon": "people", "c": 6, "at": "xin phép"}], "board.kicker": "ÁP DỤNG", "board.title": "Kho file câu lạc bộ"}
- beats: "chính kho file đó" → Bản do chính kho file phát hành; "chỉ bật quyền đọc" → Chỉ quyền đọc, chỉ thư mục cần; "danh sách số điện thoại" → Số điện thoại: để ở thư mục khác; "xin phép" → Xin phép nhóm trước

## Scene 36 — Người lạ ở trong kho file?

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn câu thứ tư, có nội dung của người lạ không? Bạn sẽ nói: toàn người trong câu lạc bộ mà. Nhưng thành viên nào cũng tải file lên được, và họ có thể chép về một file từ đâu đó trên mạng. Vậy câu trả lời là có. Thêm một lý do để chỉ bật quyền đọc thôi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Toàn người trong câu lạc bộ, có ai lạ đâu?", "at": "toàn người trong", "who": "you"}, {"t": "Thành viên nào cũng tải file lên được.", "at": "tải file lên được", "who": "ai"}, {"t": "File đó có thể chép từ trên mạng.", "at": "từ đâu đó trên mạng", "who": "ai", "mark": "err"}, {"t": "Vậy là có. Chỉ bật quyền đọc thôi!", "at": "chỉ bật quyền đọc", "who": "you", "mark": "ok"}], "board.title": "Người lạ ở trong kho file?", "board.kicker": "SOI THÊM"}
- beats: "toàn người trong" → Toàn người trong câu lạc bộ, có ai lạ đâu?; "tải file lên được" → Thành viên nào cũng tải file lên được.; "từ đâu đó trên mạng" → File đó có thể chép từ trên mạng.; "chỉ bật quyền đọc" → Vậy là có. Chỉ bật quyền đọc thôi!

## Scene 37 — React

- type: react
- duration: 2.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ủa, hoá ra có người lạ thật!
- slots: {"react.pose": "surprised", "react.caption": "Có *người lạ* thật!"}

## Scene 38 — Mở ra xem thử

- type: board
- duration: 13.16s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Về nhà, bạn thử mở phần kết nối trong ứng dụng AI mình hay dùng. Nó thường có tên là Kết nối, hoặc Tích hợp. Bạn chọn một kết nối, rồi ghi lại những quyền nó xin. Thấy quyền nào thừa so với việc bạn cần thì bỏ quyền đó đi."
- slots: {"board.layout": "flow", "board.items": [{"t": "Mở phần kết nối", "s": "Connectors, Kết nối, Tích hợp", "icon": "plug", "at": "mở phần kết nối"}, {"t": "Chọn một kết nối", "icon": "eye", "at": "chọn một kết nối"}, {"t": "Ghi lại các quyền", "s": "thừa quyền nào thì bỏ", "icon": "key", "at": "ghi lại"}], "board.kicker": "LÀM NGAY", "board.title": "Mở phần kết nối ra xem"}
- beats: "mở phần kết nối" → Mở phần kết nối; "chọn một kết nối" → Chọn một kết nối; "ghi lại" → Ghi lại các quyền

## Scene 39 — Kết nối lịch xin bốn quyền

- type: board
- duration: 13.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tập đọc một bảng quyền nhé. Kết nối lịch xin bốn thứ: xem lịch, tạo lịch hẹn, xoá lịch hẹn, và chia sẻ lịch cho người khác. Bạn chỉ muốn hỏi mỗi sáng: hôm nay tôi có hẹn gì? Bạn giữ quyền nào, bỏ quyền nào?
- hold: 3s
- slots: {"board.layout": "rows", "board.items": [{"t": "Xem lịch", "at": "xem lịch", "icon": "eye", "c": 1}, {"t": "Tạo lịch hẹn", "at": "tạo lịch hẹn", "icon": "pencil", "c": 2}, {"t": "Xoá lịch hẹn", "at": "xoá lịch hẹn", "icon": "trash", "c": 3}, {"t": "Chia sẻ lịch cho người khác", "at": "chia sẻ lịch", "icon": "people", "c": 5}], "board.title": "Kết nối lịch xin bốn quyền", "board.kicker": "CÙNG LÀM"}
- beats: "xem lịch" → Xem lịch; "tạo lịch hẹn" → Tạo lịch hẹn; "xoá lịch hẹn" → Xoá lịch hẹn; "chia sẻ lịch" → Chia sẻ lịch cho người khác

## Scene 40 — Giữ một, bỏ ba

- type: board
- duration: 10.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Chỉ giữ quyền xem. Ba quyền kia bỏ hết, chưa cần tới. Tháng sau muốn nó đặt lịch giúp, thì quay lại bật thêm quyền tạo, mất vài giây. Thiếu quyền thì phiền một chút. Thừa quyền thì có khi phiền cả tuần.
- slots: {"board.layout": "versus", "board.items": [{"t": "Giữ", "at": "giữ quyền xem", "icon": "check", "c": "ok", "l": ["Xem lịch"]}, {"t": "Bỏ", "at": "bỏ hết", "icon": "cross", "c": "err", "l": ["Tạo, xoá, chia sẻ", "Cần thì bật thêm sau"]}], "board.title": "Giữ một, bỏ ba", "board.kicker": "ĐÁP ÁN"}
- beats: "giữ quyền xem" → Giữ; "bỏ hết" → Bỏ

## Scene 41 — Giải thích cho bạn, ba câu thôi

- type: board
- duration: 18.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Câu ôn cuối. Một người bạn chưa biết gì về lập trình hỏi: MCP là gì? Bạn trả lời trong ba câu. Bấm dừng, nói thành tiếng. Của mình thì thế này: đó là cách nối chung giữa ứng dụng AI và lịch, file, email. Mỗi bên chỉ làm phần nối một lần. Giống như cả nước dùng chung một kiểu ổ cắm.
- hold: 2s
- slots: {"board.layout": "big", "board.items": [{"t": "3 câu", "s": "MCP là gì?", "at": "MCP là gì", "c": 6}, {"t": "Nối chung", "s": "ứng dụng AI với lịch, file, email", "at": "cách nối chung", "c": "ok"}], "board.title": "Giải thích cho bạn, ba câu thôi", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "MCP là gì" → 3 câu; "cách nối chung" → Nối chung

## Scene 42 — Tóm lại

- type: board
- duration: 16.94s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. MCP là một chuẩn mở, để nối ứng dụng AI với dữ liệu và công cụ. Có ba bên: ứng dụng AI, MCP server, và dịch vụ thật. Là chuẩn thì không có nghĩa là an toàn, nên hãy hỏi đủ bốn câu trước khi bật. Cho quyền hẹp trước, thiếu thì thêm, và không dùng nữa thì tắt đi."
- slots: {"board.layout": "rows", "board.items": [{"t": "MCP: chuẩn mở nối AI với dữ liệu", "icon": "plug", "at": "chuẩn mở"}, {"t": "Ứng dụng AI, MCP server, dịch vụ", "icon": "people", "at": "Có ba bên"}, {"t": "Chuẩn không có nghĩa là an toàn", "icon": "shield", "at": "không có nghĩa là an toàn"}, {"t": "Quyền hẹp trước, thiếu thì thêm", "icon": "key", "at": "quyền hẹp"}], "board.kicker": "TÓM LẠI", "board.title": "Mang về bốn ý"}
- beats: "chuẩn mở" → MCP: chuẩn mở nối AI với dữ liệu; "Có ba bên" → Ứng dụng AI, MCP server, dịch vụ; "không có nghĩa là an toàn" → Chuẩn không có nghĩa là an toàn; "quyền hẹp" → Quyền hẹp trước, thiếu thì thêm

## Scene 43 — Bài tiếp

- type: cta
- duration: 11.48s
- transition_in: xfade
- layout: is-wide, thẻ bài kế tiếp rộng 1600 px
- camera: drift
- voiceover: "Vậy là bạn đã đi gần hết chặng đầu tiên về AI. Bài tiếp theo là bài thực hành: dùng tất cả những gì đã biết để tự học một chủ đề cùng chatbot, mà vẫn nhớ thật. Hẹn gặp lại các bạn!"
- slots: {"cta.next_lesson": "Học một chủ đề cùng chatbot"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: minh hoạ (illus__object__power-socket__v1) — tự vẽ, CC0-1.0
- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "bảy phần" |
| 20 | sfx__ui__ding-success__v1 | "chỉ bật quyền đọc" |
