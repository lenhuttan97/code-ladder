def longest(words):
    best = ""
    for word in words:
        if len(word) > len(best):
            best = word
        else:
            best = words[0]
    return best


print(longest(["ba", "chuối", "ổi"]))
