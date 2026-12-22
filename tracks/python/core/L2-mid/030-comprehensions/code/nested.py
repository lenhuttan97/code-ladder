rows = [[1, 2, 3], [4, 5, 6]]

print("flatten:  ", [value for row in rows for value in row])
print("transpose:", [[row[i] for row in rows] for i in range(3)])
print("label:    ", ["even" if value % 2 == 0 else "odd" for value in rows[0]])
