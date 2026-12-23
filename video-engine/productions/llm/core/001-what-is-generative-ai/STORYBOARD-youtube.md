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
- duration: 6.4s
- transition_in: cut
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Cùng một câu hỏi, bạn hỏi AI hai lần, nhận hai câu trả lời. Vậy câu nào mới là câu nó nghĩ?
- slots: {"hook.text": "Hỏi một câu, sao AI trả lời hai kiểu?"}

## Scene 2 — Title

- type: title
- duration: 10.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Xem xong video này, bạn sẽ giải thích được AI là gì, bên trong nó tính toán ra sao, và vì sao nó giỏi như vậy mà vẫn nói sai. Bạn không cần biết lập trình đâu.
- slots: {"title.kicker": "LLM #001", "title.title": "AI tạo sinh là gì?", "title.sub": "AI là gì → Chọn thế nào → Vì sao sai"}

## Scene 3 — Intro

- type: intro
- duration: 3.6s
- transition_in: intro
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- slots: {"intro.mode": "long"}

## Scene 4 — AI là gì?

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bắt đầu từ chữ AI. Đó là các kỹ thuật giúp máy làm những việc trước đây phải cần tới đầu óc con người. Ví dụ như hiểu câu nói, nhận ra con mèo trong ảnh, gợi ý bài hát, hay viết một đoạn văn.
- slots: {"board.layout": "cards", "board.items": [{"t": "Hiểu câu nói", "at": "hiểu câu nói", "icon": "chat"}, {"t": "Nhận ra ảnh", "at": "nhận ra con mèo", "icon": "image"}, {"t": "Gợi ý", "at": "gợi ý bài hát", "icon": "heart"}, {"t": "Viết nội dung", "at": "viết một đoạn văn", "icon": "pencil"}], "board.title": "AI là gì?", "board.kicker": "PHẦN 1"}
- beats: "hiểu câu nói" → Hiểu câu nói; "nhận ra con mèo" → Nhận ra ảnh; "gợi ý bài hát" → Gợi ý; "viết một đoạn văn" → Viết nội dung

## Scene 5 — AI không nghĩ như người

- type: board
- duration: 11.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Nhiều người nghĩ AI suy nghĩ giống như người, rồi tin nó như tin một người giỏi. Mình thì hiểu thế này: AI là phần mềm học các mẫu từ dữ liệu, rồi dùng những mẫu đó để dự đoán.
- slots: {"board.layout": "versus", "board.items": [{"t": "Hay nghĩ", "at": "suy nghĩ giống như người", "l": ["AI suy nghĩ như người", "Nó hiểu mình nói gì"], "icon": "brain", "c": "err"}, {"t": "Gần thực tế hơn", "at": "AI là phần mềm", "l": ["Học mẫu từ dữ liệu", "Dùng mẫu để dự đoán"], "icon": "data", "c": "ok"}], "board.title": "AI không nghĩ như người", "board.kicker": "PHẦN 1"}
- beats: "suy nghĩ giống như người" → Hay nghĩ; "AI là phần mềm" → Gần thực tế hơn

## Scene 6 — Analogy

- type: analogy
- duration: 14.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Học mẫu là sao? Ví dụ bạn thuê một người gác cổng để lọc thư rác. Bạn không viết cho họ một nghìn điều luật. Bạn đưa cho họ xem hàng nghìn lá thư, lá nào rác, lá nào thật, đã dán nhãn sẵn. Xem nhiều thì họ tự nhận ra điểm chung.
- slots: {"analogy.illustration": ["illus__object__mail-gate__v1"], "analogy.label": "Xem nhiều thì nhận ra", "analogy.kicker": "Ví dụ"}

## Scene 7 — Học máy, từng bước một

