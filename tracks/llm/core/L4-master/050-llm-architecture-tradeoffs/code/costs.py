# module: what a request costs. Prices in USD per million tokens, read on 2026-12-23
PRICES = {  # Claude Haiku 5.5, prompts up to 100,000 tokens
    "input": 0.10,
    "output": 0.50,
    "cache_read": 0.01,
}
MINIMUM_CACHED = 512  # shorter prefixes are not cached on this model


def tokens(text):
    """Rough estimate, 4 characters per token. Use count_tokens for real numbers."""
    return max(1, len(text) // 4)


def monthly(requests, input_tokens, output_tokens, cached_tokens=0, prices=PRICES):
    """USD per month. cached_tokens is the part of the input read from the prompt cache."""
    if cached_tokens < MINIMUM_CACHED:
        cached_tokens = 0
    per_request = (
        (input_tokens - cached_tokens) * prices["input"]
        + cached_tokens * prices["cache_read"]
        + output_tokens * prices["output"]
    ) / 1e6
    return requests * per_request


def break_even_requests(server_per_month, input_tokens, output_tokens):
    """Requests per month above which a fixed-price server is cheaper than the API."""
    return server_per_month / monthly(1, input_tokens, output_tokens)
