def longest(words):
    best = ""
    for word in words:
        if len(word) > len(best):
            best = word
    return best


assert longest([]) == ""
print(longest(["ba", "chuối", "ổi"]))
