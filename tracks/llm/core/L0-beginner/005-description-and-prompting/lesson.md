---
title: "Description và kỹ thuật prompt"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/004-ai-fluency-4d
status: draft
scene3d: null
sources:
  - tài liệu AI Fluency "Description" (summary 1.5)  # Rick Dakan, Joseph Feller và Anthropic, 2025, CC BY-NC-SA 4.0, file trong myBooks/llm/anthropic-ai-fluency/
  - tài liệu AI Fluency "DD2 Handout: 6 Techniques for Effective Prompt Engineering" và "Key Terminology Cheat Sheet"  # cùng tác giả và giấy phép
license_note: Bài này diễn giải lại tài liệu CC BY-NC-SA 4.0 của Rick Dakan, Joseph Feller và Anthropic, nên giữ cùng giấy phép CC BY-NC-SA 4.0. Các ví dụ trong bài là ví dụ mới của track, không chép ví dụ trong handout.
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phân biệt ba loại mô tả: mô tả sản phẩm (product), mô tả quá trình (process), mô tả hành vi (performance).
- Kể sáu kỹ thuật viết prompt: đưa ngữ cảnh, cho ví dụ về "tốt" trông thế nào, nêu ràng buộc đầu ra, chia việc thành bước, yêu cầu suy nghĩ trước, định nghĩa vai trò.
- Viết lại một prompt mơ hồ thành prompt rõ, dùng ít nhất ba kỹ thuật.
- Nhờ chính AI giúp viết prompt khi chưa biết hỏi thế nào.

# Giải thích

Ở bài 004 bạn đã biết Description là năng lực thứ hai của 4D. Tài liệu nói: Description là khả năng giao tiếp với AI theo cách tạo ra môi trường cộng tác hiệu quả. Nói rõ ngay từ đầu tiết kiệm thời gian và cho kết quả tốt hơn. **Prompt** là phần bạn đưa vào cho AI, gồm yêu cầu và tài liệu đi kèm.

## 1. Ba loại mô tả

| Loại | Bạn định nghĩa | Ví dụ |
|---|---|---|
| Mô tả sản phẩm (product) | Bạn muốn *đầu ra* thế nào: nội dung, định dạng, người đọc, phong cách | "Viết thông báo họp câu lạc bộ, 5 dòng, giọng thân thiện, cho sinh viên năm nhất" |
| Mô tả quá trình (process) | AI nên *tiếp cận* yêu cầu thế nào, ví dụ làm theo từng bước | "Đầu tiên liệt kê ý chính, rồi mới viết thành đoạn" |
| Mô tả hành vi (performance) | AI nên *cư xử* trong lúc cộng tác: ngắn gọn hay chi tiết, phản biện hay hỗ trợ | "Hãy đóng vai gia sư đặt câu hỏi gợi mở, đừng đưa đáp án ngay" |

Ba loại có thể dùng cùng nhau trong một prompt.

## 2. Sáu kỹ thuật viết prompt

1. **Đưa ngữ cảnh.** Nói rõ phạm vi, đối tượng, thời gian, địa điểm. Thiếu ngữ cảnh thì AI phải đoán.
2. **Cho ví dụ về "tốt" trông thế nào.** Một hai ví dụ mẫu giúp AI hiểu mẫu hình, phong cách, định dạng rõ hơn mô tả bằng lời.
3. **Nêu ràng buộc đầu ra.** Độ dài, cấu trúc, định dạng, các phần bắt buộc.
4. **Chia việc phức tạp thành bước.** Liệt kê các bước giúp AI làm đủ và có hệ thống.
5. **Yêu cầu suy nghĩ trước.** Đề nghị AI cân nhắc các yếu tố và phương án trước khi trả lời, thường cho câu trả lời kỹ hơn.
6. **Định nghĩa vai trò.** Nói AI đóng vai ai, nói với ai, giọng thế nào để định hình cách tiếp cận.

Có thêm một mẹo hữu ích: khi chưa biết cách hỏi, hãy nhờ chính AI giúp viết prompt. Ví dụ: "Tôi muốn bạn giúp tôi làm [mục tiêu]. Tôi chưa chắc nên nêu yêu cầu thế nào để có kết quả tốt nhất. Bạn giúp tôi soạn một prompt hiệu quả được không?"

# Ví dụ

## Ví dụ mẫu (I Do): viết lại một prompt mơ hồ

Prompt ban đầu: "Viết cho tôi về học Python."

Vấn đề: không rõ viết cho ai, mục đích gì, dài bao nhiêu. AI sẽ đoán và có thể ra một bài chung chung.

Viết lại, từng bước:

1. **Ngữ cảnh:** "Tôi là học sinh lớp 10, chưa biết lập trình, muốn bắt đầu học Python trong một tháng."
2. **Vai trò:** "Hãy đóng vai một gia sư kiên nhẫn."
3. **Chia bước:** "Chia thành 4 tuần, mỗi tuần một chủ đề."
4. **Ràng buộc đầu ra:** "Trình bày dạng bảng 4 hàng, mỗi hàng không quá 2 câu."

