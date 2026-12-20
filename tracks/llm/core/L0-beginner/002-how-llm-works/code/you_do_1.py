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

print(after["học"].most_common(2))
