---
format: youtube
lesson: tracks/python/core/L1-junior/022-virtualenv-and-pip/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dự án A cần thư viện bản một, dự án B lại cần bản hai của chính thư viện đó. Cả hai nằm trên cùng một máy. Cài kiểu gì?"
- slots: {"hook.text": "Hai dự án, hai phiên bản?"}

## Scene 2 — Hứa

- type: title
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn tạo, kích hoạt và thoát được môi trường ảo, cài và gỡ package bằng pip, ghi lại danh sách vào requirements, và gỡ được lỗi không tìm thấy module. Ví dụ chính là một dự án cần thư viện httpx."
- slots: {"title.kicker": "PYTHON #022", "title.title": "Mỗi dự án một góc riêng", "title.sub": "venv → pip → requirements → lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Package và pip

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thư viện chuẩn có sẵn theo Python, còn rất nhiều thư viện do người khác viết được đăng ở trang pypi chấm org. Một thư viện đóng gói để cài gọi là package, và pip là công cụ đi kèm Python để tải và cài chúng."
- slots: {"board.layout": "flow", "board.title": "Package và pip", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "pypi.org", "at": "trang pypi", "icon": "search", "c": 1}, {"t": "package", "at": "gọi là package", "icon": "file", "c": 2}, {"t": "pip: tải và cài", "at": "pip là công cụ", "icon": "plug", "c": "ok"}]}
- beats: "trang pypi" → pypi.org; "gọi là package" → package; "pip là công cụ" → pip: tải và cài

## Scene 5 — Đoán cài chung

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trở lại hai dự án. Bạn cài tất cả vào một chỗ chung trên máy: trước là thư viện bản một cho dự án A, sau là bản hai cho dự án B. Theo bạn dự án A còn chạy được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cài chung", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "A cần bản 1", "at": "bản một cho dự án A", "icon": "file", "c": 1}, {"t": "B cần bản 2", "at": "bản hai cho dự án B", "icon": "file", "c": 2}, {"t": "A còn chạy?", "at": "còn chạy được không", "icon": "question", "c": 6}]}
- beats: "bản một cho dự án A" → A cần bản 1; "bản hai cho dự án B" → B cần bản 2; "còn chạy được không" → A còn chạy?

## Scene 6 — Đáp án cài chung

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Có thể hỏng. Cài chung một chỗ thì bản sau đè bản trước, nên dự án A giờ nhận bản hai mà nó không được viết cho. Một trong hai dự án sẽ gặp lỗi, và khó lần ra vì sao."
- slots: {"board.layout": "big", "board.title": "Đáp án cài chung", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Hỏng", "s": "bản sau đè bản trước", "at": "Có thể hỏng", "c": "ok"}]}
- beats: "Có thể hỏng" → Hỏng
- sound: sfx__ui__ding-success__v1 @ "Có thể hỏng"

## Scene 7 — Đoán Ubuntu

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trên Ubuntu, bạn chưa tạo gì cả, gõ thẳng pip install httpx vào Python của máy. Gói được cài như thường, hay hệ điều hành làm gì khác? Bấm dừng và đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán Ubuntu", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "Ubuntu, chưa có .venv", "at": "Trên Ubuntu", "icon": "warning", "c": 6}, {"t": "pip install httpx", "at": "gõ thẳng pip", "icon": "pencil", "c": 1}, {"t": "Cài được không?", "at": "được cài như thường", "icon": "question", "c": 6}]}
- beats: "Trên Ubuntu" → Ubuntu, chưa có .venv; "gõ thẳng pip" → pip install httpx; "được cài như thường" → Cài được không?

## Scene 8 — Hệ điều hành chặn

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bị chặn, với dòng error externally managed environment. Ubuntu và Debian dùng chính Python đó cho công cụ của mình, nên không cho pip chen vào. Đừng thêm tuỳ chọn break system packages, nó bỏ luôn lớp bảo vệ. Cách đúng là tạo môi trường ảo."
- slots: {"board.layout": "chat", "board.title": "Hệ điều hành chặn", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "error: externally-managed-environment", "at": "Bị chặn", "who": "ai", "mark": "err"}, {"t": "Python của hệ thống", "at": "dùng chính Python đó", "who": "ai"}, {"t": "đừng --break-system-packages", "at": "Đừng thêm", "who": "you"}]}
- beats: "Bị chặn" → error: externally-managed-environment; "dùng chính Python đó" → Python của hệ thống; "Đừng thêm" → đừng --break-system-packages
- sound: sfx__ui__error-buzz__v1 @ "Bị chặn"

