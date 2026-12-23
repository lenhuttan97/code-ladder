---
format: youtube
lesson: tracks/llm/core/L0-beginner/001-what-is-generative-ai/lesson.md
level: L0
catalog_version: 1
---

<!-- Ý chính: AI là gì, bên trong tính toán ra sao, vì sao hữu ích mà vẫn hay sai -->
<!-- Nguồn duy nhất của video: build_project sinh lời đọc và index.html từ file này. -->

## Scene 1 — Hook

- type: hook
- duration: 6.04s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cùng một câu hỏi, bạn hỏi AI hai lần, nhận hai câu trả lời. Vậy câu nào mới là câu nó nghĩ?
- slots: {"hook.text": "Hỏi một câu, sao AI trả lời hai kiểu?"}

## Scene 2 — Title

- type: title
- duration: 11s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem xong video này, bạn sẽ giải thích được AI là gì, bên trong nó tính toán ra sao, và vì sao nó giỏi như vậy mà vẫn nói sai. Bạn không cần biết lập trình, chỉ cần từng dùng thử một chatbot là đủ.
- slots: {"title.kicker": "LLM #001", "title.title": "AI tạo sinh là gì?", "title.sub": "AI là gì → Chọn thế nào → Vì sao sai"}

## Scene 3 — Intro

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — Năm phần của video

- type: board
- duration: 12.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mình đi qua năm phần. AI là gì. Bên trong nó tính ra sao. Hai kiểu AI bạn gặp hằng ngày. Vì sao mấy năm nay nó bùng nổ. Và cuối cùng, vì sao nó vẫn sai. Giữa các phần có câu hỏi nhỏ, bạn nhớ dừng lại tự trả lời nhé.
- slots: {"board.layout": "flow", "board.items": [{"t": "AI là gì?", "at": "AI là gì", "icon": "brain"}, {"t": "Tính ra sao?", "at": "tính ra sao", "icon": "data"}, {"t": "Hai kiểu AI", "at": "Hai kiểu AI", "icon": "people"}, {"t": "Vì sao bùng nổ?", "at": "bùng nổ", "icon": "chip"}, {"t": "Vì sao vẫn sai?", "at": "vẫn sai", "icon": "warning"}], "board.title": "Năm phần của video", "board.kicker": "LỘ TRÌNH"}
- beats: "AI là gì" → AI là gì?; "tính ra sao" → Tính ra sao?; "Hai kiểu AI" → Hai kiểu AI; "bùng nổ" → Vì sao bùng nổ?; "vẫn sai" → Vì sao vẫn sai?

## Scene 5 — AI là gì?

- type: board
- duration: 10.94s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bắt đầu từ chữ AI. Đó là các kỹ thuật giúp máy làm những việc trước đây phải cần tới đầu óc con người. Ví dụ như hiểu câu nói, nhận ra con mèo trong ảnh, gợi ý bài hát, hay viết một đoạn văn.
- slots: {"board.layout": "cards", "board.items": [{"t": "Hiểu câu nói", "at": "hiểu câu nói", "icon": "chat"}, {"t": "Nhận ra ảnh", "at": "nhận ra con mèo", "icon": "image"}, {"t": "Gợi ý", "at": "gợi ý bài hát", "icon": "heart"}, {"t": "Viết nội dung", "at": "viết một đoạn văn", "icon": "pencil"}], "board.title": "AI là gì?", "board.kicker": "PHẦN 1"}
- beats: "hiểu câu nói" → Hiểu câu nói; "nhận ra con mèo" → Nhận ra ảnh; "gợi ý bài hát" → Gợi ý; "viết một đoạn văn" → Viết nội dung

## Scene 6 — AI không nghĩ như người

- type: board
- duration: 10.06s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều người nghĩ AI suy nghĩ giống như người, rồi tin nó như tin một người giỏi. Hiểu thế này thì gần với thực tế hơn: AI là phần mềm học các mẫu từ dữ liệu, rồi dùng những mẫu đó để dự đoán.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "suy nghĩ giống như người", "l": ["AI suy nghĩ như người", "Nó hiểu mình nói gì"], "icon": "brain", "c": "err"}, {"t": "Gần thực tế hơn", "at": "AI là phần mềm", "l": ["Học mẫu từ dữ liệu", "Dùng mẫu để dự đoán"], "icon": "data", "c": "ok"}], "board.title": "AI không nghĩ như người", "board.kicker": "PHẦN 1"}
- beats: "suy nghĩ giống như người" → Hay nghĩ; "AI là phần mềm" → Gần thực tế hơn

## Scene 7 — Sáng nay bạn đã gặp AI chưa?

- type: board
- duration: 15s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mà AI đâu có ở đâu xa. Sáng nay bạn nhìn vào điện thoại để mở khoá, đó là AI nhận ra khuôn mặt. Hộp thư tự gạt thư rác sang một bên, cũng là AI. Rồi bạn nhờ chatbot viết hộ một cái email, lại là AI. Ba việc khác hẳn nhau, mà ý tưởng bên trong thì rất gần.
- slots: {"board.layout": "cards", "board.items": [{"t": "Mở khoá khuôn mặt", "at": "mở khoá", "icon": "phone", "s": "nhận ra ảnh"}, {"t": "Lọc thư rác", "at": "thư rác", "icon": "mail", "s": "phân loại chữ"}, {"t": "Viết hộ email", "at": "viết hộ", "icon": "pencil", "s": "tạo ra chữ mới"}], "board.title": "Sáng nay bạn đã gặp AI chưa?", "board.kicker": "PHẦN 1"}
- beats: "mở khoá" → Mở khoá khuôn mặt; "thư rác" → Lọc thư rác; "viết hộ" → Viết hộ email

## Scene 8 — React

- type: react
- duration: 2.56s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ủa, gặp từ sáng tới giờ luôn!
- slots: {"react.pose": "surprised", "react.caption": "Gặp *từ sáng* rồi!"}

## Scene 9 — Analogy

