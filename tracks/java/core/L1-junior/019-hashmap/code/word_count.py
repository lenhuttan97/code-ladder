sentence = "the cat and the dog and the bird"
counts = {}
for word in sentence.split(" "):
    counts[word] = counts.get(word, 0) + 1
for word in sorted(counts):
    print(f"{word}={counts[word]}")
