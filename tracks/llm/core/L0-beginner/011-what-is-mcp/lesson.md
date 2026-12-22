---
title: "MCP là gì"
track: llm/core
level: L0
prereqs:
  - tracks/llm/core/L0-beginner/010-what-is-ai-agent
status: verified
scene3d: null
sources:
  - https://modelcontextprotocol.io/docs/getting-started/intro  # MCP là chuẩn mở nối ứng dụng AI với hệ thống bên ngoài
  - https://modelcontextprotocol.io/docs/learn/architecture  # host, client, server; server chạy trên máy mình hoặc ở xa; tools, resources, prompts
  - https://modelcontextprotocol.io/specification/latest  # nguyên tắc: người dùng đồng ý và kiểm soát, riêng tư dữ liệu, an toàn công cụ
  - https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices  # server độc hại chạy trên máy, chỉ cấp quyền tối thiểu
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích vì sao ứng dụng AI cần một chuẩn chung để nối với công cụ và dữ liệu.
- Chỉ ra ứng dụng AI, MCP server và dịch vụ thật trong một tình huống.
- Nói MCP làm gì và không làm gì.
- Đi qua bốn câu hỏi trước khi bật một kết nối mới.

# Giải thích

Bài 010 nói agent cần công cụ: đọc lịch, tìm file, gửi email. Nhưng lịch của bạn nằm ở một công ty, file ở một công ty khác, còn ứng dụng AI lại của công ty thứ ba. Chúng nói chuyện với nhau bằng cách nào?

Bài này chỉ giải thích ý tưởng. Bài 030 sẽ viết một MCP server bằng code.

## 1. Vấn đề: mỗi cặp một kiểu nối

Giả sử có 3 ứng dụng AI và 4 dịch vụ: lịch, email, kho file, bảng tính. Nếu mỗi ứng dụng tự viết cách nối riêng với từng dịch vụ thì cần 3 × 4 = **12** bộ nối. Thêm một dịch vụ mới là thêm 3 bộ nữa.

Nếu tất cả đồng ý dùng chung một kiểu nối, mỗi bên chỉ làm phần của mình một lần: 3 + 4 = **7** phần. Thêm một dịch vụ chỉ thêm 1.

Giống như ổ cắm điện trong nhà. Hãng quạt không cần biết nhà bạn dùng điện của công ty nào, vì hai bên đã thống nhất hình dạng ổ cắm.

**MCP** (Model Context Protocol) là một chuẩn mở như vậy, dành cho việc nối ứng dụng AI với dữ liệu và công cụ bên ngoài. *Chuẩn* là bản thỏa thuận về cách nói chuyện. *Mở* nghĩa là ai cũng đọc và làm theo được.

## 2. Ba bên trong một kết nối

| Bên | Là gì | Ví dụ |
|---|---|---|
| **Ứng dụng AI** (tài liệu MCP gọi là *host*) | Nơi bạn trò chuyện, có mô hình bên trong | Ứng dụng chat, công cụ viết code |
| **MCP server** | Chương trình đứng giữa, biết nói chuyện theo chuẩn MCP và biết cách dùng một dịch vụ | Server cho lịch, server cho thư mục trên máy |
| **Dịch vụ thật** | Nơi giữ dữ liệu | Lịch của bạn, ổ cứng, kho file |

Chữ "server" dễ làm bạn nghĩ tới một máy tính lớn ở xa. Ở đây nó là một *chương trình*. Nó có thể chạy ở xa, hoặc ngay trên máy bạn.

Một MCP server có thể đưa ra ba loại thứ:

- **Công cụ** (tools): việc làm được, như "tạo lịch hẹn".
- **Tài nguyên** (resources): dữ liệu đọc được, như nội dung một file.
- **Mẫu prompt** (prompts): câu lệnh soạn sẵn cho việc hay làm.

## 3. Một yêu cầu đi như thế nào

Bạn hỏi: "Chiều mai tôi có rảnh không?"

1. Ứng dụng AI đã hỏi MCP server lịch: "Anh có những công cụ gì?", và nhận về một danh sách.
2. Mô hình đọc câu hỏi của bạn cùng danh sách đó, rồi viết: "dùng công cụ *xem lịch*, ngày mai".
3. Ứng dụng AI gửi yêu cầu tới MCP server. Chỗ này có thể hỏi bạn có cho phép không.
4. MCP server lấy dữ liệu từ lịch thật rồi trả về.
5. Mô hình đọc kết quả và trả lời: "Bạn bận 14–15 giờ, sau đó rảnh."

Đây chính là vòng nghĩ – làm – xem của bài 010. MCP lo phần đường đi ở bước 1, 3 và 4.

## 4. MCP không làm gì

- **Không làm mô hình giỏi hơn.** Nó đưa dữ liệu tới; hiểu đúng hay sai vẫn do mô hình.
- **Không bảo đảm server tốt.** Chuẩn nói về *cách nói chuyện*, không nói server do ai viết. Ổ cắm vừa khít không có nghĩa cái quạt an toàn.
- **Không tự quyết định quyền.** Người bấm "Cho phép" là bạn.

## 5. Rủi ro khi cấp quyền

Bật một kết nối là cho một chương trình đụng tới dữ liệu của bạn. Hỏi bốn câu trước khi bật:

