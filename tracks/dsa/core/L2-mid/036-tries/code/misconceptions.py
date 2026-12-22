from solutions import Trie

trie = Trie()
trie.insert("banana")
print("search ban:", trie.search("ban"), "| starts_with ban:", trie.starts_with("ban"))


def search_without_flag(trie, word):
    return trie._find(word) is not None


print("search without is_word:", search_without_flag(trie, "ban"))

shared = dict.fromkeys(["a", "b"], [])
shared["a"].append(1)
print("shared default:", shared)
