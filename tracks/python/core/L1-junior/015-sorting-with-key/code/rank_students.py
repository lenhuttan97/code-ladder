def names(rows):
    result = []
    for name, score, year in rows:
        result.append(name)
    return result


students = [
    ("Minh", 8.0, 2005),
    ("An", 9.5, 2006),
    ("Hoa", 8.0, 2004),
    ("Bình", 9.5, 2005),
]

by_year = sorted(students, key=lambda s: s[2])
by_score = sorted(students, key=lambda s: s[1], reverse=True)
ranking = sorted(students, key=lambda s: (-s[1], s[0]))

print("Theo năm sinh:", names(by_year))
print("Điểm cao trước:", names(by_score))
print("Điểm cao trước, trùng thì theo tên:", names(ranking))
print("Danh sách gốc:", names(students))
