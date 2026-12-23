title: Context engineering: chọn, nén, tách và lưu
+ https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents  # context rot, lấy đúng lúc, compaction, ghi chú, agent con (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/context-editing  # xóa kết quả công cụ phía server, beta (đọc 2026-12-23)
+ https://platform.claude.com/docs/en/build-with-claude/context-windows  # mọi thứ trong request đều chiếm cửa sổ (đọc 2026-12-23)

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao context dài vừa tốn tiền vừa giảm chất lượng.
2. Áp dụng bốn cách: chọn, nén, tách, lưu ra ngoài, và nói cái giá của từng cách.
3. Xóa kết quả công cụ cũ mà vẫn giữ lịch sử hợp lệ.
4. Viết bộ nhớ ngoài an toàn với tên file do mô hình chọn.

# Giải thích

Bài `029-agent-loop` cho agent chạy nhiều bước: mỗi bước thêm một lời gọi công cụ và kết quả của nó vào `messages`. Sau vài chục bước, phần lớn context là dữ liệu cũ. Bài `015-tokens-and-cost` cắt lịch sử chat; agent cần cách tinh hơn.

**Context engineering** là việc chọn đưa gì vào context ở **mỗi** lượt gọi. Context có hạn, và càng dài thì mô hình càng khó nhớ đúng từng chi tiết (hiện tượng thường gọi là **context rot**). Mục tiêu là ít token nhất mà vẫn đủ để làm đúng.

## Bốn cách

| Cách | Làm gì | Cái giá |
|---|---|---|
| **Chọn** | Chỉ đưa mục lục hay đường dẫn; agent đọc khi cần | Thêm bước, có thể đọc thiếu |
| **Nén** | Xóa kết quả cũ, hoặc tóm tắt lịch sử (**compaction**) | Mất chi tiết |
| **Tách** | Giao việc cho agent con có context riêng, nhận về tóm tắt | Thêm request, thêm tiền |
| **Lưu** | Ghi chú ra file, đọc lại khi cần | Agent phải biết ghi đúng điều |

Nên thử cách nhẹ trước: xóa kết quả công cụ cũ mất ít hơn tóm tắt cả cuộc trò chuyện.

## Một luật của Messages API

Mỗi `tool_result` phải đi sau đúng khối `tool_use` cùng `id`. Khi cắt lịch sử, giữ hoặc bỏ **cả cặp**; hoặc giữ cặp và chỉ rút ngắn nội dung kết quả.

## Làm ở server

Claude API có **context editing** (beta, header `context-management-2025-06-27`): bạn gửi nguyên lịch sử, server xóa kết quả cũ trước khi mô hình đọc. API còn có compaction phía server, là lựa chọn tài liệu khuyên dùng trước cho hội thoại dài. Tự sửa lịch sử ở client trên các mô hình mới có thể làm hỏng các khối `thinking` cũ; làm ở server thì không.

## Số trong bài từ đâu

Lịch sử trong `history.py` viết sẵn; các câu trả lời đến từ server giả `fake_claude.py`; số token là ước lượng 4 ký tự một token. Server giả **không** xóa gì theo `context_management` và không đánh giá chất lượng tóm tắt. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): một lịch sử, bốn cách

`context.py`:

@@code context.py

`history.py` dựng lịch sử của một agent đã đọc ba tài liệu `docs/refund.md`, `docs/shipping.md`, `docs/warranty.md`. `compare.py`:

@@code compare.py

@@out compare.py

- Kết quả công cụ chiếm gần hết: xóa hai cái cũ đã bớt hơn nửa.
- Tóm tắt còn ít hơn nữa, nhưng chỉ đúng bằng những gì bản tóm tắt giữ lại.
- Mục lục rẻ nhất, đổi lại agent phải đọc lại khi cần.

## Xóa ở server

@@code server_side.py

@@out server_side.py

`trigger` 30.000 token nghĩa là lịch sử nhỏ trong ví dụ sẽ chưa bị xóa gì ngay cả với API thật. `keep` giữ 3 cặp mới nhất.

## Tách: agent con

@@code subagent.py

@@out subagent.py