- type: analogy
- duration: 12.76s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Học mẫu là sao? Ví dụ bạn thuê một người gác cổng để lọc thư rác. Bạn không viết cho họ một nghìn điều luật. Bạn đưa cho họ xem hàng nghìn lá thư, lá nào rác, lá nào thật, đã dán nhãn sẵn. Xem nhiều thì họ tự nhận ra điểm chung.
- slots: {"analogy.illustration": ["illus__object__mail-gate__v1"], "analogy.label": "Xem nhiều thì nhận ra", "analogy.kicker": "Ví dụ"}

## Scene 10 — Học máy, từng bước một

- type: board
- duration: 10.94s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Máy cũng học kiểu đó, gọi là học máy. Phần mềm được dạy gọi là mô hình. Quá trình cho nó xem ví dụ rồi chỉnh dần gọi là huấn luyện. Huấn luyện xong, gặp một lá thư mới toanh, nó vẫn chấm được.
- slots: {"board.layout": "flow", "board.items": [{"t": "Ví dụ có nhãn", "s": "hàng nghìn lá thư", "icon": "mail"}, {"t": "Huấn luyện", "s": "xem rồi chỉnh dần", "at": "huấn luyện", "icon": "gear"}, {"t": "Mô hình", "s": "phần mềm đã học", "at": "Huấn luyện xong", "icon": "brain"}, {"t": "Thư mới", "s": "vẫn chấm được", "at": "một lá thư mới", "icon": "search"}], "board.title": "Học máy, từng bước một", "board.kicker": "PHẦN 1"}
- beats: "huấn luyện" → Huấn luyện; "Huấn luyện xong" → Mô hình; "một lá thư mới" → Thư mới

## Scene 11 — Viết luật hay cho xem ví dụ?

- type: board
- duration: 13.64s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: So hai cách làm cho rõ. Cách cũ, người ta viết tay từng luật: có chữ trúng thưởng thì chặn. Kẻ gửi thư rác chỉ cần đổi chữ là lọt. Còn học máy thì không cần viết luật. Có kiểu thư rác mới, mình cho nó xem thêm ví dụ mới, rồi huấn luyện lại.
- slots: {"board.layout": "versus", "board.items": [{"t": "Viết tay từng luật", "at": "Cách cũ", "icon": "pencil", "c": 5, "l": ["“Có chữ trúng thưởng thì chặn”", "Đổi chữ là lọt"]}, {"t": "Học từ ví dụ", "at": "học máy", "icon": "data", "c": 2, "l": ["Cho xem thư đã dán nhãn", "Có kiểu mới: thêm ví dụ"]}], "board.title": "Viết luật hay cho xem ví dụ?", "board.kicker": "PHẦN 1"}
- beats: "Cách cũ" → Viết tay từng luật; "học máy" → Học từ ví dụ

## Scene 12 — Nói lại bằng lời của bạn

- type: board
- duration: 14.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Dừng một chút để ôn. Câu một: AI học các mẫu từ đâu? Câu hai: mô hình là gì? Câu ba: huấn luyện là làm gì? Bạn thử trả lời thành tiếng, nói bằng lời của mình, đừng cố nhớ đúng từng chữ.
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "AI học mẫu từ đâu?", "at": "Câu một", "icon": "question", "c": 1}, {"t": "Mô hình là gì?", "at": "Câu hai", "icon": "question", "c": 2}, {"t": "Huấn luyện là làm gì?", "at": "Câu ba", "icon": "question", "c": 3}], "board.title": "Nói lại bằng lời của bạn", "board.kicker": "ÔN NHANH"}
- beats: "Câu một" → AI học mẫu từ đâu?; "Câu hai" → Mô hình là gì?; "Câu ba" → Huấn luyện là làm gì?

## Scene 13 — Ba ý của phần 1

- type: board
- duration: 12.16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nó học từ dữ liệu, tức là những ví dụ người ta cho xem. Mô hình là phần mềm được dạy bằng các ví dụ đó. Còn huấn luyện là cho nó xem rồi chỉnh dần, tới khi nó nhận ra điểm chung. Được cả ba thì mình sang phần hai.
- slots: {"board.layout": "rows", "board.items": [{"t": "Từ dữ liệu: các ví dụ", "at": "học từ dữ liệu", "icon": "check", "c": 1}, {"t": "Phần mềm được dạy bằng ví dụ", "at": "Mô hình là", "icon": "check", "c": 2}, {"t": "Cho xem ví dụ, chỉnh dần", "at": "huấn luyện là", "icon": "check", "c": 3}], "board.title": "Ba ý của phần 1", "board.kicker": "ĐÁP ÁN"}
- beats: "học từ dữ liệu" → Từ dữ liệu: các ví dụ; "Mô hình là" → Phần mềm được dạy bằng ví dụ; "huấn luyện là" → Cho xem ví dụ, chỉnh dần

## Scene 14 — React

- type: react
- duration: 1.78s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy nó chấm kiểu gì?
- slots: {"react.pose": "thinking", "react.caption": "Nó *chấm* kiểu gì?"}

## Scene 15 — Bên trong là xác suất

- type: board
- duration: 14.66s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Sang phần hai: bên trong AI. Lá thư này, nó chấm: thư rác chín mươi hai phần trăm, thư thật tám phần trăm. Phần lớn mô hình làm như vậy. Chúng không trả lời ngay một đáp án chắc nịch, mà cho mỗi lựa chọn một xác suất, tức là con số từ không đến một trăm phần trăm.
- slots: {"board.layout": "bars", "board.items": [{"t": "Thư rác", "at": "thư rác chín mươi hai", "v": 92, "c": "err"}, {"t": "Thư thật", "at": "thư thật tám", "v": 8, "c": "ok"}], "board.title": "Bên trong là xác suất", "board.kicker": "PHẦN 2", "board.note": "số minh hoạ"}
- beats: "thư rác chín mươi hai" → Thư rác; "thư thật tám" → Thư thật

