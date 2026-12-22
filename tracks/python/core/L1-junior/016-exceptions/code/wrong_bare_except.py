def average(scores):
    try:
        return sum(scores) / len(score)
    except:
        return 0


print(average([8, 10]))
