# module: solutions for the exercises
import math


def perplexity(loss):
    """How many equally likely choices a loss of this size corresponds to."""
    return math.exp(loss)


def top_k(logits, k):
    """Keep the k highest logits of each row, set the others to -inf."""
    smallest_kept = logits.topk(k, dim=-1).values[..., -1, None]
    return logits.masked_fill(logits < smallest_kept, float("-inf"))


def diagnose(history):
    """Name the shape of a curve given as (step, train loss, validation loss) rows."""
    (_, start, _), (_, train_loss, val_loss) = history[0], history[-1]
    if not math.isfinite(train_loss) or train_loss > start:
        return "diverged"
    if train_loss > start / 2:
        return "underfit"
    if val_loss > 1.5 * train_loss:
        return "overfit"
    return "ok"
