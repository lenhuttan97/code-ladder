import random

from parentheses import is_valid
from we_do_rpn import evaluate
from you_do_1_min_stack import MinStack

rng = random.Random(20)


def slow_valid(text):
    while True:
        shorter = text.replace("()", "").replace("[]", "").replace("{}", "")
        if shorter == text:
            return text == ""
        text = shorter


for _ in range(5000):
    text = "".join(rng.choice("()[]{}") for _ in range(rng.randrange(9)))
    assert is_valid(text) == slow_valid(text)

stack, expected = MinStack(), []
for _ in range(5000):
    if expected and rng.random() < 0.48:
        assert stack.pop() == expected.pop()
    else:
        value = rng.randrange(20)
        stack.push(value)
        expected.append(value)
    if expected:
        assert stack.top() == expected[-1] and stack.get_min() == min(expected)

assert evaluate(["4", "13", "5", "/", "+"]) == 6
assert evaluate(["5"]) == 5
assert evaluate(["6", "-132", "/"]) == 0
print("OK")
