from estimate import connections_needed, table_bytes


def days_until_full(disk_bytes, used_bytes, rows_per_day, bytes_per_row, keep_free=0.2):
    """Exercise 2: days left before the disk passes its safe limit."""
    usable = disk_bytes * (1 - keep_free) - used_bytes
    return int(usable // table_bytes(rows_per_day, bytes_per_row))


if __name__ == "__main__":
    print("connections:", connections_needed(400, 0.02))
    print("days left:", days_until_full(500e9, 200e9, 1_000_000, 300))
    print("log table after 30 days:", round(table_bytes(10_000_000 * 30, 150) / 1e9), "GB")
