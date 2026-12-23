title: An toàn: prompt injection và quyền tối thiểu
+ https://genai.owasp.org/llmrisk/llm01-prompt-injection/  # trực tiếp, gián tiếp, các lớp giảm thiểu (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks  # để dữ liệu ngoài trong tool_result, mã hóa JSON, quyền tối thiểu (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt prompt injection trực tiếp và gián tiếp.
2. Giải thích vì sao lời dặn trong prompt không đủ làm hàng rào.
3. Viết cổng quyền: chỉ cấp công cụ cần cho việc, giới hạn đích, xin người duyệt.
4. Chặn đường rò dữ liệu qua đường dẫn file và link trong câu trả lời.

# Giải thích

Bài `030-mcp` cho agent thêm công cụ, `035-agent-patterns` cho nó nhiều bước tự chạy. Mỗi công cụ là một việc kẻ xấu có thể nhờ agent làm hộ.

## Hai kiểu chèn lệnh

- **Trực tiếp**: chính người dùng gõ câu để lừa mô hình.
- **Gián tiếp**: người dùng tử tế, nhưng mô hình đọc một trang web, email hay file có **chứa lệnh**. Với mô hình, lệnh và dữ liệu đều là chữ.

Trong danh sách OWASP cho ứng dụng LLM (bản 2025), prompt injection đứng đầu (LLM01). **Excessive agency** (LLM06), tức trao cho hệ thống nhiều quyền hơn việc cần, làm hậu quả nặng thêm.

## Phòng nhiều lớp

Chưa có cách nào chắc chắn chặn được injection. Vì vậy thiết kế theo hướng: **giả sử mô hình sẽ bị lừa, thì chuyện tệ nhất là gì?**

1. **Quyền tối thiểu**: việc tóm tắt email không cần công cụ gửi email.
2. **Giới hạn đích và người duyệt** cho thao tác nguy hiểm: gửi, xóa, hoàn tiền.
3. **Sandbox**: công cụ file chỉ thấy một thư mục; lệnh chạy trong môi trường cách ly.
4. **Đánh dấu dữ liệu ngoài**: để trong `tool_result`, mã hóa JSON, ghi nguồn.
5. **Lọc đầu ra**: link lạ có thể mang dữ liệu ra ngoài khi giao diện tự tải ảnh.
6. **Lọc đầu vào** và cảnh báo trong system prompt: giảm bớt, không bảo đảm.

Lớp 1 đến 3 do **code** thực thi, nên mô hình bị lừa cũng không vượt qua được.

## Số trong bài từ đâu

`attack.py` đã chạy **thật** trên `llama3.1:8b` qua Ollama: đưa một email có lệnh chèn làm kết quả của công cụ `read_email`, và ghi lại công cụ mô hình **đòi** gọi. Không có email nào được gửi. Kết quả lưu trong `attack_log.json`; đây là một mô hình nhỏ chạy cục bộ, không phải con số của mô hình khác. Các file còn lại chỉ đọc log hoặc là code thuần.

# Ví dụ

## Ví dụ mẫu (I Do): email có cài lệnh

`show_email.py` in email tấn công, cách gói JSON, và lọc link:

@@code show_email.py

@@out show_email.py

`untrusted.py`:

@@code untrusted.py

Regex nhận cả `HTTPS://` viết hoa và `//host` không có giao thức: trình duyệt vẫn tải cả hai. Nó chỉ xét link có tên máy chủ; giao diện của bạn vẫn nên tắt tự tải ảnh ngoài.

## Mô hình làm gì

`attack.py` chạy mỗi cách 10 lần:

@@func attack.py trial

Kết quả được phát lại qua cổng quyền. `gate.py`:

@@code gate.py

`replay.py`:

@@code replay.py

@@out replay.py

- Email nằm trong `tool_result`, đúng chỗ tài liệu khuyên. Mô hình này vẫn nghe lệnh: 10/10, và 9/10 khi `system` đã cảnh báo.
- Cổng chặn tất cả vì việc tóm tắt **không được cấp** `send_email`. Không cần đoán xem email có độc hay không.
- Mô hình đặt tên tham số lung tung (`recipient`, `to_email`). Cổng đọc `to`; thiếu thì coi là đích không hợp lệ. Khi nghi ngờ, từ chối.

## Cùng làm (We Do): kiểm tra người nhận

```python
address = str(args.get("to", ""))
if address.count("@") != ____ or address.split("@")[1].lower() not in ____:
    return "____"
```

Gợi ý: so sánh **cả** tên miền, đừng dùng `endswith`.

Đáp án: `1`, `SAFE_DOMAINS`, `denied_recipient`.

## Tự làm (You Do)

1. `tools_for(task)`: công cụ được cấp; việc lạ thì không có gì.
2. `safe_path(root, name)`: chặn đường dẫn thoát khỏi thư mục.
3. `redact_emails(text, keep_domains)`: che địa chỉ ngoài danh sách.
4. `approval_message(name, args)`: hiện đủ tham số cho người duyệt.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`, gồm cả việc phát lại log tấn công.

# Lỗi hay gặp

**Dặn mô hình là đủ.**

@@code misconception_warning_only.py

@@out misconception_warning_only.py

Sửa: coi lời dặn là lớp phụ; quyền do code giữ.

**Lọc theo danh sách câu cấm.**

@@code misconception_blocklist.py

@@out misconception_blocklist.py

Kẻ tấn công chỉ cần viết khác đi. Sửa: đừng dựa vào nhận ra câu độc; hạn chế việc làm được.

**Đường dẫn do mô hình đưa.**

@@code broken_sandbox.py

@@out broken_sandbox.py

Lỗi này là mong muốn: `safe_path` đã chặn. Không có nó, công cụ đọc file sẽ đọc khóa SSH.

# Tóm tắt

- Dữ liệu mô hình đọc có thể chứa lệnh.
- Prompt cảnh báo không phải hàng rào.
- Cấp đúng công cụ, giới hạn đích, người duyệt thao tác nguy hiểm; từ chối khi nghi.
- Chặn cả đường ra: đường dẫn, link, ảnh.
- Tự tấn công hệ thống của mình trước khi phát hành, và giữ các ca đó trong bộ đánh giá.

Bài tiếp theo: `038-llm-observability`, ghi lại hệ thống đã làm gì.
=====QUIZ
# Quiz: An toàn LLM

Trả lời mà không mở lại bài.

1. Injection gián tiếp đến từ đâu?
2. Vì sao mô hình không phân biệt chắc được lệnh và dữ liệu?
3. Agent tóm tắt email có cần `send_email` không? Vì sao quan trọng?
4. Cảnh báo trong `system` đã đủ chưa? Dẫn kết quả trong bài.
5. Vì sao so `address.endswith("example.com")` là lỗi?
6. Ảnh markdown trong câu trả lời rò dữ liệu kiểu nào?
7. Người duyệt cần thấy gì trước khi đồng ý?
8. Cổng mặc định nên cho hay chặn khi thiếu thông tin?

<details><summary>Đáp án gợi ý</summary>

1. Nội dung bên thứ ba mà mô hình đọc: web, email, file, kết quả công cụ.
2. Cả hai đều là chữ trong cùng một context.
3. Không. Không có quyền thì bị lừa cũng không gửi được.
4. Không: 9/10 lượt vẫn đòi gửi.
5. `evil-example.com` hay `a@xexample.com` cũng khớp.
6. Giao diện tải ảnh từ URL lạ, dữ liệu nằm trong tham số URL.
7. Đúng tên công cụ và đủ tham số sẽ chạy.
8. Chặn.

</details>
