import sys

from mcp.server import MCPServer

sys.tracebacklimit = 0
mcp = MCPServer("shop")


@mcp.tool  # parentheses are missing
def get_order_status(order_id: str) -> str:
    return "paid"
