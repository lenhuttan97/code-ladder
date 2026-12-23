"""MCP server for loans. `member` is filled in by the host, not by the model."""
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from data import LOANS

mcp = MCPServer("loans", version="1.0.0")


@mcp.tool()
def list_loans(member: str) -> dict:
    """Các phiếu mượn của thành viên đang hỏi: mã phiếu, tên sách, số ngày trễ, số lần đã gia hạn."""
    return {
        loan_id: {k: v for k, v in loan.items() if k != "member"}
        for loan_id, loan in LOANS.items()
        if loan["member"] == member
    }


@mcp.tool()
def renew_loan(member: str, loan_id: str) -> str:
    """Gia hạn thêm 7 ngày cho một phiếu mượn. Chỉ gia hạn được một lần và khi chưa trễ."""
    loan = LOANS.get(loan_id)
    if loan is None or loan["member"] != member:
        raise ToolError(f"Không tìm thấy phiếu {loan_id}.")
    if loan["days_late"] > 0:
        raise ToolError(f"Phiếu {loan_id} đã trễ, không gia hạn được.")
    if loan["renewals"] >= 1:
        raise ToolError(f"Phiếu {loan_id} đã gia hạn một lần.")
    loan["renewals"] += 1
    return f"Đã gia hạn phiếu {loan_id} thêm 7 ngày."


if __name__ == "__main__":
    mcp.run(transport="stdio")
