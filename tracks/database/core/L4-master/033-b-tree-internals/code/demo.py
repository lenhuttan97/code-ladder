from btree import BTree

tree = BTree(capacity=4)
for key in [10, 20, 30, 40]:
    tree.insert(key)
print("4 keys   ", list(tree.levels()))

tree.insert(25)
print("insert 25", list(tree.levels()))

for key in [50, 60, 35, 70, 80, 90, 45, 55, 65]:
    tree.insert(key)
for depth, pages in enumerate(tree.levels()):
    print(f"level {depth}  ", pages)

print("contains 55:", tree.contains(55))
print("between 35 and 60:", tree.between(35, 60))
