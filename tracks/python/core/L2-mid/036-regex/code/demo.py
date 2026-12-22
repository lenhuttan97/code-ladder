import re

text = "Đơn DH-1024 giao 2026-03-01, đơn DH-7 giao 2026-04-15."

print(re.search(r"DH-\d+", text).group())
print(re.findall(r"DH-\d+", text))
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})", text))
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", text))
