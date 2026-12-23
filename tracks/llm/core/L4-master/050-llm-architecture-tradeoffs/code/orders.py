# module: find the order code in a message without any model
import re

CASES = [
    ("Đơn DH-1042 trễ rồi", "DH-1042"),
    ("kiểm tra giúp dh 2210 với", "DH-2210"),
    ("mã đơn: DH3301.", "DH-3301"),
    ("Mình chưa đặt đơn nào, chỉ hỏi giá", None),
    ("đơn DH-55 của tôi", None),
    ("hóa đơn số 4410 nhé", None),
    ("đơn đê hát một nghìn không trăm bốn hai", "DH-1042"),
    ("DH-7001 và DH-7002 đều chưa tới", "DH-7001"),
]


def find_code(message):
    match = re.search(r"\bdh[- ]?(\d{4})\b", message, re.IGNORECASE)
    return f"DH-{match[1]}" if match else None


def failures():
    return [(message, find_code(message)) for message, expected in CASES if find_code(message) != expected]
