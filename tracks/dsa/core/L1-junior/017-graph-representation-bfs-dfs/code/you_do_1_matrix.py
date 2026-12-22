def to_matrix(vertex_count, edges):
    matrix = [[0] * vertex_count for _ in range(vertex_count)]
    for a, b in edges:
        matrix[a][b] = 1
        matrix[b][a] = 1
    return matrix


for row in to_matrix(3, [(0, 1), (1, 2)]):
    print(row)
