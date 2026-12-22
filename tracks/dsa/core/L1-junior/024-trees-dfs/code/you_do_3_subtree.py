from depth_and_diameter import tree
from you_do_2_same import same


def has_subtree(node, sub):
    if node is None:
        return sub is None
    return same(node, sub) or has_subtree(node.left, sub) or has_subtree(node.right, sub)


if __name__ == "__main__":
    print(has_subtree(tree((3, (4, 1, 2), 5)), tree((4, 1, 2))))
    print(has_subtree(tree((3, (4, 1, (2, 0, None)), 5)), tree((4, 1, 2))))
