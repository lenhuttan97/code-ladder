---
format: youtube
lesson: tracks/python/core/L1-junior/023-uv-basics/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn cài thêm một gói, chạy ngon lành. Đồng nghiệp kéo code về thì báo thiếu đúng gói đó, vì bạn quên mất một bước. Bước nào vậy?"
- slots: {"hook.text": "Máy tôi chạy, máy bạn không?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn tạo được dự án bằng uv, thêm và gỡ package, chạy chương trình mà không cần kích hoạt, và dựng lại dự án trên máy khác từ file khoá. Ví dụ chính là một dự án nhỏ tên shop."
- slots: {"title.kicker": "PYTHON #023", "title.title": "Bốn bước gộp làm một", "title.sub": "init → add → run → uv.lock"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — uv là gì

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "uv gộp các bước của bài trước vào một công cụ, và chạy nhanh hơn pip nhiều. Bên dưới nó vẫn dùng môi trường ảo và các package từ PyPI như bạn đã biết, nên kiến thức cũ không hề phí."
- slots: {"board.layout": "flow", "board.title": "uv là gì", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "gộp các bước", "at": "gộp các bước", "icon": "gear", "c": 1}, {"t": "nhanh hơn pip", "at": "nhanh hơn pip", "icon": "check", "c": "ok"}, {"t": "vẫn là venv, PyPI", "at": "vẫn dùng môi trường ảo", "icon": "file", "c": 2}]}
- beats: "gộp các bước" → gộp các bước; "nhanh hơn pip" → nhanh hơn pip; "vẫn dùng môi trường ảo" → vẫn là venv, PyPI

## Scene 5 — Đoán uv add thay gì

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ở bài trước, muốn thêm một package cho đúng quy trình thì phải qua mấy bước, từ lúc có môi trường tới lúc file danh sách được cập nhật? Hãy kể lại trong đầu trước."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán uv add thay gì", "board.kicker": "NHỚ LẠI", "board.items": [{"t": "bài 022: thêm package", "at": "muốn thêm một package", "icon": "file", "c": 1}, {"t": "mấy bước?", "at": "qua mấy bước", "icon": "question", "c": 6}]}
- beats: "muốn thêm một package" → bài 022: thêm package; "qua mấy bước" → mấy bước?

## Scene 6 — Ba bước thành một

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Kích hoạt môi trường, pip install, rồi pip freeze ghi lại danh sách. Đó là chưa kể lần đầu còn phải tạo venv. Với uv, một lệnh uv add lo hết, nên không còn chỗ để quên. uv cũng tự ghi bản chính xác vào file khoá."
- slots: {"board.layout": "flow", "board.title": "Ba bước thành một", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "kích hoạt", "at": "Kích hoạt môi trường", "icon": "key", "c": 1}, {"t": "pip install", "at": "pip install", "icon": "plug", "c": 2}, {"t": "pip freeze", "at": "pip freeze", "icon": "pencil", "c": 3}, {"t": "uv add", "at": "một lệnh uv add", "icon": "check", "c": "ok"}]}
- beats: "Kích hoạt môi trường" → kích hoạt; "pip install" → pip install; "pip freeze" → pip freeze; "một lệnh uv add" → uv add
- sound: sfx__ui__ding-success__v1 @ "lo hết"

## Scene 7 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ một lệnh là khỏi lo quên!"
- slots: {"react.pose": "cheer", "react.caption": "*Một lệnh*, khỏi quên!"}

## Scene 8 — Cài uv

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trên Linux và macOS, lệnh cài dùng curl tải script từ astral chấm sh rồi chạy bằng sh. Windows có lệnh PowerShell tương ứng. Cài xong, mở terminal mới và gõ uv gạch gạch version để kiểm tra. Bài này chạy trên uv bản không chấm mười ba."
- slots: {"board.layout": "flow", "board.title": "Cài uv", "board.kicker": "MỘT LẦN", "board.items": [{"t": "curl ... | sh", "at": "dùng curl tải", "icon": "plug", "c": 1}, {"t": "PowerShell", "at": "Windows có lệnh", "icon": "gear", "c": 2}, {"t": "uv --version", "at": "gõ uv gạch gạch", "icon": "check", "c": "ok"}]}
- beats: "dùng curl tải" → curl ... | sh; "Windows có lệnh" → PowerShell; "gõ uv gạch gạch" → uv --version

