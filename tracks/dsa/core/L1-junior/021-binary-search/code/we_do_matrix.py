def search_matrix(matrix, target):
    rows, columns = len(matrix), len(matrix[0])
    low, high = 0, rows * columns - 1
    while low <= high:
        middle = (low + high) // 2
        value = matrix[middle // columns][middle % columns]
        if value == target:
            return True
        if value < target:
            low = middle + 1
        else:
            high = middle - 1
    return False


if __name__ == "__main__":
    matrix = [[1, 3, 5], [7, 9, 11]]
    print(search_matrix(matrix, 9), search_matrix(matrix, 4))
