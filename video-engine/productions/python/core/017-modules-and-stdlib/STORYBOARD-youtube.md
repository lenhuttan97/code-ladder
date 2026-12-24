---
format: youtube
lesson: tracks/python/core/L1-junior/017-modules-and-stdlib/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 7.3s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File của bạn đã dài vài trăm dòng, tìm một hàm phải cuộn mỏi tay. Và một chương trình khác cần đúng hàm đó. Chẳng lẽ chép sang?"
- slots: {"hook.text": "Chép hàm sang file khác?"}

## Scene 2 — Hứa

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn tách được hàm ra file riêng và import lại, hiểu dòng name bằng main, và biết tìm hàm có sẵn trong thư viện chuẩn trước khi tự viết. Ví dụ chính là module tính giá của một cửa hàng."
- slots: {"title.kicker": "PYTHON #017", "title.title": "Tách file, dùng lại", "title.sub": "import → __main__ → thư viện chuẩn → lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Module là gì

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài hàm đã gom code thành từng hàm. Khi có vài chục hàm, một file trở nên khó tìm. Module giải quyết việc đó: mỗi file đuôi py là một module, và file khác lấy được hàm của nó bằng import."
- slots: {"board.layout": "flow", "board.title": "Module là gì", "board.kicker": "KHÁI NIỆM", "board.items": [{"t": "file dài khó tìm", "at": "trở nên khó tìm", "icon": "warning", "c": "warn"}, {"t": "file .py: module", "at": "mỗi file đuôi py", "icon": "file", "c": 1}, {"t": "import để dùng lại", "at": "bằng import", "icon": "plug", "c": 6}]}
- beats: "trở nên khó tìm" → file dài khó tìm; "mỗi file đuôi py" → file .py: module; "bằng import" → import để dùng lại

## Scene 5 — Đoán gọi ceil

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File bạn viết import math ở dòng đầu, rồi ở dòng sau in ceil của hai phẩy một, gọi thẳng tên ceil. Chương trình in ra ba, hay báo lỗi? Bấm dừng và chọn."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gọi ceil", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "import math", "at": "viết import math", "icon": "plug", "c": 6}, {"t": "print(ceil(2.1))", "at": "gọi thẳng tên ceil", "icon": "pencil", "c": 1}, {"t": "Ra 3 hay lỗi?", "at": "in ra ba, hay", "icon": "question", "c": 6}]}
- beats: "viết import math" → import math; "gọi thẳng tên ceil" → print(ceil(2.1)); "in ra ba, hay" → Ra 3 hay lỗi?

## Scene 6 — Quên tên module

- type: mistake
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Name Error: tên ceil chưa được định nghĩa. Lệnh import math chỉ đưa vào file cái tên math, còn các hàm vẫn nằm bên trong nó. Phải gọi math chấm ceil thì mới tới được hàm đó, hoặc nạp riêng ceil."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/broken_no_prefix.py", "mistake.error": "NameError: name 'ceil' is not defined", "mistake.code_fix": "video-engine/productions/python/core/017-modules-and-stdlib/snippets/fixed_no_prefix.py"}
- sound: sfx__ui__error-buzz__v1 @ "Name Error"

## Scene 7 — Hai cách import

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cách thứ nhất là import pricing, rồi gọi pricing chấm add tax, nhìn là biết hàm từ đâu ra. Cách thứ hai là from pricing import add tax, rồi gọi thẳng add tax, gọn khi dùng nhiều lần. Cả hai đều chạy được, khác nhau ở chỗ đọc code."
- slots: {"board.layout": "versus", "board.title": "Hai cách import", "board.kicker": "SO SÁNH", "board.items": [{"t": "import pricing", "at": "Cách thứ nhất", "icon": "file", "c": 1, "l": ["pricing.add_tax()", "rõ nguồn gốc"]}, {"t": "from ... import", "at": "Cách thứ hai", "icon": "key", "c": 2, "l": ["gọi add_tax()", "gọn khi dùng nhiều"]}]}
- beats: "Cách thứ nhất" → import pricing; "Cách thứ hai" → from ... import

