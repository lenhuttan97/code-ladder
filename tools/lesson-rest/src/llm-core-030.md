title: Model Context Protocol (MCP)
+ https://modelcontextprotocol.io/specification/2026-07-28/architecture  # host, client, server (đọc 2026-12-23)
+ https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio  # luật của stdio
+ https://modelcontextprotocol.io/specification/2026-07-28/server/tools  # tool, isError, khuyến nghị người duyệt
+ https://pypi.org/project/mcp/  # Python SDK, bài dùng 2.4.1

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vai trò của host, client và server.
2. Viết một MCP server nhỏ có tool và resource bằng Python SDK.
3. Gọi server đó bằng một client thật, và nối tool của nó vào vòng lặp mô hình.
4. Nêu rủi ro khi nối một server lạ, và cách giới hạn.

# Giải thích

Bài 028 khai báo công cụ ngay trong ứng dụng. Ứng dụng khác muốn dùng lại thì phải chép code. **Model Context Protocol** (MCP) là giao thức chung: viết công cụ một lần thành **server**, ứng dụng nào nói MCP cũng dùng được.

## Ba vai

- **Host**: ứng dụng người dùng chạy (trợ lý, IDE). Nó quyết định nối server nào, được làm gì.
- **Client**: phần trong host giữ kết nối tới **một** server.
- **Server**: chương trình cung cấp **tool** (mô hình gọi), **resource** (dữ liệu để đọc) và **prompt** (mẫu lời nhắc).

## Phiên bản và đường truyền

Bài theo đặc tả **2026-07-28** và SDK `mcp` 2.4.1. Đặc tả này là **không trạng thái**: không còn bước bắt tay `initialize`; mỗi request tự mang phiên bản giao thức trong `_meta`. Hướng dẫn cũ nói khác thì đang nói về đặc tả trước đó.

Tin nhắn là JSON-RPC 2.0. Hai đường truyền chính: **stdio** (host chạy server như tiến trình con, mỗi dòng một tin) và Streamable HTTP (server ở xa). Bài dùng stdio.

# Ví dụ

## Ví dụ mẫu (I Do): server của cửa hàng

@@code server.py

Không phải viết JSON Schema: SDK sinh ra từ **type hint**, và docstring thành mô tả mà mô hình đọc để quyết định gọi. `ToolError` thành kết quả có `isError`, không làm sập server.

`client_demo.py` chạy `server.py` làm tiến trình con và nói chuyện qua stdio:

@@code client_demo.py

@@out client_demo.py

`shipping_fee` có `inner_city` với giá trị mặc định nên không nằm trong danh sách bắt buộc.

## Cái gì chạy trên đường ống

`wire.py` không dùng thư viện client, chỉ ghi một dòng JSON vào stdin của server:

@@func wire.py send

`wire.py` in kết quả:

@@out wire.py

Không có bắt tay trước đó: một request đủ thông tin là server trả lời.

## Nối vào mô hình (vai host)

Host đổi tool của MCP thành tool của Messages API (cùng là tên, mô tả, JSON Schema), rồi chạy vòng lặp của bài 029, chỉ khác là công cụ chạy ở server:

@@func host.py chat

`host.py` chạy một câu hỏi. Mô hình là server giả `fake_claude.py`; server MCP và client là thật:

@@out host.py

`ALLOWED` là danh sách cho phép **của host**. Server thêm công cụ mới thì mô hình cũng không thấy cho tới khi bạn thêm tên.

## Cùng làm (We Do): thêm một tool

Thêm vào `server.py`:

```python
@mcp.____()
def cancel_order(order_id: ____) -> str:
    """Hủy một đơn chưa giao. Chỉ dùng khi người dùng yêu cầu rõ ràng."""
    ...
```

Gợi ý: decorator nào đăng ký công cụ, và kiểu nào để SDK sinh schema đúng?

Đáp án: `tool` (nhớ cặp ngoặc) và `str`. Thêm xong, `host.py` vẫn không đưa nó cho mô hình vì tên chưa có trong `ALLOWED`; công cụ hủy đơn còn cần người duyệt.

