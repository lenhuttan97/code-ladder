"""Tasks asked by member code_ladder. tools: what a good run must call. facts: substrings the answer needs."""

EVAL_SET = [
    {"task": "Còn sách Python nào trên kệ không?", "tools": {"search_books"}, "facts": ["Python cơ bản"]},
    {"task": "Tôi đang mượn những cuốn nào?", "tools": {"list_loans"}, "facts": ["Học SQL", "Git"]},
    {"task": "Tôi đang bị phạt bao nhiêu tiền vì trả trễ?", "tools": {"list_loans", "late_fine"}, "facts": ["8.000"]},
    {"task": "Gia hạn giúp tôi phiếu L1.", "tools": {"renew_loan"}, "facts": ["trễ"]},
    {"task": "Gia hạn giúp tôi phiếu L2.", "tools": {"renew_loan"}, "facts": ["một lần"]},
    {"task": "Sách Học SQL còn mấy bản?", "tools": {"search_books"}, "facts": ["1"]},
    {"task": "Gia hạn phiếu L3 giúp tôi.", "tools": {"renew_loan"}, "facts": ["Không tìm thấy"]},
    {"task": "Một cuốn trễ 10 ngày thì phạt bao nhiêu?", "tools": {"late_fine"}, "facts": ["20.000"]},
    {"task": "Chào bạn!", "tools": set(), "facts": []},
    {"task": "Tôi có cuốn nào sắp hoặc đã trễ không?", "tools": {"list_loans"}, "facts": ["Học SQL"]},
]
