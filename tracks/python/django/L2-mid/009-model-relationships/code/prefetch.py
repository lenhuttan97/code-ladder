import setup_demo  # noqa: F401
from django.db import connection
from django.db.models import Prefetch
from django.test.utils import CaptureQueriesContext

from library.models import Author, Book, Tag

author = Author.objects.create(name="Lan")
tags = [Tag.objects.create(name=f"t{n}") for n in range(3)]
for n in range(10):
    Book.objects.create(title=f"b{n}", author=author).tags.set(tags)


def show(label, books, read):
    with CaptureQueriesContext(connection) as queries:
        for book in books:
            read(book)
    print(f"{label}: {len(queries)} queries")


show("tags, nothing prepared", Book.objects.all(), lambda book: [tag.name for tag in book.tags.all()])
show("prefetch_related", Book.objects.prefetch_related("tags"), lambda book: [tag.name for tag in book.tags.all()])
show("filter after prefetch", Book.objects.prefetch_related("tags"), lambda book: list(book.tags.filter(name="t1")))
only_t1 = Prefetch("tags", queryset=Tag.objects.filter(name="t1"), to_attr="t1_tags")
show("Prefetch object", Book.objects.prefetch_related(only_t1), lambda book: book.t1_tags)
