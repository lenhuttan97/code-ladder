---
format: youtube
lesson: tracks/java/core/L1-junior/019-hashmap/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Hook

- type: hook
- duration: 5s
- transition_in: cut
- voiceover: "Bỏ vào HashMap rồi lấy lại bị null. Vì sao? Hôm nay mình gỡ đúng lỗi này, trong chưa tới sáu phút."
- slots: {"hook.text": "get() trả về null?!"}
- beats: "null" → chữ null bật lên
- sound: sfx__transition__whoosh__v1 @ "Bỏ vào"

## Scene 2 — Title

- type: title
- duration: 12s
- transition_in: slide
- voiceover: "HashMap lưu cặp key→value và chọn key đúng. Tìm theo key, không duyệt từ đầu như ArrayList. Đây là cấu trúc dữ liệu quan trọng nhất trong Java, dùng xuyên suốt mọi dự án."
- slots: {"title.kicker": "JAVA #019", "title.title": "HashMap: key→value"}
- beats: "HashMap" → hiện tiêu đề lớn; "key" → nhấn từ khóa

## Scene 3 — Analogy

- type: analogy
- duration: 15s
- transition_in: slide
- voiceover: "Giống như là tủ gửi đồ ở siêu thị. Bạn gửi đồ, nhận tấm thẻ số. Đưa đúng thẻ là mở đúng ngăn. Key là tấm thẻ, value là món đồ trong ngăn. Mỗi ngăn có một số, bạn nhớ số thì không cần mở hết tủ để tìm món đồ."
- slots: {"analogy.illustration": ["illus__object__locker__v1"], "analogy.label": "key = tấm thẻ · value = món đồ", "analogy.kicker": "Giống như là"}
- beats: "tấm thẻ" → hiện thẻ số; "đúng ngăn" → ngăn sáng lên

## Scene 4 — Diagram: hashCode chọn ngăn

- type: diagram
- duration: 15s
- transition_in: slide
- voiceover: "Khi get, Java gọi hashCode để chọn ngăn chứa key. Mỗi key có một mã băm, đưa nó vào một ngăn cụ thể trong mảng bên trong HashMap. Mã băm quyết định key nằm ở đâu, nên tìm kiếm không phải quét hết mảng."
- slots: {"diagram.nodes": [{"id": "key", "label": "key"}, {"id": "hash", "label": "hashCode()"}, {"id": "bucket", "label": "chọn ngăn"}], "diagram.edges": [["key", "hash"], ["hash", "bucket"]]}
- beats: "hashCode" → sáng nút hashCode(); "chọn ngăn" → sáng nút chọn ngăn

## Scene 5 — Diagram: equals tìm value

- type: diagram
- duration: 15s
- transition_in: slide
- voiceover: "Trong ngăn đó, Java dùng equals để tìm đúng key. Nếu hai key bằng nhau theo equals, thì lấy được đúng value. Sai một bước là ra null. Hai object khác nhau nhưng bằng nhau theo equals sẽ được coi là cùng một key."
- slots: {"diagram.nodes": [{"id": "bucket", "label": "chọn ngăn"}, {"id": "eq", "label": "equals()"}, {"id": "value", "label": "value"}], "diagram.edges": [["bucket", "eq"], ["eq", "value"]]}
- beats: "equals" → sáng nút equals(); "trả về value" → sáng nút value

## Scene 6 — React

- type: react
- duration: 2.5s
- transition_in: cut
- voiceover: "Hai bước: hashCode chọn ngăn, equals tìm key."
- slots: {"react.pose": "thinking", "react.caption": "hashCode chọn ngăn, equals tìm key"}
- beats: "hashCode" → mascot chỉ tay; "equals" → mascot gật đầu
- sound: sfx__ui__pop__v1 @ "Hai bước"

## Scene 7 — Code: khai báo HashMap

- type: code
- duration: 18s
- transition_in: slide
- voiceover: "Đầu tiên, mình khai báo HashMap để lưu các cặp từ và số lần xuất hiện. Sử dụng TreeMap để in ra theo thứ tự chữ cái, thay vì thứ tự thêm vào."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java", "code.highlight": "4-5,7", "code.lang": "java", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "HashMap" → sáng dòng 4-5; "lưu từ và số lần" → sáng dòng 7

## Scene 8 — Code: vòng lặp merge

