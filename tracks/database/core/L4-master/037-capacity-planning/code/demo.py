from estimate import GB, average_per_second, connections_needed, index_bytes, peak_per_second, table_bytes

orders_per_day = 200_000
years = 3
rows = orders_per_day * 365 * years

print(f"rows after {years} years: {rows:,}")
print(f"average writes: {average_per_second(orders_per_day):.1f}/s")
print(f"peak writes (x10): {peak_per_second(orders_per_day, 10):.0f}/s")

table = table_bytes(rows, bytes_per_row=200)
indexes = 3 * index_bytes(rows, key_bytes=8)
print(f"table: {table / GB:.0f} GB, three indexes: {indexes / GB:.0f} GB")

copies = 2
backups = 7
total = (table + indexes) * (copies + backups)
print(f"with {copies} copies and {backups} daily backups: {total / GB:.0f} GB")

reads = peak_per_second(orders_per_day * 50, 10)
print(f"peak reads (50 per order): {reads:.0f}/s")
print(f"connections busy at 5 ms per query: {connections_needed(reads, 0.005):.0f}")
