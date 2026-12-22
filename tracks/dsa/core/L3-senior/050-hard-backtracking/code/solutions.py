def solve_n_queens(n: int) -> list[list[str]]:
    result = []
    queens: list[int] = []
    columns: set[int] = set()
    falling: set[int] = set()
    rising: set[int] = set()

    def place(row: int) -> None:
        if row == n:
            result.append(["." * column + "Q" + "." * (n - column - 1) for column in queens])
            return
        for column in range(n):
            if column in columns or row - column in falling or row + column in rising:
                continue
            queens.append(column)
            columns.add(column)
            falling.add(row - column)
            rising.add(row + column)
            place(row + 1)
            queens.pop()
            columns.remove(column)
            falling.remove(row - column)
            rising.remove(row + column)

    place(0)
    return result


def count_queens(n: int) -> int:
    full = (1 << n) - 1

    def place(columns: int, falling: int, rising: int) -> int:
        if columns == full:
            return 1
        count = 0
        free = full & ~(columns | falling | rising)
        while free:
            spot = free & -free
            free ^= spot
            count += place(columns | spot, (falling | spot) << 1, (rising | spot) >> 1)
        return count

    return place(0, 0, 0)


def solve_sudoku(board: list[list[str]]) -> bool:
    rows = [set() for _ in range(9)]
    columns = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty = []
    for row in range(9):
        for column in range(9):
            digit = board[row][column]
            if digit == ".":
                empty.append((row, column))
            else:
                for group in (rows[row], columns[column], boxes[row // 3 * 3 + column // 3]):
                    group.add(digit)

    def options(cell: tuple[int, int]) -> set[str]:
        row, column = cell
        return set("123456789") - rows[row] - columns[column] - boxes[row // 3 * 3 + column // 3]

    def fill() -> bool:
        if not empty:
            return True
        cell = min(empty, key=lambda candidate: len(options(candidate)))
        row, column = cell
        groups = (rows[row], columns[column], boxes[row // 3 * 3 + column // 3])
        empty.remove(cell)
        for digit in options(cell):
            board[row][column] = digit
            for group in groups:
                group.add(digit)
            if fill():
                return True
            for group in groups:
                group.remove(digit)
        board[row][column] = "."
        empty.append(cell)
        return False

    return fill()


def can_partition_k(nums: list[int], k: int) -> bool:
    target, remainder = divmod(sum(nums), k)
    if remainder or max(nums) > target:
        return False
    nums = sorted(nums, reverse=True)
    buckets = [0] * k

    def place(i: int) -> bool:
        if i == len(nums):
            return True
        tried = set()
        for bucket in range(k):
            if buckets[bucket] in tried or buckets[bucket] + nums[i] > target:
                continue
            tried.add(buckets[bucket])
            buckets[bucket] += nums[i]
            if place(i + 1):
                return True
            buckets[bucket] -= nums[i]
        return False

    return place(0)
