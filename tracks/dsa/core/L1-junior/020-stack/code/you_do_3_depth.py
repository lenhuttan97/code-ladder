def max_depth(text):
    # A counter is enough: with one bracket type, only the number waiting matters.
    depth = deepest = 0
    for symbol in text:
        if symbol == "(":
            depth += 1
            deepest = max(deepest, depth)
        elif symbol == ")":
            depth -= 1
    return deepest


print(max_depth("(1+(2*3))"))
