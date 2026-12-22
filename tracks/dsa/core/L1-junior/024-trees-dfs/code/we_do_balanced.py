from depth_and_diameter import tree


def is_balanced(root):
    def height_or_fail(node):
        if node is None:
            return 0
        left = height_or_fail(node.left)
        right = height_or_fail(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height_or_fail(root) != -1


if __name__ == "__main__":
    print(is_balanced(tree((1, (2, 3, None), 4))))
    print(is_balanced(tree((1, (2, (3, 4, None), None), 5))))
