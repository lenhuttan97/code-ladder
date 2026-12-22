def height(rows, rows_per_leaf, children_per_page):
    pages = -(-rows // rows_per_leaf)
    levels = 1
    while pages > 1:
        pages = -(-pages // children_per_page)
        levels += 1
    return levels


if __name__ == "__main__":
    for rows in [1_000, 1_000_000, 100_000_000, 1_000_000_000]:
        print(f"{rows:>13,} rows: {height(rows, 100, 400)} levels, binary tree: {rows.bit_length()}")
