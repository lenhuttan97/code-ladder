"""Business rules only: no files, no printing."""


def total_by_product(rows: list[dict[str, str]]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for row in rows:
        amount = int(row["quantity"]) * int(row["price"])
        totals[row["product"]] = totals.get(row["product"], 0) + amount
    return totals
