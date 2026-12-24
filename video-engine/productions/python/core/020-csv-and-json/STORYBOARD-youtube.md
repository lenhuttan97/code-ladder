---
format: youtube
lesson: tracks/python/core/L1-junior/020-csv-and-json/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Mồi

- type: hook
- duration: 6.8s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bảng giá có ba cột, đơn hàng có món lồng trong món. Ghi mỗi dòng một giá trị như bài trước thì đọc lại kiểu gì?"
- slots: {"hook.text": "Dữ liệu nhiều cột, ghi sao?"}

## Scene 2 — Hứa

- type: title
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Xem xong video này, bạn đọc và ghi được file CSV, lưu dữ liệu lồng nhau bằng JSON, chọn đúng định dạng cho từng loại dữ liệu, và né ba lỗi hay gặp. Ví dụ chính là một thực đơn đi từ bảng tính sang JSON."
- slots: {"title.kicker": "PYTHON #020", "title.title": "CSV và JSON", "title.sub": "CSV → đọc, ghi → JSON → ba lỗi"}

## Scene 3 — Intro kênh

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Vì sao cần định dạng chung

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nếu mỗi người tự nghĩ ra một cách ghi file thì chương trình khác sẽ không đọc được. CSV và JSON là hai định dạng mà gần như ngôn ngữ và phần mềm nào cũng hiểu, nên dùng chúng để trao đổi dữ liệu."
- slots: {"board.layout": "flow", "board.title": "Vì sao cần định dạng chung", "board.kicker": "BỐI CẢNH", "board.items": [{"t": "tự chế: khó đọc", "at": "tự nghĩ ra", "icon": "warning", "c": "warn"}, {"t": "CSV và JSON", "at": "CSV và JSON", "icon": "file", "c": 1}, {"t": "ai cũng hiểu", "at": "cũng hiểu", "icon": "check", "c": "ok"}]}
- beats: "tự nghĩ ra" → tự chế: khó đọc; "CSV và JSON" → CSV và JSON; "cũng hiểu" → ai cũng hiểu

## Scene 5 — CSV là một bảng

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong CSV, mỗi dòng là một bản ghi, các cột cách nhau bởi dấu phẩy, và dòng đầu thường là tên cột. Ví dụ dòng đầu là name, price, note, các dòng sau là từng món với giá và ghi chú."
- slots: {"board.layout": "cards", "board.title": "CSV là một bảng", "board.kicker": "HÌNH DẠNG", "board.items": [{"t": "mỗi dòng: bản ghi", "s": "một món", "at": "mỗi dòng là một bản ghi", "icon": "data"}, {"t": "cột: dấu phẩy", "s": "ngăn cách", "at": "các cột cách nhau", "icon": "cut"}, {"t": "dòng đầu: tên cột", "s": "name, price", "at": "dòng đầu thường", "icon": "key"}]}
- beats: "mỗi dòng là một bản ghi" → mỗi dòng: bản ghi; "các cột cách nhau" → cột: dấu phẩy; "dòng đầu thường" → dòng đầu: tên cột

## Scene 6 — Đoán split

- type: board
- duration: 13.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dòng ghi tên món là Bánh mì, trứng, trong ngoặc kép, rồi tới giá hai mươi lăm nghìn. Bạn tự cắt dòng đó bằng split dấu phẩy. Được mấy mảnh, hai hay nhiều hơn?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán split", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "\"Bánh mì, trứng\",25000", "at": "tên món là Bánh mì", "icon": "data", "c": 1}, {"t": "line.split(\",\")", "at": "split dấu phẩy", "icon": "cut", "c": 6}, {"t": "Mấy mảnh?", "at": "Được mấy mảnh", "icon": "question", "c": 6}]}
- beats: "tên món là Bánh mì" → "Bánh mì, trứng",25000; "split dấu phẩy" → line.split(","); "Được mấy mảnh" → Mấy mảnh?

## Scene 7 — Dùng module csv

