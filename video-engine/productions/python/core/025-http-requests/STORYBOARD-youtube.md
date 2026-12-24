---
format: youtube
lesson: tracks/python/core/L1-junior/025-http-requests/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.6s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tỷ giá, thời tiết, đơn hàng đều nằm trên máy người khác và đổi liên tục. Chương trình của bạn lấy chúng về kiểu gì?"
- slots: {"hook.text": "Dữ liệu ở máy khác, lấy sao?"}

## Scene 2 — Hứa

- type: title
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn gửi được yêu cầu GET kèm tham số, đọc JSON trả về, hiểu mã trạng thái, đặt timeout, và tách được ba tình huống hỏng khi gọi mạng. Có code chạy được cho từng trường hợp."
- slots: {"title.kicker": "PYTHON #025", "title.title": "Gọi API cho chắc", "title.sub": "GET → mã trạng thái → timeout → lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — API là gì

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài trước đọc dữ liệu từ file trên máy. Còn API là một địa chỉ mà chương trình khác gọi tới và nhận dữ liệu, thường là JSON. HTTP là cách trình duyệt và chương trình nói chuyện với máy chủ."
- slots: {"board.layout": "flow", "board.title": "API là gì", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "API: địa chỉ cho chương trình", "at": "API là một địa chỉ", "icon": "globe", "c": 1}, {"t": "trả về JSON", "at": "thường là JSON", "icon": "file", "c": 2}, {"t": "HTTP: cách nói chuyện", "at": "HTTP là cách", "icon": "chat", "c": "ok"}]}
- beats: "API là một địa chỉ" → API: địa chỉ cho chương trình; "thường là JSON" → trả về JSON; "HTTP là cách" → HTTP: cách nói chuyện

## Scene 5 — Đọc một địa chỉ

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một địa chỉ gồm ba phần. Máy chủ, ví dụ 127.0.0.1 cổng tám không hai lăm, tức là chính máy bạn. Đường dẫn gạch chéo books. Và tham số đứng sau dấu hỏi, ví dụ author bằng Lan. Đổi tên sau dấu bằng là đổi người cần tìm."
- slots: {"board.layout": "rows", "board.title": "Đọc một địa chỉ", "board.kicker": "BA PHẦN", "board.items": [{"t": "127.0.0.1:8025: máy chủ", "at": "Máy chủ", "icon": "globe", "c": 1}, {"t": "/books: đường dẫn", "at": "Đường dẫn", "icon": "file", "c": 2}, {"t": "?author=Lan: tham số", "at": "tham số đứng sau", "icon": "key", "c": 3}]}
- beats: "Máy chủ" → 127.0.0.1:8025: máy chủ; "Đường dẫn" → /books: đường dẫn; "tham số đứng sau" → ?author=Lan: tham số

## Scene 6 — Yêu cầu và phản hồi

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mỗi lượt gồm một yêu cầu gửi đi và một phản hồi trả về. GET là loại yêu cầu cho tôi xem, không thay đổi dữ liệu gì trên máy chủ. Trong bài này ta chỉ dùng đúng loại GET đó."
- slots: {"board.layout": "flow", "board.title": "Yêu cầu và phản hồi", "board.kicker": "MỘT LƯỢT", "board.items": [{"t": "yêu cầu đi", "at": "yêu cầu gửi đi", "icon": "plug", "c": 1}, {"t": "phản hồi về", "at": "phản hồi trả về", "icon": "chat", "c": 2}, {"t": "GET: chỉ xem", "at": "GET là loại", "icon": "eye", "c": "ok"}]}
- beats: "yêu cầu gửi đi" → yêu cầu đi; "phản hồi trả về" → phản hồi về; "GET là loại" → GET: chỉ xem

## Scene 7 — API chạy trên máy

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Để kết quả lần nào cũng giống nhau, ta gọi một API nhỏ chạy ngay trên máy, file fake api. Tạo dự án bằng uv init, thêm thư viện bằng uv add httpx, rồi mở terminal riêng cho máy chủ."
- slots: {"board.layout": "rows", "board.title": "API chạy trên máy", "board.kicker": "CHUẨN BỊ", "board.items": [{"t": "uv init --no-package", "at": "uv init", "icon": "file", "c": 1}, {"t": "uv add httpx", "at": "uv add httpx", "icon": "plug", "c": 2}, {"t": "python3 fake_api.py", "at": "terminal riêng", "icon": "gear", "c": 3}]}
- beats: "uv init" → uv init --no-package; "uv add httpx" → uv add httpx; "terminal riêng" → python3 fake_api.py

