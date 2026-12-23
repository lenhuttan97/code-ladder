---
title: "Model Context Protocol (MCP)"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L2-mid/028-tool-calling
status: verified
scene3d: null
sources:
  - https://modelcontextprotocol.io/docs/getting-started/intro
  - https://modelcontextprotocol.io/docs/develop/build-server
  - https://modelcontextprotocol.io/specification/2026-07-28/changelog
  - https://modelcontextprotocol.io/specification/2026-07-28/architecture  # host, client, server (đọc 2026-12-23)
  - https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio  # luật của stdio
  - https://modelcontextprotocol.io/specification/2026-07-28/server/tools  # tool, isError, khuyến nghị người duyệt
  - https://pypi.org/project/mcp/  # Python SDK, bài dùng 2.4.1
video:
  youtube: null
  tiktok: null
---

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

```python
"""An MCP server with two tools and one resource, over stdio."""
import sys

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("shop", version="1.0.0")

ORDERS = {"A100": "shipping", "A101": "delivered"}


@mcp.tool()
def get_order_status(order_id: str) -> str:
    """Trạng thái (paid, shipping, delivered) của một đơn hàng theo mã, ví dụ A100."""
    if order_id not in ORDERS:
        raise ToolError(f"Không có đơn {order_id}.")
    print(f"looked up {order_id}", file=sys.stderr)  # stdout belongs to the protocol
    return ORDERS[order_id]


@mcp.tool()
def shipping_fee(total: int, inner_city: bool = True) -> int:
    """Phí giao hàng (đồng). Miễn phí từ 300.000 đồng nội thành, 700.000 đồng đi tỉnh."""
    fee, free_from = (20_000, 300_000) if inner_city else (35_000, 700_000)
    return 0 if total >= free_from else fee


@mcp.resource("shop://policy")
def policy() -> str:
    """Chính sách đổi trả."""
    return "Đổi trong 15 ngày, trả trong 30 ngày."


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Không phải viết JSON Schema: SDK sinh ra từ **type hint**, và docstring thành mô tả mà mô hình đọc để quyết định gọi. `ToolError` thành kết quả có `isError`, không làm sập server.

`client_demo.py` chạy `server.py` làm tiến trình con và nói chuyện qua stdio:

```python
import asyncio
import sys

from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(command=sys.executable, args=["server.py"])


async def main():
    async with Client(SERVER) as client:
        print("giao thức:", client.protocol_version)
        print("server:", client.server_info.name, client.server_info.version)
        for tool in (await client.list_tools()).tools:
            print("công cụ:", tool.name, tool.input_schema["properties"], "bắt buộc:", tool.input_schema.get("required"))
        ok = await client.call_tool("get_order_status", {"order_id": "A100"})
        print("A100:", ok.content[0].text, ok.is_error)
        bad = await client.call_tool("get_order_status", {"order_id": "Z9"})
        print("Z9:", bad.content[0].text, bad.is_error)
        resource = await client.read_resource("shop://policy")
        print("resource:", resource.contents[0].text)


if __name__ == "__main__":
    asyncio.run(main())
```

```
giao thức: 2026-07-28
server: shop 1.0.0
công cụ: get_order_status {'order_id': {'type': 'string'}} bắt buộc: ['order_id']
công cụ: shipping_fee {'total': {'type': 'integer'}, 'inner_city': {'default': True, 'type': 'boolean'}} bắt buộc: ['total']
A100: shipping False
Z9: Error executing tool get_order_status: Không có đơn Z9. True
resource: Đổi trong 15 ngày, trả trong 30 ngày.
```

`shipping_fee` có `inner_city` với giá trị mặc định nên không nằm trong danh sách bắt buộc.

## Cái gì chạy trên đường ống

`wire.py` không dùng thư viện client, chỉ ghi một dòng JSON vào stdin của server:

```python
def send(server, request_id, method, **params):
    request = {"jsonrpc": "2.0", "id": request_id, "method": method, "params": {**params, "_meta": META}}
    server.stdin.write(json.dumps(request) + "\n")
    server.stdin.flush()
    return server.stdout.readline().strip()
```

`wire.py` in kết quả:

```
{
  "content": [
    {
      "text": "delivered",
      "type": "text"
    }
  ],
  "isError": false,
  "resultType": "complete",
  "structuredContent": {
    "result": "delivered"
  },
  "_meta": {
    "io.modelcontextprotocol/serverInfo": {
      "name": "shop",
      "version": "1.0.0"
    }
  }
}
```

Không có bắt tay trước đó: một request đủ thông tin là server trả lời.

## Nối vào mô hình (vai host)

Host đổi tool của MCP thành tool của Messages API (cùng là tên, mô tả, JSON Schema), rồi chạy vòng lặp của bài 029, chỉ khác là công cụ chạy ở server:

```python
async def chat(model_client, mcp_client, question, max_steps=5):
    tools = [
        {"name": t.name, "description": t.description, "input_schema": t.input_schema}
        for t in (await mcp_client.list_tools()).tools
        if t.name in ALLOWED
    ]
    messages = [{"role": "user", "content": question}]
    for _ in range(max_steps):
        response = model_client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")
        results = []
        for block in (b for b in response.content if b.type == "tool_use"):
            if block.name not in ALLOWED:
                content, failed = f"Công cụ {block.name} không được phép.", True
            else:
                outcome = await mcp_client.call_tool(block.name, block.input)
                content = "".join(c.text for c in outcome.content if c.type == "text")
                failed = outcome.is_error
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": content, "is_error": failed})
        messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": results}]
    raise RuntimeError("too many steps")
