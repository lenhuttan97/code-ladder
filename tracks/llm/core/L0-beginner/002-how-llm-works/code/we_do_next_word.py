from collections import Counter, defaultdict

text = """tôi thích học lập trình
tôi thích ăn phở
tôi thích học tiếng anh
tôi muốn ăn phở
hôm nay tôi học lập trình"""

after = defaultdict(Counter)
for line in text.split("\n"):
    words = line.split()
    for current, following in zip(words, words[1:]):
        after[current][following] += 1


def predict(word):
    if word not in after:
        return None
    return after[word].most_common(1)[0][0]


def generate(start, length):
    result = [start]
    for _ in range(length):
        next_word = predict(result[-1])
        if next_word is None:
            break
        result.append(next_word)
    return " ".join(result)


print(generate("tôi", 4))
