from solutions import count_queens, solve_n_queens


def queens_without_diagonals(n):
    def place(row, columns):
        return 1 if row == n else sum(place(row + 1, columns | {c}) for c in range(n) if c not in columns)

    return place(0, frozenset())


def queens_saving_the_live_list(n):
    result, queens = [], []

    def place(row):
        if row == n:
            result.append(queens)
            return
        for column in range(n):
            if all(column != c and row - r != abs(column - c) for r, c in enumerate(queens)):
                queens.append(column)
                place(row + 1)
                queens.pop()

    place(0)
    return result


print("no diagonals:", queens_without_diagonals(4), "expected", count_queens(4))
print("saved the live list:", queens_saving_the_live_list(4), "expected", [
    [row.index("Q") for row in board] for board in solve_n_queens(4)])