1. **Ai viết server này?** Server chạy trên máy bạn có thể làm những gì một phần mềm bình thường làm được. Server độc hại cũng nguy hiểm như cài phần mềm lạ. Ưu tiên bản của chính dịch vụ đó.
2. **Nó xin quyền gì?** Chỉ cần xem lịch thì đừng cho quyền xóa lịch. Chọn phạm vi hẹp nhất đủ dùng.
3. **Dữ liệu đi đâu?** Nội dung lấy về sẽ được đưa vào mô hình. Hỏi như khi bạn tự dán nội dung đó vào chatbot (bài 009).
4. **Nó đọc nội dung do người lạ viết không?** Email và trang web có thể giấu chỉ dẫn lạ (prompt injection, bài 010). Càng nguy hiểm khi cùng lúc có kết nối gửi được dữ liệu ra ngoài.

Kết nối nào không dùng nữa thì tắt.

# Ví dụ

Bài này không có mã nguồn. Mỗi ví dụ là một tình huống để phân tích.

## Ví dụ mẫu (I Do): cho AI đọc thư mục ghi chú

Tôi muốn hỏi AI về các ghi chú học tập trên máy. Có một MCP server cho phép đọc và ghi file.

**Xác định ba bên.** Ứng dụng AI: ứng dụng chat trên máy tôi. MCP server: chương trình đọc file, chạy trên chính máy này. Dịch vụ thật: ổ cứng của tôi.

**Bốn câu hỏi.**

1. *Ai viết?* Bản do nhóm làm MCP phát hành, có mã nguồn công khai. Tôi lấy từ trang chính thức, không lấy từ đường dẫn ai đó gửi.
2. *Quyền gì?* Nó hỏi được mở thư mục nào. Tôi chỉ chọn thư mục `ghi-chu`, không chọn cả ổ đĩa, vì ở chỗ khác có ảnh căn cước.
3. *Dữ liệu đi đâu?* Server chạy trên máy tôi, nhưng ghi chú vẫn được gửi tới mô hình trên đám mây. "Server trên máy" không có nghĩa là dữ liệu không rời máy. Ghi chú học tập thì tôi chấp nhận được.
4. *Nội dung của người lạ?* Có vài bài chép từ web. Rủi ro thấp, vì tôi không bật kết nối nào gửi được thư.

**Quyết định.** Bật, giới hạn một thư mục, giữ chế độ hỏi trước khi *ghi* file.

## Cùng làm (We Do): kết nối email

Bạn thấy một bài đăng: "MCP server này giúp AI đọc, gửi và xóa email, cài một phút là xong." Người đăng không rõ là ai. Bạn chỉ cần AI tóm tắt thư mới mỗi sáng.

1. Trong ba bên, dịch vụ thật ở đây là ____.
2. Quyền bạn thật sự cần: ____. Quyền thừa: ____.
3. Hai điều đáng lo nhất: ____ và ____.
4. Bạn làm gì? ____

Gợi ý: đi lần lượt bốn câu hỏi ở mục 5; email là nội dung do ai viết?

Đáp án: (1) Hộp thư của bạn. (2) Đọc; gửi và xóa. (3) Không biết ai viết server; thư của người lạ có thể giấu chỉ dẫn trong khi server có quyền gửi. (4) Không cài bản này. Tìm kết nối do nhà cung cấp email hoặc ứng dụng AI phát hành, và chỉ bật quyền đọc.

## Tự làm (You Do)

1. Có 5 ứng dụng AI và 6 dịch vụ. Cần bao nhiêu bộ nối nếu mỗi cặp một kiểu? Bao nhiêu phần nếu dùng chung một chuẩn?
2. Bạn hỏi "Tháng này tôi tiêu bao nhiêu?", AI lấy số liệu từ bảng tính chi tiêu qua MCP. Chỉ ra ba bên và kể năm bước của yêu cầu.
3. Một bạn định cho AI kết nối kho file của câu lạc bộ, trong đó có danh sách số điện thoại thành viên. Viết câu trả lời cho bốn câu hỏi ở mục 5.
4. Mở phần kết nối (thường tên là "Connectors", "Kết nối" hoặc "Tích hợp") trong một ứng dụng AI bạn dùng. Ghi lại một kết nối và các quyền nó xin.

Đáp án câu 1–3 ở câu 4–6 của `quiz.md`. Câu 4 đạt khi bạn chép đúng danh sách quyền mà ứng dụng hiển thị.

# Lỗi hay gặp

1. **"MCP là một loại AI mới."** MCP không có mô hình nào bên trong. Nghĩ đúng: nó là bản thỏa thuận về cách nối.
2. **"Có MCP là an toàn, vì đó là chuẩn."** Chuẩn cho biết hai bên hiểu nhau, không cho biết bên kia có tốt không. Nghĩ đúng: xét từng server.
3. **"Server chạy trên máy tôi nên dữ liệu không đi đâu."** Kết quả vẫn được đưa vào mô hình, và mô hình thường ở trên đám mây. Nghĩ đúng: hỏi mô hình chạy ở đâu.
4. **"Cho hết quyền một lần cho tiện."** Một lỗi nhỏ khi đó đụng tới mọi thứ. Nghĩ đúng: quyền hẹp trước, thiếu thì thêm.

# Tóm tắt

- MCP là chuẩn mở để ứng dụng AI nối với dữ liệu và công cụ; mỗi bên làm phần của mình một lần.
- Ba bên: ứng dụng AI, MCP server (một chương trình đứng giữa), dịch vụ thật.
- Server đưa ra công cụ, tài nguyên và mẫu prompt.
- MCP không làm mô hình giỏi hơn và không bảo đảm server đáng tin.
- Trước khi bật: ai viết, quyền gì, dữ liệu đi đâu, có đọc nội dung người lạ không.
- Bài tiếp theo: `012-project-ai-study-buddy` — dùng những gì đã học để tự học một chủ đề cùng chatbot.