## Scene 8 — Tránh dấu sao

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Còn một cách nữa là from pricing import dấu sao, nên tránh. Nó đổ mọi tên vào file của bạn, đọc code không biết tên nào từ đâu ra, và các tên dễ đè lên nhau mà không báo gì. Lấy tên nào thì ghi rõ tên đó ra."
- slots: {"board.layout": "flow", "board.title": "Tránh dấu sao", "board.kicker": "LƯU Ý", "board.items": [{"t": "from ... import *", "at": "import dấu sao", "icon": "warning", "c": "warn"}, {"t": "không rõ từ đâu", "at": "không biết tên nào", "icon": "search"}, {"t": "dễ đè lên nhau", "at": "dễ đè lên nhau", "icon": "cross", "c": "warn"}]}
- beats: "import dấu sao" → from ... import *; "không biết tên nào" → không rõ từ đâu; "dễ đè lên nhau" → dễ đè lên nhau

## Scene 9 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Rõ nguồn gốc thì đọc mới yên!"
- slots: {"react.pose": "point", "react.caption": "Rõ *nguồn* mới dễ đọc!"}

## Scene 10 — Đoán đuôi py

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bạn viết import pricing chấm py, ghi cả đuôi file cho chắc. Trong thư mục có file pricing. Python nạp được, hay báo lỗi gì? Bấm dừng rồi đoán."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đuôi py", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "import pricing.py", "at": "import pricing chấm py", "icon": "pencil", "c": 6}, {"t": "có file pricing.py", "at": "có file pricing", "icon": "file", "c": 1}, {"t": "Được hay lỗi?", "at": "nạp được, hay", "icon": "question", "c": 6}]}
- beats: "import pricing chấm py" → import pricing.py; "có file pricing" → có file pricing.py; "nạp được, hay" → Được hay lỗi?

## Scene 11 — Đáp án đuôi py

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Module Not Found Error. Sau chữ import là tên module, tức tên file bỏ đuôi py. Dấu chấm khiến Python hiểu là tìm một module con tên py bên trong pricing, mà pricing không phải package. Bỏ đuôi đi là nạp được ngay."
- slots: {"board.layout": "big", "board.title": "Đáp án đuôi py", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Lỗi", "s": "viết: import pricing", "at": "Module Not Found", "c": "ok"}]}
- beats: "Module Not Found" → Lỗi
- sound: sfx__ui__ding-success__v1 @ "Module Not Found"

## Scene 12 — Đoán chạy hai lần

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File a có một dòng in chữ A, nằm ngoài mọi hàm. File b viết import a hai lần liền nhau. Chạy b, chữ A hiện mấy lần, hay không hiện lần nào? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán chạy hai lần", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "a.py: print(\"A\")", "at": "in chữ A", "icon": "file", "c": 1}, {"t": "b.py: import a x2", "at": "import a hai lần", "icon": "repeat", "c": 6}, {"t": "Mấy lần?", "at": "hiện mấy lần", "icon": "question", "c": 6}]}
- beats: "in chữ A" → a.py: print("A"); "import a hai lần" → b.py: import a x2; "hiện mấy lần" → Mấy lần?

## Scene 13 — import chạy cả file

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đúng một lần. Lần import đầu tiên, Python chạy file từ trên xuống, kể cả lệnh print nằm ngoài hàm. Các lần sau trong cùng chương trình chỉ dùng lại kết quả đã nạp, không chạy lại. Dòng import thứ hai gần như không tốn gì."
- slots: {"board.layout": "flow", "board.title": "import chạy cả file", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "lần đầu chạy hết", "at": "Lần import đầu tiên", "icon": "repeat"}, {"t": "print cũng chạy", "at": "kể cả lệnh print", "icon": "eye"}, {"t": "lần sau: dùng lại", "at": "Các lần sau", "icon": "check", "c": "ok"}]}
- beats: "Lần import đầu tiên" → lần đầu chạy hết; "kể cả lệnh print" → print cũng chạy; "Các lần sau" → lần sau: dùng lại
- sound: sfx__ui__ding-success__v1 @ "Đúng một lần"