## Scene 9 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy giữ nhà cũng kỹ thật!"
- slots: {"react.pose": "shrug", "react.caption": "Máy *giữ nhà* kỹ thật!"}

## Scene 10 — Tạo và kích hoạt

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong thư mục dự án, gõ python3 gạch m venv chấm venv để tạo. Gõ source rồi đường dẫn tới activate để kích hoạt. Xong việc thì gõ deactivate để thoát ra. Ubuntu báo thiếu ensurepip thì cài gói python3 venv."
- slots: {"board.layout": "rows", "board.title": "Tạo và kích hoạt", "board.kicker": "LINUX, MACOS", "board.items": [{"t": "python3 -m venv .venv", "at": "để tạo", "icon": "file", "c": 1}, {"t": "source .venv/bin/activate", "at": "để kích hoạt", "icon": "key", "c": "ok"}, {"t": "deactivate", "at": "gõ deactivate", "icon": "cross", "c": 2}]}
- beats: "để tạo" → python3 -m venv .venv; "để kích hoạt" → source .venv/bin/activate; "gõ deactivate" → deactivate

## Scene 11 — Trên Windows

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trên Windows dùng PowerShell. Lệnh tạo là py gạch m venv chấm venv. Lệnh kích hoạt nằm trong thư mục Scripts, tên là Activate chấm ps1. Còn lệnh thoát thì giống hệt, vẫn là deactivate. Hai hệ chỉ khác nhau cách gọi."
- slots: {"board.layout": "rows", "board.title": "Trên Windows", "board.kicker": "POWERSHELL", "board.items": [{"t": "py -m venv .venv", "at": "Lệnh tạo", "icon": "file", "c": 1}, {"t": ".venv\\Scripts\\Activate.ps1", "at": "Lệnh kích hoạt", "icon": "key", "c": "ok"}, {"t": "deactivate", "at": "lệnh thoát", "icon": "cross", "c": 2}]}
- beats: "Lệnh tạo" → py -m venv .venv; "Lệnh kích hoạt" → .venv\Scripts\Activate.ps1; "lệnh thoát" → deactivate

## Scene 12 — Kích hoạt đổi gì

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kích hoạt xong, đầu dòng lệnh hiện chữ .venv trong ngoặc. Từ đó lệnh python và pip trỏ vào thư mục của môi trường, không còn trỏ vào Python của máy. Nhìn chữ trong ngoặc đó là biết mình đang ở đâu."
- slots: {"board.layout": "flow", "board.title": "Kích hoạt đổi gì", "board.kicker": "BÊN TRONG", "board.items": [{"t": "(.venv) ở đầu dòng", "at": "đầu dòng lệnh", "icon": "eye", "c": 1}, {"t": "trỏ vào .venv", "at": "lệnh python và pip", "icon": "plug", "c": "ok"}, {"t": "nhìn là biết", "at": "Nhìn chữ", "icon": "search"}]}
- beats: "đầu dòng lệnh" → (.venv) ở đầu dòng; "lệnh python và pip" → trỏ vào .venv; "Nhìn chữ" → nhìn là biết

