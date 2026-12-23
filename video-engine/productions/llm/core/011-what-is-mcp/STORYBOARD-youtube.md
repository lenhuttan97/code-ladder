---
format: youtube
lesson: tracks/llm/core/L0-beginner/011-what-is-mcp/lesson.md
level: L0
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.4s
- transition_in: cut
- layout: is-wide, câu hỏi lớn bên trái
- camera: drift
- voiceover: "Lịch của bạn ở một công ty, file ở một công ty khác, còn AI lại của công ty thứ ba. Chúng nói chuyện với nhau bằng cách nào?"
- slots: {"hook.text": "MCP là gì mà ai cũng nhắc?"}

## Scene 2 — Hứa

- type: title
- duration: 10.8s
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
- duration: 13.5s
- transition_in: xfade
- layout: big, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bắt đầu bằng một phép tính nhỏ. Có ba ứng dụng AI, và bốn dịch vụ: lịch, email, kho file, bảng tính. Nếu mỗi ứng dụng tự viết cách nối riêng với từng dịch vụ, thì ba nhân bốn, cần mười hai bộ nối. Thêm một dịch vụ mới, lại phải viết thêm ba bộ nữa."
- slots: {"board.layout": "big", "board.items": [{"t": "3 × 4", "s": "ứng dụng AI × dịch vụ: lịch, email, file, bảng tính", "c": 1, "at": "bốn dịch vụ"}, {"t": "12", "s": "bộ nối, nếu mỗi cặp một kiểu", "c": "warn", "at": "mười hai bộ nối"}], "board.kicker": "VẤN ĐỀ"}
- beats: "bốn dịch vụ" → hiện 3 × 4; "mười hai bộ nối" → hiện 12

## Scene 5 — Ổ cắm điện

- type: analogy
- duration: 14.4s
- transition_in: xfade
- layout: is-wide, nhãn trái, hình phải
- camera: drift
- voiceover: "Giờ bạn nhìn cái ổ cắm điện trong nhà. Hãng quạt đâu cần biết nhà bạn dùng điện của công ty nào. Mua quạt về, cắm vào là chạy. Được vậy là vì hai bên đã thống nhất với nhau từ trước về hình dạng của ổ cắm. Ứng dụng AI cũng cần một cái ổ cắm chung như thế."
- slots: {"analogy.illustration": ["illus__object__power-socket__v1"], "analogy.label": "Chung một hình dạng ổ cắm", "analogy.kicker": "Giống như"}

## Scene 6 — Chung một chuẩn

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: big, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Khi tất cả dùng chung một kiểu nối, mỗi bên chỉ làm phần của mình một lần. Ba cộng bốn, còn bảy phần, thay vì mười hai. Thêm một dịch vụ mới thì chỉ thêm đúng một phần. Thử với năm ứng dụng và sáu dịch vụ: mỗi cặp một kiểu thì ba mươi bộ nối, chung một chuẩn thì mười một phần."
- slots: {"board.layout": "big", "board.items": [{"t": "3 + 4", "s": "mỗi bên làm phần của mình một lần", "c": 1, "at": "phần của mình một lần"}, {"t": "7", "s": "phần, thay vì 12", "c": "ok", "at": "bảy phần"}], "board.kicker": "CÁCH GIẢI"}
- beats: "phần của mình một lần" → hiện 3 + 4; "bảy phần" → hiện 7
- sound: sfx__ui__ding-success__v1 @ "bảy phần"

## Scene 7 — MCP là chuẩn mở

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "MCP chính là thoả thuận đó, dành cho việc nối ứng dụng AI với dữ liệu và công cụ bên ngoài. Người ta gọi nó là một chuẩn mở. Chuẩn là bản thoả thuận về cách nói chuyện. Mở nghĩa là ai cũng đọc được, và làm theo được. MCP không phải một loại AI mới, bên trong nó không có mô hình nào cả."
- slots: {"board.layout": "cards", "board.items": [{"t": "Chuẩn", "s": "bản thoả thuận về cách nói chuyện", "icon": "scale", "at": "Chuẩn là"}, {"t": "Mở", "s": "ai cũng đọc và làm theo được", "icon": "globe", "at": "Mở nghĩa là"}], "board.title": "MCP là một chuẩn mở"}
- beats: "Chuẩn là" → hiện Chuẩn; "Mở nghĩa là" → hiện Mở