## Tự làm (You Do)

1. `to_model_tools(mcp_tools, allowed)`: đổi sang định dạng của mô hình, sắp theo tên.
2. `undescribed(mcp_tools)`: tool nào mô tả quá ngắn.
3. `result_text(result)`: nối mọi khối chữ của một kết quả.

Lời giải (`exercises.py`, kiểm tra bằng `test_server.py`, chạy server thật):

@@code exercises.py

## An toàn

Server là code chạy trên máy bạn, và mô tả cũng như kết quả của nó đi thẳng vào prompt. Đặc tả yêu cầu coi chú thích về tool là không tin được trừ khi server đáng tin, và nên có người duyệt được phép từ chối lời gọi công cụ. Chỉ nối server bạn biết nguồn gốc, cấp quyền tối thiểu, và hỏi người dùng trước thao tác ghi hoặc xóa (bài 037).

# Lỗi hay gặp

**In ra stdout trong server stdio.** stdout là đường truyền của giao thức. Đặc tả cấm ghi vào đó bất cứ thứ gì không phải tin nhắn MCP.

@@code noisy_server.py

Kết quả của `misconception_stdout.py`:

@@out misconception_stdout.py

Dòng in **trước** `mcp.run` nằm lẫn trên đường truyền, client đọc phải thứ không phải JSON. Dòng in **trong** handler thì SDK 2.4.1 đã chuyển sang stderr trong lúc phục vụ. Đừng dựa vào điều đó: SDK khác có thể không làm. Ghi log ra stderr: `print(..., file=sys.stderr)`.

**Quên ngoặc ở decorator.**

@@code broken_decorator.py

@@out broken_decorator.py

**Đưa mọi tool cho mô hình.** Server nhiều công cụ làm prompt dài và tăng cơ hội gọi nhầm; server cập nhật có thể thêm công cụ ghi mà bạn không biết. Lọc theo danh sách cho phép.

**Tưởng MCP server tự nói chuyện với mô hình.** Server không gọi mô hình và không thấy cuộc trò chuyện. Host đứng giữa, và host chịu trách nhiệm.

# Tóm tắt

- Host điều khiển, client giữ một kết nối, server cung cấp tool, resource, prompt.
- Python SDK sinh schema từ type hint và docstring.
- Đặc tả 2026-07-28 không trạng thái; stdio là một dòng JSON mỗi tin, stdout chỉ dành cho giao thức.
- Kết quả từ server là dữ liệu không tin được; lọc tool và hỏi người trước việc nguy hiểm.

Bài tiếp theo: `031-coding-agents-and-skills`, dùng một agent viết code trên repo thật.
=====QUIZ
# Quiz: MCP

Trả lời mà không mở lại bài.

1. Host, client, server: ai quyết định mô hình được dùng công cụ nào?
2. Tool khác resource thế nào?
3. SDK Python lấy schema và mô tả của một tool từ đâu?
4. Trong đặc tả 2026-07-28, client biết và báo phiên bản giao thức bằng cách nào?
5. Tool gặp đơn không tồn tại. Client nhận được gì?
6. Server stdio có `print("loaded")` ở đầu file. Chuyện gì có thể xảy ra? Sửa thế nào?
7. Bạn nối một server bên thứ ba. Nêu hai biện pháp trước khi cho mô hình dùng.
8. MCP server có gọi mô hình không?

<details><summary>Đáp án gợi ý</summary>

1. Host.
2. Tool là hành động mô hình xin gọi; resource là dữ liệu để đọc.
3. Type hint và docstring.
4. Ghi trong `_meta` của từng request; không còn bắt tay `initialize`. Sai hay gặp: nói về `initialize`.
5. Kết quả có `isError: true` kèm thông báo, không phải server sập.
6. Dòng đó nằm trên stdout, client đọc phải thứ không phải JSON. Ghi ra stderr.
7. Danh sách cho phép, người duyệt thao tác ghi, quyền tối thiểu, kiểm tra nguồn gốc.
8. Không, trong mô hình của bài; host gọi mô hình.

</details>
