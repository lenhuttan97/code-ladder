# Spec: `hook`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Mồi trong 3 giây đầu TikTok: một câu hỏi, con số gây bất ngờ hoặc cú lật để giữ người xem.

## Slots (from catalog)
- `hook.text` — `text`, bắt buộc, mẫu: `"Vì sao 90% thời gian Java chạy trong JVM?"`.
- `hook.number` — `number`, không bắt buộc, mẫu: `90`.
- `hook.icon` — `asset`, không bắt buộc, mẫu: rỗng (dùng biểu tượng dấu hỏi dựng sẵn). Nếu có đường dẫn ảnh/asset đã ánh xạ, template thay dấu hỏi bằng ảnh.

## Layout 9:16 (TikTok, 1080×1920)
- Nền tràn khung 1080×1920: màu `night` (`#0F1B2D`) phủ kín, không có dải bên cạnh, rail, đĩa hay dải trang trí.
- Cột nội dung: `x 120–960`, `y 240–1380`; chữ cần đọc giữ `x ≤ 888`; phụ đề `y 1400–1520` căn giữa; `y 0–240` và `1540–1920` chỉ nền.
- Nội dung chính trong cột: kicker `CON SỐ` (JetBrains Mono 34 px + sao SVG accent) trái trên, ô icon 84 px bên phải; con số EB Garamond 300 px màu text, đơn vị `%` JetBrains Mono 110 px; đếm từ 0 lên số đích trong 3 s đầu.
- Câu hỏi EB Garamond 72 px màu text hiện ở ~2.9 s dưới con số; không có chữ dưới 28 px; phụ đề 3–5 từ, từ đang đọc màu accent `#4FC3F7`, nằm trong vùng an toàn dưới cùng, không trùng nhãn.
- Frame 0 có kicker và số lớn đang đếm (không trống).
- Một điểm accent mỗi khung trên thứ đang nói tới (con số khi nhấn); màu `warn` không dùng trong cảnh này.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang; kicker trái trên, câu hỏi lớn bên trái, con số EB Garamond cực lớn bên phải (hoặc chuyển pha giữa câu hỏi và số), icon góc trên; phụ đề dưới. Lề an toàn tối thiểu 80 px.

## Beats
Từ neo trong lời đọc → thay đổi hình. Cảnh 8 s:
- 0–3.0 s: số đếm liên tục 0 → `hook.number`, kicker + icon hiện ngay.
- ~2.9 s: câu hỏi trượt lên và hiện dưới con số.
- ~4.4 s: đổi màu số sang accent (nhấn con số).
- ~4.6 s: con số phồng nhẹ 1.1 rồi về 1; ~5.4 s đường kẻ accent vẽ ra 260 px.
Một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
- Vào: kicker + số + icon ở frame 0; số đếm bằng `fromTo` trên đối tượng đếm; câu hỏi `fromTo`; chỉ GSAP `fromTo`, không shader WebGL.
- Ra: chuyển cảnh bằng fade-through/match-cut ở tầng dựng.

## Default transition
Đổi phần: slide hoặc whip-pan-cut, kèm whoosh 400–500 ms có đỉnh đúng khung cắt (spec §5.4).

## SFX points
- `riser → impact` khi số đếm dừng ở 3.0 s và câu hỏi lộ ra (~2.9 s).
- Có thể thêm `pop` nhẹ lúc con số đổi màu (~4.4 s) nếu giãn cách ≥ 4–5 s; không SFX ở hai cắt liền nhau; SFX không to hơn giọng.

## Duration
TikTok 6–12 s (mẫu 8 s, câu hỏi ≤ 3 s đầu); YouTube 10–25 s. Dài hơn thì tách cảnh.

## beginner vs tech
- `beginner` (L0): câu hỏi đời thường, con số dễ hiểu, không mã; icon minh hoạ.
- `tech` (L1–L4): câu hỏi kỹ thuật cụ thể hoặc con số hiệu năng có nguồn; số phải có trong kịch bản.

## Source note
Bản 9:16 tự dựng bằng token và font của kit code-ladder (màu "night", cột x 120–960, y 240–1380), không chép item registry cũ.