- type: board
- duration: 12.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Được ba mảnh, vì dấu phẩy trong tên món cũng bị cắt. Ô có dấu phẩy được bọc trong ngoặc kép, và module csv hiểu quy tắc này. Vì vậy đừng tự cắt bằng split, hãy để module lo. Cặp nháy kép đó cũng được module tự gỡ ra."
- slots: {"board.layout": "flow", "board.title": "Dùng module csv", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "split: 3 mảnh, sai", "at": "Được ba mảnh", "icon": "cross", "c": "warn"}, {"t": "ngoặc kép bọc ô", "at": "bọc trong ngoặc kép", "icon": "lock"}, {"t": "dùng module csv", "at": "module csv hiểu", "icon": "check", "c": "ok"}]}
- beats: "Được ba mảnh" → split: 3 mảnh, sai; "bọc trong ngoặc kép" → ngoặc kép bọc ô; "module csv hiểu" → dùng module csv
- sound: sfx__ui__ding-success__v1 @ "module csv hiểu"

## Scene 8 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một dấu phẩy, gãy cả dòng!"
- slots: {"react.pose": "oops", "react.caption": "Một *dấu phẩy*, gãy dòng!"}

## Scene 9 — DictReader và DictWriter

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "DictReader duyệt ra từng dòng dưới dạng dict, khoá là tên cột. DictWriter thì ghi ngược lại: writeheader ghi dòng tên cột, còn writerow ghi một dict thành một dòng. Cả hai nhận một file đang mở. Đọc và ghi đều gọi theo tên cột."
- slots: {"board.layout": "flow", "board.title": "DictReader và DictWriter", "board.kicker": "HAI CÔNG CỤ", "board.items": [{"t": "DictReader → dict", "at": "DictReader duyệt ra", "icon": "search", "c": 1}, {"t": "writeheader()", "at": "writeheader ghi", "icon": "key"}, {"t": "writerow(dict)", "at": "writerow ghi", "icon": "pencil", "c": 6}]}
- beats: "DictReader duyệt ra" → DictReader → dict; "writeheader ghi" → writeheader(); "writerow ghi" → writerow(dict)

## Scene 10 — Đoán kiểu của giá

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bảng giá ghi ba mươi lăm nghìn ở cột price. Bạn đọc bằng DictReader rồi lấy row price. Giá trị đó là một con số để cộng ngay được, hay là thứ khác?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán kiểu của giá", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "price: 35000", "at": "ba mươi lăm nghìn", "icon": "money", "c": 1}, {"t": "row[\"price\"]", "at": "lấy row price", "icon": "search", "c": 6}, {"t": "Kiểu gì?", "at": "Giá trị đó là", "icon": "question", "c": 6}]}
- beats: "ba mươi lăm nghìn" → price: 35000; "lấy row price" → row["price"]; "Giá trị đó là" → Kiểu gì?

## Scene 11 — Đáp án kiểu của giá

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Nó là chuỗi. CSV không ghi kiểu dữ liệu, nên mọi ô đọc ra đều là chuỗi, kể cả ô trông như số. Muốn cộng trừ thì phải tự đổi bằng int hoặc float. Bảng tính hiện nó là số, còn Python thì nhận chữ."
- slots: {"board.layout": "big", "board.title": "Đáp án kiểu của giá", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Chuỗi", "s": "CSV không ghi kiểu", "at": "Nó là chuỗi", "c": "ok"}]}
- beats: "Nó là chuỗi" → Chuỗi
- sound: sfx__ui__ding-success__v1 @ "Nó là chuỗi"

## Scene 12 — newline rỗng

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Khi mở file cho module csv, luôn thêm newline bằng chuỗi rỗng. Module này tự lo việc xuống dòng. Thiếu tham số đó, trên Windows file ghi ra sẽ có dòng trống xen giữa các dòng. Khi đọc cũng nên truyền tham số này."
- slots: {"board.layout": "versus", "board.title": "newline rỗng", "board.kicker": "THÓI QUEN", "board.items": [{"t": "newline=\"\"", "at": "luôn thêm newline", "icon": "check", "c": "ok", "l": ["csv tự xuống dòng"]}, {"t": "thiếu newline", "at": "Thiếu tham số đó", "icon": "warning", "c": "warn", "l": ["Windows: dòng trống"]}]}
- beats: "luôn thêm newline" → newline=""; "Thiếu tham số đó" → thiếu newline

## Scene 13 — Phản ứng

- type: react
- duration: 2.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chuỗi rỗng cứu cả bảng!"
- slots: {"react.pose": "point", "react.caption": "*newline=\"\"* là xong!"}

## Scene 14 — Đoán JSON

- type: board
- duration: 13.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ tới đơn hàng có món lồng trong món. CSV chỉ là một bảng phẳng. Nhìn vào dữ liệu Python gồm dict chứa list, định dạng JSON ghi None và True thành chữ gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán JSON", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "None, True", "at": "Nhìn vào dữ liệu", "icon": "data", "c": 6}, {"t": "{\"scores\": [8, 9.5]}", "at": "dict chứa list", "icon": "data", "c": 1}, {"t": "JSON ghi sao?", "at": "JSON ghi None", "icon": "question", "c": 6}]}
- beats: "Nhìn vào dữ liệu" → None, True; "dict chứa list" → {"scores": [8, 9.5]}; "JSON ghi None" → JSON ghi sao?

