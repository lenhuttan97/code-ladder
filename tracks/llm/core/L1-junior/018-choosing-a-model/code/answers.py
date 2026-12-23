"""Lời giải phần Tự làm."""


def accuracy(rows: list) -> float:
    return sum(row["answer"] == row["expected"] for row in rows) / len(rows)


def confusions(rows: list) -> dict:
    counts = {}
    for row in rows:
        if row["answer"] != row["expected"]:
            pair = (row["expected"], row["answer"])
            counts[pair] = counts.get(pair, 0) + 1
    return counts


def allowed_licenses(cards: dict, allowed: set) -> list:
    return sorted(name for name, card in cards.items() if card["license"] in allowed)


def fits_context(cards: dict, tokens: int) -> list:
    return sorted(name for name, card in cards.items() if card["context"] >= tokens)
