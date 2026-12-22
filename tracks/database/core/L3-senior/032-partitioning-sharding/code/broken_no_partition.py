from partitions import create, insert

try:
    insert(create(), 1, "2026-04-01", 10)
except ValueError as error:
    print("ERROR:", error)
