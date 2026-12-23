# module: solutions for the exercises


def cache_bytes(layers, d_model, tokens, bytes_per_number=2, batch=1):
    """Keys and values of every layer: 2 x d_model numbers per token and layer."""
    return batch * layers * 2 * d_model * tokens * bytes_per_number


def attention_scores(prompt, new, cached):
    """Scores for one head of one layer while generating `new` tokens after `prompt` tokens."""
    if cached:
        return prompt * prompt + sum(prompt + i for i in range(1, new))
    return sum((prompt + i) ** 2 for i in range(new))


def longest_fit(memory_bytes, layers, d_model, batch, bytes_per_number=2):
    """The largest context, in tokens, whose cache fits for a whole batch."""
    return memory_bytes // cache_bytes(layers, d_model, 1, bytes_per_number, batch)
