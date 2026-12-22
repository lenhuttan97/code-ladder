from bst import insert


def minimum(node):
    while node.left is not None:
        node = node.left
    return node.value


def maximum(node):
    while node.right is not None:
        node = node.right
    return node.value


root = None
for value in [50, 30, 70, 20, 40, 80]:
    root = insert(root, value)
print(minimum(root), maximum(root))
