from retry import backoff

print(sum(backoff(attempt, base=2, cap=20) for attempt in range(1, 6)))
