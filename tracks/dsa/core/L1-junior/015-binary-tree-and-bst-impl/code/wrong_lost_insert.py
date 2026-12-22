from bst import Node, inorder


def insert(node, value):
    if node is None:
        node = Node(value)
    elif value < node.value:
        insert(node.left, value)
    else:
        insert(node.right, value)


root = Node(5)
insert(root, 3)
print(inorder(root))