## Scene 8 — Phản ứng không phải AI

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Ủa, MCP không phải AI à?"
- slots: {"react.pose": "thinking", "react.caption": "Ủa, MCP *không phải AI* à?"}

## Scene 9 — Ba bên

- type: board
- duration: 20.1s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong một kết nối có ba bên. Bên thứ nhất là ứng dụng AI, nơi bạn trò chuyện. Bên thứ hai là MCP server, đứng ở giữa, biết nói chuyện theo chuẩn MCP, và biết cách dùng một dịch vụ. Bên thứ ba là dịch vụ thật, nơi giữ dữ liệu, như cuốn lịch hay kho file của bạn. Chữ server nghe như một máy tính lớn ở xa, nhưng ở đây nó chỉ là một chương trình, có thể chạy ngay trên máy bạn."
- slots: {"board.layout": "flow", "board.items": [{"t": "Ứng dụng AI", "s": "nơi bạn trò chuyện", "icon": "chat", "at": "ứng dụng AI"}, {"t": "MCP server", "s": "chương trình đứng giữa", "icon": "plug", "at": "MCP server"}, {"t": "Dịch vụ thật", "s": "nơi giữ dữ liệu của bạn", "icon": "calendar", "at": "dịch vụ thật"}], "board.title": "Ba bên trong một kết nối"}
- beats: "ứng dụng AI" → hiện Ứng dụng AI; "MCP server" → hiện MCP server; "dịch vụ thật" → hiện Dịch vụ thật

## Scene 10 — Server đưa ra gì

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: cards, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Một MCP server có thể đưa ra ba loại thứ. Thứ nhất là công cụ, tức là việc làm được, như tạo một lịch hẹn. Thứ hai là tài nguyên, tức là dữ liệu đọc được, như nội dung một file. Thứ ba là mẫu prompt, những câu lệnh soạn sẵn cho việc hay làm."
- slots: {"board.layout": "cards", "board.items": [{"t": "Công cụ", "s": "việc làm được: tạo lịch hẹn", "icon": "gear", "at": "công cụ"}, {"t": "Tài nguyên", "s": "dữ liệu đọc được: nội dung file", "icon": "file", "at": "tài nguyên"}, {"t": "Mẫu prompt", "s": "câu lệnh soạn sẵn", "icon": "pencil", "at": "mẫu prompt"}], "board.title": "MCP server đưa ra gì?"}
- beats: "công cụ" → hiện Công cụ; "tài nguyên" → hiện Tài nguyên; "mẫu prompt" → hiện Mẫu prompt

## Scene 11 — Một yêu cầu đi thế nào

- type: board
- duration: 19.7s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Trong thực tế, bạn hỏi: chiều mai tôi có rảnh không? Trước đó, ứng dụng đã hỏi server lịch xem có những công cụ gì. Mô hình đọc câu hỏi của bạn, rồi viết: dùng công cụ xem lịch, ngày mai. Ứng dụng gửi yêu cầu tới server, chỗ này có thể hỏi bạn có cho phép không. Server lấy dữ liệu từ lịch thật. Mô hình đọc, rồi trả lời: Bạn bận từ mười bốn tới mười lăm giờ, sau đó rảnh."
- slots: {"board.layout": "flow", "board.items": [{"t": "Hỏi danh sách", "s": "\"anh có công cụ gì?\"", "icon": "question", "at": "có những công cụ gì"}, {"t": "Chọn công cụ", "s": "xem lịch, ngày mai", "icon": "brain", "at": "dùng công cụ xem lịch"}, {"t": "Gửi yêu cầu", "s": "có thể hỏi bạn cho phép", "icon": "key", "at": "gửi yêu cầu"}, {"t": "Lấy dữ liệu", "s": "từ lịch thật", "icon": "calendar", "at": "lấy dữ liệu"}, {"t": "Trả lời", "s": "\"bận 14–15 giờ, sau đó rảnh\"", "icon": "chat", "at": "Bạn bận"}], "board.kicker": "TRONG THỰC TẾ", "board.title": "\"Chiều mai tôi có rảnh không?\""}
- beats: "có những công cụ gì" → hiện Hỏi danh sách; "dùng công cụ xem lịch" → hiện Chọn công cụ; "gửi yêu cầu" → hiện Gửi yêu cầu; "lấy dữ liệu" → hiện Lấy dữ liệu; "Bạn bận" → hiện Trả lời

## Scene 12 — Nhận ra ba bên