- type: board
- duration: 12.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Máy cũng học kiểu đó, gọi là học máy. Phần mềm được dạy gọi là mô hình. Quá trình cho nó xem ví dụ rồi chỉnh dần gọi là huấn luyện. Huấn luyện xong, gặp một lá thư mới toanh, nó vẫn chấm được.
- slots: {"board.layout": "flow", "board.items": [{"t": "Ví dụ có nhãn", "s": "hàng nghìn lá thư", "icon": "mail"}, {"t": "Huấn luyện", "s": "xem rồi chỉnh dần", "at": "huấn luyện", "icon": "gear"}, {"t": "Mô hình", "s": "phần mềm đã học", "at": "Huấn luyện xong", "icon": "brain"}, {"t": "Thư mới", "s": "vẫn chấm được", "at": "một lá thư mới", "icon": "search"}], "board.title": "Học máy, từng bước một", "board.kicker": "PHẦN 1"}
- beats: "huấn luyện" → Huấn luyện; "Huấn luyện xong" → Mô hình; "một lá thư mới" → Thư mới

## Scene 8 — React

- type: react
- duration: 2.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy nó chấm kiểu gì?
- slots: {"react.pose": "thinking", "react.caption": "Nó *chấm* kiểu gì?"}

## Scene 9 — Bên trong là xác suất

- type: board
- duration: 14.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Sang phần hai: bên trong AI. Phần lớn mô hình không trả lời ngay một đáp án chắc nịch. Với mỗi lựa chọn, nó đưa ra một xác suất, tức là con số từ không đến một trăm phần trăm. Lá thư này, thư rác chín mươi hai phần trăm. Thư thật, tám phần trăm.
- slots: {"board.layout": "bars", "board.items": [{"t": "Thư rác", "at": "thư rác chín mươi hai", "v": 92, "c": "err"}, {"t": "Thư thật", "at": "Thư thật", "v": 8, "c": "ok"}], "board.title": "Bên trong là xác suất", "board.kicker": "PHẦN 2", "board.note": "số minh hoạ"}
- beats: "thư rác chín mươi hai" → Thư rác; "Thư thật" → Thư thật

## Scene 10 — Ngưỡng: cái vạch do người đặt

- type: board
- duration: 13.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có số rồi, ai quyết định? Người làm ra ứng dụng đặt một cái vạch, gọi là ngưỡng. Đặt vạch ở năm mươi phần trăm, lá thư chín mươi hai này bị cho vào thùng rác. Đẩy vạch lên chín mươi lăm, vẫn lá thư đó lại được giữ lại.
- slots: {"board.layout": "versus", "board.items": [{"t": "Ngưỡng 50%", "at": "năm mươi phần trăm", "l": ["92% vượt vạch", "→ vào thùng rác"], "icon": "trash", "c": "err"}, {"t": "Ngưỡng 95%", "at": "lên chín mươi lăm", "l": ["92% chưa tới vạch", "→ được giữ lại"], "icon": "mail", "c": "ok"}], "board.title": "Ngưỡng: cái vạch do người đặt", "board.kicker": "PHẦN 2"}
- beats: "năm mươi phần trăm" → Ngưỡng 50%; "lên chín mươi lăm" → Ngưỡng 95%

## Scene 11 — versus

- type: board
- duration: 12.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Vậy nên đặt vạch ở đâu? Vạch thấp thì bắt được nhiều thư rác hơn, nhưng dễ chặn nhầm thư thật. Vạch cao thì ít chặn nhầm, nhưng thư rác lọt vào nhiều hơn. Không có mức nào hoàn hảo, người thiết kế phải chọn.
- slots: {"board.layout": "versus", "board.items": [{"t": "Vạch thấp", "at": "Vạch thấp", "l": ["Bắt nhiều thư rác", "Dễ chặn nhầm thư thật"]}, {"t": "Vạch cao", "at": "Vạch cao", "l": ["Ít chặn nhầm", "Thư rác lọt nhiều hơn"]}], "board.verdict": "Không có mức hoàn hảo: người phải chọn", "board.verdict_at": "Không có mức nào", "board.kicker": "PHẦN 2"}
- beats: "Vạch thấp" → Vạch thấp; "Vạch cao" → Vạch cao

## Scene 12 — Vào thùng rác hay ở lại?

