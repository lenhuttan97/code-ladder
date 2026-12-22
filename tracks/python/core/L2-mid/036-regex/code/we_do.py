import re

PHONE = re.compile(r"0\d{9}")


def is_phone(text):
    return PHONE.fullmatch(text) is not None


print([is_phone(text) for text in ("0901234567", "090123456", "0901234567x", "1901234567")])