## Scene 13 — Đoán terminal mới

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã kích hoạt, cài xong, rồi đóng máy đi ăn. Quay lại mở một cửa sổ terminal mới ở đúng thư mục dự án. Môi trường ảo có còn đang kích hoạt không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán terminal mới", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "đã kích hoạt hôm trước", "at": "đã kích hoạt, cài xong", "icon": "file", "c": 1}, {"t": "mở terminal mới", "at": "cửa sổ terminal mới", "icon": "pencil", "c": 6}, {"t": "Còn kích hoạt?", "at": "có còn đang kích hoạt", "icon": "question", "c": 6}]}
- beats: "đã kích hoạt, cài xong" → đã kích hoạt hôm trước; "cửa sổ terminal mới" → mở terminal mới; "có còn đang kích hoạt" → Còn kích hoạt?

## Scene 14 — Đáp án terminal mới

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không còn. Kích hoạt chỉ có hiệu lực trong đúng cửa sổ terminal đã gõ lệnh đó. Cửa sổ mới vẫn dùng Python của máy, nên phải kích hoạt lại. Thư mục .venv và package bên trong thì vẫn còn nguyên."
- slots: {"board.layout": "big", "board.title": "Đáp án terminal mới", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "chỉ cửa sổ đó", "at": "Không còn", "c": "ok"}]}
- beats: "Không còn" → Không
- sound: sfx__ui__ding-success__v1 @ "Không còn"

## Scene 15 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đóng cửa sổ là quên sạch!"
- slots: {"react.pose": "oops", "react.caption": "Đóng *cửa sổ* là hết!"}

## Scene 16 — Đoán where am i

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File where am i so sys prefix, là thư mục của Python đang chạy, với sys base prefix, là Python gốc, rồi in kết quả so khác nhau. Chạy trước và sau khi kích hoạt, in ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán where am i", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "sys.prefix != sys.base_prefix", "at": "so sys prefix", "icon": "search", "c": 1}, {"t": "trước khi kích hoạt", "at": "Chạy trước", "icon": "file", "c": 1}, {"t": "sau khi kích hoạt", "at": "sau khi kích hoạt", "icon": "key", "c": 2}, {"t": "In gì?", "at": "in ra gì", "icon": "question", "c": 6}]}
- beats: "so sys prefix" → sys.prefix != sys.base_prefix; "Chạy trước" → trước khi kích hoạt; "sau khi kích hoạt" → sau khi kích hoạt; "in ra gì" → In gì?

## Scene 17 — Chạy ở ngoài

- type: terminal
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy python3 where am i khi chưa kích hoạt. Kết quả là False: hai thư mục giống nhau, vì đang dùng chính Python gốc của máy. Lúc này pip sẽ nhắm vào Python của máy, không phải dự án. Muốn cài vào dự án thì kích hoạt trước."
- slots: {"terminal.command": "python3 where_am_i.py", "terminal.stdout": "Trong môi trường ảo: False"}

## Scene 18 — Chạy ở trong

- type: terminal
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kích hoạt rồi gõ python where am i, không cần số ba nữa. Lần này là True, vì sys prefix đã chỉ vào thư mục .venv, khác với Python gốc đã tạo ra nó. Thêm print sys executable thì thấy cả đường dẫn."
- slots: {"terminal.command": "python where_am_i.py", "terminal.stdout": "Trong môi trường ảo: True"}

## Scene 19 — Đoán không kích hoạt

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ bạn thoát môi trường bằng deactivate, rồi gọi thẳng file python nằm trong thư mục .venv, phần bin, để chạy where am i. Không kích hoạt gì cả, nó in True hay False?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán không kích hoạt", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "deactivate", "at": "thoát môi trường", "icon": "eye", "c": 2}, {"t": ".venv/bin/python where_am_i.py", "at": "gọi thẳng file python", "icon": "gear", "c": 1}, {"t": "True hay False?", "at": "in True hay False", "icon": "question", "c": 6}]}
- beats: "thoát môi trường" → deactivate; "gọi thẳng file python" → .venv/bin/python where_am_i.py; "in True hay False" → True hay False?