## Scene 16 — Ngưỡng: cái vạch do người đặt

- type: board
- duration: 11.88s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có số rồi, ai quyết định? Người làm ra ứng dụng đặt một cái vạch, gọi là ngưỡng. Đặt vạch ở năm mươi phần trăm, lá thư chín mươi hai này bị cho vào thùng rác. Đẩy vạch lên chín mươi lăm, vẫn lá thư đó lại được giữ lại.
- slots: {"board.layout": "versus", "board.items": [{"t": "Ngưỡng 50%", "at": "năm mươi phần trăm", "l": ["92% vượt vạch", "→ vào thùng rác"], "icon": "trash", "c": 5}, {"t": "Ngưỡng 95%", "at": "lên chín mươi lăm", "l": ["92% chưa tới vạch", "→ được giữ lại"], "icon": "mail", "c": 1}], "board.title": "Ngưỡng: cái vạch do người đặt", "board.kicker": "PHẦN 2", "board.note": "số minh hoạ"}
- beats: "năm mươi phần trăm" → Ngưỡng 50%; "lên chín mươi lăm" → Ngưỡng 95%

## Scene 17 — versus

- type: board
- duration: 11.24s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy nên đặt vạch ở đâu? Vạch thấp thì bắt được nhiều thư rác hơn, nhưng dễ chặn nhầm thư thật. Vạch cao thì ít chặn nhầm, nhưng thư rác lọt vào nhiều hơn. Không có mức nào hoàn hảo, người thiết kế phải chọn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Vạch thấp", "at": "Vạch thấp", "l": ["Bắt nhiều thư rác", "Dễ chặn nhầm thư thật"]}, {"t": "Vạch cao", "at": "Vạch cao", "l": ["Ít chặn nhầm", "Thư rác lọt nhiều hơn"]}], "board.verdict": "Không có mức hoàn hảo: người phải chọn", "board.verdict_at": "Không có mức nào", "board.kicker": "PHẦN 2"}
- beats: "Vạch thấp" → Vạch thấp; "Vạch cao" → Vạch cao

## Scene 18 — Vào thùng rác hay ở lại?

- type: board
- duration: 14.08s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ thử ngay nhé. Một email được chấm thư rác tám mươi tám phần trăm. Ứng dụng đặt ngưỡng chín mươi lăm phần trăm. Theo bạn, email đó vào thùng rác, hay ở lại hộp thư? Nghĩ ba giây rồi mình nói đáp án.
- hold: 3s
- slots: {"board.layout": "big", "board.items": [{"t": "88%", "s": "khả năng là thư rác", "at": "tám mươi tám"}, {"t": "95%", "s": "ngưỡng của ứng dụng", "at": "chín mươi lăm", "c": 6}], "board.title": "Vào thùng rác hay ở lại?", "board.kicker": "THỬ NGAY", "board.note": "số minh hoạ"}
- beats: "tám mươi tám" → 88%; "chín mươi lăm" → 95%

## Scene 19 — Chấm điểm ≠ quyết định

- type: board
- duration: 10.88s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đáp án là ở lại hộp thư, vì tám mươi tám chưa chạm tới chín mươi lăm. Bạn thấy không, ở đây có hai việc tách nhau: máy chấm điểm là một bước, còn quyết định cuối cùng là một bước khác, do cái vạch lo.
- slots: {"board.layout": "flow", "board.items": [{"t": "Mô hình", "s": "chấm 88%", "icon": "brain"}, {"t": "So với vạch", "s": "88 nhỏ hơn 95", "at": "tám mươi tám", "icon": "scale"}, {"t": "Quyết định", "s": "ở lại hộp thư", "at": "quyết định cuối cùng", "icon": "mail", "c": "ok"}], "board.title": "Chấm điểm ≠ quyết định", "board.kicker": "ĐÁP ÁN", "board.note": "số minh hoạ"}
- beats: "tám mươi tám" → So với vạch; "quyết định cuối cùng" → Quyết định
- sound: sfx__ui__ding-success__v1 @ "ở lại"

## Scene 20 — React

- type: react
- duration: 2.16s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Hoá ra là do cái vạch!
- slots: {"react.pose": "happy", "react.caption": "Là do *cái vạch*!"}

## Scene 21 — Hôm nay trời rất ___

- type: board
- duration: 11.82s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn AI viết chữ thì sao? Nó cũng chấm điểm, nhưng là chấm cho mẩu chữ kế tiếp. Ví dụ câu: Hôm nay trời rất. Chữ đẹp, bốn mươi lăm phần trăm. Chữ nóng, hai mươi lăm. Chữ lạnh, hai mươi. Chữ mưa, tám. Chữ bàn, hai.
- slots: {"board.layout": "bars", "board.items": [{"t": "đẹp", "at": "đẹp, bốn mươi lăm", "v": 45}, {"t": "nóng", "at": "nóng, hai mươi lăm", "v": 25}, {"t": "lạnh", "at": "lạnh, hai mươi", "v": 20}, {"t": "mưa", "at": "mưa, tám", "v": 8}, {"t": "bàn", "at": "bàn, hai", "v": 2}], "board.title": "Hôm nay trời rất ___", "board.note": "số minh hoạ", "board.kicker": "PHẦN 2"}
- beats: "đẹp, bốn mươi lăm" → đẹp; "nóng, hai mươi lăm" → nóng; "lạnh, hai mươi" → lạnh; "mưa, tám" → mưa; "bàn, hai" → bàn

## Scene 22 — Hai cách chọn chữ

