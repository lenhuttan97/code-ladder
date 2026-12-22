from depth_and_diameter import tree


def invert(node):
    if node is not None:
        node.left, node.right = invert(node.right), invert(node.left)
    return node


def preorder(node):
    if node is None:
        return []
    return [node.val] + preorder(node.left) + preorder(node.right)


if __name__ == "__main__":
    print(preorder(invert(tree((1, 2, (3, 4, None))))))
