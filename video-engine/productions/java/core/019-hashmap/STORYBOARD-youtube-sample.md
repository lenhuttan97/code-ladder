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
- voiceover: "Bỏ vào HashMap rồi lấy lại bị null. Vì sao? Hôm nay mình gỡ đúng lỗi này."
- slots: {"hook.text": "get() trả về null?!"}
- beats: "null" → chữ null bật lên
- sound: sfx__transition__whoosh__v1 @ "Bỏ vào"

## Scene 2 — Intro

- type: intro
- duration: 3.6s
- transition_in: cut
- slots: {"intro.mode": "long"}
- beats: gõ lệnh → Enter → tên kênh

## Scene 3 — Title

- type: title
- duration: 10s
- transition_in: cut
- voiceover: "HashMap lưu cặp key và value. Tìm theo key, không duyệt từ đầu như ArrayList. Đây là cấu trúc dữ liệu quan trọng bậc nhất trong Java, dùng xuyên suốt mọi dự án."
- slots: {"title.kicker": "JAVA #019", "title.title": "HashMap: key→value"}
- beats: "HashMap" → hiện tiêu đề

## Scene 4 — Analogy

- type: analogy
- duration: 10s
- transition_in: cut
- voiceover: "Giống như là tủ gửi đồ ở siêu thị. Bạn gửi đồ, nhận tấm thẻ số. Đưa đúng thẻ là mở đúng ngăn. Key là tấm thẻ, value là món đồ trong ngăn."
- slots: {"analogy.illustration": ["illus__object__locker__v1"], "analogy.label": "key = tấm thẻ · value = món đồ", "analogy.kicker": "Giống như là"}
- beats: "tấm thẻ" → hiện thẻ số

## Scene 5 — Diagram: hashCode chọn ngăn

- type: diagram
- duration: 10s
- transition_in: cut
- voiceover: "Khi get, Java gọi hashCode để chọn ngăn chứa key. Mã băm quyết định key nằm ở đâu, nên tìm kiếm không phải quét hết mảng."
- slots: {"diagram.nodes": [{"id": "key", "label": "key"}, {"id": "hash", "label": "hashCode()"}, {"id": "bucket", "label": "chọn ngăn"}], "diagram.edges": [["key", "hash"], ["hash", "bucket"]]}
- beats: "hashCode" → sáng nút hashCode()

## Scene 6 — Code: vòng lặp merge

- type: code
- duration: 12s
- transition_in: cut
- voiceover: "Mình duyệt qua từng từ trong câu. Với mỗi từ, mình gọi merge: nếu từ chưa có trong map, đặt giá trị là một; nếu đã có, cộng thêm một vào giá trị cũ."
- slots: {"code.file": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java", "code.highlight": "8-9", "code.lang": "java", "code.output": "and=2\nbird=1\ncat=1\ndog=1\nthe=3"}
- beats: "merge" → sáng dòng 8-9
- sound: sfx__ui__pop__v1 @ "merge"

## Scene 7 — Terminal: chạy WordCount

- type: terminal
- duration: 10s
- transition_in: cut
- voiceover: "Biên dịch rồi chạy chương trình. Kết quả in ra: and hai, bird một, cat một, dog một, the ba."
- slots: {"terminal.command": "javac -d out WordCount.java && java -cp out WordCount", "terminal.stdout": "and=2\nbird=1\ncat=1\ndog=1\nthe=3", "terminal.file": "WordCount.java", "terminal.source": "tracks/java/core/L1-junior/019-hashmap/code/WordCount.java"}
- beats: "Kết quả" → hiện đầu ra