- type: board
- duration: 11.5s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Rồi nó chọn theo một trong hai cách. Cách thứ nhất, luôn lấy số cao nhất, nên lần nào cũng ra chữ đẹp. Cách thứ hai, bốc thăm theo xác suất: cứ một trăm lần thì khoảng bốn mươi lăm lần ra đẹp, hai mươi lăm lần ra nóng.
- slots: {"board.layout": "versus", "board.items": [{"t": "Lấy cao nhất", "at": "Cách thứ nhất", "l": ["Luôn ra “đẹp”", "Ổn định, dễ đoán"], "icon": "target"}, {"t": "Bốc theo xác suất", "at": "Cách thứ hai", "l": ["100 lần: ~45 lần “đẹp”", "~25 lần “nóng”…", "Đa dạng hơn"], "icon": "repeat"}], "board.title": "Hai cách chọn chữ", "board.kicker": "PHẦN 2"}
- beats: "Cách thứ nhất" → Lấy cao nhất; "Cách thứ hai" → Bốc theo xác suất

## Scene 23 — Khi nào dùng cách nào?

- type: board
- duration: 13.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cách nào tốt hơn thì còn tuỳ việc. Luôn lấy số cao nhất thì câu ổn định, hỏi lại vẫn như cũ. Bốc thăm thì câu đa dạng hơn, hợp lúc bạn cần nhiều ý khác nhau, như nghĩ tên quán hay viết lời chúc. Đổi lại, bạn khó đoán trước nó sẽ viết gì.
- slots: {"board.layout": "versus", "board.items": [{"t": "Lấy cao nhất", "at": "câu ổn định", "icon": "target", "c": 1, "l": ["Câu ổn định", "Dễ đoán trước"]}, {"t": "Bốc thăm", "at": "Bốc thăm thì", "icon": "repeat", "c": 5, "l": ["Nhiều ý khác nhau", "Khó đoán trước"]}], "board.title": "Khi nào dùng cách nào?", "board.kicker": "PHẦN 2"}
- beats: "câu ổn định" → Lấy cao nhất; "Bốc thăm thì" → Bốc thăm

## Scene 24 — Vì sao hai lần hai kiểu

- type: board
- duration: 10.86s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đây chính là câu trả lời cho câu hỏi đầu video. Bạn hỏi hai lần, AI bốc trúng hai chữ khác nhau, nên câu trả lời khác nhau. Nó không giấu sẵn câu nào trong đầu. Cả hai câu đều vừa được viết ra lúc bạn hỏi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Hôm nay trời thế nào?", "who": "you"}, {"t": "Hôm nay trời rất đẹp.", "at": "bốc trúng", "who": "ai"}, {"t": "Hôm nay trời rất nóng.", "at": "câu trả lời khác nhau", "who": "ai", "c": 5}], "board.title": "Vì sao hai lần hai kiểu", "board.kicker": "TRẢ LỜI"}
- beats: "bốc trúng" → Hôm nay trời rất đẹp.; "câu trả lời khác nhau" → Hôm nay trời rất nóng.

## Scene 25 — React

- type: react
- duration: 2.28s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: À, ra là nó bốc thăm!
- slots: {"react.pose": "happy", "react.caption": "Ra là nó *bốc thăm*!"}

## Scene 26 — Tôi đang uống ___

- type: board
- duration: 15.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tới lượt bạn đọc bảng điểm. Câu đang có là: tôi đang uống. Cà phê, năm mươi lăm phần trăm. Trà, ba mươi. Nước, mười lăm. Câu một: luôn lấy cao nhất thì ra chữ nào? Câu hai: bốc thăm một trăm lần thì khoảng mấy lần ra trà?
- hold: 4s
- slots: {"board.layout": "bars", "board.items": [{"t": "cà phê", "at": "Cà phê,", "c": 5, "v": 55}, {"t": "trà", "at": "Trà,", "c": 2, "v": 30}, {"t": "nước", "at": "Nước,", "c": 1, "v": 15}], "board.title": "Tôi đang uống ___", "board.kicker": "CÙNG LÀM", "board.note": "số minh hoạ"}
- beats: "Cà phê," → cà phê; "Trà," → trà; "Nước," → nước

## Scene 27 — Cà phê, và khoảng 30 lần

- type: board
- duration: 10.48s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Lấy cao nhất thì luôn ra cà phê. Còn bốc thăm một trăm lần thì khoảng ba mươi lần ra trà, đúng bằng điểm của nó. Nhiều bạn trả lời là không lần nào. Nhưng điểm thấp hơn đâu có nghĩa là không có cửa.
- slots: {"board.layout": "rows", "board.items": [{"t": "Lấy cao nhất: luôn “cà phê”", "at": "luôn ra cà phê", "icon": "target", "c": 5}, {"t": "Bốc 100 lần: khoảng 30 lần “trà”", "at": "ba mươi lần", "icon": "repeat", "c": 2}, {"t": "Điểm thấp vẫn có cửa", "at": "điểm thấp hơn", "icon": "check", "c": "ok"}], "board.title": "Cà phê, và khoảng 30 lần", "board.kicker": "ĐÁP ÁN"}
- beats: "luôn ra cà phê" → Lấy cao nhất: luôn “cà phê”; "ba mươi lần" → Bốc 100 lần: khoảng 30 lần “trà”; "điểm thấp hơn" → Điểm thấp vẫn có cửa

## Scene 28 — “AI luôn lấy cái cao nhất”

- type: board
- duration: 14.12s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy câu nói AI luôn chọn đáp án cao nhất chỉ đúng một nửa. Phần tính xác suất thì đúng với đa số AI bạn gặp. Còn phần chọn thì tuỳ việc: có lúc so với vạch, có lúc lấy cao nhất, có lúc bốc thăm. Cũng có hệ thống chạy bằng luật, chẳng dùng xác suất.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đúng một nửa", "at": "tính xác suất", "icon": "check", "c": "ok", "l": ["Có tính xác suất"]}, {"t": "Nửa còn lại", "at": "phần chọn", "icon": "scale", "c": 6, "l": ["So với vạch", "Lấy cao nhất", "Bốc thăm"]}], "board.title": "“AI luôn lấy cái cao nhất”", "board.kicker": "SỬA LẠI CHO ĐÚNG"}
- beats: "tính xác suất" → Đúng một nửa; "phần chọn" → Nửa còn lại

## Scene 29 — Hai kiểu AI

