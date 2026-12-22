from math import inf


class TreeNode:
    def __init__(self, value: int, left: "TreeNode | None" = None, right: "TreeNode | None" = None) -> None:
        self.value = value
        self.left = left
        self.right = right


def max_path_sum(root: TreeNode | None) -> float:
    best = -inf

    def best_arm(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left = max(0, best_arm(node.left))
        right = max(0, best_arm(node.right))
        best = max(best, node.value + left + right)
        return node.value + max(left, right)

    best_arm(root)
    return best


def serialize(root: TreeNode | None) -> str:
    parts: list[str] = []

    def write(node: TreeNode | None) -> None:
        if node is None:
            parts.append("#")
            return
        parts.append(str(node.value))
        write(node.left)
        write(node.right)

    write(root)
    return ",".join(parts)


def deserialize(text: str) -> TreeNode | None:
    parts = iter(text.split(","))

    def read() -> TreeNode | None:
        part = next(parts)
        if part == "#":
            return None
        node = TreeNode(int(part))
        node.left = read()
        node.right = read()
        return node

    return read()


def find_words(board: list[str], words: list[str]) -> list[str]:
    trie: dict = {}
    for word in words:
        node = trie
        for char in word:
            node = node.setdefault(char, {})
        node["word"] = word

    grid = [list(row) for row in board]
    found = []

    def explore(row: int, column: int, parent: dict) -> None:
        char = grid[row][column]
        node = parent.get(char)
        if node is None:
            return
        if "word" in node:
            found.append(node.pop("word"))
        grid[row][column] = ""
        for next_row, next_column in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= next_row < len(grid) and 0 <= next_column < len(grid[0]):
                explore(next_row, next_column, node)
        grid[row][column] = char
        if not node:
            del parent[char]

    for row in range(len(grid)):
        for column in range(len(grid[0])):
            explore(row, column, trie)
    return found


def diameter(root: TreeNode | None) -> int:
    best = 0

    def depth(node: TreeNode | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best


def max_path(root: TreeNode | None) -> list[int]:
    best: tuple[float, list[int]] = (-inf, [])

    def best_arm(node: TreeNode | None) -> tuple[int, list[int]]:
        nonlocal best
        if node is None:
            return 0, []
        left_sum, left = max((0, []), best_arm(node.left), key=lambda arm: arm[0])
        right_sum, right = max((0, []), best_arm(node.right), key=lambda arm: arm[0])
        total = node.value + left_sum + right_sum
        if total > best[0]:
            best = (total, left[::-1] + [node.value] + right)
        arm_sum, arm = max((left_sum, left), (right_sum, right), key=lambda arm: arm[0])
        return node.value + arm_sum, [node.value] + arm

    best_arm(root)
    return best[1]