## Scene 14 — Đoán làm tròn lên

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cửa hàng đóng hộp, mỗi hộp sáu món. Khách mua mười ba món. Chia ra được hơn hai hộp một chút. Cần bao nhiêu hộp, và sau phép chia phải làm tròn kiểu nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán làm tròn lên", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "13 món, hộp 6", "at": "mỗi hộp sáu món", "icon": "data", "c": 1}, {"t": "13 / 6 = 2.17", "at": "hơn hai hộp", "icon": "scale"}, {"t": "Mấy hộp, hàm nào?", "at": "bao nhiêu hộp", "icon": "question", "c": 6}]}
- beats: "mỗi hộp sáu món" → 13 món, hộp 6; "hơn hai hộp" → 13 / 6 = 2.17; "bao nhiêu hộp" → Mấy hộp, hàm nào?

## Scene 15 — Module tính giá

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cần ba hộp, vì món lẻ vẫn phải có hộp đựng, và math chấm ceil làm tròn lên đúng kiểu đó. Đây là module pricing: nạp math, đặt TAX PERCENT viết hoa cho giá trị không đổi, rồi hai hàm add tax và boxes needed."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/pricing.py", "code.highlight": "1-11,14-16", "code.lang": "python", "code.output": "Thử boxes_needed: 3"}

## Scene 16 — Chạy trực tiếp

- type: terminal
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy thẳng file pricing. Hai dòng Thử hiện ra: add tax một trăm nghìn ra một trăm lẻ tám nghìn, và mười ba món cần ba hộp. Đây là phần chạy thử ở cuối file. Chạy thử kiểu này giúp kiểm hàm trước khi nơi khác dùng tới."
- slots: {"terminal.command": "python3 pricing.py", "terminal.stdout": "Thử add_tax: 108000\nThử boxes_needed: 3"}

## Scene 17 — Đoán dòng Thử

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ một file khác, shop app, viết import pricing. Mà vừa học: import chạy cả file. Vậy khi chạy shop app, hai dòng Thử có hiện ra không? Nhìn kỹ câu if ở cuối pricing."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dòng Thử", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "shop_app: import pricing", "at": "shop app, viết import", "icon": "plug", "c": 6}, {"t": "Dòng Thử có hiện?", "at": "Thử có hiện ra", "icon": "question", "c": 6}, {"t": "if __name__ == \"__main__\":", "at": "câu if ở cuối", "icon": "key", "c": 1}]}
- beats: "shop app, viết import" → shop_app: import pricing; "Thử có hiện ra" → Dòng Thử có hiện?; "câu if ở cuối" → if __name__ == "__main__":

## Scene 18 — name bằng main

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không hiện. Python gán biến name cho mỗi file. File chạy trực tiếp thì name bằng main, nên khối if chạy. File được import thì name bằng tên module, ở đây là pricing, nên khối if bị bỏ qua. Vì vậy một file vừa chạy riêng được, vừa làm module được."
- slots: {"board.layout": "versus", "board.title": "name bằng main", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "chạy trực tiếp", "at": "File chạy trực tiếp", "icon": "check", "c": "ok", "l": ["__name__ là", "__main__"]}, {"t": "được import", "at": "File được import", "icon": "plug", "c": 2, "l": ["__name__ là", "pricing"]}]}
- beats: "File chạy trực tiếp" → chạy trực tiếp; "File được import" → được import
- sound: sfx__ui__ding-success__v1 @ "Không hiện"

## Scene 19 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một câu if phân vai rõ ràng!"
- slots: {"react.pose": "cheer", "react.caption": "Một câu if, *phân vai* rõ!"}

## Scene 20 — Dùng module

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là shop app. Dòng một import cả module, dòng hai lấy riêng boxes needed. Phải trả hai trăm bảy mươi nghìn, hai mươi món cần bốn hộp, và thuế đọc thẳng từ pricing, là tám phần trăm. Mỗi hàm chỉ viết một lần, ở module."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/shop_app.py", "code.highlight": "1-2,4-7", "code.lang": "python", "code.output": "Phải trả: 270000\nSố hộp: 4\nThuế: 8 %"}