- type: board
- duration: 13.34s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần ba: có hai kiểu AI bạn gặp hằng ngày. Kiểu truyền thống chọn trong những nhãn có sẵn: thư rác hay không, mèo hay chó. Kiểu tạo sinh thì tạo ra thứ chưa từng có: một email mới, một bức ảnh mới, một đoạn nhạc mới.
- slots: {"board.layout": "versus", "board.items": [{"t": "Truyền thống", "at": "Kiểu truyền thống", "l": ["Chọn nhãn có sẵn", "Thư rác / không", "Mèo / chó"], "icon": "check"}, {"t": "Tạo sinh", "at": "Kiểu tạo sinh", "l": ["Tạo thứ chưa từng có", "Email, ảnh, âm thanh"], "icon": "pencil"}], "board.title": "Hai kiểu AI", "board.kicker": "PHẦN 3"}
- beats: "Kiểu truyền thống" → Truyền thống; "Kiểu tạo sinh" → Tạo sinh

## Scene 30 — Có sẵn, hay là mới?

- type: board
- duration: 12.48s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tạo sinh chưa chắc đã thông minh hơn. Muốn phân biệt, bạn hỏi một câu: đầu ra là chọn trong danh sách có sẵn, hay là nội dung mới? Đoán giao dịch thẻ có gian lận không, là truyền thống. Viết bài thơ mùa thu, là tạo sinh.
- slots: {"board.layout": "rows", "board.items": [{"t": "Giao dịch này gian lận không?", "s": "Truyền thống: nhãn có sẵn", "at": "Đoán giao dịch", "icon": "shield", "c": 5}, {"t": "Viết bài thơ mùa thu", "s": "Tạo sinh: nội dung mới", "at": "Viết bài thơ", "icon": "pencil", "c": 2}], "board.title": "Có sẵn, hay là mới?", "board.kicker": "PHẦN 3"}
- beats: "Đoán giao dịch" → Giao dịch này gian lận không?; "Viết bài thơ" → Viết bài thơ mùa thu

## Scene 31 — Khách khen hay chê?

- type: board
- duration: 16.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử thêm một ca nữa. Khách sạn muốn biết khách khen hay chê, qua từng bài đánh giá. Mô hình chấm một bài: khen bảy mươi phần trăm, chê ba mươi. Vạch đặt ở sáu mươi, nên bài này được dán nhãn khen. Tới đây là truyền thống. Rồi khách nhờ AI viết lại lời khen cho hay hơn, thì đoạn viết lại đó là tạo sinh.
- slots: {"board.layout": "flow", "board.title": "Khách khen hay chê?", "board.kicker": "CÙNG LÀM", "board.note": "số minh hoạ", "board.items": [{"t": "Chấm bài", "s": "khen 70%, chê 30%", "at": "Mô hình chấm", "icon": "data"}, {"t": "Dán nhãn khen", "s": "70 vượt vạch 60: truyền thống", "at": "dán nhãn khen", "icon": "check", "c": 5}, {"t": "Viết lại lời khen", "s": "nội dung mới: tạo sinh", "at": "viết lại lời khen", "icon": "pencil", "c": 2}]}
- beats: "Mô hình chấm" → Chấm bài; "dán nhãn khen" → Dán nhãn khen; "viết lại lời khen" → Viết lại lời khen

## Scene 32 — Truyền thống hay tạo sinh?

- type: board
- duration: 16.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bốn việc, bạn xếp thử. Một, nhìn ảnh rồi cho biết là mèo hay chó. Hai, tóm tắt báo cáo hai mươi trang thành năm dòng. Ba, viết một đoạn mã từ lời mô tả. Bốn, cho biết giao dịch này có đáng ngờ không.
- hold: 4s
- slots: {"board.layout": "rows", "board.items": [{"t": "Mèo hay chó?", "at": "Một,", "icon": "image", "c": 1}, {"t": "Tóm tắt 20 trang còn 5 dòng", "at": "Hai,", "icon": "file", "c": 2}, {"t": "Viết mã từ lời mô tả", "at": "Ba,", "icon": "gear", "c": 3}, {"t": "Giao dịch có đáng ngờ không?", "at": "Bốn,", "icon": "shield", "c": 5}], "board.title": "Truyền thống hay tạo sinh?", "board.kicker": "CÙNG LÀM"}
- beats: "Một," → Mèo hay chó?; "Hai," → Tóm tắt 20 trang còn 5 dòng; "Ba," → Viết mã từ lời mô tả; "Bốn," → Giao dịch có đáng ngờ không?

## Scene 33 — Việc tóm tắt hay làm người ta nhầm

- type: board
- duration: 13.62s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Mèo hay chó, và giao dịch đáng ngờ, là truyền thống: chọn trong nhãn có sẵn. Viết mã là tạo sinh. Còn tóm tắt thì nhiều người xếp nhầm. Nội dung gốc có sẵn thật, nhưng năm dòng tóm tắt là chữ mới viết ra, nên nó cũng là tạo sinh.
- slots: {"board.layout": "versus", "board.items": [{"t": "Truyền thống", "at": "Mèo hay chó", "icon": "check", "c": 5, "l": ["Mèo hay chó", "Giao dịch đáng ngờ"]}, {"t": "Tạo sinh", "at": "Viết mã", "icon": "pencil", "c": 2, "l": ["Viết mã", "Tóm tắt: năm dòng chữ mới"]}], "board.title": "Việc tóm tắt hay làm người ta nhầm", "board.kicker": "ĐÁP ÁN"}
- beats: "Mèo hay chó" → Truyền thống; "Viết mã" → Tạo sinh

## Scene 34 — React

- type: react
- duration: 2.46s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm tắt mà cũng là viết mới à?
- slots: {"react.pose": "surprised", "react.caption": "Tóm tắt cũng là *viết mới*?"}

## Scene 35 — LLM: đoán, gắn, đoán tiếp

