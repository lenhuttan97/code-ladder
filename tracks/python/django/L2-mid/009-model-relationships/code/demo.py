import setup_demo  # noqa: F401
from datetime import date

from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError

from library.models import Author, Book, Loan, Profile, Tag

lan, editor = Author.objects.create(name="Lan"), Author.objects.create(name="Hoa")
sql = Book.objects.create(title="Học SQL", author=lan, editor=editor)
git = Book.objects.create(title="Học Git", author=lan)
beginner = Tag.objects.create(name="beginner")

sql.tags.add(beginner, Tag.objects.create(name="database"))
beginner.books.add(git)
print("books of Lan:", list(lan.books.values_list("title", flat=True)))
print("books tagged beginner:", beginner.books.count(), "| tags of SQL:", sql.tags.count())

minh = User.objects.create_user("minh")
Profile.objects.create(user=minh, phone="0901")
Loan.objects.create(book=sql, reader=minh, borrowed_on=date(2026, 3, 1))
print("one to one:", minh.profile.phone, "| through:", minh.borrowed_books.get().title, minh.loans.get().borrowed_on)
try:
    with transaction.atomic():
        Loan.objects.create(book=sql, reader=minh, borrowed_on=date(2026, 3, 2))
except IntegrityError as error:
    print("IntegrityError:", error)

try:
    lan.delete()
except ProtectedError as error:
    print("PROTECT:", len(error.protected_objects), "books keep the author")
editor.delete()
sql.refresh_from_db()
print("SET_NULL:", sql.editor)
print("CASCADE:", sql.delete())