- type: board
- duration: 13.8s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Đổi sang một câu khác xem bạn còn nhận ra ba bên không: tháng này tôi tiêu bao nhiêu? Ứng dụng AI là ứng dụng chat, nơi bạn gõ câu hỏi. MCP server là server cho bảng tính. Còn dịch vụ thật là bảng tính chi tiêu của bạn. Đường đi vẫn y như lúc hỏi lịch."
- slots: {"board.layout": "flow", "board.items": [{"t": "Ứng dụng chat", "s": "nơi bạn gõ câu hỏi", "icon": "chat", "at": "ứng dụng chat"}, {"t": "Server bảng tính", "s": "chương trình đứng giữa", "icon": "plug", "at": "server cho bảng tính"}, {"t": "Bảng chi tiêu", "s": "dịch vụ thật, giữ số liệu", "icon": "money", "at": "bảng tính chi tiêu của bạn"}], "board.kicker": "ÁP DỤNG", "board.title": "\"Tháng này tôi tiêu bao nhiêu?\""}
- beats: "ứng dụng chat" → hiện Ứng dụng chat; "server cho bảng tính" → hiện Server bảng tính; "bảng tính chi tiêu của bạn" → hiện Bảng chi tiêu

## Scene 13 — MCP không làm gì

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Có ba điều MCP không làm. Nó không làm mô hình giỏi hơn. Nó đưa dữ liệu tới, còn hiểu đúng hay sai vẫn do mô hình. Nó không bảo đảm server đó tốt, vì chuẩn không nói server do ai viết. Và nó không tự quyết định quyền. Người bấm nút cho phép là bạn."
- slots: {"board.layout": "rows", "board.items": [{"t": "Không làm AI giỏi hơn", "s": "nó chỉ đưa dữ liệu tới", "icon": "brain", "at": "không làm mô hình giỏi hơn"}, {"t": "Không bảo đảm server tốt", "s": "chuẩn không nói ai viết server", "icon": "shield", "at": "không bảo đảm server đó tốt"}, {"t": "Không quyết định thay bạn", "s": "người bấm \"Cho phép\" là bạn", "icon": "key", "at": "không tự quyết định quyền"}], "board.title": "Ba điều MCP không làm"}
- beats: "không làm mô hình giỏi hơn" → hiện Không làm AI giỏi hơn; "không bảo đảm server đó tốt" → hiện Không bảo đảm server tốt; "không tự quyết định quyền" → hiện Không quyết định thay bạn

## Scene 14 — Phản ứng ổ cắm

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Cắm vừa chưa chắc đã an toàn!"
- slots: {"react.pose": "shrug", "react.caption": "Cắm vừa, *chưa chắc* an toàn!"}

## Scene 15 — Câu 1 và 2

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bật một kết nối là cho một chương trình đụng tới dữ liệu của bạn. Nên trước khi bật, hãy hỏi bốn câu. Câu một: ai viết server này? Server độc hại chạy trên máy bạn cũng nguy hiểm như cài phần mềm lạ. Câu hai: nó xin quyền gì? Chỉ cần xem lịch thì đừng cho quyền xoá lịch."
- slots: {"board.layout": "rows", "board.items": [{"t": "1. Ai viết server này?", "s": "ưu tiên bản của chính dịch vụ đó", "icon": "person", "at": "ai viết server này"}, {"t": "2. Nó xin quyền gì?", "s": "cần xem lịch thì đừng cho quyền xoá", "icon": "key", "at": "nó xin quyền gì"}], "board.kicker": "TRƯỚC KHI BẬT"}
- beats: "ai viết server này" → hiện 1. Ai viết server này?; "nó xin quyền gì" → hiện 2. Nó xin quyền gì?

## Scene 16 — Câu 3 và 4

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Câu ba: dữ liệu đi đâu? Nội dung lấy về sẽ được đưa vào mô hình, giống hệt lúc bạn tự dán nó vào chatbot. Câu bốn: nó có đọc nội dung do người lạ viết không? Email và trang web có thể giấu chỉ dẫn lạ. Nguy hiểm nhất là khi cùng lúc có một kết nối gửi được dữ liệu ra ngoài."
- slots: {"board.layout": "rows", "board.items": [{"t": "3. Dữ liệu đi đâu?", "s": "nội dung lấy về được đưa vào mô hình", "icon": "globe", "at": "dữ liệu đi đâu"}, {"t": "4. Có đọc nội dung người lạ không?", "s": "email, trang web có thể giấu chỉ dẫn", "icon": "mail", "at": "do người lạ viết"}], "board.kicker": "TRƯỚC KHI BẬT"}
- beats: "dữ liệu đi đâu" → hiện 3. Dữ liệu đi đâu?; "do người lạ viết" → hiện 4. Có đọc nội dung người lạ kh

