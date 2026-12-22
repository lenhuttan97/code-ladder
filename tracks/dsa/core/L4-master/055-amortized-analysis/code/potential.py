from growth import append_costs


def bank_balance(count):
    """Pay 3 per append. Return the lowest balance ever reached."""
    balance = lowest = 0
    for cost in append_costs(count, lambda c: c * 2):
        balance += 3 - cost
        lowest = min(lowest, balance)
    return lowest


if __name__ == "__main__":
    balance = 0
    for number, cost in enumerate(append_costs(9, lambda c: c * 2), start=1):
        balance += 3 - cost
        print(f"append {number}: cost {cost}, balance {balance}")
    print("lowest balance in 1,000,000 appends:", bank_balance(1_000_000))
