import sqlite3
import unittest

from repository import Book, BookRepository, DuplicateTitle


class RepositoryTest(unittest.TestCase):
    def setUp(self):
        conn = sqlite3.connect(":memory:")
        self.addCleanup(conn.close)
        self.books = BookRepository(conn)
        self.books.create_schema()

    def test_add_and_find(self):
        saved = self.books.add(Book("Học SQL", 90_000))
        self.assertEqual(self.books.find(saved.id), saved)
        self.assertIsNone(self.books.find(99))

    def test_errors(self):
        self.books.add(Book("Học SQL", 90_000))
        with self.assertRaises(DuplicateTitle):
            self.books.add(Book("Học SQL", 1))
        with self.assertRaises(sqlite3.IntegrityError):
            self.books.add(Book("Miễn phí", 0))

    def test_change_price(self):
        saved = self.books.add(Book("Học Git", 60_000))
        self.assertTrue(self.books.change_price(saved.id, 50_000))
        self.assertFalse(self.books.change_price(99, 50_000))
        self.assertEqual(self.books.cheaper_than(55_000), [Book("Học Git", 50_000, saved.id)])

    def test_import_is_all_or_nothing(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.books.import_all([Book("A", 1), Book("B", 2), Book("A", 3)])
        self.assertEqual(self.books.cheaper_than(1_000), [])


if __name__ == "__main__":
    unittest.main()
