from estimate import GB, peak_per_second, table_bytes

messages_per_day = 1_000_000 * 20
print(f"peak writes: {peak_per_second(messages_per_day, 5):.0f}/s")
print(f"one year: {table_bytes(messages_per_day * 365, 300) / GB:.0f} GB")
