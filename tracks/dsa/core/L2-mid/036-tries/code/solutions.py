from __future__ import annotations


class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        self.is_word = False


class Trie:
    def __init__(self) -> None:
        self._root = TrieNode()

    def insert(self, word: str) -> None:
        node = self._root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._find(prefix) is not None

    def suggest(self, prefix: str, limit: int = 3) -> list[str]:
        """Exercise 1: up to limit words with this prefix, in alphabetical order."""
        found: list[str] = []

        def visit(node: TrieNode, word: str) -> None:
            if len(found) == limit:
                return
            if node.is_word:
                found.append(word)
            for char in sorted(node.children):
                visit(node.children[char], word + char)

        start = self._find(prefix)
        if start:
            visit(start, prefix)
        return found

    def _find(self, prefix: str) -> TrieNode | None:
        node = self._root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return None
        return node


class WordDictionary:
    def __init__(self) -> None:
        self._root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self._root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def search(self, pattern: str) -> bool:
        def matches(node: TrieNode, i: int) -> bool:
            if i == len(pattern):
                return node.is_word
            if pattern[i] == ".":
                return any(matches(child, i + 1) for child in node.children.values())
            child = node.children.get(pattern[i])
            return child is not None and matches(child, i + 1)

        return matches(self._root, 0)


def shortest_root(roots: list[str], word: str) -> str:
    """Exercise 2: replace word by its shortest prefix found in roots."""
    trie = TrieNode()
    for root in roots:
        node = trie
        for char in root:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True
    node = trie
    for i, char in enumerate(word):
        node = node.children.get(char)
        if node is None:
            return word
        if node.is_word:
            return word[:i + 1]
    return word
