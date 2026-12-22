def keep_if(numbers, test):
    kept = []
    for number in numbers:
        if test(number):
            kept.append(number)
    return kept


def make_at_least(minimum):
    def check(number):
        return number >= minimum

    return check


scores = [4, 9, 6, 3, 8]
print("Đạt:", keep_if(scores, make_at_least(5)))
print("Số chẵn:", keep_if(scores, lambda number: number % 2 == 0))
