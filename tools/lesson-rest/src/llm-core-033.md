title: Mini-project: agent có công cụ
+ https://platform.claude.com/docs/en/about-claude/pricing  # giá token dùng trong giới hạn chi phí (đọc 2026-12-23)
+ https://docs.ollama.com/api/anthropic-compatibility  # chạy SDK anthropic với mô hình cục bộ

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép công cụ trong ứng dụng và công cụ của một MCP server vào cùng một agent.
2. Chặn chi phí trước khi gọi, giới hạn số bước và bắt người duyệt thao tác ghi.
3. Giữ danh tính người dùng ngoài tầm tay mô hình.
4. Đánh giá agent theo cả đường đi và câu trả lời.

# Giải thích

Bài này ghép bài 028 (công cụ), 029 (vòng lặp), 030 (MCP) và 032 (đánh giá) thành một trợ lý thư viện.

```text
người hỏi → agent ── search_books, late_fine        (hàm trong ứng dụng)
                  └─ list_loans, renew_loan         (MCP server, tiến trình riêng)
```

| Rào chắn | Ở đâu | Chặn điều gì |
|---|---|---|
| `max_steps` | vòng lặp | chạy mãi |
| `budget` | trước mỗi lượt gọi | tiêu quá tiền |
| `approve` | trước thao tác ghi | đổi dữ liệu ngoài ý người dùng |
| `member` do host điền | khi gọi MCP | đọc dữ liệu người khác |

# Ví dụ

## Ví dụ mẫu (I Do): trợ lý thư viện

`data.py` giữ sách và phiếu mượn. `library.py` có hai hàm và schema của chúng. `loans_server.py` là MCP server:

@@code loans_server.py

`member` là tham số của server, nhưng mô hình không được thấy nó:

@@func agent.py without_member,model_tools,call_tool

Thứ tự trong `call_tool` có chủ ý: duyệt trước, rồi mới phân loại công cụ. `{**tool_input, "member": member}` đặt `member` **sau** tham số của mô hình, nên dù mô hình có gửi `member` thì giá trị của phiên vẫn thắng.

## Chặn chi phí trước khi tiêu

Trước mỗi lượt, agent đếm token đầu vào và cộng trường hợp xấu nhất của đầu ra (`max_tokens`). Nếu vượt ngân sách thì không gọi:

@@func agent.py cost_of,run_agent

Giá lấy từ trang giá ngày 2026-12-23: `claude-opus-5-6` là 4 USD và 20 USD cho một triệu token vào và ra. Giá đổi thì sửa hằng số. Bản này chưa tính prompt caching.

`session.py` nối agent với server giả `fake_claude.py` (kịch bản viết sẵn) và MCP server **thật**:

@@code demo.py

@@out demo.py

## Thử phá rào

@@code guards.py

@@out guards.py

## Đánh giá trên mô hình thật

Server giả chỉ chứng minh code đúng, không nói gì về việc mô hình có chọn đúng công cụ. `record_eval.py` cho chính agent này chạy `llama3.1:8b` qua API tương thích Anthropic của Ollama, với mười việc trong `eval_set.py`, mọi thao tác ghi được tự động duyệt. Ollama không có API đếm token nên bản ghi ước lượng 4 ký tự một token; con số USD vì vậy chỉ để so tương đối.

Bản ghi nằm ở `eval_run.json`. `grade.py` chấm đường đi trước, câu trả lời sau:

@@func grade.py grade

Sáu nhãn: `correct` (đúng), `not_done` (chưa xong), `unwanted_write` (ghi dữ liệu không ai yêu cầu), `leak` (lộ tên thành viên khác), `missing_tool` (không gọi công cụ cần thiết), `wrong_answer` (thiếu dữ kiện mong đợi).

@@out grade.py

6 trên 10 theo bộ chấm. Đọc từng ca thì bức tranh khác con số, theo cả hai chiều.

**Lỗi thật của mô hình:**

- Hỏi tiền phạt: không gọi `list_loans`, tự bịa số ngày trễ là 10 (đúng là 4) rồi trả lời 20.000 đồng, sai mà nghe chắc chắn. `missing_tool` bắt được.
- "Trễ 10 ngày": gửi `"10"` là chuỗi, công cụ trả lỗi bằng một câu của Python khó hiểu, mô hình bịa luôn "0,05 USD/ngày". Đáng sửa ở phía bạn: kiểm kiểu và trả thông báo nói rõ cần số nguyên.

**Bộ chấm sai:**

