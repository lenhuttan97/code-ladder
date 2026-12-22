from depth_and_diameter import tree


def max_depth(node):
    return 1 + max(max_depth(node.left), max_depth(node.right))


max_depth(tree(1))
