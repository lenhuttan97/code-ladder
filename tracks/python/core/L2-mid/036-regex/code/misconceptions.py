import re

print("match only checks the start:", bool(re.match(r"\d{4}", "2026abc")), bool(re.fullmatch(r"\d{4}", "2026abc")))
print("unescaped dot:", bool(re.fullmatch(r"a.vn", "axvn")), bool(re.fullmatch(r"a\.vn", "axvn")))
print("findall with a group:", re.findall(r"(ab)+", "ababab"), re.findall(r"(?:ab)+", "ababab"))
try:
    re.search(r"\d+", "no digits").group()
except AttributeError as error:
    print("AttributeError:", error)
print("user text as a pattern:", re.findall("1+1", "1+1 = 11"), re.findall(re.escape("1+1"), "1+1 = 11"))