## Scene 8 — Đoán ghép tham số

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn muốn tìm tác giả tên Lan và Minh, viết bằng dấu và. Nếu tự ghép địa chỉ bằng f-string, máy chủ có nhận đúng nguyên cái tên đó không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ghép tham số", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "author = \"Lan & Minh\"", "at": "viết bằng dấu và", "icon": "person", "c": 1}, {"t": "f\"?author={author}\"", "at": "bằng f-string", "icon": "pencil", "c": 6}, {"t": "Máy chủ nhận đúng?", "at": "có nhận đúng", "icon": "question", "c": 6}]}
- beats: "viết bằng dấu và" → author = "Lan & Minh"; "bằng f-string" → f"?author={author}"; "có nhận đúng" → Máy chủ nhận đúng?

## Scene 9 — Dùng params

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Dấu và trong địa chỉ có nghĩa là bắt đầu một tham số mới, nên tên bị cắt. Đưa dict vào params thì httpx tự mã hoá ký tự đặc biệt, giá trị đến nơi còn nguyên. Dấu thăng còn làm mất luôn phần đứng sau nó."
- slots: {"board.layout": "versus", "board.title": "Dùng params", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "f-string", "at": "Dấu và trong địa chỉ", "icon": "cross", "c": "err", "l": ["& cắt tên làm hai"]}, {"t": "params=dict", "at": "Đưa dict vào params", "icon": "check", "c": "ok", "l": ["tự mã hoá", "giữ nguyên tên"]}]}
- beats: "Dấu và trong địa chỉ" → f-string; "Đưa dict vào params" → params=dict

## Scene 10 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu nhỏ cắt đôi cái tên!"
- slots: {"react.pose": "oops", "react.caption": "Một *dấu nhỏ*, cắt đôi tên!"}

## Scene 11 — Mã trạng thái

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phản hồi nào cũng có một mã. Nhóm hai trăm là thành công. Nhóm bốn trăm là yêu cầu sai, lỗi phía mình, như bốn trăm lẻ bốn không có. Nhóm năm trăm là máy chủ hỏng, lỗi phía họ."
- slots: {"board.layout": "rows", "board.title": "Mã trạng thái", "board.kicker": "BA NHÓM", "board.items": [{"t": "2xx: thành công", "at": "Nhóm hai trăm", "icon": "check", "c": "ok"}, {"t": "4xx: lỗi phía mình", "at": "Nhóm bốn trăm", "icon": "warning", "c": "warn"}, {"t": "5xx: máy chủ hỏng", "at": "Nhóm năm trăm", "icon": "cross", "c": "err"}]}
- beats: "Nhóm hai trăm" → 2xx: thành công; "Nhóm bốn trăm" → 4xx: lỗi phía mình; "Nhóm năm trăm" → 5xx: máy chủ hỏng

## Scene 12 — Đoán mã đáng thử lại

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có hai lời gọi hỏng. Một lời nhận mã bốn trăm lẻ bốn, lời kia nhận năm trăm lẻ ba. Gọi lại y hệt một lúc sau, lời nào có cơ may thành công?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán mã đáng thử lại", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "404", "at": "bốn trăm lẻ bốn", "icon": "data", "c": 1}, {"t": "503", "at": "năm trăm lẻ ba", "icon": "data", "c": 2}, {"t": "Lời nào đáng gọi lại?", "at": "lời nào có cơ may", "icon": "question", "c": 6}]}
- beats: "bốn trăm lẻ bốn" → 404; "năm trăm lẻ ba" → 503; "lời nào có cơ may" → Lời nào đáng gọi lại?

## Scene 13 — Đáp án thử lại

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Năm trăm lẻ ba. Đó là máy chủ đang bận hay hỏng tạm thời, chờ một chút có thể được. Còn bốn trăm lẻ bốn thì địa chỉ hoặc mã sai, gọi lại bao nhiêu lần vẫn là không có."
- slots: {"board.layout": "versus", "board.title": "Đáp án thử lại", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "503", "at": "Đó là máy chủ", "icon": "repeat", "c": "ok", "l": ["tạm thời", "đáng thử lại"]}, {"t": "404", "at": "Còn bốn trăm", "icon": "cross", "c": "err", "l": ["mình sai", "thử lại vô ích"]}]}
- beats: "Đó là máy chủ" → 503; "Còn bốn trăm" → 404

