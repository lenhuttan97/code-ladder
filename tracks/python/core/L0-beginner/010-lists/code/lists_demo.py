scores = [8, 7, 9]
scores.append(10)
scores.remove(7)
scores.sort()
print("Điểm:", scores)
print("Số môn:", len(scores))
print("Môn đầu:", scores[0])
print("Hai môn cuối:", scores[-2:])
print("Có điểm 9 không?", 9 in scores)
scores[0] = 6
print("Sau khi sửa:", scores)