## Scene 15 — Python sang JSON

- type: board
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "JSON trông rất giống Python: dict thành object, list và tuple thành array, chuỗi bắt buộc nháy kép. None thành null, còn True thành true viết thường. Số, đúng sai và cấu trúc lồng nhau đều giữ được. Còn tuple đọc lại sẽ thành list."
- slots: {"board.layout": "rows", "board.title": "Python sang JSON", "board.kicker": "BẢNG ĐỔI", "board.items": [{"t": "dict → object {}", "at": "dict thành object", "icon": "data", "c": 1}, {"t": "list, tuple → array", "at": "thành array", "icon": "data", "c": 2}, {"t": "None → null", "at": "None thành null", "icon": "key"}, {"t": "True → true", "at": "True thành true", "icon": "check"}]}
- beats: "dict thành object" → dict → object {}; "thành array" → list, tuple → array; "None thành null" → None → null; "True thành true" → True → true
- sound: sfx__ui__ding-success__v1 @ "None thành null"

## Scene 16 — Bốn hàm

- type: board
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Module json có bốn hàm. dump và load làm việc với file. dumps và loads, có thêm chữ s, làm việc với chuỗi. Chữ s là string. dump ghi ra, load đọc vào, nhớ theo cặp như vậy là không lẫn."
- slots: {"board.layout": "cards", "board.title": "Bốn hàm", "board.kicker": "dump VÀ dumps", "board.items": [{"t": "dump(data, file)", "s": "ghi ra file", "at": "dump và load", "icon": "file"}, {"t": "load(file)", "s": "đọc từ file", "at": "làm việc với file", "icon": "search"}, {"t": "dumps / loads", "s": "với chuỗi", "at": "dumps và loads", "icon": "chat"}]}
- beats: "dump và load" → dump(data, file); "làm việc với file" → load(file); "dumps và loads" → dumps / loads

## Scene 17 — Đoán tiếng Việt

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn đổi dict có khoá tên, giá trị Hoa, thành chuỗi JSON bằng dumps mà không thêm tham số nào. In ra màn hình, chữ tên có hiện đúng tiếng Việt không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán tiếng Việt", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "{\"tên\": \"Hoa\"}", "at": "khoá tên", "icon": "data", "c": 1}, {"t": "json.dumps(data)", "at": "bằng dumps", "icon": "gear", "c": 6}, {"t": "Chữ có dấu?", "at": "hiện đúng tiếng Việt", "icon": "question", "c": 6}]}
- beats: "khoá tên" → {"tên": "Hoa"}; "bằng dumps" → json.dumps(data); "hiện đúng tiếng Việt" → Chữ có dấu?

## Scene 18 — Đáp án tiếng Việt

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không. Chữ có dấu bị ghi thành mã kiểu gạch chéo u. Đọc lại vẫn đúng, chỉ khó đọc bằng mắt. Thêm ensure ascii bằng False thì chữ Việt giữ nguyên, và indent bằng hai để thụt lề. Hai tham số này chỉ đổi cách viết ra."
- slots: {"board.layout": "big", "board.title": "Đáp án tiếng Việt", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "ensure_ascii=False", "at": "Không. Chữ", "c": "ok"}]}
- beats: "Không. Chữ" → Không
- sound: sfx__ui__ding-success__v1 @ "Không. Chữ"

## Scene 19 — In JSON tiếng Việt

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đây là bản có ensure ascii bằng False. True trong Python ra true, None ra null, còn chữ Việt hiện đúng như gõ. Khoá và chuỗi đều nằm trong ngoặc kép, đúng quy tắc của JSON. File JSON mở ra là đọc được ngay."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/you_do_1_dumps.py", "code.highlight": "1-3", "code.lang": "python", "code.output": "{\"tên\": \"Hoa\", \"đã học\": true, \"lớp\": null}"}

