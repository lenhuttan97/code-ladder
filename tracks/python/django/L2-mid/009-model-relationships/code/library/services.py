from datetime import date

from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.db.models import QuerySet

from library.models import Book, Loan


class AlreadyBorrowed(Exception):
    pass


def borrow(book: Book, reader: User, today: date) -> Loan:
    try:
        with transaction.atomic():
            return Loan.objects.create(book=book, reader=reader, borrowed_on=today)
    except IntegrityError as error:
        raise AlreadyBorrowed(book.title) from error


def available_books() -> QuerySet[Book]:
    return Book.objects.exclude(loans__in=Loan.objects.filter(returned_on=None))


def books_with_all_tags(*names: str) -> QuerySet[Book]:
    books = Book.objects.all()
    for name in names:
        books = books.filter(tags__name=name)
    return books
