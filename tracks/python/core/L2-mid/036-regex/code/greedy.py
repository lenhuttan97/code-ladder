import re

html = "<b>một</b> và <b>hai</b>"
print("greedy:", re.findall(r"<b>(.*)</b>", html))
print("lazy:  ", re.findall(r"<b>(.*?)</b>", html))
print("class: ", re.findall(r"<b>([^<]*)</b>", html))
