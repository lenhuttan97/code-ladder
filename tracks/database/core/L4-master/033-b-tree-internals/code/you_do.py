from btree import BTree
from height import height


def split_positions(keys, capacity):
    """Exercise 1: which inserts cause at least one split?"""
    tree, positions = BTree(capacity), []
    for key in keys:
        before = tree.splits
        tree.insert(key)
        if tree.splits > before:
            positions.append(key)
    return positions


def lookup_cost(rows, wanted, rows_per_leaf, children_per_page):
    """Exercise 2: pages read by `wanted` separate lookups and by one range scan."""
    levels = height(rows, rows_per_leaf, children_per_page)
    separate = wanted * levels
    scan = levels + -(-wanted // rows_per_leaf) - 1
    return separate, scan


def largest_table(levels, rows_per_leaf, children_per_page):
    """Exercise 3: the most rows a tree with this many levels can hold."""
    return rows_per_leaf * children_per_page ** (levels - 1)


if __name__ == "__main__":
    print(split_positions([1, 2, 3, 4, 5, 6, 7], capacity=2))
    print(lookup_cost(1_000_000, 1_000, 100, 400))
    print(f"{largest_table(3, 100, 400):,}")
