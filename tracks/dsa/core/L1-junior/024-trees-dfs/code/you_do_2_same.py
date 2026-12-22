from depth_and_diameter import tree


def same(a, b):
    if a is None or b is None:
        return a is b
    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)


if __name__ == "__main__":
    print(same(tree((1, 2, None)), tree((1, 2, None))))
    print(same(tree((1, 2, None)), tree((1, None, 2))))
