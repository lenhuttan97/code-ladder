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


print(dict(after["tôi"]))
print(predict("tôi"))
print(predict("thích"))
print(predict("học"))
print(predict("xin"))