## Scene 9 — uv tự tải Python

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "uv còn lo cả bản Python. Khi dự án cần một phiên bản mà máy chưa có, uv tự tải về cho dự án đó. Phiên bản cần dùng được ghi trong file chấm python version, nên ai mở dự án cũng biết."
- slots: {"board.layout": "flow", "board.title": "uv tự tải Python", "board.kicker": "THÊM MỘT VIỆC", "board.items": [{"t": "dự án cần bản khác", "at": "Khi dự án cần", "icon": "file", "c": 1}, {"t": "uv tự tải", "at": "uv tự tải về", "icon": "plug", "c": "ok"}, {"t": ".python-version", "at": "file chấm python version", "icon": "lock", "c": 2}]}
- beats: "Khi dự án cần" → dự án cần bản khác; "uv tự tải về" → uv tự tải; "file chấm python version" → .python-version

## Scene 10 — File của dự án uv

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Gõ uv init tên shop để tạo dự án. Lệnh này tạo pyproject chấm toml ghi tên và package cần dùng, chấm python version ghi bản Python, và main chấm py là chương trình mẫu. uv.lock, ghi bản chính xác, cùng .venv, là môi trường ảo, sẽ có sau, khi uv cần tới."
- slots: {"board.layout": "rows", "board.title": "File của dự án uv", "board.kicker": "FILE DỰ ÁN", "board.items": [{"t": "pyproject.toml", "at": "tạo pyproject", "icon": "file", "c": 1}, {"t": ".python-version, main.py", "at": "chấm python version", "icon": "file", "c": 2}, {"t": "uv.lock: có sau", "at": "uv.lock, ghi", "icon": "lock", "c": 3}, {"t": ".venv/: có sau", "at": "cùng .venv", "icon": "file", "c": 4}]}
- beats: "tạo pyproject" → pyproject.toml; "chấm python version" → .python-version, main.py; "uv.lock, ghi" → uv.lock: có sau; "cùng .venv" → .venv/: có sau

## Scene 11 — Đoán file lên Git

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong các file vừa kể: pyproject, python version, main, uv.lock và thư mục .venv, có đúng một thứ không nên đưa lên Git. Đó là thứ nào, và vì sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán file lên Git", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "pyproject, uv.lock", "at": "Trong các file", "icon": "file", "c": 1}, {"t": "main.py, .venv/", "at": "thư mục .venv", "icon": "file", "c": 2}, {"t": "Thứ nào không?", "at": "Đó là thứ nào", "icon": "question", "c": 6}]}
- beats: "Trong các file" → pyproject, uv.lock; "thư mục .venv" → main.py, .venv/; "Đó là thứ nào" → Thứ nào không?

