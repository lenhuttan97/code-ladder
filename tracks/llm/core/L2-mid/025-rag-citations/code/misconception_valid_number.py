from prompt import check_answer
from retrieve import search

hits = search("Củ sạc được bảo hành bao lâu?")
print(check_answer("Củ sạc được bảo hành 24 tháng [1].", hits))
