PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(text):
    waiting = []
    for symbol in text:
        if symbol not in PAIRS:
            waiting.append(symbol)
        elif not waiting or waiting.pop() != PAIRS[symbol]:
            return False
    return not waiting


if __name__ == "__main__":
    for text in ["{[()]}", "([)]", "((", "))"]:
        print(text, is_valid(text))
