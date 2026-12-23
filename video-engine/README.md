# video-engine

Package video tự chứa của code-ladder: mọi file video nằm ở đây; `tracks/` chỉ giữ `lesson.md`, `quiz.md`, `code/`.

| Thư mục | Một nhiệm vụ | Ai ghi |
|---|---|---|
| `productions/` | Phần video của từng bài: kịch bản, storyboard, asset, project HyperFrames. | Agent làm video, Q duyệt |
| `schema/` | Lõi chung: schema storyboard và danh mục cảnh có phiên bản. | Agent làm framework |
| `scenes/` | Cảnh mẫu và kit dùng lại cho HyperFrames. | Agent làm framework |
| `library/` | Kho tài nguyên lũy kế, index và credits. | Agent làm framework |
| `brand/` | Avatar, mascot, font, màu thương hiệu. | Q và agent thiết kế |
| `clips/` | Clip sinh từ engine ngoài: ManimCE và Three.js. | Agent làm video khi bài cần |
| `voice/` | VieNeu-TTS và model cache; model không vào git. | Agent làm video |
| `tools/` | Script kiểm tra của package video. | Agent làm framework |
| `templates/` | Mẫu storyboard và scene-spec. | Agent làm framework |
| `out/` | Bản render theo `<group>/L<n>-<level>/`, bản mẫu trong `demo/`; không vào git. | Agent render |