- type: board
- duration: 13.66s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trong nhóm tạo sinh, loại làm việc với chữ gọi là LLM, viết tắt của mô hình ngôn ngữ lớn. Nó chọn một mẩu chữ, gắn vào cuối câu, rồi lại đoán tiếp. Cứ vậy mà ra cả một bài dài. Các chatbot bạn hay dùng có một LLM ở bên trong.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc câu đang có", "icon": "eye"}, {"t": "Chọn một mẩu chữ", "at": "chọn một mẩu chữ", "icon": "target"}, {"t": "Gắn vào cuối", "at": "gắn vào cuối câu", "icon": "pencil"}], "board.title": "LLM: đoán, gắn, đoán tiếp", "board.loop": true, "board.kicker": "TRONG THỰC TẾ"}
- beats: "chọn một mẩu chữ" → Chọn một mẩu chữ; "gắn vào cuối câu" → Gắn vào cuối

## Scene 36 — Mỗi vòng thêm một mẩu

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhìn nó chạy từng vòng cho dễ hình dung. Vòng một có hôm nay trời rất, nó chọn chữ nóng. Vòng hai, nó đọc hôm nay trời rất nóng, rồi chọn chữ nên. Vòng ba lại đọc cả câu dài hơn, rồi chọn tiếp. Nó không hề có sẵn đoạn kết trong đầu.
- slots: {"board.layout": "rows", "board.items": [{"t": "Hôm nay trời rất ___", "at": "Vòng một", "icon": "target", "c": 1, "s": "chọn “nóng”"}, {"t": "Hôm nay trời rất nóng ___", "at": "Vòng hai", "icon": "target", "c": 2, "s": "chọn “nên”"}, {"t": "Hôm nay trời rất nóng nên ___", "at": "Vòng ba", "icon": "repeat", "c": 3, "s": "chọn tiếp…"}], "board.title": "Mỗi vòng thêm một mẩu", "board.kicker": "CHẠY THỬ", "board.note": "ví dụ minh hoạ"}
- beats: "Vòng một" → Hôm nay trời rất ___; "Vòng hai" → Hôm nay trời rất nóng ___; "Vòng ba" → Hôm nay trời rất nóng nên ___

## Scene 37 — Không chỉ có chữ

- type: board
- duration: 12.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tạo sinh cũng không chỉ có chữ. Có mô hình tạo ảnh từ lời mô tả, có mô hình tạo âm thanh. Cách làm chi tiết thì khác, vì chúng không ghép từng mẩu chữ. Nhưng ý chung vẫn vậy: học mẫu từ dữ liệu, rồi tạo ra thứ mới theo mẫu đó.
- slots: {"board.layout": "cards", "board.items": [{"t": "Chữ", "at": "chỉ có chữ", "icon": "chat", "c": 2, "s": "LLM: ghép từng mẩu chữ"}, {"t": "Ảnh", "at": "tạo ảnh", "icon": "image", "c": 4, "s": "từ lời mô tả"}, {"t": "Âm thanh", "at": "tạo âm thanh", "icon": "heart", "c": 3, "s": "giọng nói, đoạn nhạc"}], "board.title": "Không chỉ có chữ", "board.kicker": "PHẦN 3"}
- beats: "chỉ có chữ" → Chữ; "tạo ảnh" → Ảnh; "tạo âm thanh" → Âm thanh

## Scene 38 — Không phải chuyện mới

- type: board
- duration: 16.2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần bốn: vì sao mấy năm nay AI tạo sinh bùng nổ? Dạy máy học từ chữ không phải chuyện mới. Từ những năm một nghìn chín trăm chín mươi, người ta đã dùng thống kê để máy phân loại câu chữ. Sau đó có mạng nơ-ron, máy xét được nghĩa của từ theo câu xung quanh. Nhưng gặp đoạn văn dài thì nó vẫn đuối.
- slots: {"board.layout": "flow", "board.title": "Không phải chuyện mới", "board.kicker": "PHẦN 4", "board.items": [{"t": "Thống kê", "s": "từ những năm 1990", "at": "dùng thống kê", "icon": "data"}, {"t": "Mạng nơ-ron", "s": "xét nghĩa theo ngữ cảnh", "at": "mạng nơ-ron", "icon": "brain"}, {"t": "Đoạn văn dài", "s": "vẫn đuối", "at": "đoạn văn dài", "icon": "warning", "c": "warn"}]}
- beats: "dùng thống kê" → Thống kê; "mạng nơ-ron" → Mạng nơ-ron; "đoạn văn dài" → Đoạn văn dài

## Scene 39 — React

- type: react
- duration: 1.96s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy cái gì đã thay đổi?
- slots: {"react.pose": "thinking", "react.caption": "Cái gì đã *thay đổi*?"}

## Scene 40 — Ba thứ gặp nhau

- type: board
- duration: 11.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Ba thứ gặp nhau cùng lúc. Một là transformer, kiểu thiết kế mô hình ra đời năm hai nghìn không trăm mười bảy. Hai là dữ liệu: sách, bài viết, trang web. Ba là phần cứng, những con chip như GPU tính rất nhiều phép cùng lúc.
- slots: {"board.layout": "cards", "board.items": [{"t": "Transformer (2017)", "s": "Đọc được đoạn văn dài, tập trung vào phần liên quan", "at": "Một là", "icon": "gear"}, {"t": "Dữ liệu", "s": "Sách, bài viết, trang web ở dạng số", "at": "Hai là", "icon": "book"}, {"t": "Phần cứng", "s": "Chip như GPU tính rất nhiều phép cùng lúc", "at": "Ba là", "icon": "chip"}], "board.title": "Ba thứ gặp nhau", "board.kicker": "PHẦN 4"}
- beats: "Một là" → Transformer (2017); "Hai là" → Dữ liệu; "Ba là" → Phần cứng

## Scene 41 — Transformer giúp được gì?

