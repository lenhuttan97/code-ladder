from analyze import percentile

seconds = [1.0] * 94 + [20.0] * 6
print(f"trung bình {sum(seconds) / len(seconds):.2f}s, p95 {percentile(seconds, 95):.0f}s")
