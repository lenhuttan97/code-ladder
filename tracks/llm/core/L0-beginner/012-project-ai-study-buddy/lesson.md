---
title: "Mini-project: học một chủ đề cùng chatbot"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/001-what-is-generative-ai
  - tracks/llm/core/L0-beginner/002-how-llm-works
  - tracks/llm/core/L0-beginner/003-llm-limits
  - tracks/llm/core/L0-beginner/004-choosing-ai-tools
  - tracks/llm/core/L0-beginner/005-ai-fluency-4d
  - tracks/llm/core/L0-beginner/006-dividing-work-with-ai
  - tracks/llm/core/L0-beginner/007-writing-prompts
  - tracks/llm/core/L0-beginner/008-checking-ai-answers
  - tracks/llm/core/L0-beginner/009-responsible-ai-use
status: verified
scene3d: null
sources:
  - https://aistudio.google.com/docs/prompting-strategies  # chỉ dẫn rõ, ràng buộc, sửa prompt qua nhiều vòng
  - https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations  # cho phép nói không biết; vẫn phải tự kiểm chứng thông tin quan trọng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Lập kế hoạch học một chủ đề nhỏ, ghi rõ phần của AI và phần của mình.
- Dùng AI để *hỏi mình* và *nghe mình giảng lại*, thay vì chỉ đọc câu trả lời.
- Kiểm chứng ít nhất ba chi tiết và ghi kết quả vào bảng.
- Tự kiểm tra khi không có AI, rồi nói đúng mình đã hiểu gì và còn hổng chỗ nào.

# Giải thích

Đây là bài thực hành cuối bậc L0. Bạn sẽ học một chủ đề nhỏ trong khoảng 60 phút và làm ra một **nhật ký học**. Không có kiến thức mới, chỉ ghép những gì đã học ở bài 001 đến 009.

## 1. Cái bẫy khi học cùng AI

Đọc một lời giải thích trôi chảy, bạn dễ thấy mình đã hiểu. Tắt máy đi, bạn lại không nói lại được. Cảm giác hiểu đến từ câu chữ của AI, chưa phải từ đầu bạn.

Bài 006 có câu hỏi: "Tôi cần kết quả, hay cần chính việc làm ra nó?" Khi học, bạn cần chính việc làm ra nó. Vì thế AI giữ vai người hỏi và người nghe, còn việc nhớ lại và giải thích là của bạn.

## 2. Năm chặng

| Chặng | Bạn làm | AI làm | Dùng lại bài |
|---|---|---|---|
| 1. Chọn (5 phút) | Viết mục tiêu một câu; ghi những gì đã biết | Chưa dùng | 006 |
| 2. Hiểu (15 phút) | Đọc, hỏi chỗ chưa rõ | Giải thích ngắn, đúng trình độ | 007 |
| 3. Bị hỏi (10 phút) | Trả lời trước khi xem đáp án | Đặt từng câu hỏi, chỉ gợi ý | 007 |
| 4. Dạy lại và kiểm chứng (20 phút) | Giảng lại bằng lời mình; tra ba chi tiết | Đóng vai người mới học, hỏi lại chỗ khó hiểu | 008 |
| 5. Không có AI (10 phút) | Đóng chatbot, viết ra những gì nhớ được, tự chấm | Không dùng | 009 |

Chặng 5 là chặng quyết định. Nó cho biết kiến thức đang nằm ở đầu bạn hay ở màn hình.

## 3. Chọn chủ đề

Chủ đề tốt thì **nhỏ** và **có nguồn để tra**, như sách giáo khoa hoặc trang chính thức.

- Hợp: "vì sao có ngày và đêm", "vòng tuần hoàn của nước", "lãi kép là gì".
- Không hợp: "tin tức hôm nay" (vướng mốc kiến thức, bài 003), "lịch sử thế giới" (quá rộng), "bệnh của mẹ tôi" (riêng tư và rủi ro cao, bài 006 và 009).

## 4. Nhật ký học gồm gì

Chép mẫu này ra giấy hoặc một tệp văn bản:

```text
Chủ đề:
Mục tiêu (một câu):
Tôi đã biết:

Prompt và điều tôi học được (ít nhất 3 prompt):
1.

Bảng kiểm chứng:
chi tiết | nguồn đã mở | khớp / sai / không tìm thấy

Viết lại khi không có AI:

Tôi giải thích được:
Tôi còn hổng:
AI đã giúp phần nào, tôi làm phần nào:
```

Ghi prompt ngay lúc dùng. Đợi tới cuối mới chép thì dễ quên mình đã sửa gì.

# Ví dụ

## Ví dụ mẫu (I Do): vì sao có ngày và đêm

**Chặng 1.** Mục tiêu: "Giải thích cho em lớp 4 vì sao có ngày và đêm, không cần nhìn tài liệu." Đã biết: Trái Đất quay. Chưa rõ: quay quanh cái gì thì sinh ra ngày đêm. Tôi ghi chỗ chưa rõ ra trước để lát nữa biết mình có tiến bộ không.

**Chặng 2.** Prompt 1:

"Tôi học lớp 7, muốn hiểu vì sao có ngày và đêm để giảng cho em lớp 4. Giải thích tối đa 6 câu, dùng ví dụ quả cam và đèn pin. Chỗ nào không chắc thì nói là không chắc."

**Chặng 3.** Prompt 2:

"Bây giờ hỏi tôi 4 câu về phần này, từ dễ tới khó. Hỏi từng câu một và chờ tôi trả lời. Nếu tôi sai, gợi ý một câu, đừng đưa đáp án ngay."

