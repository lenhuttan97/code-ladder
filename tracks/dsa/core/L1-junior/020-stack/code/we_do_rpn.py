OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: int(a / b),
}


def evaluate(tokens):
    numbers = []
    for token in tokens:
        if token not in OPERATIONS:
            numbers.append(int(token))
            continue
        right = numbers.pop()
        left = numbers.pop()
        numbers.append(OPERATIONS[token](left, right))
    return numbers.pop()


if __name__ == "__main__":
    print(evaluate(["8", "2", "-", "3", "*"]))
    print(evaluate(["-7", "2", "/"]))
