import weakref


class Node:
    """Exercise 2: the child points back to its parent without keeping it alive."""

    def __init__(self, name, parent=None):
        self.name = name
        self._parent = weakref.ref(parent) if parent else None
        self.children = []
        if parent:
            parent.children.append(self)

    @property
    def parent(self):
        return self._parent() if self._parent else None


if __name__ == "__main__":
    root = Node("root")
    leaf = Node("leaf", root)
    print(leaf.parent.name)
    del root
    print(leaf.parent)
