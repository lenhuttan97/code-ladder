from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase

from library.models import Author, Book, Tag
from library.services import AlreadyBorrowed, available_books, books_with_all_tags, borrow


class LibraryTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        author = Author.objects.create(name="Lan")
        cls.sql, cls.git = (Book.objects.create(title=title, author=author) for title in ("SQL", "Git"))
        cls.minh, cls.hoa = (User.objects.create_user(name) for name in ("minh", "hoa"))

    def test_one_book_one_borrower(self):
        loan = borrow(self.sql, self.minh, date(2026, 3, 1))
        with self.assertRaises(AlreadyBorrowed):
            borrow(self.sql, self.hoa, date(2026, 3, 2))
        self.assertEqual(list(available_books()), [self.git])

        loan.returned_on = date(2026, 3, 3)
        loan.save()
        borrow(self.sql, self.hoa, date(2026, 3, 4))
        self.assertEqual(self.sql.loans.count(), 2)

    def test_books_with_all_tags(self):
        easy, new = (Tag.objects.create(name=name) for name in ("easy", "new"))
        self.sql.tags.set([easy, new])
        self.git.tags.set([easy])
        self.assertEqual(set(books_with_all_tags("easy")), {self.sql, self.git})
        self.assertEqual(list(books_with_all_tags("easy", "new")), [self.sql])