## Scene 14 — raise_for_status

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "httpx coi mã lỗi vẫn là một phản hồi hợp lệ. Muốn mã bốn trăm và năm trăm thành ngoại lệ thì gọi response chấm raise for status. Mã hai trăm thì dòng đó im lặng cho qua. Không gọi thì chương trình cứ thế đi tiếp."
- slots: {"board.layout": "flow", "board.title": "raise_for_status", "board.kicker": "BIẾN MÃ THÀNH LỖI", "board.items": [{"t": "mã lỗi vẫn là phản hồi", "at": "vẫn là một phản hồi", "icon": "chat", "c": 1}, {"t": "raise_for_status()", "at": "response chấm raise", "icon": "warning", "c": "warn"}, {"t": "200: cho qua", "at": "Mã hai trăm", "icon": "check", "c": "ok"}]}
- beats: "vẫn là một phản hồi" → mã lỗi vẫn là phản hồi; "response chấm raise" → raise_for_status(); "Mã hai trăm" → 200: cho qua

## Scene 15 — Đoán thứ tự ba dòng

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có ba việc: response chấm json, httpx chấm get, và raise for status. Xếp chúng theo thứ tự nào trong hàm, và vì sao phải đúng thứ tự đó?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thứ tự ba dòng", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "response.json()", "at": "response chấm json", "icon": "file", "c": 1}, {"t": "httpx.get(...)", "at": "httpx chấm get", "icon": "globe", "c": 2}, {"t": "raise_for_status()", "at": "raise for status", "icon": "warning", "c": 3}, {"t": "Thứ tự nào?", "at": "Xếp chúng theo", "icon": "question", "c": 6}]}
- beats: "response chấm json" → response.json(); "httpx chấm get" → httpx.get(...); "raise for status" → raise_for_status(); "Xếp chúng theo" → Thứ tự nào?

## Scene 16 — Đáp án thứ tự

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "get trước, rồi raise for status, cuối cùng mới json. Phải có phản hồi thì mới kiểm được, và phải chắc là thành công rồi mới đọc nội dung, kẻo đọc nhầm một thông báo lỗi. Bỏ bước giữa thì câu báo lỗi của máy chủ cũng bị đọc như dữ liệu thật."
- slots: {"board.layout": "big", "board.title": "Đáp án thứ tự", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "get→kiểm", "s": "rồi mới json()", "at": "get trước", "c": "ok"}]}
- beats: "get trước" → get→kiểm
- sound: sfx__ui__ding-success__v1 @ "get trước"

## Scene 17 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đúng thứ tự thì mới đọc được!"
- slots: {"react.pose": "point", "react.caption": "Đúng *thứ tự*!"}

## Scene 18 — search_books

- type: code
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là search books. Một lời gọi get kèm params và timeout, rồi kiểm trạng thái, rồi lấy danh sách books từ JSON. Địa chỉ gốc để riêng trong BASE URL, vì khi chạy thật nó sẽ khác. Muốn tìm người khác chỉ cần đổi tham số khi gọi hàm."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/search_books.py", "code.highlight": "6-9", "code.lang": "python"}

## Scene 19 — Chạy tìm sách

- type: terminal
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy search books bằng uv run. Máy chủ trả hai cuốn của Lan, mỗi cuốn một dòng gồm tên và năm. Sách của Minh không có ở đây vì tham số author đã lọc ngay ở phía máy chủ. Muốn chạy được thì máy chủ phải đang bật."
- slots: {"terminal.command": "uv run search_books.py", "terminal.stdout": "Số sách: 2\n- Học Python (2024)\n- Học SQL (2025)"}

## Scene 20 — Đoán vì sao trả list

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hàm search books trả về danh sách sách, chứ không trả về nguyên đối tượng response. Trả response thì người gọi có nhiều thông tin hơn. Sao không làm vậy?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao trả list", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "return ...[\"books\"]", "at": "trả về danh sách", "icon": "file", "c": 1}, {"t": "return response?", "at": "nguyên đối tượng", "icon": "question", "c": 6}, {"t": "Sao không?", "at": "Sao không làm vậy", "icon": "question", "c": 6}]}
- beats: "trả về danh sách" → return ...["books"]; "nguyên đối tượng" → return response?; "Sao không làm vậy" → Sao không?

