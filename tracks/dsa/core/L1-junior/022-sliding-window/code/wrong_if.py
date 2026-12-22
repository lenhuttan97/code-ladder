def longest_unique(text):
    window = []
    best = 0
    for letter in text:
        if letter in window:
            window.pop(0)
        window.append(letter)
        best = max(best, len(window))
    return best


print(longest_unique("abba"))