- type: code
- duration: 18s
- transition_in: slide
- voiceover: "Mình duyệt qua từng từ trong câu một lượt. Với mỗi từ, mình gọi merge: nếu từ chưa có trong map, đặt giá trị là 1; nếu đã có, cộng thêm 1 vào giá trị cũ. Cách này ngắn gọn và dễ đọc hơn. Sau vòng lặp, map chứa đủ số lần xuất hiện của mọi từ."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java", "code.highlight": "8-9", "code.lang": "java", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "mỗi từ" → sáng dòng 8; "cộng thêm 1" → sáng dòng 9

## Scene 9 — Code: in kết quả

- type: code
- duration: 15s
- transition_in: slide
- voiceover: "Cuối cùng, mình duyệt qua map và in ra từng từ cùng số lần xuất hiện của nó. Kết quả sắp xếp theo bảng chữ cái, từ 'the' xuất hiện ba lần nhiều nhất. Các từ còn lại xuất hiện một lần, trừ 'and' xuất hiện hai lần."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java", "code.highlight": "11-13", "code.lang": "java", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "in ra" → sáng dòng 11-13

## Scene 10 — Terminal: biên dịch

- type: terminal
- duration: 15s
- transition_in: slide
- voiceover: "Biên dịch toàn bộ mã Java bằng javac. Lệnh javac -d out dịch tất cả các file .java thành bytecode và lưu vào thư mục out. Sau đó bạn có thể chạy chương trình đã biên dịch. Bytecode là định dạng mà máy ảo Java có thể hiểu và chạy được trên mọi nền tảng."
- slots: {"terminal.command": "javac -d out WordCount.java BrokenKey.java FixedKey.java", "terminal.stdout": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "javac" → hiện lệnh biên dịch

## Scene 11 — Terminal: chạy WordCount

- type: terminal
- duration: 18s
- transition_in: slide
- voiceover: "Chạy chương trình đã biên dịch. Kết quả in ra: and 2, bird 1, cat 1, dog 1, the 3. Ba ngôn ngữ Java, Python và Node.js cho cùng một kết quả, vì chúng dùng cùng cách đếm. Điều này chứng minh cách đếm tần suất từ là tương tự trên mọi ngôn ngữ."
- slots: {"terminal.command": "java -cp out WordCount", "terminal.stdout": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "Kết quả" → hiện đầu ra từng dòng

## Scene 12 — Code: Python

- type: code
- duration: 15s
- transition_in: slide
- voiceover: "Tương tự, Python dùng dict để đếm số lần xuất hiện của mỗi từ trong câu. Mình dùng get với giá trị mặc định là 0, nếu từ chưa có thì bắt đầu từ 0, rồi cộng thêm 1 mỗi lần gặp từ. Cách viết này ngắn gọn và không cần kiểm tra xem khóa đã tồn tại hay chưa."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/word_count.py", "code.highlight": "2-6", "code.lang": "python", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "mỗi từ" → sáng dòng 2-6

## Scene 13 — Code: Node.js

- type: code
- duration: 15s
- transition_in: slide
- voiceover: "JavaScript dùng Map để lưu từ và số lần xuất hiện. Mình set từ làm khóa và số lần làm giá trị, sau đó in ra theo thứ tự chữ cái. Cú pháp tương tự Java, dùng số nguyên không dấu phẩy. Map trong JavaScript giữ thứ tự thêm vào, nên kết quả in ra dễ theo dõi."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/wordCount.js", "code.highlight": "2-8", "code.lang": "javascript", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "mỗi từ" → sáng dòng 2-8

## Scene 14 — React

- type: react
- duration: 2.5s
- transition_in: cut
- voiceover: "Ba ngôn ngữ cho cùng một kết quả."
- slots: {"react.pose": "happy", "react.caption": "Ba ngôn ngữ, cùng kết quả"}
- beats: "cùng kết quả" → mascot gật đầu
- sound: sfx__ui__pop__v1 @ "Ba ngôn ngữ"

## Scene 15 — Mistake: Key thiếu equals/hashCode

- type: mistake
- duration: 22s
- transition_in: slide
- voiceover: "Class Point thiếu equals và hashCode. Mình bỏ một đối tượng Point vào map, rồi lấy lại bằng một đối tượng Point khác nhưng có cùng giá trị. Kết quả là nhận null, vì Java so sánh theo địa chỉ bộ nhớ, hai object giống hệt nhau vẫn được coi là khác nhau. Để sửa, mình cần viết equals và hashCode, hoặc dùng record để Java tự sinh."
- slots: {"mistake.code_wrong": "tracks/java/core/L1-junior/019-hashmap/code/BrokenKey.java", "mistake.error": "null", "mistake.code_fix": "tracks/java/core/L1-junior/019-hashmap/code/FixedKey.java"}
- beats: "nhận null" → hiện null đỏ; "thiếu equals" → nổi bật dòng khai báo class Point

## Scene 16 — React

- type: react
- duration: 2.5s
- transition_in: cut
- voiceover: "Giống hệt nhau mà sao lại khác?"
- slots: {"react.pose": "thinking", "react.caption": "Giống hệt nhau mà sao khác?"}
- beats: "khác" → mascot gõ trán

## Scene 17 — Code: dùng record

- type: code
- duration: 18s
- transition_in: slide
- voiceover: "Mình đổi Point thành record, Java tự động sinh equals và hashCode dựa trên các trường x và y. Lần này, hai Point có cùng giá trị x và y sẽ được coi là giống hệt nhau, nên map tìm được đúng key. Đây là cách nhanh nhất để sửa lỗi so sánh key trong Java hiện đại."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/FixedKey.java", "code.highlight": "4-11", "code.lang": "java", "code.output": "get(new Point(1, 2)) = A"}
- beats: "record" → sáng dòng 4; "tự sinh" → sáng dòng 10-11

## Scene 18 — Terminal: chạy FixedKey

- type: terminal
- duration: 15s
- transition_in: slide
- voiceover: "Mình chạy lại chương trình FixedKey. Lần này lấy được A, vì record đã sinh equals và hashCode tự động, nên map tìm được đúng key dưới ô lưu trữ. Kết quả chứng minh record giải quyết vấn đề so sánh key một cách chính xác."
- slots: {"terminal.command": "java -cp out FixedKey", "terminal.stdout": "get(new Point(1, 2)) = A"}
- beats: "lấy được A" → hiện "A" xanh

## Scene 19 — Code: Java so sánh

- type: code
- duration: 15s
- transition_in: slide
- voiceover: "Java HashMap: phương thức get trả null nếu key không có trong map. Để tránh null, bạn dùng getOrDefault với giá trị mặc định mà bạn muốn, ví dụ getOrDefault(key, 0). Cách này giúp tránh lỗi NullPointerException khi làm việc với giá trị không có."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java", "code.highlight": "38-39", "code.lang": "java", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "null" → sáng dòng getOrDefault

## Scene 20 — Code: Python so sánh

- type: code
- duration: 15s
- transition_in: slide
- voiceover: "Python dict: d[k] báo KeyError nếu key thiếu, còn d.get(k) trả None khi không tìm thấy. Muốn giá trị mặc định, bạn dùng get(k, default) thay vì truy cập trực tiếp qua ngoặc vuông. Đây là cách an toàn hơn để truy cập khóa có thể không tồn tại."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/word_count.py", "code.highlight": "1-6", "code.lang": "python", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "KeyError / None" → sáng dòng 2-6

## Scene 21 — Code: Node.js so sánh

- type: code
- duration: 15s
- transition_in: slide
- voiceover: "JavaScript Map: phương thức get trả undefined nếu key không có trong map. Để gán giá trị mặc định, bạn dùng toán tử ?? (nullish coalescing) khi get trả undefined. Toán tử ?? chỉ gán giá trị mặc định khi giá trị trái vế là null hoặc undefined."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/wordCount.js", "code.highlight": "1-8", "code.lang": "javascript", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "undefined / ??" → sáng dòng 1-8

## Scene 22 — Compare: getOrDefault vs dict.get vs Map.get ??

- type: compare
- duration: 20s
- transition_in: slide
- voiceover: "getOrDefault trong Java, get trong Python, và toán tử ?? trong JavaScript — mỗi cách xử lý key thiếu khác nhau, nhưng mục đích giống nhau: tránh null hay undefined làm hỏng chương trình khi làm việc với map. Mỗi ngôn ngữ có cách riêng, nhưng nguyên tắc luôn kiểm tra trước khi truy cập giá trị."
- slots: {"compare.left": "Java HashMap\nget(key) trả null nếu sai\ngetOrDefault(key, default)\ntránh null", "compare.right": "Python dict\nd[k] báo KeyError\nd.get(k) trả None\nget(k, default)\nJavaScript Map\nget(k) trả undefined\nget(k) ?? default", "compare.verdict": "Key nên là String, Integer, hoặc record"}
- beats: "null" → sáng cột trái; "KeyError / undefined" → sáng cột phải

## Scene 23 — Diagram: ArrayList O(n) vs HashMap O(1)

- type: diagram
- duration: 18s
- transition_in: slide
- voiceover: "ArrayList quét từ đầu đến cuối mỗi khi tìm phần tử, nên càng danh sách dài càng chậm: O(n). HashMap trung bình O(1) vì dùng hashCode để nhảy trực tiếp đến ngăn, trừ khi nhiều key rơi cùng một ngăn gây xung đột và chậm lại. Đây là lý do HashMap nhanh hơn nhiều ArrayList khi tìm kiếm."
- slots: {"diagram.nodes": [{"id": "array", "label": "ArrayList quét O(n)"}, {"id": "hash", "label": "HashMap O(1)"}, {"id": "bucket", "label": "xung đột"}], "diagram.edges": [["array", "bucket"], ["hash", "bucket"]]}
- beats: "O(n)" → sáng nút ArrayList; "O(1)" → sáng nút HashMap

## Scene 24 — Summary

- type: summary
- duration: 20s
- transition_in: slide
- voiceover: "Ba điều cần nhớ: hashCode chọn ngăn chứa key, equals tìm đúng key trong ngăn, và key nên là thứ không đổi sau khi đã đặt vào map. Dùng String, Integer, hoặc record làm key an toàn nhất."
- slots: {"summary.points": ["hashCode() chọn ngăn", "equals() tìm đúng key", "Key không đổi: String, Integer, record"]}
- beats: mỗi ý hiện theo lời đọc

## Scene 25 — Code: xem lại toàn bộ WordCount

- type: code
- duration: 18s
- transition_in: slide
- voiceover: "Xem lại toàn bộ mã WordCount, từ khai báo HashMap đến duyệt câu và in kết quả cuối cùng. Đây là cách dùng HashMap chuẩn và hiệu quả nhất trong Java."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java", "code.highlight": "4-13", "code.lang": "java", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "toàn bộ" → hiện toàn bộ mã; "từ khai báo đến in" → quét từ trên xuống

## Scene 26 — CTA

- type: cta
- duration: 20s
- transition_in: slide
- voiceover: "Bài sau: Ngoại lệ trong Java. Hẹn gặp bạn ở đó. Đừng quên theo dõi kênh để không bỏ lỡ bài tiếp theo về xử lý lỗi trong Java."
- slots: {"cta.next_lesson": "Bài sau: Ngoại lệ trong Java"}
- beats: "Ngoại lệ trong Java" → mascot vẫy tay

## Build list

Tất cả dòng dưới là tài nguyên đã có trong kho (`video-engine/library/index.json`). Mỗi `NEW:` đã được dựng, thêm vào kho, rồi thay thế bằng id thực.

- DONE: Minh họa tủ gửi đồ nhiều ngăn có số, một tấm thẻ số, nét phẳng theo bảng màu night (illus__object__locker__v1) — đã vào kho (tự vẽ, CC0)
- DONE: SFX whoosh chuyển phần đầu video (sfx__transition__whoosh__v1) — đã vào kho
- DONE: SFX báo lỗi (sfx__ui__error-buzz__v1) — đã vào kho
- DONE: SFX báo đúng (sfx__ui__ding-success__v1) — đã vào kho
- DONE: SFX pop cho mascot (sfx__ui__pop__v1) — đã vào kho
- DONE: Nhạc nền không lời dưới giọng (bgm__instrumental__insistent__v1) — đã vào kho

## Sound cue sheet

# | source id | description | go (anchor) | end | notes
1 | bgm__instrumental__insistent__v1 | nhạc nền | "Bỏ vào" | hết video | duck dưới giọng
2 | sfx__transition__whoosh__v1 | whoosh mở đầu | "Bỏ vào" | +1s | đỉnh đúng khung cắt
3 | sfx__ui__pop__v1 | mascot xuất hiện | "Hai bước" | +0.2s |
4 | sfx__ui__pop__v1 | mascot xuất hiện | "Ba ngôn ngữ" | +0.2s |
5 | sfx__ui__error-buzz__v1 | báo lỗi | "nhận null" | +0.5s | nhẹ
6 | sfx__ui__ding-success__v1 | báo đúng | "lấy được A" | +0.3s | nhẹ