## Scene 20 — Đáp án không kích hoạt

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In True. Kích hoạt chỉ là để gõ lệnh cho gọn. Gọi đúng file python trong .venv thì chương trình đã chạy trong môi trường đó rồi, và package cài ở đấy vẫn được tìm thấy. Chỉ cần ghi đúng đường dẫn."
- slots: {"board.layout": "big", "board.title": "Đáp án không kích hoạt", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "True", "s": "kích hoạt chỉ cho gọn", "at": "In True", "c": "ok"}]}
- beats: "In True" → True
- sound: sfx__ui__ding-success__v1 @ "In True"

## Scene 21 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một file, hai câu trả lời!"
- slots: {"react.pose": "cheer", "react.caption": "Một file, *hai* đáp án!"}

## Scene 22 — Lệnh pip

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba lệnh hay dùng: install để cài, list để xem đã cài gì, uninstall để gỡ. Cần đúng một phiên bản thì ghi hai dấu bằng sau tên, ví dụ httpx bằng bằng không chấm hai chín chấm không. Không ghi số thì được bản mới nhất."
- slots: {"board.layout": "cards", "board.title": "Lệnh pip", "board.kicker": "HẰNG NGÀY", "board.items": [{"t": "install", "s": "cài", "at": "install để cài", "icon": "plug"}, {"t": "list", "s": "xem", "at": "list để xem", "icon": "search"}, {"t": "uninstall", "s": "gỡ", "at": "uninstall để gỡ", "icon": "trash"}, {"t": "httpx==0.29.0", "s": "đúng bản", "at": "ghi hai dấu bằng", "icon": "key"}]}
- beats: "install để cài" → install; "list để xem" → list; "uninstall để gỡ" → uninstall; "ghi hai dấu bằng" → httpx==0.29.0

## Scene 23 — Đoán vì sao python -m

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sách hướng dẫn hay viết python gạch m pip install, dài hơn hẳn so với gõ pip install. Hai cách này tưởng như một. Vậy viết dài như thế để làm gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán vì sao python -m", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "python -m pip install httpx", "at": "python gạch m pip", "icon": "pencil", "c": 2}, {"t": "pip install httpx", "at": "gõ pip install", "icon": "pencil", "c": 1}, {"t": "Khác ở đâu?", "at": "để làm gì", "icon": "question", "c": 6}]}
- beats: "python gạch m pip" → python -m pip install httpx; "gõ pip install" → pip install httpx; "để làm gì" → Khác ở đâu?

## Scene 24 — python -m pip

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Để chắc package vào đúng Python đang dùng. Máy có nhiều Python thì lệnh pip có thể thuộc về một Python khác. Gọi pip qua python nghĩa là: chính Python này hãy cài, nên không lạc chỗ. Lệnh list và uninstall cũng viết theo kiểu đó."
- slots: {"board.layout": "flow", "board.title": "python -m pip", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "nhiều Python", "at": "Máy có nhiều Python", "icon": "warning", "c": "warn"}, {"t": "pip có thể lạc bản", "at": "lệnh pip có thể thuộc", "icon": "search"}, {"t": "đúng Python này", "at": "chính Python này", "icon": "check", "c": "ok"}]}
- beats: "Máy có nhiều Python" → nhiều Python; "lệnh pip có thể thuộc" → pip có thể lạc bản; "chính Python này" → đúng Python này
- sound: sfx__ui__ding-success__v1 @ "đúng Python đang dùng"

## Scene 25 — Đoán môi trường mới

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Máy bạn đã cài cả chục package. Giờ bạn tạo một môi trường ảo mới tinh, kích hoạt, rồi gõ python gạch m pip list. Danh sách sẽ hiện những gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán môi trường mới", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "máy có nhiều package", "at": "đã cài cả chục", "icon": "data", "c": 1}, {"t": ".venv vừa tạo", "at": "môi trường ảo mới", "icon": "file", "c": 1}, {"t": "pip list ra gì?", "at": "Danh sách sẽ hiện", "icon": "question", "c": 6}]}
- beats: "đã cài cả chục" → máy có nhiều package; "môi trường ảo mới" → .venv vừa tạo; "Danh sách sẽ hiện" → pip list ra gì?