## Scene 20 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chữ Việt đã trở lại nguyên hình!"
- slots: {"react.pose": "cheer", "react.caption": "Chữ Việt *hiện nguyên* rồi!"}

## Scene 21 — Ví dụ chính

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ làm việc thật: có menu chấm csv xuất từ bảng tính. Ta cần lọc món còn bán, đổi giá về số, rồi lưu thành file JSON cho chương trình khác dùng. Cuối cùng đọc lại file đó để kiểm."
- slots: {"board.layout": "flow", "board.title": "Ví dụ chính", "board.kicker": "THỰC ĐƠN", "board.items": [{"t": "menu.csv", "at": "menu chấm csv", "icon": "file", "c": 1}, {"t": "lọc, đổi giá", "at": "lọc món còn bán", "icon": "gear"}, {"t": "menu.json", "at": "thành file JSON", "icon": "file", "c": 2}]}
- beats: "menu chấm csv" → menu.csv; "lọc món còn bán" → lọc, đổi giá; "thành file JSON" → menu.json

## Scene 22 — Đoán đổi giá ở đâu

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Trong vòng lặp đọc CSV, bạn thêm món vào list dishes. Nên đổi price thành số ngay ở đây, hay cứ để chuỗi rồi đổi sau, ở chỗ nào cần cộng? Vì sao?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán đổi giá ở đâu", "board.kicker": "TỰ NGHĨ", "board.items": [{"t": "đổi ngay lúc đọc", "at": "ngay ở đây", "icon": "target", "c": 1}, {"t": "đổi khi cần", "at": "đổi sau", "icon": "repeat", "c": 2}, {"t": "Cách nào hơn?", "at": "Vì sao", "icon": "question", "c": 6}]}
- beats: "ngay ở đây" → đổi ngay lúc đọc; "đổi sau" → đổi khi cần; "Vì sao" → Cách nào hơn?

## Scene 23 — Đọc và lọc thực đơn

- type: code
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đổi ngay lúc đọc. Từ đây price luôn là số, chỗ khác không phải nhớ. Mỗi dòng còn bán thành một dict có name và price. Dùng row name rõ hơn row số không, và vẫn đúng khi cột đổi chỗ."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/menu_to_json.py", "code.highlight": "1-8", "code.lang": "python", "code.output": "Số món: 2"}

## Scene 24 — Ghi và đọc lại

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phần sau ghi ra menu chấm json bằng dump, gồm số món và danh sách món, rồi đọc lại bằng load. Giá đọc từ JSON vẫn là số, nên cộng thêm một nghìn được ngay, không cần đổi lần nữa."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/menu_to_json.py", "code.highlight": "10-18", "code.lang": "python", "code.output": "Trà đào 36000"}

## Scene 25 — Chạy thực đơn

- type: terminal
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chạy menu to json. Chè đã bị lọc vì không còn bán, nên chỉ còn hai món. Giá in ra đã cộng một nghìn. Tên Bánh mì, trứng vẫn nguyên vẹn một ô, dù bên trong có dấu phẩy. Giá gốc trong file menu vẫn giữ nguyên."
- slots: {"terminal.command": "python3 menu_to_json.py", "terminal.stdout": "Số món: 2\nTrà đào 36000\nBánh mì, trứng 26000"}

## Scene 26 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dấu phẩy trong ô không sao hết!"
- slots: {"react.pose": "cheer", "react.caption": "Dấu phẩy *trong ô* vẫn ổn!"}

## Scene 27 — Đoán điểm lẻ

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Cùng làm bảng điểm. Hai học sinh được tám phẩy năm và bảy, ghi ra CSV rồi đọc lại để tính trung bình. Đổi ô score bằng int có ổn không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán điểm lẻ", "board.kicker": "CÙNG LÀM", "board.items": [{"t": "score: 8.5 và 7", "at": "tám phẩy năm và bảy", "icon": "data", "c": 1}, {"t": "int(row[\"score\"])", "at": "bằng int", "icon": "gear", "c": 6}, {"t": "Ổn không?", "at": "có ổn không", "icon": "question", "c": 6}]}
- beats: "tám phẩy năm và bảy" → score: 8.5 và 7; "bằng int" → int(row["score"]); "có ổn không" → Ổn không?

## Scene 28 — Bảng điểm: ghi

