def average(scores):
    if len(scores) == 0:
        return 0
    total = 0
    for score in scores:
        total = total + score
    return total / len(scores)


print(average([7, 8, 9]))
print(average([]))
