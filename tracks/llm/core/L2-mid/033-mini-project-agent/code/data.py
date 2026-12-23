"""A small library: books on the shelf and current loans."""

BOOKS = {
    "Python cơ bản": 3,
    "Python nâng cao": 0,
    "Học SQL": 1,
    "Nhập môn Git": 2,
}

LOANS = {
    "L1": {"member": "code_ladder", "book": "Học SQL", "days_late": 4, "renewals": 0},
    "L2": {"member": "code_ladder", "book": "Nhập môn Git", "days_late": 0, "renewals": 1},
    "L3": {"member": "member_b", "book": "Python cơ bản", "days_late": 0, "renewals": 0},
}
