def count_paths(rows, columns):
    # paths[c]: ways to reach column c of the current row
    paths = [1] * columns
    for _ in range(1, rows):
        for c in range(1, columns):
            paths[c] += paths[c - 1]
    return paths[-1]


if __name__ == "__main__":
    print(count_paths(3, 4))
