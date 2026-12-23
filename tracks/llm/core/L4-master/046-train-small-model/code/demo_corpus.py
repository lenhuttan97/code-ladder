import math

from corpus import WORDS, all_sentences, split

sentences = all_sentences()
train_sentences, val_sentences = split()
print(f"sentences: {len(sentences)} (train {len(train_sentences)}, held out {len(val_sentences)})")
print(f"vocabulary: {len(WORDS)} words")
for sentence in train_sentences[:3]:
    print(" ", " ".join(sentence))
print(f"loss of guessing blindly: {math.log(len(WORDS)):.2f}")
print(f"lowest possible loss on random correct sentences: {math.log(len(sentences)) / 7:.2f}")