```

`host.py` chạy một câu hỏi. Mô hình là server giả `fake_claude.py`; server MCP và client là thật:

```
Đáp: Đơn A100 đang được giao.
công cụ gửi cho mô hình: ['get_order_status', 'shipping_fee']
kết quả gửi lại: shipping
```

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

```python
"""Solutions for the You Do exercises."""


def to_model_tools(mcp_tools, allowed):
    """Model tool definitions for the allowed MCP tools, sorted by name."""
    return [
        {"name": t.name, "description": t.description, "input_schema": t.input_schema}
        for t in sorted(mcp_tools, key=lambda t: t.name)
        if t.name in allowed
    ]


def undescribed(mcp_tools):
    """Tools whose description is too short to tell a model when to use them."""
    return [t.name for t in mcp_tools if len((t.description or "").split()) < 5]


def result_text(result):
    """All text blocks of a tool result, one per line."""
    return "\n".join(c.text for c in result.content if c.type == "text")
```

## An toàn

Server là code chạy trên máy bạn, và mô tả cũng như kết quả của nó đi thẳng vào prompt. Đặc tả yêu cầu coi chú thích về tool là không tin được trừ khi server đáng tin, và nên có người duyệt được phép từ chối lời gọi công cụ. Chỉ nối server bạn biết nguồn gốc, cấp quyền tối thiểu, và hỏi người dùng trước thao tác ghi hoặc xóa (bài 037).

# Lỗi hay gặp

**In ra stdout trong server stdio.** stdout là đường truyền của giao thức. Đặc tả cấm ghi vào đó bất cứ thứ gì không phải tin nhắn MCP.

`noisy_server.py`:

```python
"""A server that prints to stdout before serving: the mistake, not an example to copy."""
from mcp.server import MCPServer

mcp = MCPServer("noisy")


@mcp.tool()
def ping() -> str:
    """Trả về pong."""
    print("handling ping", flush=True)  # inside a handler
    return "pong"


if __name__ == "__main__":
    print("starting server", flush=True)  # before mcp.run
    mcp.run(transport="stdio")
```

Kết quả của `misconception_stdout.py`:

```
dòng 1 trên stdout: starting server
JSONDecodeError: Expecting value
dòng 2 trên stdout: {"jsonrpc":"2.0","id":1,"result":{"content":[{"tex ...
trên stderr: ['handling ping']
```

Dòng in **trước** `mcp.run` nằm lẫn trên đường truyền, client đọc phải thứ không phải JSON. Dòng in **trong** handler thì SDK 2.4.1 đã chuyển sang stderr trong lúc phục vụ. Đừng dựa vào điều đó: SDK khác có thể không làm. Ghi log ra stderr: `print(..., file=sys.stderr)`.

**Quên ngoặc ở decorator.**

`broken_decorator.py`:

```python
import sys

from mcp.server import MCPServer

sys.tracebacklimit = 0
mcp = MCPServer("shop")


@mcp.tool  # parentheses are missing
def get_order_status(order_id: str) -> str:
    return "paid"
```

```
TypeError: The @tool decorator was used incorrectly. Did you forget to call it? Use @tool() instead of @tool
```

**Đưa mọi tool cho mô hình.** Server nhiều công cụ làm prompt dài và tăng cơ hội gọi nhầm; server cập nhật có thể thêm công cụ ghi mà bạn không biết. Lọc theo danh sách cho phép.

**Tưởng MCP server tự nói chuyện với mô hình.** Server không gọi mô hình và không thấy cuộc trò chuyện. Host đứng giữa, và host chịu trách nhiệm.

# Tóm tắt

- Host điều khiển, client giữ một kết nối, server cung cấp tool, resource, prompt.
- Python SDK sinh schema từ type hint và docstring.
- Đặc tả 2026-07-28 không trạng thái; stdio là một dòng JSON mỗi tin, stdout chỉ dành cho giao thức.
- Kết quả từ server là dữ liệu không tin được; lọc tool và hỏi người trước việc nguy hiểm.

Bài tiếp theo: `031-coding-agents-and-skills`, dùng một agent viết code trên repo thật.
