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
