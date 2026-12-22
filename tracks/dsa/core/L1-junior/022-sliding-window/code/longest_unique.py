def longest_unique(text):
    window = set()
    left = 0
    best = 0
    for right, letter in enumerate(text):
        while letter in window:
            window.remove(text[left])
            left += 1
        window.add(letter)
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(longest_unique("abcabcbb"), longest_unique("bbbb"), longest_unique("pwwkew"), longest_unique(""))