## Scene 26 — Đáp án môi trường mới

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ có pip. Môi trường mới bắt đầu trống, không kéo theo package nào của máy. Nhờ vậy dự án chỉ có đúng những gì bạn chủ động cài, và danh sách không lẫn đồ thừa. Lát nữa ghi danh sách cũng gọn."
- slots: {"board.layout": "big", "board.title": "Đáp án môi trường mới", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "pip", "s": "bắt đầu trống", "at": "Chỉ có pip", "c": "ok"}]}
- beats: "Chỉ có pip" → pip
- sound: sfx__ui__ding-success__v1 @ "Chỉ có pip"

## Scene 27 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Mới tinh thì chỉ có mỗi pip!"
- slots: {"react.pose": "cheer", "react.caption": "Mới tinh, *mỗi pip*!"}

## Scene 28 — Đoán gửi cho bạn bè

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đồng nghiệp cần chạy dự án của bạn trên máy họ. Thư mục .venv đã có đủ package. Chép luôn cả .venv sang cho họ là nhanh nhất, đúng không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gửi cho bạn bè", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "máy đồng nghiệp", "at": "trên máy họ", "icon": "person", "c": 2}, {"t": "dự án + .venv", "at": "Thư mục .venv", "icon": "file", "c": 1}, {"t": "Chép .venv được không?", "at": "Chép luôn cả", "icon": "question", "c": 6}]}
- beats: "trên máy họ" → máy đồng nghiệp; "Thư mục .venv" → dự án + .venv; "Chép luôn cả" → Chép .venv được không?

## Scene 29 — Không chép .venv

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không nên. Bên trong .venv có đường dẫn cố định của máy bạn và file biên dịch riêng cho hệ điều hành, sang máy khác là hỏng. Thứ cần gửi là danh sách package, thường đặt tên requirements chấm txt."
- slots: {"board.layout": "flow", "board.title": "Không chép .venv", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "đường dẫn máy bạn", "at": "đường dẫn cố định", "icon": "lock", "c": "warn"}, {"t": "riêng từng HĐH", "at": "file biên dịch riêng", "icon": "warning", "c": "warn"}, {"t": "gửi danh sách", "at": "Thứ cần gửi", "icon": "check", "c": "ok"}]}
- beats: "đường dẫn cố định" → đường dẫn máy bạn; "file biên dịch riêng" → riêng từng HĐH; "Thứ cần gửi" → gửi danh sách
- sound: sfx__ui__ding-success__v1 @ "danh sách package"

## Scene 30 — Đoán freeze

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm. Trong môi trường mới, bạn chỉ cài đúng một package là httpx, rồi chạy pip freeze ghi ra requirements chấm txt. File đó có mấy dòng, một hay nhiều hơn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán freeze", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "chỉ cài httpx", "at": "chỉ cài đúng một", "icon": "plug", "c": 1}, {"t": "pip freeze", "at": "chạy pip freeze", "icon": "pencil", "c": 6}, {"t": "Mấy dòng?", "at": "có mấy dòng", "icon": "question", "c": 6}]}
- beats: "chỉ cài đúng một" → chỉ cài httpx; "chạy pip freeze" → pip freeze; "có mấy dòng" → Mấy dòng?

