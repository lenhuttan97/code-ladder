import cProfile
import pstats

from slow_report import load_orders


def fast_report(orders):
    """Exercise 2: one pass."""
    totals = {}
    for order in orders:
        totals[order["customer"]] = totals.get(order["customer"], 0) + order["total"]
    return totals


def calls_made(function, *arguments):
    """Exercise 1: how many function calls does this make?"""
    with cProfile.Profile() as profile:
        function(*arguments)
    return pstats.Stats(profile).total_calls


if __name__ == "__main__":
    from slow_report import build_report
    orders = load_orders()
    print("same result:", fast_report(orders) == build_report(orders))
    print("calls:", calls_made(build_report, orders), "before,", calls_made(fast_report, orders), "after")