- type: board
- duration: 12.52s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nói kỹ hơn về transformer một chút. Nó giúp hai việc. Việc đầu, gặp đoạn văn dài, nó tập trung được vào những phần liên quan với nhau. Việc sau, nó chia phép tính ra cho nhiều chỗ cùng làm một lúc. Nhờ vậy huấn luyện nhanh hơn hẳn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Đọc đoạn dài", "at": "Việc đầu", "icon": "eye", "c": 1, "l": ["Tập trung vào phần liên quan"]}, {"t": "Tính song song", "at": "Việc sau", "icon": "chip", "c": 5, "l": ["Nhiều phép tính cùng lúc", "Huấn luyện nhanh hơn"]}], "board.title": "Transformer giúp được gì?", "board.kicker": "PHẦN 4"}
- beats: "Việc đầu" → Đọc đoạn dài; "Việc sau" → Tính song song

## Scene 42 — Dữ liệu chữ có gì đặc biệt?

- type: board
- duration: 12.94s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn dữ liệu thì có một điểm rất hay. Lọc thư rác thì phải có người ngồi dán nhãn từng lá. Học viết thì khỏi. Che chữ kế tiếp trong một câu có sẵn, bắt máy đoán, rồi mở ra so. Sách và trang web tự có đáp án ở ngay trong câu.
- slots: {"board.layout": "versus", "board.items": [{"t": "Lọc thư rác", "at": "dán nhãn từng lá", "icon": "mail", "c": 5, "l": ["Người dán nhãn từng lá"]}, {"t": "Học viết", "at": "Che chữ kế tiếp", "icon": "book", "c": 2, "l": ["Che chữ kế tiếp, đoán, so", "Đáp án có sẵn trong câu"]}], "board.title": "Dữ liệu chữ có gì đặc biệt?", "board.kicker": "PHẦN 4"}
- beats: "dán nhãn từng lá" → Lọc thư rác; "Che chữ kế tiếp" → Học viết

## Scene 43 — Thiếu một thứ thì sao?

- type: board
- duration: 11.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử bỏ từng thứ xem. Không có dữ liệu, thiết kế hay mấy cũng chẳng có gì để học. Không có chip mạnh, huấn luyện lâu tới mức không ai làm nổi. Không có transformer, mô hình khó dùng hết ý của một đoạn văn dài.
- slots: {"board.layout": "rows", "board.items": [{"t": "Bỏ dữ liệu", "s": "Không có gì để học", "at": "Không có dữ liệu", "icon": "book"}, {"t": "Bỏ chip mạnh", "s": "Huấn luyện lâu tới mức không ai làm", "at": "Không có chip", "icon": "chip"}, {"t": "Bỏ transformer", "s": "Khó dùng hết ý đoạn văn dài", "at": "Không có transformer", "icon": "gear"}], "board.title": "Thiếu một thứ thì sao?", "board.kicker": "PHẦN 4"}
- beats: "Không có dữ liệu" → Bỏ dữ liệu; "Không có chip" → Bỏ chip mạnh; "Không có transformer" → Bỏ transformer

## Scene 44 — React

- type: react
- duration: 2s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy là đủ bộ ba rồi!
- slots: {"react.pose": "happy", "react.caption": "*Đủ bộ ba* rồi!"}

## Scene 45 — Thiếu bước kiểm tra

- type: board
- duration: 10.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần cuối: vì sao nó vẫn sai. Mô hình chọn chữ hợp với mẫu đã học. Trong cả quá trình đó, không có bước nào dừng lại hỏi: điều này có thật không? Nên câu rất trôi chảy vẫn có thể sai.
- slots: {"board.layout": "flow", "board.items": [{"t": "Tính xác suất", "icon": "data"}, {"t": "Chọn chữ", "at": "chọn chữ hợp", "icon": "target"}, {"t": "Có thật không?", "s": "không có bước này", "at": "không có bước nào", "icon": "question", "c": "err"}, {"t": "Viết ra", "s": "trôi chảy, chưa chắc đúng", "at": "câu rất trôi chảy", "icon": "chat"}], "board.title": "Thiếu bước kiểm tra", "board.kicker": "PHẦN 5"}
- beats: "chọn chữ hợp" → Chọn chữ; "không có bước nào" → Có thật không?; "câu rất trôi chảy" → Viết ra
- sound: sfx__ui__error-buzz__v1 @ "không có bước nào"

## Scene 46 — 99% là tự ước lượng

- type: board
- duration: 13.38s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn con số xác suất thì sao, cao vậy mà cũng sai được à? Được chứ. Đó là điểm mô hình tự chấm, dựa trên những gì nó đã học. Dữ liệu học bị thiếu, hoặc gặp chuyện lạ chưa từng thấy, thì nó vẫn có thể rất tự tin và sai.
- slots: {"board.layout": "big", "board.items": [{"t": "99%", "at": "tự chấm", "icon": "data", "c": 6, "s": "điểm nó tự chấm"}, {"t": "Vẫn sai", "at": "Dữ liệu học bị thiếu", "icon": "cross", "c": "err", "s": "thiếu dữ liệu, chuyện lạ"}], "board.title": "99% là tự ước lượng", "board.kicker": "PHẦN 5"}
- beats: "tự chấm" → 99%; "Dữ liệu học bị thiếu" → Vẫn sai

## Scene 47 — Hai hiểu lầm hay gặp

- type: board
- duration: 14.32s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có hai hiểu lầm rất hay gặp. Một là, AI giống công cụ tìm kiếm. Không phải, tìm kiếm đưa bạn trang có sẵn, còn AI tạo sinh viết câu mới. Hai là, chỉ cần thuật toán giỏi là đủ. Bạn vừa thấy rồi đó, thiếu dữ liệu hay thiếu chip thì cũng không xong.
- slots: {"board.layout": "rows", "board.items": [{"t": "“AI là công cụ tìm kiếm”", "s": "Tìm kiếm đưa trang có sẵn, AI viết câu mới", "at": "AI giống công cụ", "icon": "cross", "c": "err"}, {"t": "“Thuật toán giỏi là đủ”", "s": "Còn cần dữ liệu và chip mạnh", "at": "chỉ cần thuật toán", "icon": "cross", "c": "err"}], "board.title": "Hai hiểu lầm hay gặp", "board.kicker": "LỖI HAY GẶP"}
- beats: "AI giống công cụ" → “AI là công cụ tìm kiếm”; "chỉ cần thuật toán" → “Thuật toán giỏi là đủ”