## Scene 21 — Đáp án trả list

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vì chỗ gọi chỉ cần dữ liệu. Mọi chi tiết HTTP nằm gọn trong một hàm, nên đổi địa chỉ, đổi thư viện hay viết bài kiểm tra đều dễ, phần còn lại của chương trình không hay biết. Người đọc chỉ thấy một lời tìm sách."
- slots: {"board.layout": "big", "board.title": "Đáp án trả list", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Gọn", "s": "HTTP nằm một chỗ", "at": "Vì chỗ gọi", "c": "ok"}]}
- beats: "Vì chỗ gọi" → Gọn
- sound: sfx__ui__ding-success__v1 @ "Vì chỗ gọi"

## Scene 22 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gọn một chỗ, đỡ lo cả chương trình!"
- slots: {"react.pose": "point", "react.caption": "Gọn *một chỗ*!"}

## Scene 23 — Đoán thời gian chờ

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy chủ nhận yêu cầu rồi im luôn. Bạn gọi httpx chấm get mà không ghi timeout. Chương trình chờ mãi mãi, hay tự bỏ cuộc sau một lúc? Nếu có thì sau bao lâu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thời gian chờ", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "máy chủ im", "at": "rồi im luôn", "icon": "warning", "c": 6}, {"t": "không ghi timeout", "at": "không ghi timeout", "icon": "pencil", "c": 1}, {"t": "Chờ bao lâu?", "at": "sau bao lâu", "icon": "question", "c": 6}]}
- beats: "rồi im luôn" → máy chủ im; "không ghi timeout" → không ghi timeout; "sau bao lâu" → Chờ bao lâu?

## Scene 24 — Đáp án thời gian chờ

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "httpx tự bỏ cuộc sau năm giây, đó là mặc định của nó. Nhưng nên ghi rõ timeout theo việc đang làm, để người đọc code biết lời gọi này chịu chờ bao lâu. Máy chủ treo mà không giới hạn thì chương trình cũng treo theo."
- slots: {"board.layout": "big", "board.title": "Đáp án thời gian chờ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "5 giây", "s": "nên ghi rõ timeout", "at": "httpx tự bỏ cuộc", "c": "ok"}]}
- beats: "httpx tự bỏ cuộc" → 5 giây
- sound: sfx__ui__ding-success__v1 @ "httpx tự bỏ cuộc"

## Scene 25 — Đoán có chung một loại

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba chuyện: rút dây mạng, máy chủ trả bốn trăm lẻ một và bạn gọi raise for status, và nhận một trang HTML rồi gọi json. Theo bạn ba chuyện này ném ra cùng một loại ngoại lệ không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán có chung một loại", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "rút dây mạng", "at": "rút dây mạng", "icon": "plug", "c": 1}, {"t": "401 + raise", "at": "bốn trăm lẻ một", "icon": "lock", "c": 2}, {"t": "HTML + json()", "at": "trang HTML", "icon": "file", "c": 3}, {"t": "Cùng loại?", "at": "cùng một loại", "icon": "question", "c": 6}]}
- beats: "rút dây mạng" → rút dây mạng; "bốn trăm lẻ một" → 401 + raise; "trang HTML" → HTML + json(); "cùng một loại" → Cùng loại?

## Scene 26 — Ba loại hỏng

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba loại khác nhau. Không có phản hồi nào thì là RequestError, gồm cả quá giờ. Có phản hồi báo lỗi thì raise for status ném HTTPStatusError. Còn phản hồi hai trăm mà không phải JSON thì là JSONDecodeError. Mỗi loại cần một cách xử lý riêng."
- slots: {"board.layout": "cards", "board.title": "Ba loại hỏng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "RequestError", "s": "không có phản hồi", "at": "là RequestError", "icon": "plug"}, {"t": "HTTPStatusError", "s": "phản hồi báo lỗi", "at": "ném HTTPStatusError", "icon": "warning"}, {"t": "JSONDecodeError", "s": "không phải JSON", "at": "là JSONDecodeError", "icon": "file"}]}
- beats: "là RequestError" → RequestError; "ném HTTPStatusError" → HTTPStatusError; "là JSONDecodeError" → JSONDecodeError

## Scene 27 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hỏng cũng có ba kiểu khác nhau!"
- slots: {"react.pose": "point", "react.caption": "Hỏng cũng *ba kiểu*!"}

## Scene 28 — Đoán ba câu trả lời

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm. describe book đặt timeout nửa giây và bắt hai loại lỗi. Gọi sách một, sách chín mươi chín, và sách slow mất hai giây mới trả lời. Ba câu in ra là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán ba câu trả lời", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "sách 1: có", "at": "Gọi sách một", "icon": "file", "c": 1}, {"t": "sách 99: không có", "at": "sách chín mươi chín", "icon": "warning", "c": 2}, {"t": "slow: 2 giây", "at": "sách slow", "icon": "repeat", "c": 3}, {"t": "Ba câu gì?", "at": "Ba câu in ra", "icon": "question", "c": 6}]}
- beats: "Gọi sách một" → sách 1: có; "sách chín mươi chín" → sách 99: không có; "sách slow" → slow: 2 giây; "Ba câu in ra" → Ba câu gì?

## Scene 29 — describe_book

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tên sách, rồi Máy chủ báo lỗi bốn trăm lẻ bốn, rồi Không kết nối được. Sách slow mất hai giây, vượt nửa giây nên bị cắt, và quá giờ nằm trong nhóm RequestError. Hai except cho hai cách xử lý."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/we_do_safe_get.py", "code.highlight": "6-14,17-18", "code.lang": "python", "code.output": "Học Python\nMáy chủ báo lỗi 404\nKhông kết nối được, thử lại sau"}

## Scene 30 — Đoán quên kiểm trạng thái

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi hay gặp. Một đoạn gọi sách chín mươi chín rồi in thẳng trường title của JSON, không kiểm gì. Máy chủ trả bốn trăm lẻ bốn. Thông báo lỗi sẽ nói gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán quên kiểm trạng thái", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "GET /books/99", "at": "gọi sách chín mươi chín", "icon": "globe", "c": 1}, {"t": "json()[\"title\"]", "at": "trường title", "icon": "pencil", "c": 6}, {"t": "Lỗi nói gì?", "at": "sẽ nói gì", "icon": "question", "c": 6}]}
- beats: "gọi sách chín mươi chín" → GET /books/99; "trường title" → json()["title"]; "sẽ nói gì" → Lỗi nói gì?