## Scene 21 — Đoán kiểu import

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bài tên khách. Module text tools có hàm clean name. Trong chương trình chính, dòng in gọi thẳng clean name, không có tên module phía trước. Vậy dòng đầu file phải viết import theo kiểu nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán kiểu import", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "text_tools.clean_name", "at": "Module text tools", "icon": "file", "c": 1}, {"t": "gọi: clean_name(guest)", "at": "gọi thẳng clean name", "icon": "pencil", "c": 6}, {"t": "import kiểu nào?", "at": "viết import theo kiểu nào", "icon": "question", "c": 6}]}
- beats: "Module text tools" → text_tools.clean_name; "gọi thẳng clean name" → gọi: clean_name(guest); "viết import theo kiểu nào" → import kiểu nào?

## Scene 22 — Đáp án kiểu import

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Viết from text tools import clean name. Chỉ kiểu này mới đưa thẳng tên clean name vào file. Nếu viết import text tools thì dòng in phải gọi text tools chấm clean name mới chạy được. Lệnh from chỉ đưa vào đúng tên đứng sau chữ import."
- slots: {"board.layout": "big", "board.title": "Đáp án kiểu import", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "from", "s": "from text_tools import clean_name", "at": "Viết from", "c": "ok"}]}
- beats: "Viết from" → from
- sound: sfx__ui__ding-success__v1 @ "Viết from"

## Scene 23 — Đoán làm sạch tên

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "clean name cắt chuỗi bằng split không đối số, nối lại bằng một dấu cách, rồi gọi title để viết hoa chữ đầu mỗi từ. Đưa vào chữ lan anh thừa rất nhiều khoảng trắng, bạn nhận được gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán làm sạch tên", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "split, join, title", "at": "cắt chuỗi bằng split", "icon": "gear"}, {"t": "\"  lan   anh \"", "at": "chữ lan anh thừa", "icon": "data", "c": 1}, {"t": "Kết quả?", "at": "bạn nhận được gì", "icon": "question", "c": 6}]}
- beats: "cắt chuỗi bằng split" → split, join, title; "chữ lan anh thừa" → "  lan   anh "; "bạn nhận được gì" → Kết quả?

## Scene 24 — Module tên khách

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nhận được Lan Anh, gọn và viết hoa đúng. split không đối số bỏ hết khoảng trắng thừa, join nối lại bằng một dấu cách, title viết hoa chữ đầu mỗi từ. Chữ MINH viết hoa hết cũng thành Minh."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/text_tools.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "Lan Anh"}

## Scene 25 — Chạy danh sách khách

- type: code
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy we do guests: hai khách in ra Lan Anh và Minh. Dòng cuối in biến name của chính file đang chạy trực tiếp, nên bạn thấy chữ main bọc trong hai dấu gạch dưới. Module được import thì mang tên của nó, file đang chạy thì không."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/we_do_guests.py", "code.highlight": "1,3-5", "code.lang": "python", "code.output": "Khách: Lan Anh\nKhách: Minh\nTên module: __main__"}

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một hàm dọn sạch cả danh sách!"
- slots: {"react.pose": "happy", "react.caption": "Một hàm, *dọn sạch* cả list!"}

## Scene 27 — Một chỗ sửa thuế

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nếu thuế đổi, bạn chỉ sửa TAX PERCENT trong pricing. Mọi chương trình import module đó đều nhận giá trị mới ở lần chạy sau. Và đặt import ở đầu file để người đọc thấy ngay file cần gì. Chép hàm sang nhiều file thì phải sửa từng nơi."
- slots: {"board.layout": "flow", "board.title": "Một chỗ sửa thuế", "board.kicker": "LỢI ÍCH", "board.items": [{"t": "sửa một chỗ", "at": "chỉ sửa TAX", "icon": "pencil", "c": 1}, {"t": "mọi nơi nhận", "at": "Mọi chương trình import", "icon": "plug", "c": "ok"}, {"t": "import ở đầu", "at": "đặt import ở đầu", "icon": "file"}]}
- beats: "chỉ sửa TAX" → sửa một chỗ; "Mọi chương trình import" → mọi nơi nhận; "đặt import ở đầu" → import ở đầu

