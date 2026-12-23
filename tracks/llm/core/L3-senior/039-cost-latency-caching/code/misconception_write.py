from cost import cost

once = {"input_tokens": 1_000_000, "output_tokens": 0}
written = {"input_tokens": 0, "cache_creation_input_tokens": 1_000_000, "output_tokens": 0}
print(f"Gửi một lần, không cache: {cost('claude-sonnet-5-6', once):.2f} USD")
print(f"Gửi một lần, có ghi cache: {cost('claude-sonnet-5-6', written):.2f} USD")
