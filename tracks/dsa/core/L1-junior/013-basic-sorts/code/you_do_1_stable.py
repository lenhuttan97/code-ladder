def sort_by_score(rows):
    for i in range(1, len(rows)):
        row = rows[i]
        j = i
        while j > 0 and rows[j - 1][1] > row[1]:
            rows[j] = rows[j - 1]
            j -= 1
        rows[j] = row


rows = [("An", 8), ("Bình", 7), ("Chi", 8), ("Dũng", 7)]
sort_by_score(rows)
print(*[name for name, score in rows])