## Scene 28 — Đoán random trùng tên

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn lưu một file tên random chấm py cạnh chương trình, rồi trong chương trình import random và gọi randint. Máy tung được xúc xắc, hay có chuyện? Bấm dừng."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán random trùng tên", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "có file random.py", "at": "file tên random chấm py", "icon": "file", "c": 1}, {"t": "random.randint(1, 6)", "at": "gọi randint", "icon": "pencil", "c": 6}, {"t": "Tung được không?", "at": "tung được xúc xắc", "icon": "question", "c": 6}]}
- beats: "file tên random chấm py" → có file random.py; "gọi randint" → random.randint(1, 6); "tung được xúc xắc" → Tung được không?

## Scene 29 — File bạn đứng trước

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Attribute Error: module random không có randint. Python tìm trong thư mục chương trình trước, rồi mới tới thư viện chuẩn, nên lấy nhầm file của bạn. Đổi tên nó thành dice game là xong. Phần sau của thông báo cũng gợi ý đổi tên."
- slots: {"board.layout": "chat", "board.title": "File bạn đứng trước", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "AttributeError: no attribute 'randint'", "at": "Báo Attribute Error", "who": "ai", "mark": "err"}, {"t": "thư mục chương trình được tìm trước", "at": "tìm trong thư mục", "who": "ai"}, {"t": "đổi tên: dice_game.py", "at": "Đổi tên nó", "who": "you", "mark": "ok"}]}
- beats: "Báo Attribute Error" → AttributeError: no attribute 'randint'; "tìm trong thư mục" → thư mục chương trình được tìm trước; "Đổi tên nó" → đổi tên: dice_game.py
- sound: sfx__ui__error-buzz__v1 @ "Attribute Error"

## Scene 30 — Đoán gõ sai tên

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn viết import pricng, thiếu chữ i, rồi gọi add tax qua cái tên đó. Lỗi báo ngay ở dòng import, hay đợi tới dòng gọi hàm? Bấm dừng rồi trả lời."
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán gõ sai tên", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "import pricng", "at": "viết import pricng", "icon": "pencil", "c": 6}, {"t": "pricng.add_tax(1000)", "at": "gọi add tax", "icon": "data", "c": 1}, {"t": "Lỗi ở dòng nào?", "at": "ở dòng import", "icon": "question", "c": 6}]}
- beats: "viết import pricng" → import pricng; "gọi add tax" → pricng.add_tax(1000); "ở dòng import" → Lỗi ở dòng nào?

## Scene 31 — Không tìm thấy module

- type: mistake
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi ngay ở dòng import: Module Not Found Error, không có module tên pricng. Có ba lý do thường gặp: gõ sai tên, file nằm ở thư mục khác, hoặc package chưa cài. So từng chữ với tên file là thấy. Dòng gọi hàm phía sau chưa kịp chạy."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/broken_missing_module.py", "mistake.error": "ModuleNotFoundError: No module named 'pricng'", "mistake.code_fix": "video-engine/productions/python/core/017-modules-and-stdlib/snippets/fixed_missing_module.py"}
- sound: sfx__ui__error-buzz__v1 @ "Module Not Found"

## Scene 32 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Thiếu một chữ là lạc cả module!"
- slots: {"react.pose": "oops", "react.caption": "Thiếu *một chữ* là lạc!"}

## Scene 33 — Thư viện chuẩn

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cài Python là có sẵn hàng trăm module, gọi chung là thư viện chuẩn. math cho phép toán, random cho số ngẫu nhiên, statistics cho thống kê, còn datetime, json và csv sẽ gặp ở các bài sau. Muốn biết module có gì thì mở trang tài liệu của nó."
- slots: {"board.layout": "cards", "board.title": "Thư viện chuẩn", "board.kicker": "CÓ SẴN", "board.items": [{"t": "math", "s": "toán", "at": "math cho phép toán", "icon": "data"}, {"t": "random", "s": "ngẫu nhiên", "at": "random cho số", "icon": "repeat"}, {"t": "statistics", "s": "thống kê", "at": "statistics cho", "icon": "scale"}, {"t": "json, csv", "s": "bài sau", "at": "json và csv", "icon": "file"}]}
- beats: "math cho phép toán" → math; "random cho số" → random; "statistics cho" → statistics; "json và csv" → json, csv

