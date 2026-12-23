from agent import TOOLS, run, scripted_model

print("1. 'the model runs the function'")
del TOOLS["check_stock"]
try:
    run(scripted_model, "Shop còn vở không?")
except KeyError as error:
    print("  without the program's function the loop fails: KeyError", error)

print("2. a plan can pass every check and still teach something false")
from plan import PLAN, review

wrong = {**PLAN, "goal": "giải thích rằng mô hình tự chạy công cụ"}
print("  problems found:", review(wrong))
