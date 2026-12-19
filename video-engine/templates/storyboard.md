---
format: tiktok
lesson: tracks/<track>/L<n>-<level>/<nnn>-<slug>/lesson.md
level: L1
catalog_version: 1
---

## Scene 1 — Hook

- type: hook
- duration: 8s
- transition_in: cut
- layout: kicker y 300; số lớn + câu hỏi trong x 120–888 (vùng an toàn 9:16 là hướng dẫn, phá thì ghi lý do)
- camera: drift
- voiceover: "Hơn 3 tỷ thiết bị đang chạy Java. Vì sao lại là Java?"
- slots: {"hook.text": "3 tỷ thiết bị", "hook.number": 3}
- beats: "3 tỷ" → hiện số lớn; "thiết bị" → zoom nhẹ
- sound: sfx__transition__whoosh__v1 @ 1.0s

## Scene 2 — Code

- type: code
- duration: 10s
- transition_in: xfade
- layout: thẻ code x 120–888, output bên dưới
- camera: drift; punch-in dòng 9 tại "đầu tiên"
- voiceover: "Chúng ta viết chương trình Java đầu tiên."
- slots: {"code.file": "tracks/java/L1-basics/001-hello-world/code/Main.java", "code.highlight": "3-5,9", "code.lang": "java"}
- beats: "viết" → hiện dòng 3-5; "đầu tiên" → highlight dòng 9
- sound: sfx__ui__click__v1 @ "viết"

## Build list

Không nhạc nền: chỉ giọng và SFX. Tất cả dòng dưới là tài nguyên đã có trong kho (`video-engine/library/index.json`). Mỗi `NEW:` đã được dựng, thêm vào kho, rồi thay thế bằng id thực.

- DONE: SFX whoosh chuyển phần đầu video (sfx__transition__whoosh__v1) — đã vào kho
- DONE: SFX click bấm nút giao diện (sfx__ui__click__v1) — đã vào kho

## Sound cue sheet

# | source id | description | go (anchor) | end | notes
1 | sfx__transition__whoosh__v1 | whoosh chuyển phần | "Hơn 3 tỷ" | +1s | đỉnh đúng khung cắt
2 | sfx__ui__click__v1 | click bấm nút | "viết" | +0.2s | nhẹ, dưới giọng

Lưu ý: cột `go (anchor)` ghi từ neo trong lời đọc; số giây (`@ 1.0s`) được điền sau khi đã thu giọng và chuyển âm thanh thành chữ (transcribe), vì mới biết thời điểm thực sự của từng từ.