## Scene 34 — Đoán sqrt

- type: board
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "math có hàm sqrt tính căn bậc hai. Cạnh huyền của tam giác vuông ba và bốn là căn của hai mươi lăm. print math chấm sqrt của hai mươi lăm hiện năm, hay năm chấm không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán sqrt", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "math.sqrt(25)", "at": "tính căn bậc hai", "icon": "data", "c": 6}, {"t": "5 hay 5.0?", "at": "hiện năm, hay", "icon": "question", "c": 6}]}
- beats: "tính căn bậc hai" → math.sqrt(25); "hiện năm, hay" → 5 hay 5.0?

## Scene 35 — Căn và làm tròn xuống

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hiện năm chấm không, vì sqrt trả về số thực. Dòng dưới dùng math chấm floor, làm tròn xuống, nên bảy phẩy chín thành bảy. Hai hàm này có sẵn, không phải tự viết vòng lặp nào. Muốn ra số nguyên năm thì bọc thêm int."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/you_do_1_math.py", "code.highlight": "1,3-4", "code.lang": "python", "code.output": "5.0\n7"}

## Scene 36 — Đoán trung vị

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cần trung bình và trung vị của ba số bốn, tám, chín. Trung vị là số đứng giữa sau khi xếp. Hai con số là bao nhiêu, và trung bình có bằng trung vị không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán trung vị", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "[4, 8, 9]", "at": "ba số bốn, tám, chín", "icon": "data", "c": 1}, {"t": "trung vị = số giữa", "at": "số đứng giữa", "icon": "target"}, {"t": "mean, median = ?", "at": "Hai con số", "icon": "question", "c": 6}]}
- beats: "ba số bốn, tám, chín" → [4, 8, 9]; "số đứng giữa" → trung vị = số giữa; "Hai con số" → mean, median = ?

## Scene 37 — statistics

- type: code
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trung bình là bảy, trung vị là tám, không bằng nhau. Bạn chỉ cần from statistics import mean và median. Tra tài liệu trước khi tự viết thì được ngay hàm đã kiểm kỹ, mà code ngắn hẳn. Số bốn nhỏ đã kéo trung bình xuống."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/you_do_2_statistics.py", "code.highlight": "1,3-5", "code.lang": "python", "code.output": "7\n8"}

## Scene 38 — Tra trước khi viết

- type: board
- duration: 12.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cần một hàm phổ biến thì làm theo ba bước. Tra mục lục thư viện chuẩn. Đọc mô tả hàm. Rồi thử với một list nhỏ đã biết trước đáp án, đúng thì mới đem dùng. Tự viết lại thì dễ sót trường hợp hơn hàm đã được dùng rộng rãi."
- slots: {"board.layout": "flow", "board.title": "Tra trước khi viết", "board.kicker": "THÓI QUEN", "board.items": [{"t": "tra mục lục", "at": "Tra mục lục", "icon": "search", "c": 1}, {"t": "đọc mô tả", "at": "Đọc mô tả", "icon": "file", "c": 2}, {"t": "thử list nhỏ", "at": "thử với một list", "icon": "check", "c": "ok"}]}
- beats: "Tra mục lục" → tra mục lục; "Đọc mô tả" → đọc mô tả; "thử với một list" → thử list nhỏ

## Scene 39 — Tự làm năm nhuận

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Tra module calendar, tìm hàm kiểm tra năm nhuận, rồi in các năm nhuận từ hai nghìn hai mươi đến hai nghìn ba mươi. range phải viết tới số nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm năm nhuận", "board.kicker": "TỰ LÀM", "board.items": [{"t": "module calendar", "at": "Tra module calendar", "icon": "search", "c": 6}, {"t": "in năm nhuận 2020-2030", "at": "in các năm nhuận", "icon": "data"}, {"t": "range tới số nào?", "at": "range phải viết", "icon": "question", "c": 6}]}
- beats: "Tra module calendar" → module calendar; "in các năm nhuận" → in năm nhuận 2020-2030; "range phải viết" → range tới số nào?

