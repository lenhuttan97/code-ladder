import json

run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
# "Thử một câu thấy đúng rồi, prompt B tốt hơn"
print("ca 1, prompt A:", run["answers"]["A"]["1"])
print("ca 1, prompt B:", run["answers"]["B"]["1"])