## Scene 31 — Quên kiểm trạng thái

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nó nói Key Error title, không nhắc gì tới bốn trăm lẻ bốn. Máy chủ trả về một JSON chỉ có trường error, chương trình vẫn đi tiếp và hỏng ở dòng sau. Thêm raise for status ngay sau lời gọi."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/broken_no_status_check.py", "code.highlight": "3-4", "code.lang": "python", "code.output": "KeyError: 'title'"}

## Scene 32 — Đoán cách xem thật

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Địa chỉ gạch chéo page trả mã hai trăm, nên raise for status im lặng, nhưng response chấm json vẫn hỏng. Muốn biết máy chủ thật sự gửi gì, bạn in thứ gì ra?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cách xem thật", "board.kicker": "TÌM LỖI", "board.items": [{"t": "GET /page: 200", "at": "gạch chéo page", "icon": "globe", "c": 1}, {"t": "json() hỏng", "at": "vẫn hỏng", "icon": "cross", "c": 6}, {"t": "In gì ra?", "at": "in thứ gì", "icon": "question", "c": 6}]}
- beats: "gạch chéo page" → GET /page: 200; "vẫn hỏng" → json() hỏng; "in thứ gì" → In gì ra?

## Scene 33 — Không phải JSON

- type: code
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In response chấm text. Ở đây bạn sẽ thấy một trang web, không phải JSON, nên json báo lỗi ngay ký tự đầu tiên. Hay gặp khi gõ nhầm địa chỉ trang web thay cho địa chỉ API. Mã hai trăm chỉ nói máy chủ trả lời được, không hứa đó là JSON."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/broken_not_json.py", "code.highlight": "3-4", "code.lang": "python", "code.output": "json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)"}

