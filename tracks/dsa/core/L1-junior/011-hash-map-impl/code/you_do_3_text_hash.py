def text_hash(text):
    h = 0
    for ch in text:
        h = (h * 31 + ord(ch)) % 2**32
    return h


# Adding ord() alone would give anagrams such as "ab" and "ba" the same hash.
print(text_hash("ab"))
print(text_hash("ba"))