## Scene 12 — Đáp án file lên Git

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chỉ .venv. Nó lớn, gắn với máy của bạn, và uv tạo lại được bất cứ lúc nào. Bốn thứ còn lại đều đưa lên, vì người khác cần chúng để dựng lại đúng dự án. Trong đó có cả file khoá do uv tự ghi."
- slots: {"board.layout": "big", "board.title": "Đáp án file lên Git", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": ".venv/", "s": "uv tạo lại được", "at": "Chỉ .venv", "c": "ok"}]}
- beats: "Chỉ .venv" → .venv/
- sound: sfx__ui__ding-success__v1 @ "Chỉ .venv"

## Scene 13 — --no-package

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong bài này ta thêm gạch gạch no package khi init, dành cho chương trình chạy trực tiếp. Không có nó, bản uv hiện tại đặt code trong thư mục src để đóng gói, cách đó sẽ học ở level sau."
- slots: {"board.layout": "versus", "board.title": "--no-package", "board.kicker": "TUỲ CHỌN", "board.items": [{"t": "--no-package", "at": "no package khi init", "icon": "check", "c": "ok", "l": ["chạy trực tiếp"]}, {"t": "không có", "at": "Không có nó", "icon": "file", "c": 2, "l": ["code trong src/"]}]}
- beats: "no package khi init" → --no-package; "Không có nó" → không có

## Scene 14 — Đoán chạy lần đầu

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vừa init xong dự án shop. Bạn chưa tạo môi trường ảo nào, cũng chưa kích hoạt gì, mà gõ luôn uv run main chấm py. Nó chạy được, hay đòi tạo venv trước?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chạy lần đầu", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "vừa uv init", "at": "Vừa init xong", "icon": "file", "c": 1}, {"t": "chưa có .venv", "at": "chưa tạo môi trường", "icon": "warning", "c": 6}, {"t": "Chạy được không?", "at": "Nó chạy được", "icon": "question", "c": 6}]}
- beats: "Vừa init xong" → vừa uv init; "chưa tạo môi trường" → chưa có .venv; "Nó chạy được" → Chạy được không?

## Scene 15 — Lần chạy đầu

- type: terminal
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy được. Lần uv run đầu tiên tự tạo .venv rồi mới chạy chương trình. Dòng cuối in ra là Hello from shop. Bạn không phải gõ lệnh tạo, cũng không phải kích hoạt, hai bước đó uv lo. Lần sau uv chạy luôn."
- slots: {"terminal.command": "uv run main.py", "terminal.stdout": "Creating virtual environment at: .venv\nHello from shop!"}

## Scene 16 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chưa làm gì mà đã chạy!"
- slots: {"react.pose": "surprised", "react.caption": "Chưa làm gì, *đã chạy*!"}

## Scene 17 — Đoán khoảng phiên bản

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Sau khi thêm httpx, trong pyproject có dòng httpx lớn hơn hoặc bằng không chấm hai chín chấm không. Theo dòng đó, bản không chấm ba mươi có được phép cài không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán khoảng phiên bản", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "\"httpx>=0.29.0\"", "at": "trong pyproject có dòng", "icon": "file", "c": 1}, {"t": "bản 0.30.0", "at": "bản không chấm ba mươi", "icon": "data", "c": 6}, {"t": "Được cài không?", "at": "có được phép cài", "icon": "question", "c": 6}]}
- beats: "trong pyproject có dòng" → "httpx>=0.29.0"; "bản không chấm ba mươi" → bản 0.30.0; "có được phép cài" → Được cài không?

## Scene 18 — Muốn và đang dùng

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Được, vì dấu lớn hơn hoặc bằng cho phép bản mới hơn. pyproject ghi điều bạn muốn. uv.lock ghi điều đang dùng: đúng bản nào, kể cả package đi kèm. Đừng sửa uv.lock bằng tay. File đầu do bạn quyết định, file sau do uv ghi."
- slots: {"board.layout": "versus", "board.title": "Muốn và đang dùng", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "pyproject.toml", "at": "pyproject ghi điều", "icon": "file", "c": 1, "l": ["điều mong muốn", "cho cả khoảng"]}, {"t": "uv.lock", "at": "uv.lock ghi điều", "icon": "lock", "c": 2, "l": ["bản chính xác", "uv tự ghi"]}]}
- beats: "pyproject ghi điều" → pyproject.toml; "uv.lock ghi điều" → uv.lock

## Scene 19 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một file để mong, một file để giữ!"
- slots: {"react.pose": "point", "react.caption": "Một file *mong*, một file *giữ*!"}

## Scene 20 — Đoán nửa năm sau

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai người mở cùng một dự án, cách nhau nửa năm. Trong thời gian đó httpx ra bản mới. Repo có cả uv.lock. Người thứ hai nhận bản mới nhất, hay bản cũ?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán nửa năm sau", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "cách nhau nửa năm", "at": "cách nhau nửa năm", "icon": "data", "c": 1}, {"t": "repo có uv.lock", "at": "Repo có cả", "icon": "lock", "c": 2}, {"t": "Bản mới hay cũ?", "at": "Người thứ hai nhận", "icon": "question", "c": 6}]}
- beats: "cách nhau nửa năm" → cách nhau nửa năm; "Repo có cả" → repo có uv.lock; "Người thứ hai nhận" → Bản mới hay cũ?

