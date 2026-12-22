class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree(spec):
    if spec is None:
        return None
    if not isinstance(spec, tuple):
        return TreeNode(spec)
    value, left, right = spec
    return TreeNode(value, tree(left), tree(right))


def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))


def diameter(root):
    best = 0

    def depth(node):
        nonlocal best
        if node is None:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best


if __name__ == "__main__":
    root = tree((1, (2, (3, 4, None), (5, None, 6)), 7))
    print(max_depth(root), diameter(root))
