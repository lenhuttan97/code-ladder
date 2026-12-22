def should_retry(status):
    return status == 429 or status >= 500


print(*[should_retry(status) for status in [200, 404, 429, 503]])