- type: board
- duration: 15.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Giờ thử ngay nhé. Một email được chấm thư rác tám mươi tám phần trăm. Ứng dụng đặt ngưỡng chín mươi lăm phần trăm. Theo bạn, email đó vào thùng rác, hay ở lại hộp thư? Nghĩ ba giây rồi mình nói đáp án.
- hold: 3s
- slots: {"board.layout": "big", "board.items": [{"t": "88%", "s": "khả năng là thư rác", "at": "tám mươi tám"}, {"t": "95%", "s": "ngưỡng của ứng dụng", "at": "chín mươi lăm", "c": 6}], "board.title": "Vào thùng rác hay ở lại?", "board.kicker": "THỬ NGAY"}
- beats: "tám mươi tám" → 88%; "chín mươi lăm" → 95%

## Scene 13 — Chấm điểm ≠ quyết định

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đáp án là ở lại hộp thư, vì tám mươi tám chưa chạm tới chín mươi lăm. Bạn thấy không: máy chấm điểm là một bước, còn quyết định cuối cùng là một bước khác, do cái vạch lo.
- slots: {"board.layout": "flow", "board.items": [{"t": "Mô hình", "s": "chấm 88%", "icon": "brain"}, {"t": "So với vạch", "s": "88 nhỏ hơn 95", "at": "tám mươi tám", "icon": "scale"}, {"t": "Quyết định", "s": "ở lại hộp thư", "at": "quyết định cuối cùng", "icon": "mail", "c": "ok"}], "board.title": "Chấm điểm ≠ quyết định", "board.kicker": "ĐÁP ÁN"}
- beats: "tám mươi tám" → So với vạch; "quyết định cuối cùng" → Quyết định
- sound: sfx__ui__ding-success__v1 @ "ở lại"

## Scene 14 — Hôm nay trời rất ___

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Còn AI viết chữ thì sao? Nó cũng chấm điểm, nhưng là chấm cho mẩu chữ kế tiếp. Ví dụ câu: Hôm nay trời rất. Chữ đẹp, bốn mươi lăm phần trăm. Chữ nóng, hai mươi lăm. Chữ lạnh, hai mươi. Chữ mưa, tám. Chữ bàn, hai.
- slots: {"board.layout": "bars", "board.items": [{"t": "đẹp", "at": "đẹp, bốn mươi lăm", "v": 45}, {"t": "nóng", "at": "nóng, hai mươi lăm", "v": 25}, {"t": "lạnh", "at": "lạnh, hai mươi", "v": 20}, {"t": "mưa", "at": "mưa, tám", "v": 8}, {"t": "bàn", "at": "bàn, hai", "v": 2}], "board.title": "Hôm nay trời rất ___", "board.note": "số minh hoạ", "board.kicker": "PHẦN 2"}
- beats: "đẹp, bốn mươi lăm" → đẹp; "nóng, hai mươi lăm" → nóng; "lạnh, hai mươi" → lạnh; "mưa, tám" → mưa; "bàn, hai" → bàn

## Scene 15 — Hai cách chọn chữ

- type: board
- duration: 13.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Rồi nó chọn theo một trong hai cách. Cách thứ nhất, luôn lấy số cao nhất, nên lần nào cũng ra chữ đẹp. Cách thứ hai, bốc thăm theo xác suất: cứ một trăm lần thì khoảng bốn mươi lăm lần ra đẹp, hai mươi lăm lần ra nóng.
- slots: {"board.layout": "versus", "board.items": [{"t": "Lấy cao nhất", "at": "Cách thứ nhất", "l": ["Luôn ra “đẹp”", "Ổn định, dễ đoán"], "icon": "target"}, {"t": "Bốc theo xác suất", "at": "Cách thứ hai", "l": ["100 lần: ~45 lần “đẹp”", "~25 lần “nóng”…", "Đa dạng hơn"], "icon": "repeat"}], "board.title": "Hai cách chọn chữ", "board.kicker": "PHẦN 2"}
- beats: "Cách thứ nhất" → Lấy cao nhất; "Cách thứ hai" → Bốc theo xác suất

