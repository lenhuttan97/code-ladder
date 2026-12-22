class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


def contains(node, value):
    while node is not None and node.value != value:
        node = node.left if value < node.value else node.right
    return node is not None


def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


if __name__ == "__main__":
    root = None
    for value in [50, 30, 70, 20, 40, 80]:
        root = insert(root, value)
    print("pre ", preorder(root))
    print("in  ", inorder(root))
    print("post", postorder(root))
    print(contains(root, 40), contains(root, 45), "cao", height(root))
