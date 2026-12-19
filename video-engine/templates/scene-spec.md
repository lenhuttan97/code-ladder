# Spec: `<scene-id>`

Một cảnh mẫu trong danh mục (`video-engine/schema/scene-catalog.json`). Mỗi loại cảnh có một spec này, viết trung tính (không nhắc engine cụ thể ngoài trường `engine` trong catalog).

## Purpose
Một câu mô tả vai trò của cảnh trong bài học (ví dụ: "mồi trong 3 giây đầu TikTok").

## Slots (from catalog)
Danh sách ô, mỗi ô: tên, kiểu (`text`, `number`, `path`, `asset`, `asset[]`, `ranges`, `enum`, `json`), bắt buộc hay không, giá trị mẫu.

## Layout 9:16 (TikTok, 1080×1920)
- Vùng an toàn: y 288–1248, x 120–888, x tối đa 780 bên dưới y 840.
- Hình chính ≥ 60% vùng an toàn; không khung trống; frame 0 có chủ thể.
- Phụ đề: 3–5 từ, từ đang đọc màu `#CC785C`, nằm trong vùng an toàn dưới cùng, không trùng nhãn.

## Layout 16:9 (YouTube, 1920×1080)
Cùng nội dung, bố cục ngang; kicker trái trên, hình chính giữa, phụ đề dưới.

## Beats
Từ neo trong lời đọc → thay đổi hình (khối mới, highlight, zoom, đếm số). Một nhịp mỗi 3–5 s, không đứng yên quá 3 s (TikTok).

## In/Out motion
Hiệu ứng vào và ra cảnh (fade-through, slide, whip-pan-cut…), GSAP `fromTo` chỉ, không shader WebGL.

## Default transition
Chuyển cảnh mặc định theo bảng âm thanh và chuyển cảnh (spec §5.4).

## SFX points
Loại SFX gắn với sự kiện (whoosh đổi phần, pop hiện phần tử, riser→impact lộ kết quả, ding đúng, buzz sai, typing rất nhẹ). Tối đa 1 SFX mỗi 4–5 s, không SFX hai cắt liền, whoosh 400–500 ms đỉnh đúng khung cắt.

## Duration
TikTok 6–12 s, YouTube 10–25 s; dài hơn thì tách cảnh.

## beginner vs tech
Biến thể cho L0 (bỏ `code`, `terminal`, `mistake` có code, dùng `analogy` thay thế) và L1–L4 (tech).
