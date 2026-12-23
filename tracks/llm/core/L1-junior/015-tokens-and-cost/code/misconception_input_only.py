from cost import PRICES, cost

model, input_tokens, output_tokens = "claude-sonnet-5-6", 2_000, 500
print(f"Chỉ tính đầu vào: {input_tokens * PRICES[model][0] / 1_000_000:.4f} USD")
print(f"Tính cả đầu ra:   {cost(model, input_tokens, output_tokens):.4f} USD")
