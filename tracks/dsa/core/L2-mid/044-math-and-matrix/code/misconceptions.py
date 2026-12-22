from solutions import set_zeroes, spiral_order


def transpose_twice(matrix):
    n = len(matrix)
    for row in range(n):
        for col in range(n):
            matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
    return matrix


def zeroes_while_scanning(matrix):
    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            if matrix[row][col] == 0:
                matrix[row] = [0] * len(matrix[0])
                for line in matrix:
                    line[col] = 0
    return matrix


def spiral_without_checks(matrix):
    top, bottom, left, right, result = 0, len(matrix) - 1, 0, len(matrix[0]) - 1, []
    while top <= bottom and left <= right:
        result += [matrix[top][c] for c in range(left, right + 1)]
        result += [matrix[r][right] for r in range(top + 1, bottom + 1)]
        result += [matrix[bottom][c] for c in range(right - 1, left - 1, -1)]
        result += [matrix[r][left] for r in range(bottom - 1, top, -1)]
        top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
    return result


print("transpose twice:", transpose_twice([[1, 2], [3, 4]]))
fixed = [[1, 0, 1], [1, 1, 1]]
print("zero while scanning:", zeroes_while_scanning([[1, 0, 1], [1, 1, 1]]), end=" ")
set_zeroes(fixed)
print("| correct:", fixed)
print("spiral, one row:", spiral_without_checks([[1, 2, 3]]), "| correct:", spiral_order([[1, 2, 3]]))
