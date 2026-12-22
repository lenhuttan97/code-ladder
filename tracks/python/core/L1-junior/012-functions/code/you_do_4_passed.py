def count_passed(scores, pass_mark=5):
    count = 0
    for score in scores:
        if score >= pass_mark:
            count = count + 1
    return count


scores = [4, 5, 7, 9]
print(count_passed(scores))
print(count_passed(scores, pass_mark=8))
