# video-engine/library/ — thay đổi kho tài nguyên

## 2026-12-18 (batch 1)
- Tạo cấu trúc kho: sfx/, bgm/, icons/tech/, icons/ui/, illustrations/, photos/, clips/, archive/
- Thêm index.json đầu tiên với tài nguyên batch 1 (SFX, BGM, logo Devicon)
- Ghi credits.md cho tài sản yêu cầu dẫn nguồn

## 2026-12-18 (batch 2 — Task 5)
- Thêm sfx__ui__ding-success__v1: thay thế bản click 0,04s bằng tiếng ding thật (Kenney bong_001, 0,120s, CC0) — giữ id cũ, ghi chú trong changelog
- Thêm sfx__transition__whoosh__v1: whoosh 0,450s, CC0 (OpenGameArt Air Woosh Move)
- Thêm sfx__foley__typing-loop__v1: vòm typing khuyết khít 4,491s, CC0 (OpenGameArt typing soundeffect)
- Thêm bgm__instrumental__insistent__v1: nhạc nền instrumental không lời 128,693s, CC0 (OpenGameArt Insistent background loop)
- Xử lý SFX theo spec: cắt, fade 5 ms, chuẩn hóa peak -3 dBFS, 48 kHz wav, ghi peak_dbfs + duration_s
- Cập nhật nguồn gốc 6 SFX đã có: thay source_url từ mirror Mcamento8 sang trang gốc Kenney (interface-sounds) và OpenGameArt (37 hits/punches; Level up, power up, Coin get) — đã đọc văn bản giấy phép CC0

## 2026-12-18 (batch 3)
- Thêm illus__object__locker__v1: SVG tự vẽ, tủ gửi đồ siêu thị 3x3 + vé số 5 (hashmap key-value), CC0, tác giả code-ladder