## Scene 21 — Đáp án nửa năm sau

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bản cũ, đúng bộ đã ghi trong uv.lock. Nhờ file khoá mà hai máy cài y hệt nhau, kể cả các package đi kèm. Muốn lên bản mới thì phải chủ động, không tự xảy ra. Hai máy vì thế dùng cùng một bộ thư viện."
- slots: {"board.layout": "big", "board.title": "Đáp án nửa năm sau", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Bản cũ", "s": "theo uv.lock", "at": "Bản cũ", "c": "ok"}]}
- beats: "Bản cũ" → Bản cũ
- sound: sfx__ui__ding-success__v1 @ "Bản cũ"

## Scene 22 — uv add sửa ba nơi

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "uv add httpx sửa ba nơi cùng lúc: pyproject, uv.lock và .venv, nên danh sách không bao giờ lệch thực tế. Còn uv tree vẽ ra httpx cùng các package mà nó kéo theo, uv remove thì gỡ. Vì vậy không còn phải freeze nữa."
- slots: {"board.layout": "flow", "board.title": "uv add sửa ba nơi", "board.kicker": "THÊM PACKAGE", "board.items": [{"t": "pyproject.toml", "at": "cùng lúc", "icon": "file", "c": 1}, {"t": "uv.lock", "at": "uv.lock", "icon": "lock", "c": 2}, {"t": ".venv", "at": ".venv, nên", "icon": "plug", "c": 3}, {"t": "uv tree", "at": "uv tree vẽ", "icon": "search", "c": 4}]}
- beats: "cùng lúc" → pyproject.toml; "uv.lock" → uv.lock; ".venv, nên" → .venv; "uv tree vẽ" → uv tree

## Scene 23 — pip và uv

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "So với bài trước: thêm package từ ba lệnh còn uv add. Chạy chương trình từ kích hoạt rồi python còn uv run. Dựng lại máy mới từ tạo venv rồi cài còn đúng một lệnh uv sync. Ít bước thì ít chỗ quên."
- slots: {"board.layout": "rows", "board.title": "pip và uv", "board.kicker": "SO SÁNH", "board.items": [{"t": "thêm: uv add", "at": "còn uv add", "icon": "plug", "c": 1}, {"t": "chạy: uv run", "at": "còn uv run", "icon": "gear", "c": 2}, {"t": "dựng lại: uv sync", "at": "lệnh uv sync", "icon": "repeat", "c": "ok"}]}
- beats: "còn uv add" → thêm: uv add; "còn uv run" → chạy: uv run; "lệnh uv sync" → dựng lại: uv sync

## Scene 24 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ba dòng lệnh gộp còn một!"
- slots: {"react.pose": "cheer", "react.caption": "Ba lệnh gộp *còn một*!"}

## Scene 25 — Đoán pip chen ngang

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong dự án uv, một bạn quen tay dùng pip install rich cài thẳng vào .venv. Máy bạn ấy chạy được. Đồng nghiệp kéo code về, chạy uv sync. Họ có rich không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán pip chen ngang", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "pip install rich vào .venv", "at": "dùng pip install rich", "icon": "pencil", "c": 6}, {"t": "đồng nghiệp: uv sync", "at": "chạy uv sync", "icon": "repeat", "c": 1}, {"t": "Có rich không?", "at": "Họ có rich", "icon": "question", "c": 6}]}
- beats: "dùng pip install rich" → pip install rich vào .venv; "chạy uv sync" → đồng nghiệp: uv sync; "Họ có rich" → Có rich không?

## Scene 26 — Đáp án pip chen ngang

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Cách cài đó không ghi vào pyproject hay uv.lock, nên uv sync chẳng biết rich tồn tại, lần đồng bộ sau còn có thể gỡ nó đi. Đã dùng uv thì thêm bằng uv add rich. Máy mình chạy được chưa chắc máy khác chạy được."
- slots: {"board.layout": "big", "board.title": "Đáp án pip chen ngang", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "không được ghi lại", "at": "Không", "c": "ok"}]}
- beats: "Không" → Không
- sound: sfx__ui__ding-success__v1 @ "Không"

