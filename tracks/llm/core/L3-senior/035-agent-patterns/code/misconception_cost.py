# Mỗi lượt giả định 800 token vào, 200 token ra, giá claude-sonnet-5-6 (2 và 10 USD/1 triệu)
one_call = (800 * 2 + 200 * 10) / 1_000_000
for name, calls in [("một lượt", 1), ("chaining 2 bước", 2), ("voting 3 phiếu", 3), ("orchestrator 4 worker", 6)]:
    print(f"{name:22} {calls} lượt  {calls * one_call * 100_000:7,.0f} USD / 100.000 yêu cầu")
