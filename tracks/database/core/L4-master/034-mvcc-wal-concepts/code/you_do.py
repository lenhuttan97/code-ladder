from mvcc import Store, WriteConflict


def sell_with_retry(store, before_write=lambda: None):
    """Exercise 2: start again with a fresh snapshot after a conflict."""
    while True:
        transaction = store.begin()
        amount = transaction.read("stock")
        before_write()
        try:
            transaction.write("stock", amount - 1)
        except WriteConflict:
            store.active.remove(transaction)
            before_write = lambda: None
            continue
        transaction.commit()
        return amount - 1


def replay(disk, log):
    """Exercise 3: the state after recovery."""
    memory, pending = dict(disk), {}
    for record in log:
        if record == ("commit",):
            memory |= pending
            pending = {}
        else:
            pending[record[1]] = record[2]
    return memory


if __name__ == "__main__":
    store = Store()
    setup = store.begin()
    setup.write("stock", 10)
    setup.commit()
    print("stock:", sell_with_retry(store, before_write=lambda: sell_with_retry(store)))

    log = [("set", "a", 1), ("commit",), ("set", "a", 2), ("set", "b", 3)]
    print(replay({"a": 0, "b": 0}, log))
