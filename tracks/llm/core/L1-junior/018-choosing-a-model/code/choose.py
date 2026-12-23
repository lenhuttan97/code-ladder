# Giá USD/1 triệu token và xếp hạng độ trễ: trang "Models overview", xem ngày 2026-12-23.
MODELS = [
    {"id": "claude-fable-5-2", "input": 8.00, "output": 40.00, "latency": 3, "context": 1_000_000},
    {"id": "claude-opus-5-6", "input": 4.00, "output": 20.00, "latency": 3, "context": 1_000_000},
    {"id": "claude-sonnet-5-6", "input": 2.00, "output": 10.00, "latency": 2, "context": 1_000_000},
    {"id": "claude-haiku-5-5", "input": 0.10, "output": 0.50, "latency": 1, "context": 1_000_000},
]  # latency: 1 nhanh nhất, 3 vừa phải. Giá Haiku là cho prompt tới 100.000 token.


def monthly(model: dict, input_tokens: int, output_tokens: int, calls: int) -> float:
    return (input_tokens * model["input"] + output_tokens * model["output"]) * calls / 1_000_000


def cheapest_passing(models: list, scores: dict, min_score: float, max_latency: int = 3):
    """Rẻ nhất trong các mô hình đạt ngưỡng trên bộ đánh giá CỦA BẠN; không có thì None."""
    passing = [m for m in models if scores.get(m["id"], 0) >= min_score and m["latency"] <= max_latency]
    return min(passing, key=lambda m: m["output"], default=None)


if __name__ == "__main__":
    # Điểm giả định để minh họa cách chọn; hãy thay bằng điểm đo trên bộ đánh giá của bạn.
    scores = {"claude-haiku-5-5": 0.86, "claude-sonnet-5-6": 0.93, "claude-opus-5-6": 0.97}
    for need in (0.80, 0.90, 0.99):
        chosen = cheapest_passing(MODELS, scores, need)
        if chosen is None:
            print(f"ngưỡng {need:.2f}: chưa mô hình nào đạt")
        else:
            print(f"ngưỡng {need:.2f}: {chosen['id']}, {monthly(chosen, 1000, 200, 100_000):,.0f} USD cho 100.000 lượt")