## Scene 40 — Đáp án năm nhuận

- type: code
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "range phải viết tới hai nghìn ba mươi mốt, vì điểm dừng không được lấy. Hàm cần tìm là isleap, nạp bằng from calendar import isleap. Vòng lặp in ra hai nghìn hai mươi, hai mươi tư và hai mươi tám. Module calendar lo luôn quy tắc năm chia hết cho một trăm."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/you_do_4_leap.py", "code.highlight": "1,3-5", "code.lang": "python", "code.output": "2020\n2024\n2028"}

## Scene 41 — Đoán kết quả nhiệt độ

- type: board
- duration: 15.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một bài để luyện: module temperature có hàm to fahrenheit, tính celsius nhân chín, chia năm, cộng ba mươi hai. Chương trình weather import hàm đó. Với ba mươi độ C, nó in ra số nào, số nguyên hay số thực?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán kết quả nhiệt độ", "board.kicker": "TỰ LÀM", "board.items": [{"t": "temperature.py", "at": "module temperature", "icon": "file", "c": 1}, {"t": "c * 9 / 5 + 32", "at": "celsius nhân chín", "icon": "scale"}, {"t": "30 độ C: in gì?", "at": "ba mươi độ C", "icon": "question", "c": 6}]}
- beats: "module temperature" → temperature.py; "celsius nhân chín" → c * 9 / 5 + 32; "ba mươi độ C" → 30 độ C: in gì?

## Scene 42 — Đáp án nhiệt độ

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "In tám mươi sáu chấm không. Phép chia một gạch chéo luôn cho số thực, nên kết quả mang đuôi chấm không. Muốn ra số nguyên thì phải tự đổi bằng int hoặc dùng hai gạch chéo ngay trong công thức."
- slots: {"code.file": "tracks/python/core/L1-junior/017-modules-and-stdlib/code/you_do_3_weather.py", "code.highlight": "1,3", "code.lang": "python", "code.output": "86.0"}

## Scene 43 — Ôn nhanh

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. import math xong thì gọi ceil thế nào? File được import thì name bằng gì? Và vì sao không đặt tên file là random chấm py? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Gọi ceil thế nào?", "at": "gọi ceil thế nào", "icon": "question", "c": 1}, {"t": "import: name bằng gì?", "at": "thì name bằng gì", "icon": "question", "c": 2}, {"t": "Sao tránh random.py?", "at": "không đặt tên file", "icon": "question", "c": 3}]}
- beats: "gọi ceil thế nào" → Gọi ceil thế nào?; "thì name bằng gì" → import: name bằng gì?; "không đặt tên file" → Sao tránh random.py?

## Scene 44 — Tóm lại

- type: summary
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. Mỗi file py là một module. import chạy cả file một lần, nên phần thử đặt trong khối name bằng main. Đừng đặt tên trùng thư viện chuẩn, và tra thư viện trước khi tự viết. Gặp lỗi lạ thì xem lại tên file."
- slots: {"summary.points": ["import module hoặc from ... import", "import chạy cả file một lần", "Phần thử: if __name__ == __main__", "Tra thư viện chuẩn trước"]}

## Scene 45 — Bài tiếp

- type: cta
- duration: 10.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đã biết chia code thành nhiều file. Giờ là lúc ghép hàm, dict, ngoại lệ và module thành một chương trình thật. Bài tiếp theo: dự án sổ liên lạc. Nhớ tự làm bài năm nhuận trước nhé. Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Dự án sổ liên lạc"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 6 | sfx__ui__error-buzz__v1 | "Name Error" |
| 11 | sfx__ui__ding-success__v1 | "Module Not Found" |
| 13 | sfx__ui__ding-success__v1 | "Đúng một lần" |
| 18 | sfx__ui__ding-success__v1 | "Không hiện" |
| 22 | sfx__ui__ding-success__v1 | "Viết from" |
| 29 | sfx__ui__error-buzz__v1 | "Attribute Error" |
| 31 | sfx__ui__error-buzz__v1 | "Module Not Found" |