## Scene 27 — Đoán bỏ qua sync

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm: nhận dự án của đồng nghiệp. Bạn git clone về, vào thư mục, bỏ qua uv sync và gõ thẳng uv run main chấm py. Chương trình có chạy được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán bỏ qua sync", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "git clone <link> shop", "at": "git clone về", "icon": "file", "c": 1}, {"t": "bỏ qua uv sync", "at": "bỏ qua uv sync", "icon": "warning", "c": 6}, {"t": "uv run có chạy?", "at": "có chạy được không", "icon": "question", "c": 6}]}
- beats: "git clone về" → git clone <link> shop; "bỏ qua uv sync" → bỏ qua uv sync; "có chạy được không" → uv run có chạy?

## Scene 28 — Đáp án bỏ qua sync

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy được, vì uv run tự làm bước đó: dựng môi trường đúng theo uv.lock rồi mới chạy. Gõ uv sync riêng khi bạn muốn cài xong trước, ví dụ trước khi mất mạng. Cả hai cách đều ra cùng một bộ package."
- slots: {"board.layout": "big", "board.title": "Đáp án bỏ qua sync", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Được", "s": "uv run tự sync", "at": "Chạy được", "c": "ok"}]}
- beats: "Chạy được" → Được
- sound: sfx__ui__ding-success__v1 @ "Chạy được"

## Scene 29 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Clone về là chạy luôn được ngay!"
- slots: {"react.pose": "point", "react.caption": "Clone về, *chạy luôn*!"}

## Scene 30 — Đoán git add

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Vẫn dự án đó. Bạn uv add rich để thêm một package, rồi chuẩn bị commit. Trong các file do Git theo dõi, lệnh vừa rồi đụng tới những file nào? Bạn git add gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán git add", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "uv add rich", "at": "Bạn uv add rich", "icon": "plug", "c": 1}, {"t": "git add ___ ___", "at": "Bạn git add gì", "icon": "question", "c": 6}]}
- beats: "Bạn uv add rich" → uv add rich; "Bạn git add gì" → git add ___ ___

## Scene 31 — Đáp án git add

- type: board
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai file: pyproject chấm toml và uv.lock. Một file ghi thêm tên package, file kia ghi bản chính xác. .venv cũng đổi nhưng Git bỏ qua nó. Commit cả hai cùng lúc. Bạn không phải tự sửa dòng nào trong hai file."
- slots: {"board.layout": "big", "board.title": "Đáp án git add", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "2 file", "s": "pyproject.toml uv.lock", "at": "Hai file", "c": "ok"}]}
- beats: "Hai file" → 2 file
- sound: sfx__ui__ding-success__v1 @ "Hai file"

## Scene 32 — Đoán python3 main

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi hay gặp đầu tiên. Bạn đã uv add httpx, chương trình có import httpx. Theo thói quen, bạn gõ python3 main chấm py. Chuyện gì xảy ra?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán python3 main", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "đã uv add httpx", "at": "Bạn đã uv add", "icon": "plug", "c": 1}, {"t": "python3 main.py", "at": "gõ python3 main", "icon": "pencil", "c": 6}, {"t": "Chuyện gì?", "at": "Chuyện gì xảy ra", "icon": "question", "c": 6}]}
- beats: "Bạn đã uv add" → đã uv add httpx; "gõ python3 main" → python3 main.py; "Chuyện gì xảy ra" → Chuyện gì?

## Scene 33 — Chạy nhầm Python

- type: terminal
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Module Not Found Error. python3 là Python của máy, còn httpx nằm trong .venv của dự án. Sửa bằng cách chạy uv run main chấm py, không cần cài thêm gì vào máy cả. Gói vẫn còn nguyên trong dự án."
- slots: {"terminal.command": "python3 main.py", "terminal.stdout": "ModuleNotFoundError: No module named 'httpx'"}

## Scene 34 — Đoán uv add ngoài dự án

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn mở terminal ở một thư mục không thuộc dự án nào, các thư mục cha cũng không, rồi gõ uv add httpx. uv tự tạo dự án mới, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán uv add ngoài dự án", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "thư mục không có dự án", "at": "không thuộc dự án", "icon": "warning", "c": 6}, {"t": "uv add httpx", "at": "rồi gõ uv add", "icon": "plug", "c": 1}, {"t": "Tạo mới hay lỗi?", "at": "tự tạo dự án", "icon": "question", "c": 6}]}
- beats: "không thuộc dự án" → thư mục không có dự án; "rồi gõ uv add" → uv add httpx; "tự tạo dự án" → Tạo mới hay lỗi?