## Scene 16 — Vì sao hai lần hai kiểu

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Đây chính là câu trả lời cho câu hỏi đầu video. Bạn hỏi hai lần, AI bốc trúng hai chữ khác nhau, nên câu trả lời khác nhau. Nó không giấu sẵn câu nào trong đầu. Cả hai câu đều vừa được viết ra lúc bạn hỏi.
- slots: {"board.layout": "chat", "board.items": [{"t": "Hôm nay trời thế nào?", "who": "you"}, {"t": "Hôm nay trời rất đẹp.", "at": "bốc trúng", "who": "ai"}, {"t": "Hôm nay trời rất nóng.", "at": "câu trả lời khác nhau", "who": "ai", "c": 5}], "board.title": "Vì sao hai lần hai kiểu", "board.kicker": "TRẢ LỜI"}
- beats: "bốc trúng" → Hôm nay trời rất đẹp.; "câu trả lời khác nhau" → Hôm nay trời rất nóng.

## Scene 17 — React

- type: react
- duration: 2.3s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: À, ra là nó bốc thăm!
- slots: {"react.pose": "happy", "react.caption": "Ra là nó *bốc thăm*!"}

## Scene 18 — Hai kiểu AI

- type: board
- duration: 12.9s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần ba: có hai kiểu AI bạn gặp hằng ngày. Kiểu truyền thống chọn trong những nhãn có sẵn: thư rác hay không, mèo hay chó. Kiểu tạo sinh thì tạo ra thứ chưa từng có: một email mới, một bức ảnh mới, một đoạn nhạc mới.
- slots: {"board.layout": "versus", "board.items": [{"t": "Truyền thống", "at": "Kiểu truyền thống", "l": ["Chọn nhãn có sẵn", "Thư rác / không", "Mèo / chó"], "icon": "check"}, {"t": "Tạo sinh", "at": "Kiểu tạo sinh", "l": ["Tạo thứ chưa từng có", "Email, ảnh, âm thanh"], "icon": "pencil"}], "board.title": "Hai kiểu AI", "board.kicker": "PHẦN 3"}
- beats: "Kiểu truyền thống" → Truyền thống; "Kiểu tạo sinh" → Tạo sinh

## Scene 19 — Có sẵn, hay là mới?

- type: board
- duration: 13.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tạo sinh chưa chắc đã thông minh hơn. Muốn phân biệt, bạn hỏi một câu: đầu ra là chọn trong danh sách có sẵn, hay là nội dung mới? Đoán giao dịch thẻ có gian lận không, là truyền thống. Viết bài thơ mùa thu, là tạo sinh.
- slots: {"board.layout": "rows", "board.items": [{"t": "Giao dịch này gian lận không?", "s": "Truyền thống: nhãn có sẵn", "at": "Đoán giao dịch", "icon": "shield", "c": 5}, {"t": "Viết bài thơ mùa thu", "s": "Tạo sinh: nội dung mới", "at": "Viết bài thơ", "icon": "pencil", "c": 2}], "board.title": "Có sẵn, hay là mới?", "board.kicker": "PHẦN 3"}
- beats: "Đoán giao dịch" → Giao dịch này gian lận không?; "Viết bài thơ" → Viết bài thơ mùa thu

## Scene 20 — LLM: đoán, gắn, đoán tiếp

- type: board
- duration: 14.1s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Trong nhóm tạo sinh, loại làm việc với chữ gọi là LLM, viết tắt của mô hình ngôn ngữ lớn. Nó chọn một mẩu chữ, gắn vào cuối câu, rồi lại đoán tiếp. Cứ vậy mà ra cả một bài dài. Các chatbot bạn hay dùng có một LLM ở bên trong.
- slots: {"board.layout": "flow", "board.items": [{"t": "Đọc câu đang có", "icon": "eye"}, {"t": "Chọn một mẩu chữ", "at": "chọn một mẩu chữ", "icon": "target"}, {"t": "Gắn vào cuối", "at": "gắn vào cuối câu", "icon": "pencil"}], "board.title": "LLM: đoán, gắn, đoán tiếp", "board.loop": true, "board.kicker": "TRONG THỰC TẾ"}
- beats: "chọn một mẩu chữ" → Chọn một mẩu chữ; "gắn vào cuối câu" → Gắn vào cuối