## Scene 48 — React

- type: react
- duration: 2.18s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thế thì dùng sao cho an toàn?
- slots: {"react.pose": "shrug", "react.caption": "Vậy dùng sao cho *an toàn*?"}

## Scene 49 — Ba thứ luôn tra lại

- type: board
- duration: 11.38s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn tập giúp mình một thói quen. Khi AI đưa ra tên riêng, con số, hoặc ngày tháng, hãy tra lại trước khi dùng. Còn viết nháp, tóm tắt, gợi ý cách diễn đạt, thì cứ để nó giúp, sai một chút cũng dễ sửa.
- slots: {"board.layout": "cards", "board.items": [{"t": "Tên riêng", "at": "tên riêng", "icon": "person", "c": "warn"}, {"t": "Con số", "at": "con số", "icon": "data", "c": "warn"}, {"t": "Ngày tháng", "at": "ngày tháng", "icon": "calendar", "c": "warn"}, {"t": "Viết nháp, gợi ý", "at": "viết nháp", "icon": "pencil", "c": "ok"}], "board.title": "Ba thứ luôn tra lại", "board.kicker": "ÁP DỤNG"}
- beats: "tên riêng" → Tên riêng; "con số" → Con số; "ngày tháng" → Ngày tháng; "viết nháp" → Viết nháp, gợi ý

## Scene 50 — Gạch chỗ cần tra

- type: board
- duration: 14.98s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Làm thử một lần nhé. Bạn hỏi transformer ra đời khi nào, AI trả lời: năm hai nghìn không trăm mười bảy. Con số này đúng, nhưng lúc nhận câu trả lời bạn đâu có biết. Thấy có năm, có tên riêng, thì mở nguồn gốc ra so. Đúng thì dùng, mất chưa tới vài phút.
- slots: {"board.layout": "chat", "board.items": [{"t": "Transformer ra đời khi nào?", "at": "ra đời khi nào", "who": "you"}, {"t": "Kiến trúc transformer được giới thiệu năm 2017.", "at": "AI trả lời", "who": "ai"}, {"t": "Có năm, có tên riêng: mở nguồn ra so đã!", "at": "mở nguồn gốc", "who": "you", "mark": "ok"}], "board.title": "Gạch chỗ cần tra", "board.kicker": "ÁP DỤNG"}
- beats: "ra đời khi nào" → Transformer ra đời khi nào?; "AI trả lời" → Kiến trúc transformer được giới thiệu năm 2017.; "mở nguồn gốc" → Có năm, có tên riêng: mở nguồn ra so đã!

## Scene 51 — Ba câu trước khi đi

- type: board
- duration: 18.54s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trước khi tóm lại, ba câu ôn cuối. Câu một: AI truyền thống và AI tạo sinh khác nhau ở đầu ra thế nào? Câu hai: ba thứ nào làm AI tạo sinh bùng nổ? Câu ba: vì sao một câu rất trôi chảy vẫn có thể sai? Bấm dừng nếu bạn cần thêm giờ.
- hold: 5s
- slots: {"board.layout": "rows", "board.items": [{"t": "Truyền thống khác tạo sinh ở đâu?", "at": "Câu một", "icon": "question", "c": 1}, {"t": "Ba thứ nào làm nó bùng nổ?", "at": "Câu hai", "icon": "question", "c": 2}, {"t": "Vì sao trôi chảy vẫn sai?", "at": "Câu ba", "icon": "question", "c": 3}], "board.title": "Ba câu trước khi đi", "board.kicker": "ÔN CUỐI BÀI"}
- beats: "Câu một" → Truyền thống khác tạo sinh ở đâu?; "Câu hai" → Ba thứ nào làm nó bùng nổ?; "Câu ba" → Vì sao trôi chảy vẫn sai?

## Scene 52 — Mang về năm ý

- type: board
- duration: 17.58s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: So với câu của bạn nhé. AI là phần mềm học mẫu từ dữ liệu. Nó chấm xác suất, rồi chọn. AI truyền thống chọn trong nhãn có sẵn, còn AI tạo sinh làm ra nội dung mới. Nó bùng nổ nhờ transformer, dữ liệu, và phần cứng. Và trôi chảy không có nghĩa là đúng, vì không có bước nào đối chiếu với sự thật.
- slots: {"board.layout": "rows", "board.items": [{"t": "Học mẫu từ dữ liệu", "at": "AI là phần mềm"}, {"t": "Chấm xác suất, rồi mới chọn", "at": "Nó chấm xác suất"}, {"t": "Nhãn có sẵn / nội dung mới", "at": "AI truyền thống"}, {"t": "Transformer, dữ liệu, phần cứng", "at": "Nó bùng nổ"}, {"t": "Trôi chảy ≠ đúng", "at": "trôi chảy", "c": "err"}], "board.title": "Mang về năm ý", "board.kicker": "TÓM TẮT"}
- beats: "AI là phần mềm" → Học mẫu từ dữ liệu; "Nó chấm xác suất" → Chấm xác suất, rồi mới chọn; "AI truyền thống" → Nhãn có sẵn / nội dung mới; "Nó bùng nổ" → Transformer, dữ liệu, phần cứng; "trôi chảy" → Trôi chảy ≠ đúng

## Scene 53 — Cta

- type: cta
- duration: 12.02s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bài sau, mình mở nắp một LLM ra xem nó đọc chữ thế nào, và vì sao từng chữ lại được viết ra lần lượt. Phần bài đọc và câu hỏi ôn tập có trong mô tả. Hẹn gặp lại các bạn!
- slots: {"cta.next_lesson": "LLM hoạt động thế nào?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
