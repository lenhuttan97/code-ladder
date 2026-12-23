"""The two tools that live inside the application."""
from data import BOOKS

FINE_PER_DAY = 2_000


def search_books(keyword):
    """Titles containing the keyword, with copies available."""
    return {title: copies for title, copies in BOOKS.items() if keyword.lower() in title.lower()}


def late_fine(days_late):
    if days_late < 0:
        raise ValueError("days_late phải từ 0 trở lên")
    return days_late * FINE_PER_DAY


FUNCTIONS = {"search_books": search_books, "late_fine": late_fine}

TOOLS = [
    {
        "name": "search_books",
        "description": "Tìm sách theo một phần tên, trả về tên và số bản còn trên kệ (0 là đã cho mượn hết).",
        "input_schema": {"type": "object", "properties": {"keyword": {"type": "string"}}, "required": ["keyword"]},
    },
    {
        "name": "late_fine",
        "description": "Tính tiền phạt trả muộn (đồng) cho MỘT cuốn theo số ngày trễ. Lấy số ngày trễ từ list_loans.",
        "input_schema": {"type": "object", "properties": {"days_late": {"type": "integer"}}, "required": ["days_late"]},
    },
]
