# USD cho một triệu token (vào, ra). Trang giá chính thức, xem ngày 2026-12-23.
PRICES = {
    "claude-opus-5-6": (4.00, 20.00),
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),  # prompt tới 100.000 token
}
HAIKU_LONG = (0.50, 2.50)  # prompt trên 100.000 token


def cost(model: str, input_tokens: int, output_tokens: int) -> float:
    input_price, output_price = PRICES[model]
    if model == "claude-haiku-5-5" and input_tokens > 100_000:
        input_price, output_price = HAIKU_LONG
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


if __name__ == "__main__":
    # Một trợ lý: 2.000 token vào, 500 token ra, 10.000 lượt mỗi ngày.
    for model in PRICES:
        one = cost(model, 2_000, 500)
        print(f"{model:18} {one:.5f} USD/lượt  {one * 10_000 * 30:8,.0f} USD/tháng")