- type: code
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không ổn, int của chuỗi tám chấm năm báo Value Error, phải dùng float. Phần ghi mở file với newline rỗng, tạo DictWriter với fieldnames là name và score, gọi writeheader rồi writerow từng học sinh. File ghi ra mở được bằng bảng tính."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/we_do_scores_csv.py", "code.highlight": "1-11", "code.lang": "python", "code.output": "Trung bình: 7.75"}

## Scene 29 — Bảng điểm: đọc

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Phần đọc dùng DictReader. Dòng tên cột không bị tính là dữ liệu, vì nó đã được lấy làm khoá. Mỗi dòng cộng điểm đã đổi bằng float và đếm thêm một. Trung bình ra bảy phẩy bảy lăm. Đọc cũng truyền newline rỗng như lúc ghi."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/we_do_scores_csv.py", "code.highlight": "13-19", "code.lang": "python", "code.output": "Trung bình: 7.75"}

## Scene 30 — Đoán khoá số

- type: board
- duration: 13.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có dict với khoá là số một, giá trị chữ một. Đổi ra chuỗi JSON rồi đọc ngược lại bằng loads. Khoá quay về vẫn là số một, hay đã đổi kiểu?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán khoá số", "board.kicker": "ĐOÁN KẾT QUẢ", "board.items": [{"t": "{1: \"một\"}", "at": "khoá là số một", "icon": "key", "c": 1}, {"t": "dumps rồi loads", "at": "đọc ngược lại", "icon": "repeat", "c": 6}, {"t": "Khoá kiểu gì?", "at": "Khoá quay về", "icon": "question", "c": 6}]}
- beats: "khoá là số một" → {1: "một"}; "đọc ngược lại" → dumps rồi loads; "Khoá quay về" → Khoá kiểu gì?

## Scene 31 — Đáp án khoá số

- type: board
- duration: 12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đã thành chuỗi một. Khoá trong JSON luôn là chuỗi, nên đi một vòng qua JSON thì khoá số biến thành chữ. Tra cứu bằng số một sau đó sẽ không thấy, phải tra bằng chuỗi. Khi thiết kế dữ liệu, nên dùng khoá chữ ngay từ đầu."
- slots: {"board.layout": "big", "board.title": "Đáp án khoá số", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "'1'", "s": "khoá JSON là chuỗi", "at": "Đã thành chuỗi", "c": "ok"}]}
- beats: "Đã thành chuỗi" → '1'
- sound: sfx__ui__ding-success__v1 @ "Đã thành chuỗi"

## Scene 32 — Đoán cộng hai ô

- type: board
- duration: 14.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi hay gặp đầu tiên. Cột qty có hai dòng, bút là hai và vở là mười. Gom hai ô vào list, rồi in tổng hai phần tử và in max. Bạn đoán hai dòng in ra gì?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán cộng hai ô", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "bút,2 và vở,10", "at": "bút là hai", "icon": "data", "c": 1}, {"t": "a + b, max(...)", "at": "in tổng hai phần tử", "icon": "gear", "c": 6}, {"t": "In ra gì?", "at": "hai dòng in ra gì", "icon": "question", "c": 6}]}
- beats: "bút là hai" → bút,2 và vở,10; "in tổng hai phần tử" → a + b, max(...); "hai dòng in ra gì" → In ra gì?

## Scene 33 — Cộng chuỗi

- type: code
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ra hai trăm mười, rồi hai. Cộng hai chuỗi là nối chữ, còn so chuỗi thì so từng ký tự, nên chữ hai đứng sau chữ một và thắng mười. Chương trình chạy trơn tru, không báo một lỗi nào."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/wrong_csv_text.py", "code.highlight": "4-8", "code.lang": "python", "code.output": "210\n2"}

## Scene 34 — Đổi kiểu ngay

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bọc int quanh ô qty ngay khi append vào list. Cộng ra mười hai, và max trả về mười. Đây là kiểu lỗi không có thông báo nào, chỉ có kết quả sai, nên cứ đọc CSV xong là đổi kiểu cột số ngay."
- slots: {"board.layout": "versus", "board.title": "Đổi kiểu ngay", "board.kicker": "CÁCH SỬA", "board.items": [{"t": "append(row[\"qty\"])", "at": "Bọc int quanh", "icon": "warning", "c": "warn", "l": ["chuỗi: 210 và 2"]}, {"t": "int(row[\"qty\"])", "at": "Cộng ra mười hai", "icon": "check", "c": "ok", "l": ["số: 12 và 10"]}]}
- beats: "Bọc int quanh" → append(row["qty"]); "Cộng ra mười hai" → int(row["qty"])

