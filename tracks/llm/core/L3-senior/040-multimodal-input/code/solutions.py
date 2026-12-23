# module: solutions for the exercises
import math

from receipt import Receipt, problems

PATCH = 28
LIMITS = {"standard": (1568, 1568), "high": (2576, 4784)}  # (long edge in px, visual tokens)


def fits(width, height, tier):
    """True when the image is sent to the model without being downscaled."""
    long_edge, tokens = LIMITS[tier]
    return max(width, height) <= long_edge and math.ceil(width / PATCH) * math.ceil(height / PATCH) <= tokens


def encoded_size(raw_bytes):
    """Length of the base64 text for a file of this many bytes."""
    return 4 * math.ceil(raw_bytes / 3)


def route(receipt: Receipt, limit: int = 1_000_000) -> str:
    """Large amounts always go to a person, even when the arithmetic agrees."""
    if problems(receipt) or receipt.total > limit:
        return "review"
    return "auto"
