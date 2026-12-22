import gc
import unittest
import weakref

from you_do import Node


class NodeTest(unittest.TestCase):
    def test_tree_is_freed_without_the_cycle_collector(self):
        gc.disable()
        self.addCleanup(gc.enable)
        root = Node("root")
        Node("leaf", root)
        seen = weakref.ref(root)
        del root
        self.assertIsNone(seen())

    def test_parent_is_reachable_while_it_lives(self):
        root = Node("root")
        self.assertIs(Node("leaf", root).parent, root)


unittest.main()
