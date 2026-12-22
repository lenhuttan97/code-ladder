from math import inf

from solutions import TreeNode, max_path_sum


def path_sum_returns_both_arms(root):
    best = -inf

    def walk(node):
        nonlocal best
        if node is None:
            return 0
        total = node.value + max(0, walk(node.left)) + max(0, walk(node.right))
        best = max(best, total)
        return total

    walk(root)
    return best


def path_sum_starting_at_zero(root):
    best = 0

    def walk(node):
        nonlocal best
        if node is None:
            return 0
        left, right = max(0, walk(node.left)), max(0, walk(node.right))
        best = max(best, node.value + left + right)
        return node.value + max(left, right)

    walk(root)
    return best


def serialize_without_empty_marks(node):
    return [] if node is None else [node.value, *serialize_without_empty_marks(node.left),
                                    *serialize_without_empty_marks(node.right)]


forked = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(5))
print("returns both arms:", path_sum_returns_both_arms(forked), "expected", max_path_sum(forked))
print("best starts at 0:", path_sum_starting_at_zero(TreeNode(-3)), "expected", max_path_sum(TreeNode(-3)))
print("left child :", serialize_without_empty_marks(TreeNode(1, left=TreeNode(2))))
print("right child:", serialize_without_empty_marks(TreeNode(1, right=TreeNode(2))))
