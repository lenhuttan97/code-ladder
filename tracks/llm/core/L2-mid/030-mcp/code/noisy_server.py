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