## Scene 34 — Đoán thiếu http

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn gõ địa chỉ 127.0.0.1 cổng tám không hai lăm gạch chéo books, không có http ở đầu, giống hệt cách gõ trên trình duyệt. httpx có tự thêm giúp bạn không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thiếu http", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "\"127.0.0.1:8025/books\"", "at": "Bạn gõ địa chỉ", "icon": "pencil", "c": 6}, {"t": "thiếu http://", "at": "không có http", "icon": "warning", "c": "warn"}, {"t": "Tự thêm không?", "at": "tự thêm giúp", "icon": "question", "c": 6}]}
- beats: "Bạn gõ địa chỉ" → "127.0.0.1:8025/books"; "không có http" → thiếu http://; "tự thêm giúp" → Tự thêm không?

## Scene 35 — Thiếu giao thức

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Nó báo UnsupportedProtocol. Trình duyệt tự thêm http cho bạn, còn thư viện thì không, nên phải ghi đủ. Với API trên Internet luôn dùng https, vì http gửi dữ liệu không mã hoá. Lỗi nổ ngay ở lời gọi get."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/broken_no_protocol.py", "code.highlight": "3", "code.lang": "python", "code.output": "httpx.UnsupportedProtocol: Request URL is missing an 'http://' or 'https://' protocol."}

## Scene 36 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thư viện không đoán giúp bạn!"
- slots: {"react.pose": "shrug", "react.caption": "Thư viện *không đoán* giúp!"}

## Scene 37 — Đoán vòng lặp thử lại

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một đoạn viết while True, gọi địa chỉ, và chỉ break khi mã trạng thái là hai trăm. Trông rất kiên trì. Trong trường hợp nào nó chạy mãi không dừng?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vòng lặp thử lại", "board.kicker": "TÌM LỖI", "board.items": [{"t": "while True:", "at": "viết while True", "icon": "repeat", "c": 1}, {"t": "break khi 200", "at": "chỉ break khi", "icon": "data", "c": 2}, {"t": "Khi nào chạy mãi?", "at": "nó chạy mãi", "icon": "question", "c": 6}]}
- beats: "viết while True" → while True:; "chỉ break khi" → break khi 200; "nó chạy mãi" → Khi nào chạy mãi?

## Scene 38 — Đáp án vòng lặp

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi máy chủ luôn trả mã khác hai trăm, ví dụ bốn trăm lẻ bốn. Phải giới hạn số lần bằng for attempt in range, để hết lượt là vòng lặp tự dừng, rồi báo lỗi cho người dùng. Ví dụ range ba thì thử nhiều nhất ba lần."
- slots: {"board.layout": "big", "board.title": "Đáp án vòng lặp", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Luôn khác 200", "s": "giới hạn số lần thử", "at": "Khi máy chủ", "c": "ok"}]}
- beats: "Khi máy chủ" → Luôn khác 200
- sound: sfx__ui__ding-success__v1 @ "Khi máy chủ"

## Scene 39 — Tự làm in mã

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. In mã trạng thái của ba đường dẫn: books một, books chín mươi chín, và broken, mà không để ngoại lệ nào ném ra. Bạn đọc thuộc tính nào, và ra ba số gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm in mã", "board.kicker": "TỰ LÀM", "board.items": [{"t": "/books/1", "at": "books một", "icon": "file", "c": 1}, {"t": "/books/99", "at": "books chín mươi chín", "icon": "file", "c": 2}, {"t": "/broken", "at": "và broken", "icon": "warning", "c": 3}, {"t": "Ba số gì?", "at": "ra ba số gì", "icon": "question", "c": 6}]}
- beats: "books một" → /books/1; "books chín mươi chín" → /books/99; "và broken" → /broken; "ra ba số gì" → Ba số gì?

## Scene 40 — Đáp án in mã

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đọc status code, được hai trăm, bốn trăm lẻ bốn và năm trăm. Không gọi raise for status thì không có ngoại lệ nào, chương trình chỉ đọc con số trên phản hồi rồi đi tiếp sang đường dẫn kế."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/you_do_1_status.py", "code.highlight": "1-4", "code.lang": "python", "code.output": "200\n404\n500"}

## Scene 41 — Tự làm sách mới nhất

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài tiếp. Gọi books không kèm tham số để lấy mọi cuốn, rồi in tên cuốn mới nhất. Trong ba cuốn năm hai mươi tư, hai lăm, hai sáu, bạn chọn cuốn mới nhất bằng hàm nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm sách mới nhất", "board.kicker": "TỰ LÀM", "board.items": [{"t": "GET /books", "at": "không kèm tham số", "icon": "globe", "c": 1}, {"t": "2024, 2025, 2026", "at": "Trong ba cuốn", "icon": "data", "c": 2}, {"t": "Hàm nào?", "at": "bằng hàm nào", "icon": "question", "c": 6}]}
- beats: "không kèm tham số" → GET /books; "Trong ba cuốn" → 2024, 2025, 2026; "bằng hàm nào" → Hàm nào?