## Scene 35 — Không có pyproject

- type: terminal
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo lỗi: không tìm thấy pyproject chấm toml ở đây hay ở thư mục cha. uv tìm từ chỗ bạn đứng đi ngược lên. Cách sửa là cd vào đúng dự án, hoặc uv init nếu chưa có dự án nào."
- slots: {"terminal.command": "uv add httpx", "terminal.stdout": "error: No `pyproject.toml` found in current directory or any parent directory"}

## Scene 36 — Phản ứng

- type: react
- duration: 2.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "uv không đoán dự án giúp bạn đâu!"
- slots: {"react.pose": "shrug", "react.caption": "uv *không đoán* dự án!"}

## Scene 37 — Đoán thiếu uv.lock

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn không đưa uv.lock lên Git, chỉ commit pyproject. Vài tháng sau máy khác clone về và chạy. Có báo lỗi ngay không, và phiên bản cài ra sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán thiếu uv.lock", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "không commit uv.lock", "at": "không đưa uv.lock", "icon": "warning", "c": 6}, {"t": "chỉ có pyproject", "at": "chỉ commit pyproject", "icon": "file", "c": 1}, {"t": "Ra sao?", "at": "phiên bản cài", "icon": "question", "c": 6}]}
- beats: "không đưa uv.lock" → không commit uv.lock; "chỉ commit pyproject" → chỉ có pyproject; "phiên bản cài" → Ra sao?

## Scene 38 — Thiếu file khoá

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không báo lỗi gì, nhưng máy đó có thể nhận phiên bản mới hơn và chạy khác đi. Thiếu uv.lock, uv phải chọn lại bản trong khoảng ghi ở pyproject. Vì thế commit cả hai, chỉ bỏ qua .venv. Chuyện này rất khó lần ra."
- slots: {"board.layout": "flow", "board.title": "Thiếu file khoá", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "không báo lỗi", "at": "Không báo lỗi", "icon": "warning", "c": "warn"}, {"t": "nhận bản khác", "at": "nhận phiên bản mới", "icon": "data"}, {"t": "commit cả hai", "at": "commit cả hai", "icon": "check", "c": "ok"}]}
- beats: "Không báo lỗi" → không báo lỗi; "nhận phiên bản mới" → nhận bản khác; "commit cả hai" → commit cả hai
- sound: sfx__ui__ding-success__v1 @ "commit cả hai"

## Scene 39 — Tự làm dự án greeting

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Tạo dự án greeting, sửa main chấm py để in Xin chào từ uv. Bạn cần những lệnh nào, từ lúc chưa có gì tới lúc thấy dòng chữ đó?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm dự án greeting", "board.kicker": "TỰ LÀM", "board.items": [{"t": "dự án greeting", "at": "Tạo dự án greeting", "icon": "file", "c": 1}, {"t": "in Xin chào từ uv", "at": "in Xin chào", "icon": "chat", "c": 2}, {"t": "Lệnh nào?", "at": "những lệnh nào", "icon": "question", "c": 6}]}
- beats: "Tạo dự án greeting" → dự án greeting; "in Xin chào" → in Xin chào từ uv; "những lệnh nào" → Lệnh nào?

## Scene 40 — Đáp án greeting

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "uv init gạch gạch no package greeting, cd vào đó, sửa main, rồi uv run main chấm py. File main có hàm main và khối name bằng main quen thuộc từ bài module. Ba lệnh là xong cả dự án."
- slots: {"code.file": "tracks/python/core/L1-junior/023-uv-basics/code/you_do_1_main.py", "code.highlight": "1-6", "code.lang": "python", "code.output": "Xin chào từ uv"}

## Scene 41 — Tự làm thêm rồi gỡ

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài tiếp, trong dự án đó. uv add rich, xem uv tree, rồi uv remove rich. Sau khi gỡ, mở pyproject lên, dòng dependencies sẽ trông như thế nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm thêm rồi gỡ", "board.kicker": "TỰ LÀM", "board.items": [{"t": "uv add rich", "at": "uv add rich", "icon": "plug", "c": 1}, {"t": "uv remove rich", "at": "rồi uv remove", "icon": "trash", "c": 2}, {"t": "dependencies = ?", "at": "dòng dependencies", "icon": "question", "c": 6}]}
- beats: "uv add rich" → uv add rich; "rồi uv remove" → uv remove rich; "dòng dependencies" → dependencies = ?

