from bst import Node


def is_bst(node):
    if node is None:
        return True
    if node.left and node.left.value >= node.value:
        return False
    if node.right and node.right.value <= node.value:
        return False
    return is_bst(node.left) and is_bst(node.right)


print(is_bst(Node(5, Node(3, None, Node(9)), Node(8))))