## Scene 21 — Ba thứ gặp nhau

- type: board
- duration: 15.7s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần bốn: vì sao mấy năm nay AI tạo sinh bùng nổ? Vì ba thứ gặp nhau. Một là transformer, kiểu thiết kế mô hình ra đời năm hai nghìn không trăm mười bảy. Hai là dữ liệu: sách, bài viết, trang web. Ba là phần cứng, những con chip như GPU tính rất nhiều phép cùng lúc.
- slots: {"board.layout": "cards", "board.items": [{"t": "Transformer (2017)", "s": "Đọc được đoạn văn dài, tập trung vào phần liên quan", "at": "Một là", "icon": "gear"}, {"t": "Dữ liệu", "s": "Sách, bài viết, trang web ở dạng số", "at": "Hai là", "icon": "book"}, {"t": "Phần cứng", "s": "Chip như GPU tính rất nhiều phép cùng lúc", "at": "Ba là", "icon": "chip"}], "board.title": "Ba thứ gặp nhau", "board.kicker": "PHẦN 4"}
- beats: "Một là" → Transformer (2017); "Hai là" → Dữ liệu; "Ba là" → Phần cứng

## Scene 22 — Thiếu một thứ thì sao?

- type: board
- duration: 12.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thử bỏ từng thứ xem. Không có dữ liệu, thiết kế hay mấy cũng chẳng có gì để học. Không có chip mạnh, huấn luyện lâu tới mức không ai làm nổi. Không có transformer, mô hình khó dùng hết ý của một đoạn văn dài.
- slots: {"board.layout": "rows", "board.items": [{"t": "Bỏ dữ liệu", "s": "Không có gì để học", "at": "Không có dữ liệu", "icon": "book"}, {"t": "Bỏ chip mạnh", "s": "Huấn luyện lâu tới mức không ai làm", "at": "Không có chip", "icon": "chip"}, {"t": "Bỏ transformer", "s": "Khó dùng hết ý đoạn văn dài", "at": "Không có transformer", "icon": "gear"}], "board.title": "Thiếu một thứ thì sao?", "board.kicker": "PHẦN 4"}
- beats: "Không có dữ liệu" → Bỏ dữ liệu; "Không có chip" → Bỏ chip mạnh; "Không có transformer" → Bỏ transformer

## Scene 23 — Thiếu bước kiểm tra

- type: board
- duration: 11.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Phần cuối: vì sao nó vẫn sai. Mô hình chọn chữ hợp với mẫu đã học. Trong cả quá trình đó, không có bước nào dừng lại hỏi: điều này có thật không? Nên câu rất trôi chảy vẫn có thể sai.
- slots: {"board.layout": "flow", "board.items": [{"t": "Tính xác suất", "icon": "data"}, {"t": "Chọn chữ", "at": "chọn chữ hợp", "icon": "target"}, {"t": "Có thật không?", "s": "không có bước này", "at": "không có bước nào", "icon": "question", "c": "err"}, {"t": "Viết ra", "s": "trôi chảy, chưa chắc đúng", "at": "câu rất trôi chảy", "icon": "chat"}], "board.title": "Thiếu bước kiểm tra", "board.kicker": "PHẦN 5"}
- beats: "chọn chữ hợp" → Chọn chữ; "không có bước nào" → Có thật không?; "câu rất trôi chảy" → Viết ra
- sound: sfx__ui__error-buzz__v1 @ "không có bước nào"

## Scene 24 — Hai hiểu lầm hay gặp

