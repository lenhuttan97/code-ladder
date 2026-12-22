waiting = []
for symbol in ")(":
    if symbol == "(":
        waiting.append(symbol)
    else:
        waiting.pop()