Prompt hoàn chỉnh: "Tôi là học sinh lớp 10, chưa biết lập trình, muốn bắt đầu học Python trong một tháng. Hãy đóng vai một gia sư kiên nhẫn và lập kế hoạch 4 tuần, mỗi tuần một chủ đề. Trình bày dạng bảng 4 hàng, mỗi hàng không quá 2 câu."

Vì sao tốt hơn? Mỗi câu thêm vào trả lời một câu hỏi mà AI từng phải đoán.

## Cùng làm (We Do): điền vào chỗ trống

Prompt ban đầu: "Giúp tôi viết email xin việc."

Hoàn thành:

1. Ngữ cảnh: "Tôi vừa tốt nghiệp ngành ____, ứng tuyển vị trí thực tập sinh marketing."
2. Ràng buộc đầu ra: "Email dài tối đa ____ câu, có lời chào và lời cảm ơn."
3. Vai trò: "Hãy đóng vai một ____ có kinh nghiệm duyệt hồ sơ."

Gợi ý: so với ví dụ mẫu, mỗi chỗ trống là một thông tin bạn phải cung cấp mà AI không thể đoán.

Đáp án gợi ý: (1) ngành của bạn, ví dụ "quản trị kinh doanh"; (2) một con số, ví dụ 8; (3) nhà tuyển dụng (hoặc chuyên viên nhân sự). Đáp án mở: cách điền khác vẫn đúng nếu làm prompt rõ hơn.

## Tự làm (You Do)

1. Viết lại prompt "Giải thích về quang hợp" cho một học sinh lớp 6, dùng kỹ thuật ngữ cảnh và vai trò.
2. Viết lại prompt "Làm cho bài này hay hơn" (kèm đoạn văn của bạn) bằng cách nêu rõ ràng buộc đầu ra.
3. Cho một ví dụ mẫu vào prompt: bạn muốn AI chuyển câu "Nhiệm vụ này hoàn thành đúng hạn" thành giọng thân thiện, đưa một ví dụ trước rồi mới đưa câu cần chuyển.
4. Viết prompt nhờ AI giúp bạn viết prompt cho việc "chuẩn bị phỏng vấn thực tập".

Đáp án gợi ý (đáp án mở, cách viết khác vẫn đúng nếu prompt rõ hơn):

1. "Hãy đóng vai một cô giáo kiên nhẫn và giải thích quang hợp cho học sinh lớp 6, dùng ví dụ về cây trong vườn, không quá 6 câu."
2. "Giữ nguyên ý, sửa cho mạch lạc hơn, tối đa 150 từ, giọng trang trọng, và liệt kê 3 chỗ bạn đã đổi."
3. "Ví dụ: 'Báo cáo chưa nộp đúng hạn' thành 'Mình chưa kịp nộp báo cáo, hẹn bạn thứ Sáu nhé'. Hãy chuyển câu sau theo cùng cách: 'Nhiệm vụ này hoàn thành đúng hạn'."
4. "Tôi muốn bạn giúp tôi chuẩn bị phỏng vấn thực tập. Tôi chưa chắc nên nêu yêu cầu thế nào. Bạn giúp tôi soạn một prompt hiệu quả được không?"

# Lỗi hay gặp

Mỗi mục là một hiểu lầm có thật, theo thứ tự: nghĩ sai, vì sao sai, cách nghĩ đúng.

1. **"Prompt càng ngắn càng tốt."** Prompt quá ngắn buộc AI phải đoán. Ngắn vẫn tốt khi việc đơn giản, nhưng việc quan trọng cần đủ ngữ cảnh và ràng buộc.
2. **"Prompt dài là prompt tốt."** Dài mà lan man không giúp. Mỗi câu nên thêm một thông tin có ích: ngữ cảnh, ràng buộc, vai trò, bước.
3. **"Viết một lần là xong."** Description là quá trình hai chiều. Xem kết quả rồi chỉnh prompt, hoặc dùng kiểu hội thoại để tinh chỉnh qua nhiều vòng.
4. **"Chỉ mô tả sản phẩm là đủ."** Có khi bạn cần mô tả cả cách làm (process) hoặc cách cư xử (performance), ví dụ muốn gia sư gợi mở thay vì đưa đáp án ngay.
5. **"Mô tả bằng lời luôn rõ hơn ví dụ."** Một hai ví dụ mẫu thường truyền đạt phong cách và định dạng tốt hơn nhiều câu mô tả.

# Tóm tắt

- Ba loại mô tả: sản phẩm (đầu ra), quá trình (cách làm), hành vi (cách cư xử khi cộng tác).
- Sáu kỹ thuật: ngữ cảnh, ví dụ về "tốt", ràng buộc đầu ra, chia bước, yêu cầu suy nghĩ trước, định nghĩa vai trò.
- Khi chưa biết hỏi thế nào, nhờ AI giúp viết prompt.
- Nói rõ từ đầu tiết kiệm thời gian; prompt tốt thường chỉnh qua vài vòng.
- Bài tiếp theo: `006-discernment-and-diligence` — đánh giá kết quả và chịu trách nhiệm khi dùng AI.