## Scene 31 — Đáp án freeze

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nhiều hơn một. Ngoài dòng httpx bằng bằng không chấm hai chín chấm không, còn có idna và vài package khác. Đó là những thứ httpx cần để chạy, pip tự cài theo, và freeze ghi hết lại. Mỗi dòng kèm đúng số phiên bản."
- slots: {"board.layout": "big", "board.title": "Đáp án freeze", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Nhiều", "s": "cả package đi kèm", "at": "Nhiều hơn một", "c": "ok"}]}
- beats: "Nhiều hơn một" → Nhiều
- sound: sfx__ui__ding-success__v1 @ "Nhiều hơn một"

## Scene 32 — Ghi và dựng lại

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ghi danh sách bằng python gạch m pip freeze, dấu lớn hơn, requirements chấm txt. Dựng lại bằng python gạch m pip install gạch r requirements chấm txt. Một lệnh ghi ra, một lệnh cài từ file, là đủ. File này là công thức dựng lại."
- slots: {"board.layout": "rows", "board.title": "Ghi và dựng lại", "board.kicker": "HAI LỆNH", "board.items": [{"t": "python -m pip freeze", "at": "Ghi danh sách", "icon": "pencil", "c": 1}, {"t": "> requirements.txt", "at": "dấu lớn hơn", "icon": "file", "c": 2}, {"t": "python -m pip install", "at": "Dựng lại bằng", "icon": "repeat", "c": "ok"}, {"t": "-r requirements.txt", "at": "gạch r requirements", "icon": "file", "c": "ok"}]}
- beats: "Ghi danh sách" → python -m pip freeze; "dấu lớn hơn" → > requirements.txt; "Dựng lại bằng" → python -m pip install; "gạch r requirements" → -r requirements.txt

## Scene 33 — Phản ứng

- type: react
- duration: 2.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một file chữ mà dựng lại cả môi trường!"
- slots: {"react.pose": "happy", "react.caption": "Một *file chữ*, đủ cả!"}

## Scene 34 — Xoá rồi tạo lại

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Môi trường ảo xoá thoải mái vì nó không chứa code của bạn: xoá, tạo lại, rồi cài từ requirements. Nhưng trước khi gõ rm gạch r chấm venv, hãy kiểm kỹ mình đang đứng đúng thư mục dự án."
- slots: {"board.layout": "flow", "board.title": "Xoá rồi tạo lại", "board.kicker": "CẨN THẬN", "board.items": [{"t": "không chứa code", "at": "không chứa code", "icon": "check", "c": "ok"}, {"t": "tạo lại, cài -r", "at": "tạo lại", "icon": "repeat", "c": 2}, {"t": "kiểm chỗ đứng", "at": "gõ rm gạch r", "icon": "warning", "c": "warn"}]}
- beats: "không chứa code" → không chứa code; "tạo lại" → tạo lại, cài -r; "gõ rm gạch r" → kiểm chỗ đứng

## Scene 35 — Git

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "requirements chấm txt thì đưa lên Git, vì đủ để ai cũng dựng lại được. Còn thư mục .venv thì ghi vào gitignore: nó lớn, gắn với máy, và tạo lại được bất cứ lúc nào bạn cần. Người nhận tự tạo .venv của họ."
- slots: {"board.layout": "versus", "board.title": "Git", "board.kicker": "CÁI NÀO ĐƯA LÊN", "board.items": [{"t": "requirements.txt", "at": "thì đưa lên Git", "icon": "check", "c": "ok", "l": ["đủ để dựng lại"]}, {"t": ".venv/", "at": "ghi vào gitignore", "icon": "cross", "c": "warn", "l": ["lớn, theo máy"]}]}
- beats: "thì đưa lên Git" → requirements.txt; "ghi vào gitignore" → .venv/

## Scene 36 — Đoán cài rồi vẫn thiếu

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi hay gặp. Chương trình import goi chua cai rồi in nó ra. Bạn chắc mình đã cài package vào .venv, nhưng chạy bằng Python ở ngoài. Kết quả là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cài rồi vẫn thiếu", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "import goi_chua_cai", "at": "import goi chua cai", "icon": "pencil", "c": 1}, {"t": "chạy Python ngoài .venv", "at": "Python ở ngoài", "icon": "warning", "c": 6}, {"t": "Kết quả?", "at": "Kết quả là gì", "icon": "question", "c": 6}]}
- beats: "import goi chua cai" → import goi_chua_cai; "Python ở ngoài" → chạy Python ngoài .venv; "Kết quả là gì" → Kết quả?

## Scene 37 — Module Not Found

- type: code
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Module Not Found Error. Package nằm trong .venv nhưng chương trình chạy bằng Python khác, nên không thấy. Hay gặp khi quên kích hoạt ở terminal mới, hoặc trình soạn thảo đang chọn Python khác. Code thì không sai gì cả."
- slots: {"code.file": "tracks/python/core/L1-junior/022-virtualenv-and-pip/code/broken_not_installed.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "ModuleNotFoundError: No module named 'goi_chua_cai'"}

## Scene 38 — Cách tìm nguyên nhân

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gặp lỗi này, in sys executable trong chương trình để biết Python nào đang chạy. Rồi so với python gạch m pip version để biết pip đang cài vào đâu. Khác nhau thì kích hoạt lại và chọn đúng Python."
- slots: {"board.layout": "flow", "board.title": "Cách tìm nguyên nhân", "board.kicker": "HAI BƯỚC", "board.items": [{"t": "sys.executable", "at": "in sys executable", "icon": "search", "c": 1}, {"t": "pip --version", "at": "python gạch m pip version", "icon": "eye", "c": 2}, {"t": "kích hoạt lại", "at": "Khác nhau thì", "icon": "check", "c": "ok"}]}
- beats: "in sys executable" → sys.executable; "python gạch m pip version" → pip --version; "Khác nhau thì" → kích hoạt lại

## Scene 39 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đúng Python là đúng tất cả!"
- slots: {"react.pose": "point", "react.caption": "Đúng *Python* là xong!"}

## Scene 40 — Tự làm nhắc kích hoạt

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Viết chương trình in Đã sẵn sàng khi đang trong môi trường ảo, ngược lại thì nhắc người dùng kích hoạt .venv. Bạn kiểm tra điều kiện bằng gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm nhắc kích hoạt", "board.kicker": "TỰ LÀM", "board.items": [{"t": "trong .venv: Đã sẵn sàng", "at": "in Đã sẵn sàng", "icon": "chat", "c": 1}, {"t": "ngoài: nhắc kích hoạt", "at": "nhắc người dùng", "icon": "warning", "c": 6}, {"t": "Điều kiện gì?", "at": "kiểm tra điều kiện", "icon": "question", "c": 6}]}
- beats: "in Đã sẵn sàng" → trong .venv: Đã sẵn sàng; "nhắc người dùng" → ngoài: nhắc kích hoạt; "kiểm tra điều kiện" → Điều kiện gì?

## Scene 41 — Đáp án nhắc kích hoạt

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "So sys prefix với sys base prefix, giống file where am i. Khác nhau thì in Đã sẵn sàng, còn lại in Hãy kích hoạt .venv trước. Chạy cả hai cách để thấy hai câu. Ở đây là lần chạy trong môi trường ảo."
- slots: {"code.file": "tracks/python/core/L1-junior/022-virtualenv-and-pip/code/you_do_1_warn.py", "code.highlight": "1-6", "code.lang": "python", "code.output": "Đã sẵn sàng"}

## Scene 42 — Tự làm tách dòng

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài tiếp. Viết parse requirement nhận một dòng như httpx bằng bằng phiên bản, trả về tuple tên và bản. Dòng chỉ có chữ rich, không ghi bản, thì phần thứ hai nên là gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm tách dòng", "board.kicker": "TỰ LÀM", "board.items": [{"t": "\"httpx==0.29.0\"", "at": "một dòng như", "icon": "file", "c": 1}, {"t": "\"rich\"", "at": "chỉ có chữ rich", "icon": "file", "c": 2}, {"t": "phần thứ hai?", "at": "phần thứ hai", "icon": "question", "c": 6}]}
- beats: "một dòng như" → "httpx==0.29.0"; "chỉ có chữ rich" → "rich"; "phần thứ hai" → phần thứ hai?