Tôi trả lời sai câu 3: tôi nói ngày đêm là do Trái Đất đi quanh Mặt Trời. AI gợi ý: "Đi hết một vòng quanh Mặt Trời mất bao lâu?" Một năm. Vậy ngày và đêm không thể do chuyển động đó. Tôi tự sửa: do Trái Đất tự quay quanh trục.

**Chặng 4.** Prompt 3:

"Đóng vai học sinh lớp 4. Tôi sẽ giảng, bạn hỏi lại chỗ khó hiểu, mỗi lần một câu. Đừng khen, đừng giảng thay tôi."

"Học sinh" hỏi: "Vậy buổi tối Mặt Trời tắt ạ?" Tôi phải nghĩ ra cách nói mới, và nhờ thế hiểu chắc hơn.

Bảng kiểm chứng:

| Chi tiết | Nguồn đã mở | Kết quả |
|---|---|---|
| Ngày và đêm do Trái Đất tự quay quanh trục | Sách giáo khoa | Khớp |
| Trái Đất đi quanh Mặt Trời hết khoảng một năm | Sách giáo khoa | Khớp |
| Một câu nói về tốc độ quay ở Hà Nội mà AI đưa thêm | Không tìm thấy | Bỏ |

**Chặng 5.** Tôi đóng chatbot và viết 5 câu. Tôi nói được nguyên nhân và dùng được ví dụ quả cam, nhưng không giải thích được vì sao mùa hè ngày dài hơn.

- Giải thích được: vì sao có ngày và đêm.
- Còn hổng: vì sao độ dài ngày thay đổi theo mùa. Đây là chủ đề cho lần sau.
- AI đã giải thích, đặt câu hỏi và đóng vai người học. Tôi trả lời, giảng lại, tra sách và viết phần cuối.

Nhật ký này tốt vì nó ghi cả chỗ sai và chỗ hổng. Một nhật ký toàn "đã hiểu" thường là dấu hiệu chưa làm chặng 5.

## Cùng làm (We Do): vòng tuần hoàn của nước

Mục tiêu đã có: "Vẽ và giải thích được vòng tuần hoàn của nước cho bạn cùng lớp."

1. Prompt chặng 2: "Tôi học lớp ____, muốn ____. Giải thích tối đa ____ câu."
2. Prompt chặng 3: "Hỏi tôi 4 câu, ____ (hỏi thế nào?). Nếu tôi sai thì ____."
3. Prompt chặng 4: "Đóng vai ____. Tôi giảng, bạn ____."
4. Chi tiết "nước bốc hơi rồi ngưng tụ thành mây" bạn tra ở đâu? ____
5. Chặng 5 bạn làm gì với hình vẽ? ____

Gợi ý: so với ba prompt trong ví dụ mẫu; mỗi prompt đều có một câu ngăn AI làm thay bạn.

Đáp án mẫu: (1) 6; vẽ và giải thích vòng tuần hoàn của nước; 6. (2) Từng câu một và chờ tôi trả lời; gợi ý trước, chưa đưa đáp án. (3) Bạn cùng lớp chưa học bài này; hỏi lại chỗ khó hiểu, không giảng thay. (4) Sách giáo khoa khoa học. (5) Đóng chatbot, vẽ lại từ trí nhớ rồi mới so với sách.

## Tự làm (You Do): nhật ký của bạn

Chọn một chủ đề, đi đủ năm chặng, điền mẫu nhật ký. Sau đó tự chấm:

| Tiêu chí | Đạt khi |
|---|---|
| Mục tiêu | Một câu, có động từ làm được như *giải thích*, *vẽ*, *tính* |
| Prompt | Ít nhất ba, trong đó một để AI hỏi bạn và một để bạn dạy lại |
| Kiểm chứng | Ba chi tiết, mỗi chi tiết có nguồn bạn đã mở |
| Không có AI | Phần viết lại là chữ của bạn, làm khi đã đóng chatbot |
| Trung thực | Có ít nhất một chỗ hổng; có câu nói rõ AI giúp phần nào |
| Riêng tư | Không có thông tin riêng của người khác trong prompt |

Dòng nào chưa đạt thì làm lại đúng chặng đó, không cần làm lại từ đầu. Hai ngày sau, thử viết lại phần chặng 5 một lần nữa mà không nhìn nhật ký.

# Lỗi hay gặp

1. **"AI giải thích hay quá, tôi hiểu rồi."** Hiểu khi đang đọc khác với tự nói lại được. Sửa: làm chặng 5 rồi mới kết luận.
2. **Xin luôn đáp án của câu hỏi ôn.** Khi đó bạn chỉ đọc thêm một lần nữa. Sửa: ghi trong prompt "chờ tôi trả lời", và viết câu trả lời ra trước khi xem.
3. **Để AI giảng thay ở chặng 4.** Chatbot hay nhảy vào giải thích. Sửa: nhắc "bạn là học sinh, chỉ hỏi".
4. **Kiểm chứng bằng cách hỏi lại chatbot.** Đó không phải nguồn ngoài. Sửa: mở sách hoặc trang chính thức (bài 008).
5. **Chọn chủ đề quá rộng.** Bạn sẽ hết giờ ở chặng 2. Sửa: thu nhỏ tới khi mục tiêu vừa một câu.

# Tóm tắt

- Khi học, AI hỏi và nghe; bạn nhớ lại và giải thích.
- Năm chặng: chọn, hiểu, bị hỏi, dạy lại và kiểm chứng, không có AI.
- Chặng không có AI cho biết bạn thật sự nhớ gì.
- Nhật ký tốt ghi cả chỗ sai và chỗ còn hổng.
- Bạn đã xong bậc L0. Bài tiếp theo ở bậc L1: `013-call-model-api` — gọi mô hình từ code (cần học trước `python/core` bậc L1).