## Scene 35 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Hai cộng mười ra hai trăm mười!"
- slots: {"react.pose": "surprised", "react.caption": "2 + 10 = *210*?!"}

## Scene 36 — Đoán nháy đơn

- type: board
- duration: 12.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Lỗi tiếp theo. Bạn đưa cho loads một chuỗi viết kiểu Python, khoá name và giá trị Lan nằm trong nháy đơn. loads đọc được không, hay báo lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán nháy đơn", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "json.loads(...)", "at": "cho loads", "icon": "gear", "c": 1}, {"t": "\"{'name': 'Lan'}\"", "at": "nằm trong nháy đơn", "icon": "pencil", "c": 6}, {"t": "Đọc được không?", "at": "loads đọc được", "icon": "question", "c": 6}]}
- beats: "cho loads" → json.loads(...); "nằm trong nháy đơn" → "{'name': 'Lan'}"; "loads đọc được" → Đọc được không?

## Scene 37 — JSON cần nháy kép

- type: mistake
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo JSON Decode Error: tên thuộc tính phải nằm trong nháy kép, kèm dòng và cột. JSON không nhận nháy đơn. Chuỗi kiểu này thường do ghi str của data ra file, thay vì dùng dumps. Nhìn dòng và cột để tìm chỗ sai."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/020-csv-and-json/code/broken_single_quotes.py", "mistake.error": "json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)", "mistake.code_fix": "video-engine/productions/python/core/020-csv-and-json/snippets/fixed_single_quotes.py"}
- sound: sfx__ui__error-buzz__v1 @ "JSON Decode Error"

## Scene 38 — Đoán load chuỗi

- type: board
- duration: 12.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bạn có chuỗi JSON đúng chuẩn nằm trong một biến, và gọi json chấm load, không có chữ s, với chuỗi đó. Python đọc ra dict, hay dừng vì lỗi?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán load chuỗi", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "chuỗi JSON đúng", "at": "chuỗi JSON đúng chuẩn", "icon": "file", "c": 1}, {"t": "json.load(chuỗi)", "at": "không có chữ s", "icon": "gear", "c": 6}, {"t": "Ra dict hay lỗi?", "at": "đọc ra dict", "icon": "question", "c": 6}]}
- beats: "chuỗi JSON đúng chuẩn" → chuỗi JSON đúng; "không có chữ s" → json.load(chuỗi); "đọc ra dict" → Ra dict hay lỗi?

## Scene 39 — load khác loads

- type: mistake
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Báo Attribute Error: chuỗi không có thuộc tính read. load cần một file đang mở và gọi read trên đó. Có chuỗi trong tay thì dùng loads. Nhớ chữ s là string thì sẽ chọn đúng hàm. Với dump và dumps cũng nhớ y vậy."
- slots: {"mistake.code_wrong": "tracks/python/core/L1-junior/020-csv-and-json/code/broken_load_text.py", "mistake.error": "AttributeError: 'str' object has no attribute 'read'", "mistake.code_fix": "video-engine/productions/python/core/020-csv-and-json/snippets/fixed_load_text.py"}
- sound: sfx__ui__error-buzz__v1 @ "Attribute Error"

## Scene 40 — Phản ứng

- type: react
- duration: 2.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Một chữ s mà khác cả hàm!"
- slots: {"react.pose": "oops", "react.caption": "Thiếu *chữ s* là sai hàm!"}

## Scene 41 — Đoán dấu phẩy thừa

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "File JSON chứa object có khoá x bằng một, và còn một dấu phẩy sau phần tử cuối, giống cách Python vẫn cho phép. load đọc file này có được không?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Đoán dấu phẩy thừa", "board.kicker": "ĐOÁN LỖI", "board.items": [{"t": "{\"x\": 1,}", "at": "khoá x bằng một", "icon": "file", "c": 1}, {"t": "dấu phẩy cuối", "at": "dấu phẩy sau phần tử cuối", "icon": "cut", "c": 6}, {"t": "Đọc được không?", "at": "đọc file này", "icon": "question", "c": 6}]}
- beats: "khoá x bằng một" → {"x": 1,}; "dấu phẩy sau phần tử cuối" → dấu phẩy cuối; "đọc file này" → Đọc được không?

## Scene 42 — Đáp án dấu phẩy thừa