## Scene 43 — Đáp án tách dòng

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Là None. Hàm kiểm tra có hai dấu bằng trong dòng không. Không có thì trả tên kèm None, có thì split tại hai dấu bằng thành tên và phiên bản. strip bỏ khoảng trắng thừa ở hai đầu dòng."
- slots: {"code.file": "tracks/python/core/L1-junior/022-virtualenv-and-pip/code/you_do_2_parse.py", "code.highlight": "1-5,8-9", "code.lang": "python", "code.output": "('httpx', '0.29.0')\n('rich', None)"}

## Scene 44 — Tự làm hỏi phiên bản

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Thư viện chuẩn có importlib metadata cho biết phiên bản package đã cài. Hỏi một package không tồn tại thì hàm version làm gì, và bạn xử lý ra sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm hỏi phiên bản", "board.kicker": "TỰ LÀM", "board.items": [{"t": "importlib.metadata", "at": "Thư viện chuẩn có", "icon": "search", "c": 1}, {"t": "khong-co-goi-nay", "at": "package không tồn tại", "icon": "warning", "c": 6}, {"t": "version() làm gì?", "at": "hàm version làm gì", "icon": "question", "c": 6}]}
- beats: "Thư viện chuẩn có" → importlib.metadata; "package không tồn tại" → khong-co-goi-nay; "hàm version làm gì" → version() làm gì?