## Scene 42 — Đáp án sách mới nhất

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng max với key là năm, giống cách dùng key của sorted. Không có tham số author thì máy chủ trả đủ ba cuốn. Cuốn năm hai sáu là Học Redis. Vẫn kiểm trạng thái trước khi đọc JSON. Nó trả về cả cuốn sách, ta lấy title."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/you_do_2_newest.py", "code.highlight": "3-6", "code.lang": "python", "code.output": "Học Redis"}

## Scene 43 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba cuốn, chọn một trong một dòng!"
- slots: {"react.pose": "point", "react.caption": "Chọn bằng *một dòng*!"}

## Scene 44 — Tự làm thử lại

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. flaky báo năm trăm lẻ ba hai lần đầu, lần thứ ba mới được. Viết get with retry thử tối đa ba lần, gặp lỗi bốn trăm thì báo ngay. Điều kiện break là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm thử lại", "board.kicker": "TỰ LÀM", "board.items": [{"t": "/flaky: 503, 503, ok", "at": "hai lần đầu", "icon": "repeat", "c": 1}, {"t": "tối đa 3 lần", "at": "thử tối đa ba", "icon": "data", "c": 2}, {"t": "break khi nào?", "at": "Điều kiện break", "icon": "question", "c": 6}]}
- beats: "hai lần đầu" → /flaky: 503, 503, ok; "thử tối đa ba" → tối đa 3 lần; "Điều kiện break" → break khi nào?

## Scene 45 — Đáp án thử lại

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "break khi mã nhỏ hơn năm trăm, tức là không phải lỗi máy chủ. Thành công hay lỗi bốn trăm đều thoát vòng, rồi raise for status lo phần báo lỗi. Ta thấy hai dòng năm trăm lẻ ba rồi chữ ok."
- slots: {"code.file": "tracks/python/core/L1-junior/025-http-requests/code/you_do_3_retry.py", "code.highlight": "4-11,14", "code.lang": "python", "code.output": "Lần 1: 503\nLần 2: 503\nok"}

## Scene 46 — Ôn nhanh

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Sau lời gọi get thì làm gì trước khi đọc JSON? Lỗi nhóm nào đáng thử lại? Và lời gọi mạng nào cũng nên có thêm gì? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Trước json() làm gì?", "at": "trước khi đọc JSON", "icon": "question", "c": 1}, {"t": "Nhóm nào thử lại?", "at": "đáng thử lại", "icon": "question", "c": 2}, {"t": "Nên có thêm gì?", "at": "nên có thêm gì", "icon": "question", "c": 3}]}
- beats: "trước khi đọc JSON" → Trước json() làm gì?; "đáng thử lại" → Nhóm nào thử lại?; "nên có thêm gì" → Nên có thêm gì?

## Scene 47 — Tóm lại

- type: summary
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. get, rồi raise for status, rồi json. Lỗi bốn trăm là mình, năm trăm là họ. Lời gọi nào cũng đặt timeout. Không phản hồi là RequestError, phản hồi báo lỗi là HTTPStatusError. Chỉ thử lại lỗi tạm thời."
- slots: {"summary.points": ["get → raise_for_status → json", "4xx: mình; 5xx: máy chủ", "Luôn đặt timeout", "Chỉ thử lại lỗi tạm thời"]}

## Scene 48 — Bài tiếp

- type: cta
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chương trình của bạn đã lấy được dữ liệu từ xa. Nhưng khi nó chạy sai mà không rõ vì đâu, bạn lần ra nguyên nhân theo cách nào? Bài tiếp theo: gỡ lỗi có phương pháp. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Gỡ lỗi có phương pháp"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 16 | sfx__ui__ding-success__v1 | "get trước" |
| 21 | sfx__ui__ding-success__v1 | "Vì chỗ gọi" |
| 24 | sfx__ui__ding-success__v1 | "httpx tự bỏ cuộc" |
| 38 | sfx__ui__ding-success__v1 | "Khi máy chủ" |
