from bst import Node


def is_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not low < node.value < high:
        return False
    return is_bst(node.left, low, node.value) and is_bst(node.right, node.value, high)


if __name__ == "__main__":
    print(is_bst(Node(5, Node(3), Node(8))))
    print(is_bst(Node(5, Node(3, None, Node(9)), Node(8))))
