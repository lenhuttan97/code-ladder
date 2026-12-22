from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def level_order(root: TreeNode | None) -> list[list[int]]:
    levels = []
    queue = deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            queue.extend(child for child in (node.left, node.right) if child)
        levels.append(level)
    return levels


def right_side_view(root: TreeNode | None) -> list[int]:
    return [level[-1] for level in level_order(root)]


def is_valid_bst(root: TreeNode | None) -> bool:
    def within(node: TreeNode | None, low: float, high: float) -> bool:
        if node is None:
            return True
        return (
            low < node.val < high
            and within(node.left, low, node.val)
            and within(node.right, node.val, high)
        )

    return within(root, float("-inf"), float("inf"))


def lowest_common_ancestor(root: TreeNode, p: int, q: int) -> TreeNode:
    node = root
    while True:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node


def kth_smallest(root: TreeNode | None, k: int) -> int:
    path: list[TreeNode] = []
    node = root
    while True:
        while node:
            path.append(node)
            node = node.left
        node = path.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right


def good_nodes(root: TreeNode | None) -> int:
    def count(node: TreeNode | None, highest: float) -> int:
        if node is None:
            return 0
        highest = max(highest, node.val)
        return (node.val == highest) + count(node.left, highest) + count(node.right, highest)

    return count(root, float("-inf"))


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    position = {value: i for i, value in enumerate(inorder)}
    values = iter(preorder)

    def build(low: int, high: int) -> TreeNode | None:
        if low > high:
            return None
        root = TreeNode(next(values))
        middle = position[root.val]
        root.left = build(low, middle - 1)
        root.right = build(middle + 1, high)
        return root

    return build(0, len(inorder) - 1)
