from collections import Counter


def rotate(matrix: list[list[int]]) -> None:
    """Rotate a square matrix 90 degrees clockwise in place."""
    n = len(matrix)
    for row in range(n):
        for col in range(row + 1, n):
            matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
    for line in matrix:
        line.reverse()


def spiral_order(matrix: list[list[int]]) -> list[int]:
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        result.extend(matrix[top][col] for col in range(left, right + 1))
        top += 1
        result.extend(matrix[row][right] for row in range(top, bottom + 1))
        right -= 1
        if top <= bottom:
            result.extend(matrix[bottom][col] for col in range(right, left - 1, -1))
            bottom -= 1
        if left <= right:
            result.extend(matrix[row][left] for row in range(bottom, top - 1, -1))
            left += 1
    return result


def power(base: float, exponent: int) -> float:
    if exponent < 0:
        base, exponent = 1 / base, -exponent
    result = 1.0
    while exponent:
        if exponent % 2:
            result *= base
        base *= base
        exponent //= 2
    return result


def set_zeroes(matrix: list[list[int]]) -> None:
    rows, cols = len(matrix), len(matrix[0])
    first_col_has_zero = any(matrix[row][0] == 0 for row in range(rows))
    for row in range(rows):
        for col in range(1, cols):
            if matrix[row][col] == 0:
                matrix[row][0] = matrix[0][col] = 0
    for row in range(rows - 1, -1, -1):
        for col in range(1, cols):
            if matrix[row][0] == 0 or matrix[0][col] == 0:
                matrix[row][col] = 0
        if first_col_has_zero:
            matrix[row][0] = 0


def multiply(a: str, b: str) -> str:
    digits = [0] * (len(a) + len(b))
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            total = digits[i + j + 1] + int(a[i]) * int(b[j])
            digits[i + j + 1] = total % 10
            digits[i + j] += total // 10
    return "".join(map(str, digits)).lstrip("0") or "0"


class DetectSquares:
    def __init__(self) -> None:
        self._points: Counter[tuple[int, int]] = Counter()

    def add(self, point: list[int]) -> None:
        self._points[tuple(point)] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        return sum(
            amount * self._points[x, other_y] * self._points[other_x, y]
            for (other_x, other_y), amount in self._points.items()
            if other_x != x and abs(other_x - x) == abs(other_y - y)
        )