- type: board
- duration: 16.4s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Có hai hiểu lầm rất hay gặp. Một là, xác suất cao nghĩa là đúng. Không phải, đó chỉ là mức mô hình tự ước lượng, nó tự tin chín mươi chín phần trăm vẫn sai được. Hai là, AI giống công cụ tìm kiếm. Cũng không, tìm kiếm đưa bạn trang có sẵn, còn AI tạo sinh viết câu mới.
- slots: {"board.layout": "rows", "board.items": [{"t": "“Xác suất cao là đúng”", "s": "Chỉ là ước lượng: 99% vẫn có thể sai", "at": "xác suất cao nghĩa là đúng", "icon": "cross", "c": "err"}, {"t": "“AI là công cụ tìm kiếm”", "s": "Tìm kiếm đưa trang có sẵn, AI viết câu mới", "at": "AI giống công cụ", "icon": "cross", "c": "err"}], "board.title": "Hai hiểu lầm hay gặp", "board.kicker": "LỖI HAY GẶP"}
- beats: "xác suất cao nghĩa là đúng" → “Xác suất cao là đúng”; "AI giống công cụ" → “AI là công cụ tìm kiếm”

## Scene 25 — React

- type: react
- duration: 2.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Thế thì dùng sao cho an toàn?
- slots: {"react.pose": "shrug", "react.caption": "Vậy dùng sao cho *an toàn*?"}

## Scene 26 — Ba thứ luôn tra lại

- type: board
- duration: 10.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bạn tập giúp mình một thói quen. Khi AI đưa ra tên riêng, con số, hoặc ngày tháng, hãy tra lại trước khi dùng. Còn viết nháp, tóm tắt, gợi ý cách diễn đạt, thì cứ để nó giúp.
- slots: {"board.layout": "cards", "board.items": [{"t": "Tên riêng", "at": "tên riêng", "icon": "person", "c": "warn"}, {"t": "Con số", "at": "con số", "icon": "data", "c": "warn"}, {"t": "Ngày tháng", "at": "ngày tháng", "icon": "calendar", "c": "warn"}, {"t": "Viết nháp, gợi ý", "at": "viết nháp", "icon": "pencil", "c": "ok"}], "board.title": "Ba thứ luôn tra lại", "board.kicker": "ÁP DỤNG"}
- beats: "tên riêng" → Tên riêng; "con số" → Con số; "ngày tháng" → Ngày tháng; "viết nháp" → Viết nháp, gợi ý

## Scene 27 — Mang về bốn ý

- type: board
- duration: 11.8s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Tóm lại, AI là phần mềm học mẫu từ dữ liệu. Nó chấm xác suất, rồi chọn: so với ngưỡng, lấy cao nhất, hoặc bốc thăm. AI tạo sinh thì tạo ra nội dung mới. Và trôi chảy không có nghĩa là đúng.
- slots: {"board.layout": "rows", "board.items": [{"t": "AI học mẫu từ dữ liệu", "at": "AI là phần mềm"}, {"t": "Chấm xác suất, rồi mới chọn", "at": "Nó chấm xác suất"}, {"t": "Tạo sinh = nội dung mới", "at": "AI tạo sinh"}, {"t": "Trôi chảy ≠ đúng", "at": "trôi chảy", "c": "err"}], "board.title": "Mang về bốn ý", "board.kicker": "TÓM TẮT"}
- beats: "AI là phần mềm" → AI học mẫu từ dữ liệu; "Nó chấm xác suất" → Chấm xác suất, rồi mới chọn; "AI tạo sinh" → Tạo sinh = nội dung mới; "trôi chảy" → Trôi chảy ≠ đúng

## Scene 28 — Cta

- type: cta
- duration: 11.6s
- transition_in: xfade
- layout: .is-wide, nội dung trong x 160–1760, y 90–950
- camera: drift
- voiceover: Bài sau, mình mở nắp một LLM ra xem nó đọc chữ thế nào, và vì sao từng chữ lại được viết ra lần lượt. Phần bài đọc và câu hỏi ôn tập có trong mô tả. Hẹn gặp lại các bạn!
- slots: {"cta.next_lesson": "LLM hoạt động thế nào?"}

## Build list

Không nhạc nền: chỉ giọng và SFX. Mọi tài nguyên dùng trong cảnh đều có id trong `video-engine/library/index.json`; whoosh, tiếng intro do công cụ thêm.