- type: board
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Không được, load báo JSON Decode Error. JSON không cho dấu phẩy sau phần tử cuối, khác với list và dict của Python. Tạo file bằng dump thì không bao giờ gặp lỗi này. Sửa file bằng tay thì nhớ bỏ dấu phẩy đó."
- slots: {"board.layout": "big", "board.title": "Đáp án dấu phẩy thừa", "board.kicker": "ĐÁP ÁN", "board.items": [{"t": "Không", "s": "bỏ dấu phẩy cuối", "at": "Không được", "c": "ok"}]}
- beats: "Không được" → Không
- sound: sfx__ui__ding-success__v1 @ "Không được"

## Scene 43 — Tự làm tính qty

- type: board
- duration: 14.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Đến lượt bạn. Một chuỗi JSON có items là list, gồm hai dict, qty lần lượt hai và năm. Viết code tính tổng qty. Phải đi qua mấy lớp dữ liệu mới tới từng con số?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm tính qty", "board.kicker": "TỰ LÀM", "board.items": [{"t": "items: qty 2 và 5", "at": "qty lần lượt", "icon": "data", "c": 1}, {"t": "tính tổng qty", "at": "tính tổng qty", "icon": "pencil"}, {"t": "Mấy lớp dữ liệu?", "at": "mấy lớp dữ liệu", "icon": "question", "c": 6}]}
- beats: "qty lần lượt" → items: qty 2 và 5; "tính tổng qty" → tính tổng qty; "mấy lớp dữ liệu" → Mấy lớp dữ liệu?

## Scene 44 — Đáp án tính qty

- type: code
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng loads, vì đang có chuỗi. Kết quả là dict, lấy items ra được list, duyệt từng phần tử rồi cộng qty. Số trong JSON đọc ra vẫn là số, nên tổng là bảy chứ không bị nối chữ. Nếu là CSV thì còn phải gọi int."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/you_do_2_loads.py", "code.highlight": "1-7", "code.lang": "python", "code.output": "7"}

## Scene 45 — Tự làm cấu hình

- type: board
- duration: 13s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cấu hình. load settings đọc file JSON, nhưng lần đầu chạy chưa hề có file. Bạn muốn khi đó dùng giao diện sáng. Viết phần xử lý lỗi thế nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm cấu hình", "board.kicker": "TỰ LÀM", "board.items": [{"t": "load_settings(path)", "at": "load settings đọc", "icon": "gear", "c": 1}, {"t": "chưa có file: light", "at": "giao diện sáng", "icon": "file"}, {"t": "Bắt lỗi gì?", "at": "Viết phần xử lý", "icon": "question", "c": 6}]}
- beats: "load settings đọc" → load_settings(path); "giao diện sáng" → chưa có file: light; "Viết phần xử lý" → Bắt lỗi gì?

## Scene 46 — Đáp án cấu hình

- type: code
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bắt File Not Found Error rồi trả về dict có theme là light. Lần gọi đầu vì thế ra light. Sau khi dump theme dark vào file, lần gọi thứ hai đọc được và ra dark. Người dùng mới vẫn chạy được ngay."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/you_do_3_settings.py", "code.highlight": "4-9,12-15", "code.lang": "python", "code.output": "light\ndark"}

## Scene 47 — Tự làm gộp doanh thu

- type: board
- duration: 13.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Bài cuối. File sales có cột city và amount, với Huế một trăm, Vinh năm mươi, Huế ba mươi. Cần tổng theo từng thành phố. Bạn cộng dồn bằng cấu trúc nào?"
- hold: 5s
- slots: {"board.layout": "rows", "board.title": "Tự làm gộp doanh thu", "board.kicker": "TỰ LÀM", "board.items": [{"t": "Huế 100, Vinh 50, Huế 30", "at": "với Huế một trăm", "icon": "data", "c": 1}, {"t": "tổng theo thành phố", "at": "theo từng thành phố", "icon": "target"}, {"t": "Cấu trúc nào?", "at": "bằng cấu trúc nào", "icon": "question", "c": 6}]}
- beats: "với Huế một trăm" → Huế 100, Vinh 50, Huế 30; "theo từng thành phố" → tổng theo thành phố; "bằng cấu trúc nào" → Cấu trúc nào?

## Scene 48 — Đáp án gộp doanh thu