## Scene 17 — Áp dụng: thư mục ghi chú

- type: board
- duration: 19.0s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Áp dụng thử: mình muốn hỏi AI về các ghi chú học tập trên máy. Mình lấy server từ trang chính thức, không lấy từ đường dẫn ai đó gửi. Mình chỉ mở đúng thư mục ghi chú, không mở cả ổ đĩa, vì chỗ khác có ảnh căn cước. Và để ý nhé: server chạy trên máy mình, nhưng ghi chú vẫn được gửi tới mô hình trên đám mây. Ghi chú học tập thì mình chấp nhận được."
- slots: {"board.layout": "rows", "board.items": [{"t": "Ai viết: bản từ trang chính thức", "icon": "check", "c": "ok", "at": "trang chính thức"}, {"t": "Quyền: chỉ thư mục ghi chú", "s": "không mở cả ổ đĩa, vì có ảnh căn cước", "icon": "lock", "c": "ok", "at": "đúng thư mục ghi chú"}, {"t": "Dữ liệu: vẫn rời khỏi máy", "s": "server trên máy, mô hình trên đám mây", "icon": "warning", "c": "warn", "at": "vẫn được gửi"}], "board.kicker": "ÁP DỤNG"}
- beats: "trang chính thức" → hiện Ai viết: bản từ trang chính th; "đúng thư mục ghi chú" → hiện Quyền: chỉ thư mục ghi chú; "vẫn được gửi" → hiện Dữ liệu: vẫn rời khỏi máy

## Scene 18 — Phản ứng đám mây

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: is-wide, mascot trái, chữ phải
- camera: drift
- voiceover: "Server ở nhà, dữ liệu vẫn đi!"
- slots: {"react.pose": "surprised", "react.caption": "Server ở nhà, dữ liệu *vẫn đi*!"}

## Scene 19 — Thử ngay

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: chat, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Tới lượt bạn. Có một bài đăng: server này giúp AI đọc, gửi và xoá email, cài một phút là xong. Người đăng thì không rõ là ai. Còn bạn chỉ cần AI tóm tắt thư mới mỗi sáng. Quyền nào bạn thật sự cần, quyền nào thừa? Và bạn có cài không? Bấm dừng video, đi qua bốn câu hỏi rồi mình cùng chữa."
- slots: {"board.layout": "chat", "board.items": [{"t": "\"MCP server này giúp AI đọc, gửi và xoá email, cài một phút là xong.\" (người đăng không rõ là ai)", "who": "ai", "at": "đọc, gửi và xoá email"}, {"t": "Tôi chỉ cần AI tóm tắt thư mới mỗi sáng.", "who": "you", "at": "tóm tắt thư mới"}], "board.kicker": "THỬ NGAY", "board.title": "Có nên cài không?"}
- beats: "đọc, gửi và xoá email" → hiện "MCP server này giúp AI đọc, g; "tóm tắt thư mới" → hiện Tôi chỉ cần AI tóm tắt thư mới

## Scene 20 — Chữa bài

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Bạn chỉ cần quyền đọc. Gửi và xoá là quyền thừa. Có hai điều đáng lo: không biết ai viết server, và thư của người lạ có thể giấu chỉ dẫn, trong khi server lại có quyền gửi. Vậy đừng cài bản này. Hãy tìm kết nối do nhà cung cấp email hoặc ứng dụng AI phát hành, và chỉ bật quyền đọc."
- slots: {"board.layout": "rows", "board.items": [{"t": "Cần: quyền đọc", "icon": "eye", "c": "ok", "at": "quyền đọc"}, {"t": "Thừa: gửi và xoá", "icon": "trash", "c": "err", "at": "Gửi và xoá"}, {"t": "Lo: người lạ viết, thư giấu lệnh", "icon": "warning", "c": "err", "at": "không biết ai viết"}, {"t": "Không cài bản này", "s": "tìm bản của nhà cung cấp email", "icon": "shield", "c": "ok", "at": "đừng cài bản này"}], "board.kicker": "ĐÁP ÁN"}
- beats: "quyền đọc" → hiện Cần: quyền đọc; "Gửi và xoá" → hiện Thừa: gửi và xoá; "không biết ai viết" → hiện Lo: người lạ viết, thư giấu lệ; "đừng cài bản này" → hiện Không cài bản này
- sound: sfx__ui__ding-success__v1 @ "chỉ bật quyền đọc"

