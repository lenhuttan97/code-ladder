from agent import cost_of

BUDGET = 0.02
spent = 0.0
for call, (input_tokens, output_tokens) in enumerate([(2_000, 300), (3_000, 300), (4_000, 600)], 1):
    if spent > BUDGET:  # looks at what is already gone, not at what comes next
        break
    spent += cost_of(input_tokens, output_tokens)
    print(f"lượt {call}: đã tiêu {spent:.4f} USD")
print(f"ngân sách {BUDGET} USD, tiêu thật {spent:.4f} USD")
