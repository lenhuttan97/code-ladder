---
format: tiktok
lesson: tracks/java/core/L1-junior/019-hashmap/lesson.md
level: L1
catalog_version: 1
---

<!-- Độ dài cảnh khớp giọng thật assets/voice-tiktok.wav (57.9 s: bản raw 50.9 s + khoảng lặng 0.8–1.2 s giữa các cảnh); cảnh title bỏ vì giọng chỉ 3.2 s, câu của nó gộp vào hook. -->
<!-- TikTok = mồi sang YouTube nhưng giải trọn một vấn đề: vì sao get() trả null với key tự định nghĩa. Đoạn code trong snippets/ cắt từ tracks/java/core/L1-junior/019-hashmap/code/{BrokenKey,FixedKey}.java (run.sh PASS); kết quả null / "A" là output thật. -->

## Scene 1 — Hook

- type: hook
- duration: 7.3s
- transition_in: cut
- voiceover: "Bỏ vào HashMap rồi, lấy ra lại được null. Vì sao? Hôm nay mình gỡ đúng lỗi này, trong chưa tới hai phút."
- slots: {"hook.text": "get() trả về null?!"}
- beats: "null" → chữ null bật lên
- sound: sfx__transition__whoosh__v1 @ "Bỏ vào"

## Scene 2 — Analogy

- type: analogy
- duration: 7.75s
- transition_in: slide
- voiceover: "Giống như là tủ gửi đồ ở siêu thị. Gửi đồ, bạn nhận tấm thẻ có số; đưa đúng thẻ là mở đúng ngăn. Key là tấm thẻ, value là món đồ."
- slots: {"analogy.illustration": ["illus__object__locker__v1"], "analogy.label": "key = tấm thẻ · value = món đồ", "analogy.kicker": "Giống như là"}
- beats: "tấm thẻ" → hiện thẻ; "đúng ngăn" → ngăn sáng lên

## Scene 3 — Diagram

- type: diagram
- duration: 7.55s
- transition_in: slide
- voiceover: "Khi get, Java làm hai bước: hashCode để chọn ngăn, rồi equals để tìm đúng key trong ngăn. Sai một bước là ra null."
- slots: {"diagram.nodes": [{"id": "key", "label": "key"}, {"id": "hash", "label": "hashCode()"}, {"id": "bucket", "label": "chọn ngăn"}, {"id": "eq", "label": "equals()"}, {"id": "value", "label": "value"}], "diagram.edges": [["key", "hash"], ["hash", "bucket"], ["bucket", "eq"], ["eq", "value"]]}
- beats: "hashCode" → sáng nút hashCode(); "chọn ngăn" → sáng nút chọn ngăn; "equals" → sáng nút equals(); "null" → mũi tên cuối đổi màu cảnh báo

## Scene 4 — Mistake

- type: mistake
- duration: 11.25s
- transition_in: slide
- voiceover: "Class Point thiếu equals và hashCode. Bỏ vào Point một hai, lấy bằng Point một hai mới: nhận về null. Đổi thành record, Java tự sinh hai hàm đó, và lấy ra được A."
- slots: {"mistake.code_wrong": "video-engine/productions/java/core/019-hashmap/snippets/PointWrong.java", "mistake.error": "null", "mistake.code_fix": "video-engine/productions/java/core/019-hashmap/snippets/PointFix.java"}
- beats: "nhận về null" → hiện null đỏ; "record" → chuyển sang code sửa; "được A" → hiện "A"
- sound: sfx__ui__error-buzz__v1 @ "nhận về null"; sfx__ui__ding-success__v1 @ "được A"

## Scene 5 — React

- type: react
- duration: 2.6s
- transition_in: cut
- voiceover: "Hai Point giống hệt nhau mà?"
- slots: {"react.pose": "shrug", "react.caption": "Giống hệt nhau mà?"}
- beats: "giống hệt" → mascot nhún vai
- sound: sfx__ui__pop__v1 @ "Hai Point"

## Scene 6 — Compare

- type: compare
- duration: 8.7s
- transition_in: slide
- voiceover: "Không có equals, Java so hai object theo địa chỉ, nên hai Point mới là hai thứ khác nhau. Record thì so theo giá trị x và y."
- slots: {"compare.left": "class Point\nso theo địa chỉ\n→ null", "compare.right": "record Point\nso theo giá trị\n→ \"A\"", "compare.verdict": "Key nên là String, Integer hoặc record"}
- beats: "địa chỉ" → sáng cột trái; "giá trị" → sáng cột phải

## Scene 7 — Summary

- type: summary
- duration: 6.2s
- transition_in: slide
- voiceover: "Nhớ ba điều: hashCode chọn ngăn, equals tìm đúng key, và key nên là thứ không đổi."
- slots: {"summary.points": ["hashCode() chọn ngăn", "equals() tìm đúng key", "Key không đổi: String, Integer, record"]}
- beats: mỗi ý hiện theo lời đọc

## Scene 8 — CTA

- type: cta
- duration: 6.65s
- transition_in: slide
- voiceover: "Bản đầy đủ có đếm từ bằng Java, Python, Node.js trên YouTube. Hẹn gặp bạn ở đó."
- slots: {"cta.next_lesson": "Bản đầy đủ trên YouTube: HashMap trong Java"}
- beats: "YouTube" → mascot vẫy tay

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
3 | sfx__ui__error-buzz__v1 | báo lỗi | "nhận về null" | +0.5s | nhẹ
4 | sfx__ui__ding-success__v1 | báo đúng | "được A" | +0.3s | nhẹ
5 | sfx__ui__pop__v1 | mascot xuất hiện | "Hai Point" | +0.2s |
