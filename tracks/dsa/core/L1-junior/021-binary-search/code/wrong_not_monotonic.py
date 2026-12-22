from search import first_true

answers = [False, True, False, False, True]
print(first_true(0, 4, lambda i: answers[i]))