## Scene 45 — Đáp án hỏi phiên bản

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "version báo Package Not Found Error, nên installed version bắt đúng lỗi đó và trả về chữ chưa cài. Có package thì trả về chuỗi phiên bản. Chỉ bắt đúng loại lỗi này, lỗi khác vẫn hiện ra. Nhờ vậy thiếu gói thì chương trình vẫn chạy tiếp."
- slots: {"code.file": "tracks/python/core/L1-junior/022-virtualenv-and-pip/code/you_do_3_installed.py", "code.highlight": "1-11", "code.lang": "python", "code.output": "chưa cài"}

## Scene 46 — Ôn nhanh

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Tạo môi trường ảo bằng lệnh nào? Mở terminal mới thì phải làm gì? Và đồng nghiệp cần file nào để dựng lại môi trường? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Lệnh tạo?", "at": "bằng lệnh nào", "icon": "question", "c": 1}, {"t": "Terminal mới?", "at": "Mở terminal mới", "icon": "question", "c": 2}, {"t": "File nào gửi đi?", "at": "cần file nào", "icon": "question", "c": 3}]}
- beats: "bằng lệnh nào" → Lệnh tạo?; "Mở terminal mới" → Terminal mới?; "cần file nào" → File nào gửi đi?

## Scene 47 — Tóm lại

- type: summary
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Mỗi dự án một môi trường ảo, nhớ kích hoạt. Cài bằng python gạch m pip. freeze ghi lại, install gạch r dựng lại. Báo thiếu module thì xem sys executable, và đừng đưa .venv lên Git."
- slots: {"summary.points": ["Mỗi dự án một .venv", "python -m pip install", "freeze > ... và install -r", "Đừng commit .venv"]}

## Scene 48 — Bài tiếp

- type: cta
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã tự dựng được môi trường cho từng dự án. Nhưng phải nhớ tạo, kích hoạt, cài rồi freeze, quên một bước là lệch. Có công cụ nào gộp lại không? Bài tiếp theo: quản lý dự án bằng uv. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Quản lý dự án Python bằng uv"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "Có thể hỏng" |
| 8 | sfx__ui__error-buzz__v1 | "Bị chặn" |
| 14 | sfx__ui__ding-success__v1 | "Không còn" |
| 20 | sfx__ui__ding-success__v1 | "In True" |
| 24 | sfx__ui__ding-success__v1 | "đúng Python đang dùng" |
| 26 | sfx__ui__ding-success__v1 | "Chỉ có pip" |
| 29 | sfx__ui__ding-success__v1 | "danh sách package" |
| 31 | sfx__ui__ding-success__v1 | "Nhiều hơn một" |