- type: code
- duration: 11.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Dùng dict, khoá là tên thành phố. get trả về không khi thành phố chưa có, rồi cộng thêm int của amount. Huế gộp thành một trăm ba mươi, Vinh năm mươi, và dumps in ra dạng JSON. Mỗi thành phố chỉ còn một khoá."
- slots: {"code.file": "tracks/python/core/L1-junior/020-csv-and-json/code/you_do_4_group.py", "code.highlight": "7-11", "code.lang": "python", "code.output": "{\"Huế\": 130, \"Vinh\": 50}"}

## Scene 49 — CSV hay JSON

- type: board
- duration: 10.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Chọn theo hình dạng dữ liệu. Năm nghìn giao dịch gửi kế toán là một bảng phẳng, dùng CSV, mở được bằng bảng tính. Cấu hình có phần lồng trong phần thì dùng JSON, vì CSV không diễn tả được."
- slots: {"board.layout": "versus", "board.title": "CSV hay JSON", "board.kicker": "CHỌN ĐỊNH DẠNG", "board.items": [{"t": "CSV", "at": "dùng CSV", "icon": "data", "c": 1, "l": ["bảng phẳng", "mọi ô là chuỗi"]}, {"t": "JSON", "at": "dùng JSON", "icon": "file", "c": 2, "l": ["lồng nhau", "giữ kiểu"]}]}
- beats: "dùng CSV" → CSV; "dùng JSON" → JSON

## Scene 50 — Ôn nhanh

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Ôn nhanh ba câu. Ô CSV đọc ra kiểu gì? Có chuỗi JSON thì gọi load hay loads? Và muốn giữ chữ Việt khi ghi thì thêm tham số nào? Trả lời thành tiếng rồi nghe tóm lại."
- hold: 4s
- slots: {"board.layout": "rows", "board.title": "Ôn nhanh", "board.kicker": "ÔN CUỐI BÀI", "board.items": [{"t": "Ô CSV kiểu gì?", "at": "Ô CSV đọc ra", "icon": "question", "c": 1}, {"t": "load hay loads?", "at": "load hay loads", "icon": "question", "c": 2}, {"t": "Giữ chữ Việt?", "at": "giữ chữ Việt", "icon": "question", "c": 3}]}
- beats: "Ô CSV đọc ra" → Ô CSV kiểu gì?; "load hay loads" → load hay loads?; "giữ chữ Việt" → Giữ chữ Việt?

## Scene 51 — Tóm lại

- type: summary
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Tóm lại nhé. CSV là bảng phẳng, mọi ô là chuỗi, mở file nhớ newline rỗng. JSON giữ kiểu và cấu trúc lồng. dump load cho file, dumps loads cho chuỗi. Số đọc từ CSV thì nhớ đổi kiểu. Khoá JSON luôn là chuỗi."
- slots: {"summary.points": ["CSV: bảng phẳng, ô là chuỗi", "open(..., newline=\"\")", "JSON: giữ kiểu, lồng được", "dump/load file, dumps/loads chuỗi"]}

## Scene 52 — Bài tiếp

- type: cta
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: "Giờ dữ liệu của bạn đã trao đổi được với phần mềm khác. Nhưng còn ngày đặt hàng và giờ giao ở hai nước khác nhau thì sao? Bài tiếp theo: ngày giờ và múi giờ. Nhớ làm bài gộp doanh thu trước nhé! Hẹn gặp lại!"
- slots: {"cta.next_lesson": "Ngày giờ và múi giờ"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi dòng là tài nguyên đã có trong `video-engine/library/index.json`.

- DONE: SFX (sfx__ui__ding-success__v1)
- DONE: SFX (sfx__ui__error-buzz__v1)
- DONE: SFX whoosh ở mỗi điểm cắt (sfx__transition__whoosh__v1) — do `video_tools.xfade` thêm

## Sound cue sheet

| Cảnh | source id | từ neo |
|---|---|---|
| 7 | sfx__ui__ding-success__v1 | "module csv hiểu" |
| 11 | sfx__ui__ding-success__v1 | "Nó là chuỗi" |
| 15 | sfx__ui__ding-success__v1 | "None thành null" |
| 18 | sfx__ui__ding-success__v1 | "Không. Chữ" |
| 31 | sfx__ui__ding-success__v1 | "Đã thành chuỗi" |
| 37 | sfx__ui__error-buzz__v1 | "JSON Decode Error" |
| 39 | sfx__ui__error-buzz__v1 | "Attribute Error" |
| 42 | sfx__ui__ding-success__v1 | "Không được" |