## Scene 42 — Đáp án thêm rồi gỡ

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trở về danh sách rỗng, hai ngoặc vuông không có gì bên trong. uv remove dọn cả pyproject, uv.lock và .venv, nên không để lại dấu vết như khi bạn gỡ tay rồi quên ghi lại. Thư mục .venv cũng không còn gói đó."
- slots: {"board.layout": "big", "board.title": "Đáp án thêm rồi gỡ", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "[]", "s": "dọn cả ba nơi", "at": "Trở về", "c": "ok"}]}
- beats: "Trở về" → []
- sound: sfx__ui__ding-success__v1 @ "Trở về"

## Scene 43 — Tự làm đọc toml

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. Thư viện chuẩn có tomllib để đọc file TOML. File mẫu có name là shop và hai package. Viết code in tên dự án và số package. Lấy số package bằng cách nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm đọc toml", "board.kicker": "TỰ LÀM", "board.items": [{"t": "tomllib", "at": "Thư viện chuẩn có", "icon": "search", "c": 1}, {"t": "name, dependencies", "at": "File mẫu có", "icon": "file", "c": 2}, {"t": "Đếm bằng gì?", "at": "bằng cách nào", "icon": "question", "c": 6}]}
- beats: "Thư viện chuẩn có" → tomllib; "File mẫu có" → name, dependencies; "bằng cách nào" → Đếm bằng gì?

## Scene 44 — Đáp án đọc toml

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng len của list dependencies. tomllib load đọc file mở ở chế độ rb, trả về dict, lấy bảng project ra. Từ đó name là chuỗi shop, còn dependencies là list hai phần tử, nên len ra hai. Thư viện này có sẵn, không phải cài."
- slots: {"code.file": "tracks/python/core/L1-junior/023-uv-basics/code/you_do_4_read_toml.py", "code.highlight": "1-6", "code.lang": "python", "code.output": "shop\n2"}

## Scene 45 — Ôn nhanh

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Lệnh nào thêm package? Chạy chương trình bằng lệnh nào để khỏi kích hoạt? Và hai file nào phải commit cùng nhau? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Thêm package?", "at": "Lệnh nào thêm", "icon": "question", "c": 1}, {"t": "Chạy không kích hoạt?", "at": "để khỏi kích hoạt", "icon": "question", "c": 2}, {"t": "Commit hai file nào?", "at": "hai file nào", "icon": "question", "c": 3}]}
- beats: "Lệnh nào thêm" → Thêm package?; "để khỏi kích hoạt" → Chạy không kích hoạt?; "hai file nào" → Commit hai file nào?

## Scene 46 — Tóm lại

- type: summary
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. uv init tạo dự án, uv add và uv remove quản lý package. uv run chạy trong đúng môi trường. pyproject ghi điều muốn, uv.lock ghi bản chính xác, commit cả hai. uv sync dựng lại. Đừng cài chen bằng pip."
- slots: {"summary.points": ["uv init, add, remove", "uv run: khỏi kích hoạt", "commit pyproject.toml + uv.lock", "uv sync dựng lại"]}

## Scene 47 — Bài tiếp

- type: cta
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã có công cụ gọn để dựng dự án. Giờ là lúc làm một dự án thật: đọc file CSV chi tiêu và xuất báo cáo theo tháng. Bài tiếp theo: mini-project báo cáo chi tiêu. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Mini-project: báo cáo chi tiêu theo tháng"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__ding-success__v1 | "lo hết" |
| 12 | sfx__ui__ding-success__v1 | "Chỉ .venv" |
| 21 | sfx__ui__ding-success__v1 | "Bản cũ" |
| 26 | sfx__ui__ding-success__v1 | "Không" |
| 28 | sfx__ui__ding-success__v1 | "Chạy được" |
| 31 | sfx__ui__ding-success__v1 | "Hai file" |
| 38 | sfx__ui__ding-success__v1 | "commit cả hai" |
| 42 | sfx__ui__ding-success__v1 | "Trở về" |
