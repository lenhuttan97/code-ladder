import unittest

from mvcc import Store
from wal import Crash, LoggedStore


class ConceptTest(unittest.TestCase):
    def test_uncommitted_write_is_invisible_to_others(self):
        store = Store()
        writer, reader = store.begin(), store.begin()
        writer.write("x", 1)
        self.assertEqual(writer.read("x"), 1)
        self.assertIsNone(reader.read("x"))

    def test_vacuum_keeps_the_version_an_open_reader_needs(self):
        store = Store()
        first = store.begin()
        first.write("x", 1)
        first.commit()
        reader = store.begin()
        second = store.begin()
        second.write("x", 2)
        second.commit()
        store.vacuum()
        self.assertEqual(reader.read("x"), 1)

    def test_recovery_never_loses_or_creates_money(self):
        store = LoggedStore()
        store.memory = {"a": 100, "b": 0}
        store.checkpoint()
        store.transfer("a", "b", 10)
        with self.assertRaises(Crash):
            store.transfer("a", "b", 10, crash_before_commit=True)
        store.recover()
        self.assertEqual(store.memory, {"a": 90, "b": 10})


unittest.main()