Ba request đầu mang một tài liệu mỗi cái; request cuối chỉ mang ba dòng ghi chú. Tổng token gửi đi **không giảm**, lại thêm ba lượt gọi. Cái được là context của agent chính gọn, và mỗi agent con chỉ thấy việc của nó.

## Lưu: ghi chú ngoài

@@code notes.py

Tên ghi chú do mô hình chọn, nên coi như đầu vào không tin được: `_path` chỉ nhận tên nằm ngay trong thư mục.

## Cùng làm (We Do): xóa mà vẫn giữ cặp

```python
def shorten(block):
    if block.get("type") == "____" and block["____"] in old:
        return {**block, "____": CLEARED}
    return block
```

Gợi ý: chỉ nội dung thay đổi, `id` giữ nguyên.

Đáp án: `tool_result`, `tool_use_id`, `content`.

## Tự làm (You Do)

1. `select_docs(question, index)`: tên tài liệu có từ khóa nằm trong câu hỏi.
2. `needs_compaction(tokens, window, ratio=0.8)`: đã tới ngưỡng chưa.
3. `keep_recent(messages, summary, turns)`: tóm tắt ở đầu, giữ nguyên `turns` cặp cuối, vai vẫn luân phiên.
4. `append_note(path, line)`: thêm một dòng vào file ghi chú.

Lời giải:

@@code answers.py

Kiểm tra trong `test_answers.py`. Bài 3 áp dụng cho chat chữ; lịch sử có công cụ thì phải cắt ở ranh giới cặp.

# Lỗi hay gặp

**Cắt rời một cặp.**

@@code misconception_drop_pair.py

@@out misconception_drop_pair.py

API thật từ chối lịch sử như vậy. Sửa: cắt cả cặp, hoặc chỉ rút nội dung.

**Tin rằng tóm tắt giữ đủ.**

@@code misconception_lossy.py

@@out misconception_lossy.py

Sửa: nói rõ trong prompt tóm tắt điều gì phải giữ, lưu điều quan trọng ra ghi chú, và có ca kiểm tra hỏi lại chi tiết sau khi nén.

**Ghi file theo tên mô hình đưa.**

@@code broken_note_name.py

@@out broken_note_name.py

Lỗi này là cố ý: không có kiểm tra, mô hình (hoặc kẻ chèn lệnh vào tài liệu) ghi được ra ngoài thư mục. Bài `037-llm-security` nói tiếp.

# Tóm tắt

- Context là ngân sách: ít token nhất mà vẫn đủ.
- Chọn, nén, tách, lưu; mỗi cách có cái giá.
- Giữ cặp `tool_use` và `tool_result`.
- Đo lại chất lượng sau khi nén, đừng chỉ đo token.

Bài tiếp theo: `035-agent-patterns`, chọn mẫu agent đơn giản nhất đủ dùng.
=====QUIZ
# Quiz: Context engineering

Trả lời mà không mở lại bài.

1. Vì sao không cứ dùng cửa sổ 1 triệu token mà nhồi hết vào?
2. Kể bốn cách quản lý context và một cái giá của mỗi cách.
3. Vì sao thử xóa kết quả công cụ cũ trước khi tóm tắt cả lịch sử?
4. Bỏ tin `assistant` chứa `tool_use` mà giữ `tool_result` thì sao?
5. Agent con có làm giảm tổng số token không? Nó giúp gì?
6. Tên ghi chú do mô hình chọn: kiểm tra gì?
7. Context editing phía server khác tự cắt ở client ở điểm nào?
8. Làm sao biết bản tóm tắt đã làm mất điều cần thiết?

<details><summary>Đáp án gợi ý</summary>

1. Tốn tiền, chậm, và độ chính xác giảm khi context dài.
2. Chọn (thêm bước), nén (mất chi tiết), tách (thêm request), lưu (phải ghi đúng điều).
3. Mất ít thông tin hơn, và có thể đọc lại.
4. Lịch sử không hợp lệ, API từ chối.
5. Không nhất thiết; nó giữ context của agent chính gọn và tập trung.
6. Đường dẫn đã chuẩn hóa phải nằm ngay trong thư mục ghi chú.
7. Client giữ nguyên lịch sử, server lọc trước khi mô hình đọc; khối thinking không bị hỏng.
8. Ca kiểm tra hỏi đúng chi tiết đó sau khi nén.

</details>