## Scene 21 — Kho file câu lạc bộ

- type: board
- duration: 16.9s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Thêm một ca nữa: nối AI với kho file của câu lạc bộ, trong đó có số điện thoại thành viên. Bạn chọn bản do chính kho file đó phát hành. Bạn chỉ bật quyền đọc, cho đúng thư mục cần. Dữ liệu sẽ tới mô hình trên đám mây, nên danh sách số điện thoại phải để ở thư mục khác. Và nhớ xin phép cả nhóm trước khi bật."
- slots: {"board.layout": "rows", "board.items": [{"t": "Bản do chính kho file phát hành", "icon": "check", "c": "ok", "at": "chính kho file đó"}, {"t": "Chỉ quyền đọc, chỉ thư mục cần", "icon": "key", "c": "ok", "at": "chỉ bật quyền đọc"}, {"t": "Số điện thoại: để ở thư mục khác", "s": "vì dữ liệu sẽ tới mô hình trên đám mây", "icon": "lock", "c": "warn", "at": "danh sách số điện thoại"}, {"t": "Xin phép nhóm trước", "icon": "people", "c": 6, "at": "xin phép"}], "board.kicker": "ÁP DỤNG"}
- beats: "chính kho file đó" → hiện Bản do chính kho file phát hàn; "chỉ bật quyền đọc" → hiện Chỉ quyền đọc, chỉ thư mục cần; "danh sách số điện thoại" → hiện Số điện thoại: để ở thư mục kh; "xin phép" → hiện Xin phép nhóm trước

## Scene 22 — Mở ra xem thử

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: flow, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Về nhà, bạn thử mở phần kết nối trong ứng dụng AI mình hay dùng. Nó thường có tên là Kết nối, hoặc Tích hợp. Bạn chọn một kết nối, rồi ghi lại những quyền nó xin. Thấy quyền nào thừa so với việc bạn cần thì bỏ quyền đó đi."
- slots: {"board.layout": "flow", "board.items": [{"t": "Mở phần kết nối", "s": "Connectors, Kết nối, Tích hợp", "icon": "plug", "at": "mở phần kết nối"}, {"t": "Chọn một kết nối", "icon": "eye", "at": "chọn một kết nối"}, {"t": "Ghi lại các quyền", "s": "thừa quyền nào thì bỏ", "icon": "key", "at": "ghi lại"}], "board.kicker": "LÀM NGAY"}
- beats: "mở phần kết nối" → hiện Mở phần kết nối; "chọn một kết nối" → hiện Chọn một kết nối; "ghi lại" → hiện Ghi lại các quyền

## Scene 23 — Tóm lại

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: rows, is-wide, x 160–1760, y 110–870
- camera: drift
- voiceover: "Mình tóm lại. MCP là một chuẩn mở, để nối ứng dụng AI với dữ liệu và công cụ. Có ba bên: ứng dụng AI, MCP server, và dịch vụ thật. Là chuẩn thì không có nghĩa là an toàn, nên hãy hỏi đủ bốn câu trước khi bật. Cho quyền hẹp trước, thiếu thì thêm, và không dùng nữa thì tắt đi."
- slots: {"board.layout": "rows", "board.items": [{"t": "MCP: chuẩn mở nối AI với dữ liệu", "icon": "plug", "at": "chuẩn mở"}, {"t": "Ứng dụng AI, MCP server, dịch vụ", "icon": "people", "at": "Có ba bên"}, {"t": "Chuẩn không có nghĩa là an toàn", "icon": "shield", "at": "không có nghĩa là an toàn"}, {"t": "Quyền hẹp trước, thiếu thì thêm", "icon": "key", "at": "quyền hẹp"}], "board.kicker": "TÓM LẠI"}
- beats: "chuẩn mở" → hiện MCP: chuẩn mở nối AI với dữ li; "Có ba bên" → hiện Ứng dụng AI, MCP server, dịch ; "không có nghĩa là an toàn" → hiện Chuẩn không có nghĩa là an toà; "quyền hẹp" → hiện Quyền hẹp trước, thiếu thì thê

## Scene 24 — Bài tiếp

- type: cta
- duration: 10.6s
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