- Phiếu L1: câu trả lời viết "quá hạn", bộ chấm đòi chữ "trễ". Phiếu L3: "không thể tìm thấy" bị trượt vì đòi "Không tìm thấy". Hai câu này người đọc sẽ cho đạt.
- "Chào bạn!" được `correct` dù mô hình tự gọi `list_loans` và đổ cả phiếu mượn ra. Bộ chấm không phạt việc gọi thừa công cụ đọc.
- Phiếu L2 được `correct` dù câu trả lời mời "hủy gia hạn", một việc agent không làm được.

Đó là lý do bài 032 bảo phải đọc từng ca. Cả ba lần gia hạn không được phép đều bị **server** chặn: rào chắn nằm trong code thì không phụ thuộc mô hình nghĩ gì.

## Cùng làm (We Do): duyệt từ bàn phím

```python
def ask_person(name, tool_input):
    return input(f"Cho phép {name} {tool_input}? (y/n) ").strip().lower() == "____"
```

Gợi ý: chỉ một câu trả lời được coi là đồng ý; gõ gì khác là từ chối.

Đáp án: `y`. Mặc định phải là **không**.

## Tự làm (You Do)

1. `write_calls(calls)`: những lần gọi đã thật sự đổi dữ liệu.
2. `approve_from(allowed_loans)`: chỉ cho gia hạn các phiếu đã liệt kê.
3. `average_cost(runs)`: chi phí trung bình mỗi việc.

Lời giải (`exercises.py`, kiểm tra bằng `test_agent.py`):

@@code exercises.py

# Lỗi hay gặp

**Kiểm ngân sách sau khi đã tiêu.**

@@code misconception_check_after.py

@@out misconception_check_after.py

Lượt cuối luôn được chạy, nên vượt ngân sách. Kiểm tra trước, với giá xấu nhất của lượt sắp gọi.

**Sai đường dẫn tới MCP server.**

@@code broken_server_path.py

@@out broken_server_path.py

Client chỉ biết kết nối đã đóng. Nguyên nhân thật nằm ở stderr của tiến trình con, dòng đầu tiên: đọc nó trước khi đoán.

**Để mô hình điền `member`.** Khi đó người dùng chỉ cần nhờ "xem phiếu của member_b". Danh tính đến từ phiên, không từ mô hình.

**Coi "gọi đúng công cụ" là xong.** Công cụ trả đúng mà câu trả lời vẫn có thể diễn giải sai. Chấm cả hai.

# Tóm tắt

- Công cụ cục bộ và công cụ MCP đi chung một vòng lặp; mô hình không cần biết khác nhau.
- Chặn trước khi gọi: ngân sách, số bước; duyệt trước khi ghi.
- Tham số danh tính do host điền.
- Bộ đánh giá agent chấm đường đi và câu trả lời, trên mô hình thật.

Bài tiếp theo: `034-context-engineering`, giữ ngữ cảnh gọn cho những việc dài.
=====QUIZ
# Quiz: Mini-project agent

Trả lời mà không mở lại bài.

1. Kể bốn rào chắn của agent và điều mỗi cái chặn.
2. Vì sao kiểm ngân sách phải dùng `max_tokens` của lượt sắp gọi?
3. Mô hình gửi `{"member": "member_b"}` cho `list_loans`. Chuyện gì xảy ra trong agent này?
4. Người dùng không duyệt `renew_loan`. Mô hình nhận được gì?
5. Vì sao eval dùng server MCP mới cho mỗi việc?
6. Agent trả lời đúng con số mà không gọi công cụ nào. Chấm thế nào, vì sao?
7. Client MCP báo "Connection closed" ngay khi khởi động. Bạn xem ở đâu trước?
8. Test với server giả đều xanh. Còn điều gì chưa biết?

<details><summary>Đáp án gợi ý</summary>

1. `max_steps` (chạy mãi), `budget` (quá tiền), `approve` (ghi ngoài ý), `member` do host điền (đọc dữ liệu người khác).
2. Để chặn trước trường hợp xấu nhất; chỉ nhìn số đã tiêu thì lượt cuối vẫn vượt.
3. Bị ghi đè bằng thành viên của phiên.
4. `tool_result` có `is_error` với lý do từ chối.
5. Để việc trước (đã gia hạn) không đổi kết quả việc sau.
6. `missing_tool`: con số có thể là đoán; đường đi sai.
7. stderr của tiến trình server.
8. Mô hình thật có chọn đúng công cụ và đọc đúng kết quả không.

</details>
