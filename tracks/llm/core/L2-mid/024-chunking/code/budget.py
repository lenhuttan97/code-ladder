from chunking import STRATEGIES
from evaluate import found_within
from questions import QUESTIONS

budgets = [400, 800, 1600]
print(f"{'cách chia':16}" + "".join(f"{b:>6}" for b in budgets))
for name in STRATEGIES:
    print(f"{name:16}" + "".join(f"{found_within(name, b):>6}" for b in budgets))
print("trên", len(QUESTIONS), "câu hỏi")
