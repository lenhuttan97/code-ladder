from solutions import TreeNode, is_valid_bst


def bst_checks_children_only(node):
    if node is None:
        return True
    if node.left and node.left.val >= node.val:
        return False
    if node.right and node.right.val <= node.val:
        return False
    return bst_checks_children_only(node.left) and bst_checks_children_only(node.right)


tree = TreeNode(5, TreeNode(3, TreeNode(1), TreeNode(9)), TreeNode(8))
print("children only:", bst_checks_children_only(tree))
print("with bounds:  ", is_valid_bst(tree))
